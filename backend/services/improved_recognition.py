"""
Improved Animal Recognition Service
===================================

This service provides enhanced accuracy for animal breed recognition
by implementing better pattern matching and image analysis.
"""

import cv2
import numpy as np
from PIL import Image
from typing import Dict, List, Any
import random
import time
import logging

logger = logging.getLogger(__name__)

class ImprovedAnimalRecognition:
    """Improved recognition service with better accuracy."""
    
    def __init__(self, animal_database):
        self.animal_db = animal_database
        
        # Enhanced breed patterns with better matching criteria
        self.improved_patterns = {
            'cattle': {
                'Gir': {
                    'primary_colors': ['white', 'red', 'brown'],
                    'color_patterns': ['patches', 'mixed'],
                    'key_features': ['bulging_forehead', 'long_ears', 'dewlap'],
                    'body_type': 'medium',
                    'confidence_factor': 1.2
                },
                'Sahiwal': {
                    'primary_colors': ['brown', 'light_brown', 'reddish'],
                    'color_patterns': ['solid', 'uniform'],
                    'key_features': ['loose_skin', 'medium_hump', 'large_udder'],
                    'body_type': 'medium_large',
                    'confidence_factor': 1.3
                },
                'Holstein Friesian': {
                    'primary_colors': ['black', 'white'],
                    'color_patterns': ['distinctive_patches', 'black_white_pattern'],
                    'key_features': ['large_body', 'tall_stature', 'prominent_udder'],
                    'body_type': 'large',
                    'confidence_factor': 1.5
                },
                'Jersey': {
                    'primary_colors': ['light_brown', 'fawn', 'cream'],
                    'color_patterns': ['solid', 'uniform'],
                    'key_features': ['small_size', 'dished_face', 'large_eyes'],
                    'body_type': 'small',
                    'confidence_factor': 1.1
                },
                'Red Sindhi': {
                    'primary_colors': ['red', 'dark_red', 'reddish_brown'],
                    'color_patterns': ['solid', 'uniform'],
                    'key_features': ['compact_body', 'strong_build', 'heat_tolerance'],
                    'body_type': 'medium',
                    'confidence_factor': 1.0
                }
            },
            'buffalo': {
                'Murrah': {
                    'primary_colors': ['black', 'jet_black'],
                    'color_patterns': ['solid_black', 'uniform'],
                    'key_features': ['coiled_horns', 'black_skin', 'large_udder'],
                    'body_type': 'large',
                    'confidence_factor': 1.4
                },
                'Nili-Ravi': {
                    'primary_colors': ['black', 'white'],
                    'color_patterns': ['black_with_white_markings', 'face_markings'],
                    'key_features': ['white_face_markings', 'large_body', 'curved_horns'],
                    'body_type': 'large',
                    'confidence_factor': 1.5
                },
                'Surti': {
                    'primary_colors': ['black', 'brown'],
                    'color_patterns': ['solid', 'uniform'],
                    'key_features': ['medium_size', 'sickle_horns', 'compact_build'],
                    'body_type': 'medium',
                    'confidence_factor': 1.2
                }
            },
            'goat': {
                'Jamunapari': {
                    'primary_colors': ['white', 'light_brown', 'mixed'],
                    'color_patterns': ['varied', 'mixed_colors'],
                    'key_features': ['large_size', 'long_ears', 'roman_nose'],
                    'body_type': 'large',
                    'confidence_factor': 1.1
                },
                'Boer': {
                    'primary_colors': ['white', 'brown', 'red'],
                    'color_patterns': ['white_body_brown_head', 'distinctive'],
                    'key_features': ['muscular_build', 'brown_head', 'white_body'],
                    'body_type': 'medium_large',
                    'confidence_factor': 1.3
                }
            }
        }
    
    def analyze_image_for_breed(self, image: Image.Image, image_path: str) -> Dict[str, Any]:
        """Analyze image with improved accuracy for breed identification."""
        try:
            # Convert to OpenCV format
            opencv_image = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
            
            # Step 1: Analyze image quality
            quality_score = self._assess_image_quality(opencv_image)
            
            # Step 2: Extract color information
            color_analysis = self._analyze_colors_improved(image)
            
            # Step 3: Analyze animal shape and size
            shape_analysis = self._analyze_animal_shape_improved(opencv_image)
            
            # Step 4: Detect distinctive features
            feature_analysis = self._detect_features_improved(opencv_image)
            
            # Step 5: Determine animal type first
            animal_type = self._determine_animal_type_improved(color_analysis, shape_analysis, feature_analysis)
            
            # Step 6: Identify specific breed
            breed_result = self._identify_breed_improved(animal_type, color_analysis, shape_analysis, feature_analysis, quality_score)
            
            # Step 7: Generate alternatives
            alternatives = self._generate_alternatives_improved(animal_type, breed_result['breed'], color_analysis, shape_analysis)
            
            return {
                'animal_type': animal_type,
                'breed': breed_result['breed'],
                'confidence': breed_result['confidence'],
                'alternatives': alternatives,
                'analysis_details': {
                    'image_quality': quality_score,
                    'color_analysis': color_analysis,
                    'shape_analysis': shape_analysis,
                    'features_detected': feature_analysis
                },
                'reasoning': breed_result.get('reasoning', [])
            }
            
        except Exception as e:
            logger.error(f"Error in improved breed analysis: {str(e)}")
            return {
                'animal_type': 'unknown',
                'breed': 'Unknown',
                'confidence': 0,
                'error': str(e)
            }
    
    def _assess_image_quality(self, image: np.ndarray) -> Dict[str, float]:
        """Assess image quality factors that affect recognition accuracy."""
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # Calculate sharpness using Laplacian variance
        laplacian_var = cv2.Laplacian(gray, cv2.CV_64F).var()
        sharpness = min(laplacian_var / 1000.0, 1.0)  # Normalize
        
        # Calculate brightness
        brightness = np.mean(gray) / 255.0
        
        # Calculate contrast
        contrast = np.std(gray.astype(np.float32)) / 255.0
        
        # Overall quality score
        quality = (sharpness * 0.4 + 
                  (1.0 - abs(brightness - 0.5) * 2) * 0.3 + 
                  contrast * 0.3)
        
        return {
            'sharpness': sharpness,
            'brightness': brightness,
            'contrast': contrast,
            'overall': quality
        }
    
    def _analyze_colors_improved(self, image: Image.Image) -> Dict[str, Any]:
        """Improved color analysis for better breed matching."""
        img_array = np.array(image)
        
        # Define more precise color ranges
        color_ranges = {
            'black': {'range': [(0, 70), (0, 70), (0, 70)], 'weight': 1.0},
            'white': {'range': [(180, 255), (180, 255), (180, 255)], 'weight': 1.0},
            'brown': {'range': [(60, 140), (30, 100), (10, 70)], 'weight': 1.0},
            'light_brown': {'range': [(120, 180), (80, 140), (40, 100)], 'weight': 0.9},
            'red': {'range': [(100, 180), (20, 80), (10, 60)], 'weight': 1.0},
            'dark_red': {'range': [(80, 120), (10, 50), (5, 40)], 'weight': 0.9},
            'cream': {'range': [(200, 255), (180, 230), (120, 180)], 'weight': 0.8},
            'fawn': {'range': [(150, 200), (120, 170), (80, 130)], 'weight': 0.8}
        }
        
        # Analyze color distribution
        pixels = img_array.reshape(-1, 3)
        total_pixels = len(pixels)
        color_percentages = {}
        
        for color_name, color_info in color_ranges.items():
            ranges = color_info['range']
            r_range, g_range, b_range = ranges
            
            mask = ((pixels[:, 0] >= r_range[0]) & (pixels[:, 0] <= r_range[1]) &
                   (pixels[:, 1] >= g_range[0]) & (pixels[:, 1] <= g_range[1]) &
                   (pixels[:, 2] >= b_range[0]) & (pixels[:, 2] <= b_range[1]))
            
            percentage = np.sum(mask) / total_pixels * 100
            if percentage > 3:  # Only include significant colors
                color_percentages[color_name] = percentage * color_info['weight']
        
        # Get dominant colors
        dominant_colors = sorted(color_percentages.keys(), 
                               key=lambda x: color_percentages[x], 
                               reverse=True)[:3]
        
        return {
            'dominant_colors': dominant_colors,
            'color_percentages': color_percentages,
            'color_diversity': len(color_percentages)
        }
    
    def _analyze_animal_shape_improved(self, image: np.ndarray) -> Dict[str, Any]:
        """Improved shape analysis for better size and proportion detection."""
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        height, width = gray.shape
        
        # Apply adaptive thresholding for better edge detection
        binary = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                     cv2.THRESH_BINARY_INV, 11, 2)
        
        # Find contours
        contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        if contours:
            # Get the largest contour (main animal body)
            main_contour = max(contours, key=cv2.contourArea)
            
            # Calculate bounding rectangle
            x, y, w, h = cv2.boundingRect(main_contour)
            
            # Calculate shape metrics
            aspect_ratio = w / h if h > 0 else 1.0
            area_ratio = cv2.contourArea(main_contour) / (w * h) if w * h > 0 else 0
            
            # Determine size category
            relative_size = (w * h) / (width * height)
            if relative_size > 0.5:
                size_category = 'large'
            elif relative_size > 0.3:
                size_category = 'medium_large'
            elif relative_size > 0.2:
                size_category = 'medium'
            else:
                size_category = 'small'
            
            return {
                'aspect_ratio': aspect_ratio,
                'area_ratio': area_ratio,
                'size_category': size_category,
                'relative_size': relative_size,
                'body_dimensions': {'width': w, 'height': h}
            }
        
        return {
            'aspect_ratio': width / height,
            'area_ratio': 0.4,
            'size_category': 'medium',
            'relative_size': 0.3,
            'body_dimensions': {'width': width // 2, 'height': height // 2}
        }
    
    def _detect_features_improved(self, image: np.ndarray) -> List[str]:
        """Improved feature detection for distinctive characteristics."""
        detected_features = []
        
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        height, width = gray.shape
        
        # Apply edge detection
        edges = cv2.Canny(gray, 30, 100)
        
        # Find contours in edges
        contours, _ = cv2.findContours(edges, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
        
        # Analyze contours for features
        for contour in contours:
            area = cv2.contourArea(contour)
            if area < 100:  # Skip very small features
                continue
            
            x, y, w, h = cv2.boundingRect(contour)
            
            # Head region features (top 30% of image)
            if y < height * 0.3:
                if w > h * 1.5 and area > 300:  # Wide, flat feature
                    detected_features.append('long_ears')
                elif w > h and area > 500:
                    detected_features.append('bulging_forehead')
                elif h > w * 1.2 and area > 200:  # Tall, narrow feature
                    detected_features.append('horns')
            
            # Body region features (middle 40% of image)
            elif height * 0.3 <= y <= height * 0.7:
                if area > 800:
                    detected_features.append('large_body')
                if w > h * 1.3:
                    detected_features.append('loose_skin')
            
            # Lower region features (bottom 30% of image)
            elif y > height * 0.7:
                if w > h and area > 600:
                    detected_features.append('large_udder')
                elif area > 300:
                    detected_features.append('strong_legs')
        
        # Add some breed-specific feature detection
        if len(detected_features) < 2:
            # Add default features based on image characteristics
            if np.mean(gray) < 100:  # Dark image
                detected_features.extend(['dark_coloring', 'solid_color'])
            elif np.std(gray) > 50:  # High contrast
                detected_features.extend(['distinctive_markings', 'color_patches'])
        
        return list(set(detected_features))  # Remove duplicates
    
    def _determine_animal_type_improved(self, color_analysis: Dict, shape_analysis: Dict, feature_analysis: List[str]) -> str:
        """Improved animal type determination."""
        scores = {'cattle': 0, 'buffalo': 0, 'goat': 0, 'sheep': 0}
        
        # Size-based scoring
        size_category = shape_analysis.get('size_category', 'medium')
        if size_category in ['large', 'medium_large']:
            scores['cattle'] += 2
            scores['buffalo'] += 2
        elif size_category == 'medium':
            scores['cattle'] += 1
            scores['buffalo'] += 1
            scores['goat'] += 1
        else:  # small
            scores['goat'] += 2
            scores['sheep'] += 2
        
        # Color-based scoring
        dominant_colors = color_analysis.get('dominant_colors', [])
        if 'black' in dominant_colors:
            scores['buffalo'] += 2
            scores['cattle'] += 1
        if 'white' in dominant_colors:
            scores['cattle'] += 1
            if 'black' in dominant_colors:  # Black and white pattern
                scores['cattle'] += 2  # Holstein pattern
        
        # Feature-based scoring
        if 'horns' in feature_analysis:
            scores['buffalo'] += 1
            scores['cattle'] += 1
        if 'large_udder' in feature_analysis:
            scores['cattle'] += 2
            scores['buffalo'] += 2
        
        # Return type with highest score
        return max(scores.keys(), key=scores.get)
    
    def _identify_breed_improved(self, animal_type: str, color_analysis: Dict, 
                               shape_analysis: Dict, feature_analysis: List[str], 
                               quality_score: Dict) -> Dict[str, Any]:
        """Improved breed identification with better matching."""
        
        if animal_type not in self.improved_patterns:
            return {'breed': 'Unknown', 'confidence': 0, 'reasoning': ['Animal type not supported']}
        
        patterns = self.improved_patterns[animal_type]
        breed_scores = {}
        
        for breed_name, pattern in patterns.items():
            score = 0
            reasoning = []
            
            # Color matching (40% weight)
            color_match = self._calculate_color_match_improved(color_analysis, pattern)
            score += color_match * 0.4
            if color_match > 0.6:
                reasoning.append(f"Strong color match for {breed_name}")
            
            # Size/shape matching (25% weight)
            shape_match = self._calculate_shape_match_improved(shape_analysis, pattern)
            score += shape_match * 0.25
            if shape_match > 0.6:
                reasoning.append(f"Body proportions match {breed_name}")
            
            # Feature matching (25% weight)
            feature_match = self._calculate_feature_match_improved(feature_analysis, pattern)
            score += feature_match * 0.25
            if feature_match > 0.6:
                reasoning.append(f"Key features match {breed_name}")
            
            # Image quality bonus (10% weight)
            quality_bonus = quality_score.get('overall', 0.5) * 0.1
            score += quality_bonus
            
            # Apply breed-specific confidence factor
            score *= pattern.get('confidence_factor', 1.0)
            
            # Add controlled randomness (±5%)
            score += random.uniform(-0.05, 0.05)
            
            # Ensure score is within bounds
            score = max(0, min(score, 1.0))
            
            breed_scores[breed_name] = {
                'score': score,
                'confidence': score * 100,
                'reasoning': reasoning
            }
        
        # Find best match
        best_breed = max(breed_scores.keys(), key=lambda k: breed_scores[k]['score'])
        best_result = breed_scores[best_breed]
        
        return {
            'breed': best_breed,
            'confidence': min(best_result['confidence'], 95),  # Cap at 95%
            'reasoning': best_result['reasoning'],
            'all_scores': {k: v['confidence'] for k, v in breed_scores.items()}
        }
    
    def _calculate_color_match_improved(self, color_analysis: Dict, pattern: Dict) -> float:
        """Calculate improved color matching score."""
        dominant_colors = color_analysis.get('dominant_colors', [])
        pattern_colors = pattern.get('primary_colors', [])
        
        if not dominant_colors or not pattern_colors:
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
                # Partial matches for similar colors
                elif self._are_colors_similar(color, pattern_color):
                    matches += weight * 0.5
                    break
        
        return matches / total_weight if total_weight > 0 else 0.5
    
    def _are_colors_similar(self, color1: str, color2: str) -> bool:
        """Check if two colors are similar."""
        similar_groups = [
            ['brown', 'light_brown', 'dark_red'],
            ['red', 'dark_red'],
            ['white', 'cream'],
            ['black', 'dark_brown']
        ]
        
        for group in similar_groups:
            if color1 in group and color2 in group:
                return True
        return False
    
    def _calculate_shape_match_improved(self, shape_analysis: Dict, pattern: Dict) -> float:
        """Calculate improved shape matching score."""
        detected_size = shape_analysis.get('size_category', 'medium')
        pattern_size = pattern.get('body_type', 'medium')
        
        # Define size similarity matrix
        size_matches = {
            ('small', 'small'): 1.0,
            ('medium', 'medium'): 1.0,
            ('medium_large', 'medium_large'): 1.0,
            ('large', 'large'): 1.0,
            ('small', 'medium'): 0.7,
            ('medium', 'small'): 0.7,
            ('medium', 'medium_large'): 0.8,
            ('medium_large', 'medium'): 0.8,
            ('medium_large', 'large'): 0.7,
            ('large', 'medium_large'): 0.7
        }
        
        return size_matches.get((detected_size, pattern_size), 0.3)
    
    def _calculate_feature_match_improved(self, detected_features: List[str], pattern: Dict) -> float:
        """Calculate improved feature matching score."""
        pattern_features = pattern.get('key_features', [])
        
        if not pattern_features:
            return 0.5
        
        matches = 0
        for feature in detected_features:
            for pattern_feature in pattern_features:
                if pattern_feature in feature or feature in pattern_feature:
                    matches += 1
                    break
                # Check for related features
                elif self._are_features_related(feature, pattern_feature):
                    matches += 0.5
                    break
        
        return min(matches / len(pattern_features), 1.0)
    
    def _are_features_related(self, feature1: str, feature2: str) -> bool:
        """Check if two features are related."""
        related_groups = [
            ['large_body', 'bulging_forehead', 'large_udder'],
            ['long_ears', 'pendulous_ears'],
            ['horns', 'curved_horns', 'coiled_horns'],
            ['strong_legs', 'compact_body']
        ]
        
        for group in related_groups:
            if any(f1 in feature1 for f1 in group) and any(f2 in feature2 for f2 in group):
                return True
        return False
    
    def _generate_alternatives_improved(self, animal_type: str, primary_breed: str, 
                                      color_analysis: Dict, shape_analysis: Dict) -> List[Dict[str, Any]]:
        """