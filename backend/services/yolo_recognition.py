"""
YOLOv8-based Animal Recognition Service
Provides real computer vision-based animal detection and breed classification.
"""

import os
import logging
from typing import Dict, List, Tuple, Optional
import numpy as np
from PIL import Image
import cv2
from ultralytics import YOLO
import torch

from database.animal_database import AnimalDatabase

logger = logging.getLogger(__name__)

class YOLOAnimalRecognition:
    """
    YOLOv8-based animal recognition service for cattle and domestic animals.
    """
    
    def __init__(self):
        self.animal_db = AnimalDatabase()
        self.yolo_model = None
        self.device = 'cuda' if torch.cuda.is_available() else 'cpu'
        self.confidence_threshold = 0.25
        self.iou_threshold = 0.45
        
        # Animal class mappings (YOLOv8 COCO classes relevant to our use case)
        self.animal_classes = {
            17: 'cat',  # Not our target but good to detect
            16: 'bird',  # Not our target but good to detect
            18: 'dog',   # Not our target but good to detect
            21: 'cow',   # Primary target
            22: 'sheep', # Primary target
            # Note: YOLOv8 COCO doesn't have specific buffalo/goat classes
            # We'll need to use cow/sheep as base and enhance with feature analysis
        }
        
        # Breed classification features (for post-YOLO analysis)
        self.breed_features = {
            'cattle': {
                'color_patterns': ['solid', 'spotted', 'striped', 'mixed'],
                'size_indicators': ['small', 'medium', 'large'],
                'horn_presence': ['horned', 'polled'],
            },
            'buffalo': {
                'color_patterns': ['dark', 'grey', 'black'],
                'body_build': ['robust', 'heavy'],
                'horn_shape': ['curved', 'straight'],
            },
            'goat': {
                'size_indicators': ['small', 'compact'],
                'ear_types': ['erect', 'drooping'],
                'coat_types': ['short', 'long'],
            },
            'sheep': {
                'wool_presence': ['woolly', 'hair'],
                'tail_types': ['fat_tail', 'thin_tail'],
                'face_colors': ['white', 'black', 'brown'],
            }
        }
        
        self._initialize_model()
    
    def _initialize_model(self):
        """Initialize YOLOv8 model."""
        try:
            logger.info(f"Initializing YOLOv8 model on device: {self.device}")
            
            # Use YOLOv8n (nano) for faster inference, can upgrade to YOLOv8s/m/l/x for better accuracy
            self.yolo_model = YOLO('yolov8n.pt')
            
            # Warm up the model
            dummy_image = np.zeros((640, 640, 3), dtype=np.uint8)
            _ = self.yolo_model(dummy_image, verbose=False)
            
            logger.info("YOLOv8 model initialized successfully")
            
        except Exception as e:
            logger.error(f"Failed to initialize YOLOv8 model: {str(e)}")
            self.yolo_model = None
    
    def identify_animal(self, image: Image.Image, image_path: str = None) -> Dict:
        """
        Main method to identify animals using YOLOv8 and classify breeds.
        
        Args:
            image (Image.Image): PIL Image object
            image_path (str): Optional path to the image file
            
        Returns:
            Dict: Recognition results with breed, confidence, and detected features
        """
        try:
            if self.yolo_model is None:
                return {
                    'error': 'YOLOv8 model not available',
                    'fallback_required': True
                }
            
            # Convert PIL to numpy array for YOLO
            img_array = np.array(image)
            
            # Run YOLOv8 detection
            results = self.yolo_model(img_array, conf=self.confidence_threshold, 
                                    iou=self.iou_threshold, verbose=False)
            
            # Process detection results
            detection_result = self._process_detections(results[0], img_array)
            
            if not detection_result['animals_detected']:
                return {
                    'breed': 'Unknown',
                    'animal_type': 'Unknown',
                    'confidence': 0.0,
                    'message': 'No animals detected in the image',
                    'detection_details': detection_result
                }
            
            # Select the best detection (highest confidence)
            best_detection = max(detection_result['detections'], 
                               key=lambda x: x['confidence'])
            
            # Perform breed classification on the detected animal
            breed_result = self._classify_breed(image, best_detection, img_array)
            
            return {
                'breed': breed_result['breed'],
                'animal_type': breed_result['animal_type'],
                'confidence': best_detection['confidence'],
                'yolo_detection': best_detection,
                'breed_analysis': breed_result,
                'detection_details': detection_result,
                'processing_info': {
                    'model': 'YOLOv8',
                    'device': self.device,
                    'total_detections': len(detection_result['detections'])
                }
            }
            
        except Exception as e:
            logger.error(f"Error in YOLOv8 animal identification: {str(e)}")
            return {
                'error': f'YOLOv8 recognition failed: {str(e)}',
                'fallback_required': True
            }
    
    def _process_detections(self, results, img_array: np.ndarray) -> Dict:
        """
        Process YOLOv8 detection results to find animals.
        
        Args:
            results: YOLOv8 detection results
            img_array: Original image as numpy array
            
        Returns:
            Dict: Processed detection information
        """
        detections = []
        animals_detected = False
        
        if results.boxes is not None:
            boxes = results.boxes.xyxy.cpu().numpy()
            confidences = results.boxes.conf.cpu().numpy()
            classes = results.boxes.cls.cpu().numpy().astype(int)
            
            for i, (box, conf, cls) in enumerate(zip(boxes, confidences, classes)):
                if cls in self.animal_classes:
                    animals_detected = True
                    
                    x1, y1, x2, y2 = box.astype(int)
                    
                    # Crop the detected animal region
                    animal_crop = img_array[y1:y2, x1:x2]
                    
                    detection_info = {
                        'class_id': int(cls),
                        'class_name': self.animal_classes[cls],
                        'confidence': float(conf),
                        'bbox': [int(x1), int(y1), int(x2), int(y2)],
                        'area': int((x2 - x1) * (y2 - y1)),
                        'crop': animal_crop,
                        'center': [(x1 + x2) // 2, (y1 + y2) // 2]
                    }
                    
                    detections.append(detection_info)
        
        return {
            'animals_detected': animals_detected,
            'detections': detections,
            'total_objects': len(results.boxes) if results.boxes is not None else 0
        }
    
    def _classify_breed(self, original_image: Image.Image, detection: Dict, 
                       img_array: np.ndarray) -> Dict:
        """
        Classify the breed of the detected animal using additional feature analysis.
        
        Args:
            original_image: Original PIL image
            detection: Detection information from YOLO
            img_array: Image as numpy array
            
        Returns:
            Dict: Breed classification results
        """
        try:
            animal_class = detection['class_name']
            animal_crop = detection['crop']
            
            # Convert animal class to our animal types
            animal_type = self._map_yolo_class_to_animal_type(animal_class)
            
            # Analyze features of the cropped animal
            features = self._analyze_animal_features(animal_crop)
            
            # Get possible breeds for this animal type
            possible_breeds = self.animal_db.get_breeds_by_type(animal_type)
            
            if not possible_breeds:
                return {
                    'breed': f'{animal_type.title()} (Generic)',
                    'animal_type': animal_type,
                    'confidence': detection['confidence'],
                    'features': features,
                    'method': 'yolo_generic'
                }
            
            # Score breeds based on features
            breed_scores = self._score_breeds_by_features(possible_breeds, features, animal_type)
            
            # Select best matching breed
            if breed_scores:
                best_breed = max(breed_scores.items(), key=lambda x: x[1])
                breed_name = best_breed[0]
                breed_score = best_breed[1]
            else:
                breed_name = f'{animal_type.title()} (Generic)'
                breed_score = detection['confidence']
            
            return {
                'breed': breed_name,
                'animal_type': animal_type,
                'confidence': float(breed_score),
                'features': features,
                'method': 'yolo_enhanced',
                'breed_scores': breed_scores
            }
            
        except Exception as e:
            logger.error(f"Error in breed classification: {str(e)}")
            return {
                'breed': 'Unknown',
                'animal_type': 'unknown',
                'confidence': 0.0,
                'error': str(e)
            }
    
    def _map_yolo_class_to_animal_type(self, yolo_class: str) -> str:
        """Map YOLO class names to our animal types."""
        mapping = {
            'cow': 'cattle',
            'sheep': 'sheep',
            # For classes that might be misclassified
            'horse': 'cattle',  # Sometimes large cattle might be detected as horses
            'dog': 'goat',      # Small animals might be misclassified
        }
        return mapping.get(yolo_class, yolo_class)
    
    def _analyze_animal_features(self, animal_crop: np.ndarray) -> Dict:
        """
        Analyze visual features of the detected animal crop.
        
        Args:
            animal_crop: Cropped image of the detected animal
            
        Returns:
            Dict: Analyzed features
        """
        try:
            if animal_crop.size == 0:
                return {'error': 'Empty crop'}
            
            # Convert to different color spaces for analysis
            hsv = cv2.cvtColor(animal_crop, cv2.COLOR_RGB2HSV)
            gray = cv2.cvtColor(animal_crop, cv2.COLOR_RGB2GRAY)
            
            # Color analysis
            color_features = self._analyze_colors(animal_crop, hsv)
            
            # Texture analysis
            texture_features = self._analyze_texture(gray)
            
            # Shape analysis
            shape_features = self._analyze_shape(animal_crop)
            
            # Size estimation (relative to image)
            height, width = animal_crop.shape[:2]
            size_features = {
                'relative_size': 'large' if width * height > 50000 else 'medium' if width * height > 15000 else 'small',
                'aspect_ratio': width / height if height > 0 else 1.0,
                'crop_dimensions': [width, height]
            }
            
            return {
                'colors': color_features,
                'texture': texture_features,
                'shape': shape_features,
                'size': size_features
            }
            
        except Exception as e:
            logger.error(f"Error analyzing animal features: {str(e)}")
            return {'error': str(e)}
    
    def _analyze_colors(self, rgb_crop: np.ndarray, hsv_crop: np.ndarray) -> Dict:
        """Analyze color characteristics of the animal."""
        try:
            # Dominant colors in RGB
            pixels = rgb_crop.reshape(-1, 3)
            
            # Calculate color statistics
            mean_color = np.mean(pixels, axis=0)
            color_std = np.std(pixels, axis=0)
            
            # HSV analysis for better color categorization
            h_mean = np.mean(hsv_crop[:, :, 0])
            s_mean = np.mean(hsv_crop[:, :, 1])
            v_mean = np.mean(hsv_crop[:, :, 2])
            
            # Categorize main color
            main_color = self._categorize_color(mean_color, h_mean, s_mean, v_mean)
            
            # Pattern detection (simplified)
            pattern = self._detect_pattern(rgb_crop)
            
            return {
                'main_color': main_color,
                'rgb_mean': mean_color.tolist(),
                'color_variation': float(np.mean(color_std)),
                'brightness': float(v_mean),
                'saturation': float(s_mean),
                'pattern': pattern
            }
            
        except Exception as e:
            logger.error(f"Error in color analysis: {str(e)}")
            return {'error': str(e)}
    
    def _categorize_color(self, rgb_mean: np.ndarray, h_mean: float, 
                         s_mean: float, v_mean: float) -> str:
        """Categorize the main color of the animal."""
        try:
            # Low saturation indicates grayscale colors
            if s_mean < 30:
                if v_mean < 50:
                    return 'black'
                elif v_mean > 200:
                    return 'white'
                else:
                    return 'gray'
            
            # Color based on hue
            if h_mean < 15 or h_mean > 165:
                return 'red_brown'
            elif h_mean < 30:
                return 'orange_brown'
            elif h_mean < 60:
                return 'yellow_cream'
            elif h_mean < 90:
                return 'green'  # Unlikely for animals
            elif h_mean < 120:
                return 'brown'
            else:
                return 'mixed'
                
        except Exception:
            return 'unknown'
    
    def _detect_pattern(self, rgb_crop: np.ndarray) -> str:
        """Detect basic patterns in the animal's coat."""
        try:
            gray = cv2.cvtColor(rgb_crop, cv2.COLOR_RGB2GRAY)
            
            # Calculate local standard deviation to detect patterns
            kernel = np.ones((5, 5), np.uint8)
            local_std = cv2.morphologyEx(gray, cv2.MORPH_GRADIENT, kernel)
            pattern_score = np.std(local_std)
            
            if pattern_score > 20:
                return 'spotted_striped'
            elif pattern_score > 10:
                return 'mixed_pattern'
            else:
                return 'solid'
                
        except Exception:
            return 'unknown'
    
    def _analyze_texture(self, gray_crop: np.ndarray) -> Dict:
        """Analyze texture characteristics."""
        try:
            # Simple texture measures
            laplacian_var = cv2.Laplacian(gray_crop, cv2.CV_64F).var()
            
            # Estimate texture type
            if laplacian_var > 500:
                texture_type = 'rough_hairy'
            elif laplacian_var > 100:
                texture_type = 'medium'
            else:
                texture_type = 'smooth'
            
            return {
                'texture_type': texture_type,
                'roughness_score': float(laplacian_var)
            }
            
        except Exception as e:
            return {'error': str(e)}
    
    def _analyze_shape(self, rgb_crop: np.ndarray) -> Dict:
        """Analyze shape characteristics of the animal."""
        try:
            height, width = rgb_crop.shape[:2]
            
            # Basic shape metrics
            aspect_ratio = width / height if height > 0 else 1.0
            
            # Determine body build based on aspect ratio
            if aspect_ratio > 1.5:
                build = 'elongated'
            elif aspect_ratio < 0.8:
                build = 'tall'
            else:
                build = 'balanced'
            
            return {
                'aspect_ratio': float(aspect_ratio),
                'build_type': build,
                'dimensions': [width, height]
            }
            
        except Exception as e:
            return {'error': str(e)}
    
    def _score_breeds_by_features(self, possible_breeds: List[str], 
                                 features: Dict, animal_type: str) -> Dict[str, float]:
        """
        Score breeds based on analyzed features.
        
        Args:
            possible_breeds: List of possible breed names
            features: Analyzed features from the image
            animal_type: Type of animal (cattle, sheep, etc.)
            
        Returns:
            Dict: Breed names mapped to confidence scores
        """
        breed_scores = {}
        
        try:
            for breed_name in possible_breeds:
                breed_info = self.animal_db.get_breed_info(breed_name)
                if not breed_info:
                    continue
                
                score = 0.0
                max_score = 0.0
                
                # Color matching
                if 'colors' in features and 'main_color' in features['colors']:
                    main_color = features['colors']['main_color']
                    breed_colors = breed_info.get('colors', [])
                    
                    color_match = self._match_color_to_breed(main_color, breed_colors)
                    score += color_match * 0.4  # 40% weight for color
                    max_score += 0.4
                
                # Size matching
                if 'size' in features and 'relative_size' in features['size']:
                    size = features['size']['relative_size']
                    breed_size = breed_info.get('size_category', 'medium')
                    
                    if size == breed_size:
                        score += 0.3  # 30% weight for size
                    elif abs(['small', 'medium', 'large'].index(size) - 
                            ['small', 'medium', 'large'].index(breed_size)) == 1:
                        score += 0.15  # Partial match
                    max_score += 0.3
                
                # Pattern matching
                if 'colors' in features and 'pattern' in features['colors']:
                    pattern = features['colors']['pattern']
                    breed_patterns = breed_info.get('patterns', [])
                    
                    pattern_match = self._match_pattern_to_breed(pattern, breed_patterns)
                    score += pattern_match * 0.2  # 20% weight for pattern
                    max_score += 0.2
                
                # Physical characteristics
                physical_score = self._match_physical_traits(features, breed_info)
                score += physical_score * 0.1  # 10% weight for other traits
                max_score += 0.1
                
                # Normalize score
                if max_score > 0:
                    normalized_score = score / max_score
                    breed_scores[breed_name] = normalized_score
                
            return breed_scores
            
        except Exception as e:
            logger.error(f"Error scoring breeds: {str(e)}")
            return {}
    
    def _match_color_to_breed(self, detected_color: str, breed_colors: List[str]) -> float:
        """Match detected color to breed color characteristics."""
        if not breed_colors:
            return 0.5  # Neutral score if no breed colors specified
        
        color_mappings = {
            'black': ['black', 'dark', 'ebony'],
            'white': ['white', 'cream', 'light'],
            'brown': ['brown', 'chocolate', 'chestnut'],
            'red_brown': ['red', 'reddish', 'brown', 'bay'],
            'gray': ['gray', 'grey', 'silver'],
            'yellow_cream': ['yellow', 'cream', 'golden', 'buff'],
            'mixed': ['mixed', 'varied', 'multiple']
        }
        
        possible_matches = color_mappings.get(detected_color, [detected_color])
        
        for breed_color in breed_colors:
            breed_color_lower = breed_color.lower()
            for match in possible_matches:
                if match in breed_color_lower or breed_color_lower in match:
                    return 1.0
        
        return 0.2  # Low score if no match
    
    def _match_pattern_to_breed(self, detected_pattern: str, breed_patterns: List[str]) -> float:
        """Match detected pattern to breed pattern characteristics."""
        if not breed_patterns:
            return 0.5  # Neutral score
        
        pattern_mappings = {
            'solid': ['solid', 'uniform', 'single'],
            'spotted_striped': ['spotted', 'striped', 'patched', 'marked'],
            'mixed_pattern': ['mixed', 'varied', 'irregular']
        }
        
        possible_matches = pattern_mappings.get(detected_pattern, [detected_pattern])
        
        for breed_pattern in breed_patterns:
            breed_pattern_lower = breed_pattern.lower()
            for match in possible_matches:
                if match in breed_pattern_lower or breed_pattern_lower in match:
                    return 1.0
        
        return 0.3  # Low score if no match
    
    def _match_physical_traits(self, features: Dict, breed_info: Dict) -> float:
        """Match other physical traits."""
        score = 0.0
        checks = 0
        
        # Check aspect ratio for body build
        if 'shape' in features and 'build_type' in features['shape']:
            build = features['shape']['build_type']
            breed_build = breed_info.get('build', '')
            
            if build in breed_build.lower() or breed_build.lower() in build:
                score += 1.0
            checks += 1
        
        return score / checks if checks > 0 else 0.5
    
    def get_model_info(self) -> Dict:
        """Get information about the loaded YOLOv8 model."""
        if self.yolo_model is None:
            return {'status': 'not_loaded', 'error': 'Model not initialized'}
        
        return {
            'status': 'loaded',
            'model_type': 'YOLOv8n',
            'device': self.device,
            'confidence_threshold': self.confidence_threshold,
            'iou_threshold': self.iou_threshold,
            'supported_classes': list(self.animal_classes.values())
        }