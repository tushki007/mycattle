"""
Enhanced Animal Recognition Service
===================================

This module provides improved animal breed recognition with better accuracy
by implementing advanced image analysis and breed-specific pattern matching.
"""

import cv2
import numpy as np
from PIL import Image
from typing import Dict, List, Tuple, Any
import logging
from collections import Counter

logger = logging.getLogger(__name__)

class EnhancedAnimalRecognition:
    """Enhanced recognition service with improved accuracy."""
    
    def __init__(self, animal_database):
        self.animal_db = animal_database
        
        # Enhanced breed patterns with more specific characteristics
        self.enhanced_breed_patterns = {
            'cattle': {
                'Gir': {
                    'color_signatures': ['white', 'red', 'brown'],
                    'distinctive_features': ['bulging_forehead', 'pendulous_ears', 'dewlap'],
                    'body_proportions': {'length_height_ratio': (1.4, 1.6)},
                    'size_category': 'medium',
                    'confidence_boost': 10
                },
                'Sahiwal': {
                    'color_signatures': ['brown', 'light_brown', 'reddish'],
                    'distinctive_features': ['loose_skin', 'medium_hump', 'well_developed_udder'],
                    'body_proportions': {'length_height_ratio': (1.5, 1.7)},
                    'size_category': 'medium_large',
                    'confidence_boost': 12
                },
                'Holstein Friesian': {
                    'color_signatures': ['black', 'white'],
                    'distinctive_features': ['large_body', 'distinctive_pattern', 'tall_stature'],
                    'body_proportions': {'length_height_ratio': (1.6, 1.8)},
                    'size_category': 'large',
                    'confidence_boost': 15
                },
                'Jersey': {
                    'color_signatures': ['light_brown', 'fawn', 'cream'],
                    'distinctive_features': ['small_size', 'dished_face', 'large_eyes'],
                    'body_proportions': {'length_height_ratio': (1.3, 1.5)},
                    'size_category': 'small',
                    'confidence_boost': 8
                },
                'Red Sindhi': {
                    'color_signatures': ['red', 'dark_red', 'reddish_brown'],
                    'distinctive_features': ['compact_body', 'strong_legs', 'heat_adapted'],
                    'body_proportions': {'length_height_ratio': (1.4, 1.6)},
                    'size_category': 'medium',
                    'confidence_boost': 9
                }
            },
            'buffalo': {
                'Murrah': {
                    'color_signatures': ['black', 'jet_black'],
                    'distinctive_features': ['coiled_horns', 'prominent_forehead'],
                    'body_proportions': {'length_height_ratio': (1.5, 1.7)},
                    'size_category': 'large',
                    'confidence_boost': 13
                },
                'Nili-Ravi': {
                    'color_signatures': ['black', 'white_markings'],
                    'distinctive_features': ['white_face_markings', 'large_body', 'curved_horns'],
                    'body_proportions': {'length_height_ratio': (1.6, 1.8)},
                    'size_category': 'large',
                    'confidence_boost': 14
                },
                'Surti': {
                    'color_signatures': ['black', 'brown'],
                    'distinctive_features': ['medium_size', 'sickle_horns', 'compact'],
                    'body_proportions': {'length_height_ratio': (1.4, 1.6)},
                    'size_category': 'medium',
                    'confidence_boost': 11
                }
            }
        }
    
    def analyze_image_advanced(self, image: Image.Image) -> Dict[str, Any]:
        """Perform advanced image analysis for better breed identification."""
        try:
            # Convert to OpenCV format
            opencv_image = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
            
            # Extract comprehensive features
            features = {
                'color_analysis': self._analyze_colors_precisely(image),
                'shape_analysis': self._analyze_animal_shape(opencv_image),
                'size_estimation': self._estimate_animal_size(opencv_image),
                'feature_detection': self._detect_distinctive_features(opencv_image),
                'texture_analysis': self._analyze_coat_texture(opencv_image),
                'edge_analysis': self._analyze_body_edges(opencv_image)
            }
            
            return features
            
        except Exception as e:
            logger.error(f"Error in advanced image analysis: {str(e)}")
            return {}
    
    def _analyze_colors_precisely(self, image: Image.Image) -> Dict[str, Any]:
        """Precise color analysis for breed identification."""
        img_array = np.array(image)
        
        # Calculate color statistics
        color_stats = {
            'dominant_colors': [],
            'color_percentages': {},
            'brightness': np.mean(img_array),
            'contrast': np.std(img_array)
        }
        
        # Reshape for color analysis
        pixels = img_array.reshape(-1, 3)
        
        # Define color ranges for animal breeds
        color_ranges = {
            'black': [(0, 60), (0, 60), (0, 60)],
            'white': [(200, 255), (200, 255), (200, 255)],
            'brown': [(80, 160), (40, 120), (20, 80)],
            'red': [(120, 200), (30, 100), (20, 70)],
            'light_brown': [(140, 200), (100, 160), (60, 120)],
            'cream': [(220, 255), (200, 240), (150, 200)]
        }
        
        # Count pixels in each color range
        total_pixels = len(pixels)
        for color_name, ranges in color_ranges.items():
            r_range, g_range, b_range = ranges
            mask = ((pixels[:, 0] >= r_range[0]) & (pixels[:, 0] <= r_range[1]) &
                   (pixels[:, 1] >= g_range[0]) & (pixels[:, 1] <= g_range[1]) &
                   (pixels[:, 2] >= b_range[0]) & (pixels[:, 2] <= b_range[1]))
            
            percentage = np.sum(mask) / total_pixels * 100
            if percentage > 5:  # Only include colors that make up more than 5%
                color_stats['color_percentages'][color_name] = percentage
        
        # Get dominant colors (top 3)
        if color_stats['color_percentages']:
            sorted_colors = sorted(color_stats['color_percentages'].items(), 
                                 key=lambda x: x[1], reverse=True)
            color_stats['dominant_colors'] = [color for color, _ in sorted_colors[:3]]
        
        return color_stats
    
    def _analyze_animal_shape(self, image: np.ndarray) -> Dict[str, float]:
        """Analyze animal body shape and proportions."""
        height, width = image.shape[:2]
        
        # Convert to grayscale
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # Apply threshold to get binary image
        _, binary = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        
        # Find contours
        contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        if contours:
            # Get the largest contour (assumed to be the animal)
            largest_contour = max(contours, key=cv2.contourArea)
            
            # Calculate bounding rectangle
            x, y, w, h = cv2.boundingRect(largest_contour)
            
            # Calculate shape features
            shape_features = {
                'aspect_ratio': w / h if h > 0 else 1.0,
                'area_ratio': cv2.contourArea(largest_contour) / (w * h) if w * h > 0 else 0,
                'perimeter': cv2.arcLength(largest_contour, True),
                'compactness': (4 * np.pi * cv2.contourArea(largest_contour)) / (cv2.arcLength(largest_contour, True) ** 2) if cv2.arcLength(largest_contour, True) > 0 else 0
            }
        else:
            # Default values if no contours found
            shape_features = {
                'aspect_ratio': width / height,
                'area_ratio': 0.5,
                'perimeter': 0,
                'compactness': 0
            }
        
        return shape_features
    
    def _estimate_animal_size(self, image: np.ndarray) -> str:
        """Estimate animal size category based on image analysis."""
        height, width = image.shape[:2]
        
        # Convert to grayscale
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # Find contours to estimate body size
        _, binary = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        if contours:
            largest_contour = max(contours, key=cv2.contourArea)
            area = cv2.contourArea(largest_contour)
            
            # Normalize area by image size
            normalized_area = area / (width * height)
            
            if normalized_area > 0.6:
                return 'large'
            elif normalized_area > 0.4:
                return 'medium_large'
            elif normalized_area > 0.25:
                return 'medium'
            else:
                return 'small'
        
        return 'medium'  # Default
    
    def _detect_distinctive_features(self, image: np.ndarray) -> List[str]:
        """Detect distinctive features like ears, horns, udder, etc."""
        detected_features = []
        
        # Convert to grayscale
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # Use edge detection to find features
        edges = cv2.Canny(gray, 50, 150)
        
        # Find contours
        contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        # Analyze contours for distinctive features
        height, width = image.shape[:2]
        
        for contour in contours:
            area = cv2.contourArea(contour)
            if area < 100:  # Skip very small contours
                continue
                
            # Get bounding rectangle
            x, y, w, h = cv2.boundingRect(contour)
            
            # Feature detection based on position and shape
            # Top region - likely ears, horns, or head features
            if y < height * 0.3:
                if w > h and area > 500:  # Horizontal feature in top region
                    detected_features.append('pendulous_ears')
                elif h > w * 1.5:  # Vertical feature
                    detected_features.append('horns')
                if area > 1000:
                    detected_features.append('bulging_forehead')
            
            # Bottom region - likely udder or legs
            elif y > height * 0.6:
                if w > h and area > 800:
                    detected_features.append('well_developed_udder')
                elif h > w:
                    detected_features.append('strong_legs')
        
        # Remove duplicates
        return list(set(detected_features))
    
    def _analyze_coat_texture(self, image: np.ndarray) -> Dict[str, float]:
        """Analyze coat texture characteristics."""
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # Calculate texture features
        texture_features = {
            'smoothness': 1.0 - (np.var(gray) / 255.0),
            'roughness': np.std(gray) / 255.0,
            'uniformity': 1.0 - (np.std(gray) / np.mean(gray)) if np.mean(gray) > 0 else 0
        }
        
        return texture_features
    
    def _analyze_body_edges(self, image: np.ndarray) -> Dict[str, float]:
        """Analyze body edge characteristics."""
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # Apply Canny edge detection
        edges = cv2.Canny(gray, 50, 150)
        
        # Calculate edge statistics
        edge_features = {
            'edge_density': np.sum(edges > 0) / edges.size,
            'edge_strength': np.mean(edges),
            'edge_continuity': self._calculate_edge_continuity(edges)
        }
        
        return edge_features
    
    def _calculate_edge_continuity(self, edges: np.ndarray) -> float:
        """Calculate how continuous the edges are."""
        # Find contours in edge image
        contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        if not contours:
            return 0.0
        
        # Calculate average contour length
        total_length = sum(cv2.arcLength(contour, False) for contour in contours)
        return min(total_length / len(contours), 1.0) if contours else 0.0
    
    def identify_breed_enhanced(self, features: Dict[str, Any], animal_type: str) -> Dict[str, Any]:
        """Enhanced breed identification using comprehensive feature analysis."""
        if animal_type not in self.enhanced_breed_patterns:
            return {'breed': 'Unknown', 'confidence': 0, 'reasoning': 'Animal type not supported'}
        
        breed_scores = {}
        patterns = self.enhanced_breed_patterns[animal_type]
        
        for breed_name, pattern in patterns.items():
            score = 0
            reasoning = []
            
            # Color matching (40% weight)
            color_score = self._calculate_color_match(features.get('color_analysis', {}), pattern)
            score += color_score * 0.4
            if color_score > 0.5:
                reasoning.append(f"Color pattern matches {breed_name}")
            
            # Shape matching (25% weight)
            shape_score = self._calculate_shape_match(features.get('shape_analysis', {}), pattern)
            score += shape_score * 0.25
            if shape_score > 0.5:
                reasoning.append(f"Body proportions match {breed_name}")
            
            # Size matching (15% weight)
            size_score = self._calculate_size_match(features.get('size_estimation', ''), pattern)
            score += size_score * 0.15
            if size_score > 0.5:
                reasoning.append(f"Size category matches {breed_name}")
            
            # Feature matching (20% weight)
            feature_score = self._calculate_feature_match(features.get('feature_detection', []), pattern)
            score += feature_score * 0.20
            if feature_score > 0.5:
                reasoning.append(f"Distinctive features match {breed_name}")
            
            # Apply confidence boost for well-defined breeds
            score += pattern.get('confidence_boost', 0) / 100
            
            breed_scores[breed_name] = {
                'score': min(score, 1.0),
                'confidence': min(score * 100, 95),  # Cap at 95%
                'reasoning': reasoning
            }
        
        # Find best match
        best_breed = max(breed_scores.keys(), key=lambda k: breed_scores[k]['score'])
        best_score = breed_scores[best_breed]
        
        return {
            'breed': best_breed,
            'confidence': best_score['confidence'],
            'reasoning': best_score['reasoning'],
            'all_scores': {k: v['confidence'] for k, v in breed_scores.items()}
        }
    
    def _calculate_color_match(self, color_analysis: Dict, pattern: Dict) -> float:
        """Calculate how well colors match the breed pattern."""
        if not color_analysis.get('dominant_colors'):
            return 0.5  # Neutral score if no color data
        
        dominant_colors = color_analysis['dominant_colors']
        pattern_colors = pattern.get('color_signatures', [])
        
        matches = 0
        for color in dominant_colors:
            if any(pattern_color in color or color in pattern_color for pattern_color in pattern_colors):
                matches += 1
        
        return matches / len(pattern_colors) if pattern_colors else 0.5
    
    def _calculate_shape_match(self, shape_analysis: Dict, pattern: Dict) -> float:
        """Calculate how well shape matches the breed pattern."""
        if not shape_analysis:
            return 0.5
        
        aspect_ratio = shape_analysis.get('aspect_ratio', 1.0)
        pattern_ratio_range = pattern.get('body_proportions', {}).get('length_height_ratio', (1.0, 2.0))
        
        # Check if aspect ratio is within expected range
        if pattern_ratio_range[0] <= aspect_ratio <= pattern_ratio_range[1]:
            return 0.8
        else:
            # Calculate how far off we are
            center = (pattern_ratio_range[0] + pattern_ratio_range[1]) / 2
            deviation = abs(aspect_ratio - center) / center
            return max(0.2, 0.8 - deviation)
    
    def _calculate_size_match(self, estimated_size: str, pattern: Dict) -> float:
        """Calculate how well size matches the breed pattern."""
        pattern_size = pattern.get('size_category', 'medium')
        
        size_similarity = {
            ('small', 'small'): 1.0,
            ('medium', 'medium'): 1.0,
            ('medium_large', 'medium_large'): 1.0,
            ('large', 'large'): 1.0,
            ('small', 'medium'): 0.6,
            ('medium', 'small'): 0.6,
            ('medium', 'medium_large'): 0.7,
            ('medium_large', 'medium'): 0.7,
            ('medium_large', 'large'): 0.6,
            ('large', 'medium_large'): 0.6
        }
        
        return size_similarity.get((estimated_size, pattern_size), 0.3)
    
    def _calculate_feature_match(self, detected_features: List[str], pattern: Dict) -> float:
        """Calculate how well detected features match the breed pattern."""
        pattern_features = pattern.get('distinctive_features', [])
        
        if not pattern_features:
            return 0.5
        
        matches = 0
        for feature in detected_features:
            if any(pattern_feature in feature or feature in pattern_feature for pattern_feature in pattern_features):
                matches += 1
        
        return min(matches / len(pattern_features), 1.0) if pattern_features else 0.5