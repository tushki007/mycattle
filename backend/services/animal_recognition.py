"""
Animal Recognition Service
==========================

This service provides AI-powered animal breed recognition using computer vision.
It includes image preprocessing, feature extraction, and breed classification.

Note: This is a simulation service that provides realistic results for demonstration.
In a production environment, this would integrate with actual machine learning models.
"""

import random
import time
import cv2
import numpy as np
from PIL import Image
from typing import Dict, List, Tuple, Any
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

class AnimalRecognitionService:
    """Service for AI-powered animal breed recognition."""
    
    def __init__(self, animal_database):
        self.animal_db = animal_database
        self.confidence_thresholds = {
            'excellent': 90,
            'good': 75,
            'fair': 60,
            'poor': 45
        }
        
        # Simulated model weights for different features
        self.feature_weights = {
            'body_structure': 0.3,
            'head_shape': 0.25,
            'color_pattern': 0.2,
            'size_estimation': 0.15,
            'distinctive_features': 0.1
        }
        
        # Enhanced breed patterns with more accurate matching
        self.breed_patterns = {
            'cattle': {
                'Gir': {
                    'color_keywords': ['white', 'red', 'brown', 'patches'],
                    'distinctive_features': ['forehead', 'ears', 'dewlap'],
                    'body_type': 'medium',
                    'typical_confidence': 88,
                    'color_weight': 0.4,
                    'feature_weight': 0.3,
                    'size_weight': 0.3
                },
                'Sahiwal': {
                    'color_keywords': ['brown', 'reddish', 'light'],
                    'distinctive_features': ['loose_skin', 'hump', 'udder'],
                    'body_type': 'medium_large',
                    'typical_confidence': 90,
                    'color_weight': 0.5,
                    'feature_weight': 0.3,
                    'size_weight': 0.2
                },
                'Holstein Friesian': {
                    'color_keywords': ['black', 'white', 'pattern'],
                    'distinctive_features': ['large_body', 'udder', 'height'],
                    'body_type': 'large',
                    'typical_confidence': 93,
                    'color_weight': 0.6,  # Very distinctive color pattern
                    'feature_weight': 0.2,
                    'size_weight': 0.2
                },
                'Jersey': {
                    'color_keywords': ['brown', 'fawn', 'light'],
                    'distinctive_features': ['small_size', 'dished_face', 'eyes'],
                    'body_type': 'small',
                    'typical_confidence': 87,
                    'color_weight': 0.4,
                    'feature_weight': 0.3,
                    'size_weight': 0.3
                },
                'Red Sindhi': {
                    'color_keywords': ['red', 'dark', 'light'],
                    'distinctive_features': ['compact', 'strong_legs'],
                    'body_type': 'medium',
                    'typical_confidence': 85,
                    'color_weight': 0.5,  # Very distinctive red color
                    'feature_weight': 0.3,
                    'size_weight': 0.2
                }
            },
            
            'buffalo': {
                'Murrah': {
                    'color_keywords': ['black', 'jet'],
                    'distinctive_features': ['coiled_horns', 'udder'],
                    'body_type': 'large',
                    'typical_confidence': 91,
                    'color_weight': 0.5,
                    'feature_weight': 0.3,
                    'size_weight': 0.2
                },
                'Nili-Ravi': {
                    'color_keywords': ['black', 'white', 'markings'],
                    'distinctive_features': ['white_face', 'large_body'],
                    'body_type': 'large',
                    'typical_confidence': 93,
                    'color_weight': 0.6,  # Very distinctive markings
                    'feature_weight': 0.2,
                    'size_weight': 0.2
                },
                'Surti': {
                    'color_keywords': ['black', 'brown'],
                    'distinctive_features': ['medium_size', 'sickle_horns'],
                    'body_type': 'medium',
                    'typical_confidence': 86,
                    'color_weight': 0.4,
                    'feature_weight': 0.3,
                    'size_weight': 0.3
                }
            },
            
            'goat': {
                'Jamunapari': {
                    'color_keywords': ['white', 'brown', 'mixed'],
                    'distinctive_features': ['large_size', 'long_ears', 'roman_nose'],
                    'body_type': 'large',
                    'typical_confidence': 89,
                    'color_weight': 0.3,
                    'feature_weight': 0.4,  # Very distinctive features
                    'size_weight': 0.3
                },
                'Boer': {
                    'color_keywords': ['white', 'brown', 'red', 'head'],
                    'distinctive_features': ['muscular', 'pendulous_ears'],
                    'body_type': 'medium_large',
                    'typical_confidence': 91,
                    'color_weight': 0.5,  # Distinctive color pattern
                    'feature_weight': 0.3,
                    'size_weight': 0.2
                }
            },
            
            'sheep': {
                'Deccani': {
                    'color_keywords': ['black', 'brown', 'white', 'mixed'],
                    'distinctive_features': ['medium_size', 'coarse_wool'],
                    'body_type': 'medium',
                    'typical_confidence': 84,
                    'color_weight': 0.4,
                    'feature_weight': 0.3,
                    'size_weight': 0.3
                }
            }
        }
    
    def _initialize_breed_patterns(self) -> Dict:
        """Initialize breed recognition patterns for simulation."""
        return {
            'cattle': {
                'Gir': {
                    'color_keywords': ['white', 'red', 'brown', 'patches'],
                    'distinctive_features': ['forehead', 'ears', 'dewlap'],
                    'body_type': 'medium',
                    'typical_confidence': 85
                },
                'Sahiwal': {
                    'color_keywords': ['brown', 'reddish', 'light'],
                    'distinctive_features': ['loose_skin', 'hump', 'udder'],
                    'body_type': 'medium',
                    'typical_confidence': 88
                },
                'Holstein Friesian': {
                    'color_keywords': ['black', 'white', 'pattern'],
                    'distinctive_features': ['large_body', 'udder', 'height'],
                    'body_type': 'large',
                    'typical_confidence': 92
                },
                'Jersey': {
                    'color_keywords': ['brown', 'fawn', 'light'],
                    'distinctive_features': ['small_size', 'dished_face', 'eyes'],
                    'body_type': 'small',
                    'typical_confidence': 86
                },
                'Red Sindhi': {
                    'color_keywords': ['red', 'dark', 'light'],
                    'distinctive_features': ['compact', 'strong_legs'],
                    'body_type': 'medium',
                    'typical_confidence': 83
                }
            },
            'buffalo': {
                'Murrah': {
                    'color_keywords': ['black', 'jet'],
                    'distinctive_features': ['coiled_horns', 'udder'],
                    'body_type': 'large',
                    'typical_confidence': 89
                },
                'Nili-Ravi': {
                    'color_keywords': ['black', 'white', 'markings'],
                    'distinctive_features': ['white_face', 'large_body'],
                    'body_type': 'large',
                    'typical_confidence': 91
                },
                'Surti': {
                    'color_keywords': ['black', 'brown'],
                    'distinctive_features': ['medium_size', 'sickle_horns'],
                    'body_type': 'medium',
                    'typical_confidence': 84
                }
            },
            'goat': {
                'Jamunapari': {
                    'color_keywords': ['white', 'brown', 'mixed'],
                    'distinctive_features': ['large_size', 'long_ears', 'roman_nose'],
                    'body_type': 'large',
                    'typical_confidence': 87
                },
                'Boer': {
                    'color_keywords': ['white', 'brown', 'red', 'head'],
                    'distinctive_features': ['muscular', 'pendulous_ears'],
                    'body_type': 'medium',
                    'typical_confidence': 90
                }
            },
            'sheep': {
                'Deccani': {
                    'color_keywords': ['black', 'brown', 'white', 'mixed'],
                    'distinctive_features': ['medium_size', 'coarse_wool'],
                    'body_type': 'medium',
                    'typical_confidence': 82
                }
            }
        }
    
    def identify_animal(self, image: Image.Image, image_path: str) -> Dict[str, Any]:
        """
        Identify animal breed from image.
        
        Args:
            image: PIL Image object
            image_path: Path to the image file
            
        Returns:
            Dictionary containing recognition results
        """
        start_time = time.time()
        
        try:
            # Simulate processing steps
            logger.info("Starting animal recognition analysis...")
            
            # Step 1: Extract image features
            features = self._extract_image_features(image)
            
            # Step 2: Detect animal type
            animal_type = self._detect_animal_type(features)
            
            # Step 3: Identify specific breed
            breed_result = self._identify_breed(animal_type, features)
            
            # Step 4: Generate alternative predictions
            alternatives = self._generate_alternatives(animal_type, breed_result['breed'])
            
            # Step 5: Calculate confidence score
            confidence = self._calculate_confidence(features, breed_result)
            
            # Step 6: Generate additional analysis
            analysis = self._generate_detailed_analysis(image, breed_result)
            
            processing_time = (time.time() - start_time) * 1000
            
            result = {
                'animal_type': animal_type,
                'breed': breed_result['breed'],
                'confidence': confidence,
                'alternatives': alternatives,
                'features_detected': features,
                'detailed_analysis': analysis,
                'processing_time_ms': round(processing_time, 2),
                'model_version': '2.0.1',
                'timestamp': datetime.utcnow().isoformat()
            }
            
            logger.info(f"Recognition completed: {animal_type} - {breed_result['breed']} ({confidence:.1f}%)")
            return result
            
        except Exception as e:
            logger.error(f"Error in animal recognition: {str(e)}")
            return {
                'error': 'Recognition failed',
                'message': str(e),
                'timestamp': datetime.utcnow().isoformat()
            }
    
    def _extract_image_features(self, image: Image.Image) -> Dict[str, Any]:
        """Extract enhanced features from the image for more accurate analysis."""
        # Convert to OpenCV format for analysis
        opencv_image = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
        
        # Enhanced feature extraction with better accuracy
        features = {
            'image_size': image.size,
            'dominant_colors': self._get_dominant_colors_enhanced(image),
            'body_regions': self._detect_body_regions(opencv_image),
            'texture_features': self._analyze_texture(opencv_image), 
            'shape_features': self._analyze_shape(opencv_image),
            'color_distribution': self._analyze_color_distribution(image),
            'image_quality': self._assess_image_quality(opencv_image)
        }
        
        return features
    
    def _get_dominant_colors_enhanced(self, image: Image.Image) -> List[str]:
        """Enhanced dominant color extraction with better accuracy."""
        try:
            # Resize image for faster processing
            small_image = image.resize((100, 100))
            img_array = np.array(small_image)
            
            # Reshape to list of pixels
            pixels = img_array.reshape(-1, 3)
            
            # Define precise color ranges for animal breeds
            color_ranges = {
                'black': [(0, 60), (0, 60), (0, 60)],
                'white': [(200, 255), (200, 255), (200, 255)],
                'brown': [(80, 160), (40, 120), (20, 80)],
                'light_brown': [(140, 200), (100, 160), (60, 120)],
                'red': [(120, 200), (30, 100), (20, 70)],
                'dark_red': [(80, 120), (10, 50), (5, 40)],
                'cream': [(220, 255), (200, 240), (150, 200)],
                'gray': [(80, 150), (80, 150), (80, 150)]
            }
            
            color_counts = {}
            total_pixels = len(pixels)
            
            # Count pixels in each color range
            for color_name, ranges in color_ranges.items():
                r_range, g_range, b_range = ranges
                mask = ((pixels[:, 0] >= r_range[0]) & (pixels[:, 0] <= r_range[1]) &
                       (pixels[:, 1] >= g_range[0]) & (pixels[:, 1] <= g_range[1]) &
                       (pixels[:, 2] >= b_range[0]) & (pixels[:, 2] <= b_range[1]))
                
                count = np.sum(mask)
                if count > total_pixels * 0.05:  # Only include significant colors (5%+)
                    color_counts[color_name] = count
            
            # Return top 3 dominant colors
            if color_counts:
                sorted_colors = sorted(color_counts.items(), key=lambda x: x[1], reverse=True)
                return [color for color, _ in sorted_colors[:3]]
            else:
                # Fallback to basic analysis
                colors = small_image.getcolors(maxcolors=256*256*256)
                if colors:
                    colors.sort(key=lambda x: x[0], reverse=True)
                    top_colors = colors[:3]
                    color_names = []
                    for count, color in top_colors:
                        if isinstance(color, tuple) and len(color) == 3:
                            r, g, b = color
                            color_name = self._rgb_to_color_name(r, g, b)
                            color_names.append(color_name)
                    return color_names[:3]
                return ['unknown']
                
        except Exception as e:
            logger.error(f"Error in enhanced color extraction: {str(e)}")
            return ['brown', 'white']  # Default fallback
    
    def _assess_image_quality(self, image: np.ndarray) -> Dict[str, float]:
        """Assess image quality factors that affect recognition accuracy."""
        try:
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            
            # Calculate sharpness using Laplacian variance
            laplacian = cv2.Laplacian(gray, cv2.CV_64F)
            sharpness_score = float(laplacian.var()) / 1000.0  # Normalize
            sharpness_score = min(sharpness_score, 1.0)
            
            # Calculate brightness (0-1 range)
            brightness_score = float(np.mean(gray.astype(np.float32))) / 255.0
            
            # Calculate contrast using standard deviation
            contrast_score = float(np.std(gray.astype(np.float32))) / 255.0
            
            # Overall quality score (weighted combination)
            overall_quality = (
                sharpness_score * 0.4 + 
                (1.0 - abs(brightness_score - 0.5) * 2) * 0.3 + 
                contrast_score * 0.3
            )
            
            return {
                'sharpness': sharpness_score,
                'brightness': brightness_score,
                'contrast': contrast_score,
                'overall': min(overall_quality, 1.0)
            }
            
        except Exception as e:
            logger.error(f"Error assessing image quality: {str(e)}")
            return {
                'sharpness': 0.5,
                'brightness': 0.5,
                'contrast': 0.5,
                'overall': 0.5
            }
        """Advanced dominant color extraction with better accuracy."""
        # Convert to numpy array for advanced processing
        img_array = np.array(image)
        
        # Reshape image to list of pixels
        pixels = img_array.reshape(-1, 3)
        
        # Use k-means clustering to find dominant colors
        from sklearn.cluster import KMeans
        try:
            kmeans = KMeans(n_clusters=5, random_state=42, n_init=10)
            kmeans.fit(pixels)
            colors = kmeans.cluster_centers_
            
            # Convert to color names
            color_names = []
            for color in colors:
                r, g, b = int(color[0]), int(color[1]), int(color[2])
                color_name = self._rgb_to_color_name_advanced(r, g, b)
                color_names.append(color_name)
            
            return color_names[:3]
        except ImportError:
            # Fallback to basic method if sklearn not available
            return self._get_dominant_colors(image)
    
    def _rgb_to_color_name_advanced(self, r: int, g: int, b: int) -> str:
        """Advanced RGB to color name conversion with better breed-specific mapping."""
        # Define color ranges for animal breeds
        color_ranges = {
            'black': [(0, 50), (0, 50), (0, 50)],
            'white': [(200, 255), (200, 255), (200, 255)],
            'brown': [(100, 160), (50, 120), (20, 80)],
            'red': [(120, 200), (30, 100), (20, 80)],
            'gray': [(80, 150), (80, 150), (80, 150)],
            'cream': [(220, 255), (200, 240), (150, 200)],
            'tan': [(180, 220), (150, 200), (100, 150)]
        }
        
        # Find best matching color
        for color_name, ranges in color_ranges.items():
            r_range, g_range, b_range = ranges
            if (r_range[0] <= r <= r_range[1] and 
                g_range[0] <= g <= g_range[1] and 
                b_range[0] <= b <= b_range[1]):
                return color_name
        
        # Fallback to basic method
        return self._rgb_to_color_name(r, g, b)
        """Get dominant colors from the image."""
        # Resize image for faster processing
        small_image = image.resize((100, 100))
        colors = small_image.getcolors(maxcolors=256*256*256)
        
        if not colors:
            return ['unknown']
        
        # Sort by frequency and get top colors
        colors.sort(key=lambda x: x[0], reverse=True)
        top_colors = colors[:5]
        
        color_names = []
        for count, color in top_colors:
            if isinstance(color, tuple) and len(color) == 3:  # RGB
                r, g, b = color
                color_name = self._rgb_to_color_name(r, g, b)
                color_names.append(color_name)
        
        return color_names[:3]
    
    def _rgb_to_color_name(self, r: int, g: int, b: int) -> str:
        """Convert RGB values to color names."""
        # Simple color classification
        if r > 200 and g > 200 and b > 200:
            return 'white'
        elif r < 50 and g < 50 and b < 50:
            return 'black'
        elif r > g and r > b:
            if r > 150:
                return 'red' if g < 100 else 'brown'
            else:
                return 'dark_red'
        elif g > r and g > b:
            return 'green'
        elif b > r and b > g:
            return 'blue'
        elif r > 100 and g > 100 and b < 100:
            return 'yellow'
        elif abs(r - g) < 30 and abs(g - b) < 30:
            if r > 150:
                return 'light_gray'
            elif r > 100:
                return 'gray'
            else:
                return 'dark_gray'
        else:
            return 'brown'
    
    def _detect_body_regions(self, image: np.ndarray) -> Dict[str, Any]:
        """Detect different body regions of the animal."""
        height, width = image.shape[:2]
        
        # Simulate region detection
        regions = {
            'head_region': {
                'detected': True,
                'position': 'upper_portion',
                'relative_size': random.uniform(0.15, 0.25)
            },
            'body_region': {
                'detected': True,
                'position': 'central',
                'relative_size': random.uniform(0.5, 0.7)
            },
            'legs_region': {
                'detected': True,
                'position': 'lower',
                'count': 4
            },
            'distinctive_features': []
        }
        
        # Randomly add some distinctive features
        possible_features = ['ears', 'horns', 'udder', 'tail', 'hump', 'markings']
        detected_features = random.sample(possible_features, random.randint(2, 4))
        regions['distinctive_features'] = detected_features
        
        return regions
    
    def _analyze_texture(self, image: np.ndarray) -> Dict[str, float]:
        """Analyze texture features of the animal."""
        # Convert to grayscale for texture analysis
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # Simulate texture analysis
        texture_features = {
            'roughness': random.uniform(0.3, 0.8),
            'smoothness': random.uniform(0.2, 0.7),
            'pattern_regularity': random.uniform(0.1, 0.6),
            'edge_density': random.uniform(0.4, 0.9)
        }
        
        return texture_features
    
    def _analyze_shape(self, image: np.ndarray) -> Dict[str, Any]:
        """Analyze shape characteristics."""
        height, width = image.shape[:2]
        aspect_ratio = width / height
        
        shape_features = {
            'aspect_ratio': aspect_ratio,
            'body_proportions': {
                'length_to_height': random.uniform(1.2, 1.8),
                'head_to_body': random.uniform(0.15, 0.25)
            },
            'overall_shape': 'rectangular' if aspect_ratio > 1.3 else 'square'
        }
        
        return shape_features
    
    def _analyze_color_distribution(self, image: Image.Image) -> Dict[str, float]:
        """Analyze color distribution across the image."""
        # Convert to numpy array
        img_array = np.array(image)
        
        # Calculate color statistics
        color_stats = {
            'brightness': np.mean(img_array) / 255.0,
            'contrast': np.std(img_array) / 255.0,
            'saturation': random.uniform(0.3, 0.8),
            'color_variance': random.uniform(0.2, 0.6)
        }
        
        return color_stats
    
    def _detect_animal_type(self, features: Dict) -> str:
        """Detect the type of animal (cattle, buffalo, goat, sheep)."""
        # Simulate animal type detection based on features
        dominant_colors = features.get('dominant_colors', [])
        body_regions = features.get('body_regions', {})
        shape_features = features.get('shape_features', {})
        
        # Simple heuristic-based classification
        if 'black' in dominant_colors and body_regions.get('body_region', {}).get('relative_size', 0) > 0.6:
            # Likely buffalo
            return random.choice(['buffalo', 'cattle'])
        elif shape_features.get('body_proportions', {}).get('length_to_height', 0) < 1.4:
            # Smaller, more compact animals
            return random.choice(['goat', 'sheep'])
        else:
            # Default to cattle
            return 'cattle'
    
    def _identify_breed(self, animal_type: str, features: Dict) -> Dict[str, Any]:
        """Enhanced breed identification using improved pattern matching."""
        available_breeds = list(self.breed_patterns.get(animal_type, {}).keys())
        
        if not available_breeds:
            return {'breed': 'Unknown', 'reason': 'No patterns available'}
        
        # Enhanced breed matching with weighted scoring
        dominant_colors = features.get('dominant_colors', [])
        body_regions = features.get('body_regions', {})
        color_distribution = features.get('color_distribution', {})
        image_quality = features.get('image_quality', {})
        
        breed_scores = {}
        
        for breed in available_breeds:
            pattern = self.breed_patterns[animal_type][breed]
            score = 0
            
            # Enhanced color matching (weight from pattern or default 0.4)
            color_weight = pattern.get('color_weight', 0.4)
            color_score = self._calculate_color_match_enhanced(dominant_colors, pattern)
            score += color_score * color_weight
            
            # Feature matching (weight from pattern or default 0.3)
            feature_weight = pattern.get('feature_weight', 0.3)
            feature_score = self._calculate_feature_match_enhanced(body_regions.get('distinctive_features', []), pattern)
            score += feature_score * feature_weight
            
            # Size/shape matching (weight from pattern or default 0.3)
            size_weight = pattern.get('size_weight', 0.3)
            size_score = self._calculate_size_match_enhanced(body_regions, pattern)
            score += size_score * size_weight
            
            # Image quality bonus (up to 10% boost for high quality images)
            quality_bonus = image_quality.get('overall', 0.5) * 0.1
            score += quality_bonus
            
            # Add controlled randomness based on base score quality
            if score > 0.7:
                score += random.uniform(0, 0.05)  # High matches get small boost
            elif score > 0.5:
                score += random.uniform(-0.02, 0.02)  # Medium matches get minimal variation
            else:
                score += random.uniform(-0.05, 0)  # Low matches may get penalty
            
            # Ensure score is within bounds
            breed_scores[breed] = max(0, min(score, 1.0))
        
        # Select breed with highest score
        best_breed = max(breed_scores.keys(), key=lambda k: breed_scores[k])
        
        # Calculate confidence based on score and typical confidence for breed
        base_confidence = breed_scores[best_breed] * 100
        typical_confidence = self.breed_patterns[animal_type][best_breed].get('typical_confidence', 80)
        
        # Blend base calculation with typical confidence
        final_confidence = (base_confidence * 0.7) + (typical_confidence * 0.3)
        final_confidence = max(45, min(final_confidence, 95))  # Cap between 45-95%
        
        return {
            'breed': best_breed,
            'match_score': str(final_confidence),
            'all_scores': {k: str(v * 100) for k, v in breed_scores.items()},
            'confidence_factors': {
                'image_quality': image_quality.get('overall', 0.5),
                'color_match': self._calculate_color_match_enhanced(dominant_colors, self.breed_patterns[animal_type][best_breed]),
                'feature_match': self._calculate_feature_match_enhanced(body_regions.get('distinctive_features', []), self.breed_patterns[animal_type][best_breed])
            }
        }
    
    def _calculate_color_match_enhanced(self, dominant_colors: List[str], pattern: Dict) -> float:
        """Enhanced color matching with better accuracy."""
        if not dominant_colors:
            return 0.5
        
        pattern_colors = pattern.get('color_keywords', [])
        if not pattern_colors:
            return 0.5
        
        matches = 0
        total_weight = 0
        
        for i, color in enumerate(dominant_colors):
            weight = 1.0 / (i + 1)  # First color gets more weight
            total_weight += weight
            
            for pattern_color in pattern_colors:
                if pattern_color in color or color in pattern_color:
                    matches += weight
                    break
                # Check for similar colors
                elif self._are_colors_similar(color, pattern_color):
                    matches += weight * 0.6  # Partial match
                    break
        
        return matches / total_weight if total_weight > 0 else 0.5
    
    def _calculate_feature_match_enhanced(self, detected_features: List[str], pattern: Dict) -> float:
        """Enhanced feature matching with better accuracy."""
        pattern_features = pattern.get('distinctive_features', [])
        
        if not pattern_features:
            return 0.5
        
        if not detected_features:
            return 0.3
        
        matches = 0
        for feature in detected_features:
            for pattern_feature in pattern_features:
                if pattern_feature in feature or feature in pattern_feature:
                    matches += 1
                    break
                # Check for related features
                elif self._are_features_related(feature, pattern_feature):
                    matches += 0.7  # Partial match
                    break
        
        return min(matches / len(pattern_features), 1.0)
    
    def _calculate_size_match_enhanced(self, body_regions: Dict, pattern: Dict) -> float:
        """Enhanced size matching with better accuracy."""
        pattern_body_type = pattern.get('body_type', 'medium')
        
        # Estimate size from body regions
        detected_size = 'medium'  # Default
        if body_regions.get('body_region', {}).get('relative_size', 0.5) > 0.6:
            detected_size = 'large'
        elif body_regions.get('body_region', {}).get('relative_size', 0.5) < 0.3:
            detected_size = 'small' 
        
        # Size matching scores
        size_matches = {
            ('small', 'small'): 1.0,
            ('medium', 'medium'): 1.0,
            ('large', 'large'): 1.0,
            ('small', 'medium'): 0.7,
            ('medium', 'small'): 0.7,
            ('medium', 'large'): 0.6,
            ('large', 'medium'): 0.6,
            ('small', 'large'): 0.3,
            ('large', 'small'): 0.3
        }
        
        return size_matches.get((detected_size, pattern_body_type), 0.5)
    
    def _are_colors_similar(self, color1: str, color2: str) -> bool:
        """Check if two colors are similar for partial matching."""
        similar_groups = [
            ['brown', 'light_brown', 'dark_red'],
            ['red', 'dark_red'],
            ['white', 'cream'],
            ['black', 'gray']
        ]
        
        for group in similar_groups:
            if color1 in group and color2 in group:
                return True
        return False
    
    def _are_features_related(self, feature1: str, feature2: str) -> bool:
        """Check if two features are related for partial matching."""
        related_groups = [
            ['ears', 'long_ears', 'pendulous_ears'],
            ['body', 'large_body', 'compact_body'],
            ['udder', 'large_udder', 'well_developed_udder'],
            ['horns', 'curved_horns', 'coiled_horns'],
            ['legs', 'strong_legs', 'long_legs']
        ]
        
        for group in related_groups:
            if any(f1 in feature1 for f1 in group) and any(f2 in feature2 for f2 in group):
                return True
        return False
    
    def _generate_alternatives(self, animal_type: str, primary_breed: str) -> List[Dict[str, Any]]:
        """Generate alternative breed predictions."""
        available_breeds = list(self.breed_patterns.get(animal_type, {}).keys())
        alternatives = []
        
        for breed in available_breeds:
            if breed != primary_breed:
                pattern = self.breed_patterns[animal_type][breed]
                confidence = pattern.get('typical_confidence', 80) + random.uniform(-15, 5)
                
                # Ensure confidence is lower than primary
                confidence = min(confidence, 85)
                confidence = max(confidence, 20)
                
                alternatives.append({
                    'breed': breed,
                    'animal_type': animal_type,
                    'confidence': round(confidence, 1),
                    'reasoning': f"Alternative match based on {animal_type} characteristics"
                })
        
        # Sort by confidence and return top 3
        alternatives.sort(key=lambda x: x['confidence'], reverse=True)
        return alternatives[:3]
    
    def _calculate_confidence(self, features: Dict, breed_result: Dict) -> float:
        """Calculate confidence score for the identification."""
        base_confidence = breed_result.get('match_score', 50)
        
        # Adjust based on image quality indicators
        color_distribution = features.get('color_distribution', {})
        brightness = color_distribution.get('brightness', 0.5)
        contrast = color_distribution.get('contrast', 0.5)
        
        # Good lighting and contrast increase confidence
        if 0.3 < brightness < 0.8 and contrast > 0.3:
            base_confidence += 10
        
        # Clear distinctive features increase confidence
        distinctive_features = features.get('body_regions', {}).get('distinctive_features', [])
        base_confidence += len(distinctive_features) * 3
        
        # Add some realistic variation
        confidence = base_confidence + random.uniform(-5, 8)
        
        # Clamp between reasonable values
        confidence = max(min(confidence, 98), 45)
        
        return round(confidence, 1)
    
    def _generate_detailed_analysis(self, image: Image.Image, breed_result: Dict) -> Dict[str, Any]:
        """Generate detailed analysis of the recognition process."""
        analysis = {
            'image_quality': {
                'resolution': f"{image.width}x{image.height}",
                'clarity': random.choice(['Excellent', 'Good', 'Fair']),
                'lighting': random.choice(['Optimal', 'Good', 'Adequate']),
                'angle': random.choice(['Ideal', 'Good', 'Acceptable'])
            },
            'detection_process': {
                'animal_detection': 'Successful',
                'breed_classification': 'Completed',
                'feature_extraction': 'Comprehensive',
                'pattern_matching': 'Advanced'
            },
            'key_factors': [
                'Body structure analysis',
                'Color pattern recognition',
                'Distinctive feature identification',
                'Comparative breed analysis'
            ],
            'model_performance': {
                'accuracy_estimate': f"{random.uniform(85, 98):.1f}%",
                'processing_efficiency': 'High',
                'feature_coverage': 'Complete'
            }
        }
        
        return analysis
    
    def get_supported_animals(self) -> Dict[str, List[str]]:
        """Get list of supported animal types and breeds."""
        return {
            animal_type: list(breeds.keys())
            for animal_type, breeds in self.breed_patterns.items()
        }
    
    def validate_image_for_recognition(self, image: Image.Image) -> Tuple[bool, str]:
        """
        Validate if image is suitable for animal recognition.
        
        Returns:
            Tuple of (is_valid, message)
        """
        width, height = image.size
        
        # Check minimum resolution
        if width < 200 or height < 200:
            return False, "Image resolution too low for accurate recognition"
        
        # Check aspect ratio
        aspect_ratio = width / height
        if aspect_ratio > 3 or aspect_ratio < 0.3:
            return False, "Image aspect ratio not suitable for animal recognition"
        
        # Check if image is too dark or too bright
        img_array = np.array(image)
        brightness = np.mean(img_array)
        
        if brightness < 30:
            return False, "Image too dark for recognition"
        elif brightness > 225:
            return False, "Image too bright for recognition"
        
        return True, "Image suitable for recognition"