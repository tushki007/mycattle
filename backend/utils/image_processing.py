"""
Image Processing Utilities
===========================

This module provides image processing and validation utilities for the
animal recognition system including:
- Image preprocessing
- Format validation
- Quality enhancement
- Feature extraction support
"""

import cv2
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter
from typing import Tuple, Dict, List, Any, Optional
import logging
import io

logger = logging.getLogger(__name__)

class ImageProcessor:
    """Utility class for image processing and validation."""
    
    def __init__(self):
        self.supported_formats = {'.jpg', '.jpeg', '.png', '.bmp', '.webp', '.tiff'}
        self.max_dimension = 2048
        self.min_dimension = 100
        
    def preprocess_image(self, image_path: str) -> Image.Image:
        """
        Enhanced preprocessing for optimal recognition results.
        
        Args:
            image_path: Path to the image file
            
        Returns:
            Preprocessed PIL Image optimized for animal recognition
        """
        try:
            # Open and validate image
            image = Image.open(image_path)
            
            # Convert to RGB if necessary
            if image.mode != 'RGB':
                image = image.convert('RGB')
            
            # Resize to optimal dimensions for recognition
            image = self._resize_for_recognition(image)
            
            # Enhanced quality improvements
            image = self._enhance_for_recognition(image)
            
            # Apply noise reduction optimized for animal features
            image = self._reduce_noise_advanced(image)
            
            logger.info(f"Enhanced preprocessing completed: {image.size}")
            return image
            
        except Exception as e:
            logger.error(f"Error in enhanced preprocessing: {str(e)}")
            raise
    
    def _resize_for_recognition(self, image: Image.Image) -> Image.Image:
        """Resize image to optimal dimensions for animal recognition."""
        width, height = image.size
        
        # Optimal size range for recognition: 800-1200 pixels on longest side
        target_size = 1000
        
        if max(width, height) > target_size * 1.5:
            # Scale down large images
            scale_factor = target_size / max(width, height)
            new_width = int(width * scale_factor)
            new_height = int(height * scale_factor)
            return image.resize((new_width, new_height), Image.Resampling.LANCZOS)
        elif max(width, height) < 600:
            # Scale up small images
            scale_factor = 600 / max(width, height)
            new_width = int(width * scale_factor)
            new_height = int(height * scale_factor)
            return image.resize((new_width, new_height), Image.Resampling.LANCZOS)
        
        return image  # Size is already optimal
    
    def _enhance_for_recognition(self, image: Image.Image) -> Image.Image:
        """Enhanced image quality optimization for animal recognition."""
        # Enhanced contrast for better feature detection
        contrast_enhancer = ImageEnhance.Contrast(image)
        image = contrast_enhancer.enhance(1.2)
        
        # Enhanced sharpness for edge detection
        sharpness_enhancer = ImageEnhance.Sharpness(image)
        image = sharpness_enhancer.enhance(1.3)
        
        # Adaptive brightness adjustment
        img_array = np.array(image)
        avg_brightness = np.mean(img_array)
        
        brightness_enhancer = ImageEnhance.Brightness(image)
        if avg_brightness < 100:  # Dark image
            image = brightness_enhancer.enhance(1.3)
        elif avg_brightness > 180:  # Bright image
            image = brightness_enhancer.enhance(0.9)
        
        # Enhanced color saturation for better color detection
        color_enhancer = ImageEnhance.Color(image)
        image = color_enhancer.enhance(1.1)
        
        return image
    
    def _reduce_noise_advanced(self, image: Image.Image) -> Image.Image:
        """Advanced noise reduction optimized for animal features."""
        # Convert to numpy array for advanced processing
        img_array = np.array(image)
        
        # Apply bilateral filter to reduce noise while preserving edges
        # This is better for animal features than simple gaussian blur
        try:
            # Convert to OpenCV format
            bgr_image = cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)
            
            # Apply bilateral filter (reduces noise, preserves edges)
            filtered = cv2.bilateralFilter(bgr_image, 9, 75, 75)
            
            # Convert back to RGB
            rgb_filtered = cv2.cvtColor(filtered, cv2.COLOR_BGR2RGB)
            
            return Image.fromarray(rgb_filtered)
            
        except Exception as e:
            logger.warning(f"Advanced noise reduction failed, using basic method: {str(e)}")
            # Fallback to basic gaussian blur
            return image.filter(ImageFilter.GaussianBlur(radius=0.8))
    
    def _resize_image(self, image: Image.Image) -> Image.Image:
        """Resize image to optimal dimensions."""
        width, height = image.size
        
        # Skip if already in good range
        if (self.min_dimension <= width <= self.max_dimension and 
            self.min_dimension <= height <= self.max_dimension):
            return image
        
        # Calculate new dimensions maintaining aspect ratio
        if width > self.max_dimension or height > self.max_dimension:
            # Downscale large images
            scale_factor = min(self.max_dimension / width, self.max_dimension / height)
            new_width = int(width * scale_factor)
            new_height = int(height * scale_factor)
        else:
            # Upscale small images
            scale_factor = max(self.min_dimension / width, self.min_dimension / height)
            new_width = int(width * scale_factor)
            new_height = int(height * scale_factor)
        
        return image.resize((new_width, new_height), Image.Resampling.LANCZOS)
    
    def _enhance_image(self, image: Image.Image) -> Image.Image:
        """Enhance image quality for better recognition."""
        # Enhance contrast
        contrast_enhancer = ImageEnhance.Contrast(image)
        image = contrast_enhancer.enhance(1.1)
        
        # Enhance sharpness
        sharpness_enhancer = ImageEnhance.Sharpness(image)
        image = sharpness_enhancer.enhance(1.2)
        
        # Adjust brightness if needed
        brightness_enhancer = ImageEnhance.Brightness(image)
        
        # Check if image is too dark or too bright
        img_array = np.array(image)
        avg_brightness = np.mean(img_array)
        
        if avg_brightness < 80:
            # Brighten dark images
            image = brightness_enhancer.enhance(1.3)
        elif avg_brightness > 200:
            # Darken overly bright images
            image = brightness_enhancer.enhance(0.8)
        
        return image
    
    def _reduce_noise(self, image: Image.Image) -> Image.Image:
        """Apply noise reduction to improve image quality."""
        # Apply slight gaussian blur to reduce noise
        return image.filter(ImageFilter.GaussianBlur(radius=0.5))
    
    def validate_image_file(self, file_path: str) -> Tuple[bool, str]:
        """
        Validate image file for processing.
        
        Args:
            file_path: Path to the image file
            
        Returns:
            Tuple of (is_valid, message)
        """
        try:
            # Check file extension
            if not any(file_path.lower().endswith(fmt) for fmt in self.supported_formats):
                return False, f"Unsupported file format. Supported: {', '.join(self.supported_formats)}"
            
            # Try to open and validate image
            with Image.open(file_path) as image:
                # Check dimensions
                width, height = image.size
                if width < 50 or height < 50:
                    return False, "Image dimensions too small (minimum 50x50)"
                
                if width > 10000 or height > 10000:
                    return False, "Image dimensions too large (maximum 10000x10000)"
                
                # Check if image can be converted to RGB
                try:
                    image.convert('RGB')
                except:
                    return False, "Unable to convert image to RGB format"
            
            return True, "Image validation successful"
            
        except Exception as e:
            return False, f"Invalid image file: {str(e)}"
    
    def get_image_info(self, image_path: str) -> Dict[str, Any]:
        """
        Get detailed information about an image.
        
        Args:
            image_path: Path to the image file
            
        Returns:
            Dictionary containing image information
        """
        try:
            with Image.open(image_path) as image:
                info = {
                    'format': image.format,
                    'mode': image.mode,
                    'size': image.size,
                    'width': image.width,
                    'height': image.height,
                    'aspect_ratio': round(image.width / image.height, 2),
                    'has_transparency': image.mode in ('RGBA', 'LA') or 'transparency' in image.info
                }
                
                # Calculate file size
                try:
                    import os
                    info['file_size'] = os.path.getsize(image_path)
                except:
                    info['file_size'] = None
                
                # Get EXIF data if available
                exif_data = self._extract_exif_data(image)
                if exif_data:
                    info['exif'] = exif_data
                
                return info
                
        except Exception as e:
            logger.error(f"Error getting image info: {str(e)}")
            return {'error': str(e)}
    
    def _extract_exif_data(self, image: Image.Image) -> Optional[Dict[str, Any]]:
        """Extract EXIF data from image if available."""
        try:
            exif_dict = image.getexif()
            if not exif_dict:
                return None
            
            # Extract useful EXIF tags
            useful_tags = {
                'Make': 271,
                'Model': 272,
                'DateTime': 306,
                'ExposureTime': 33434,
                'ISOSpeedRatings': 34855,
                'Flash': 37385,
                'FocalLength': 37386,
                'ColorSpace': 40961
            }
            
            exif_info = {}
            for name, tag_id in useful_tags.items():
                if tag_id in exif_dict:
                    exif_info[name] = exif_dict[tag_id]
            
            return exif_info if exif_info else None
            
        except Exception:
            return None
    
    def convert_to_format(self, image: Image.Image, format: str = 'JPEG', quality: int = 95) -> bytes:
        """
        Convert image to specified format and return as bytes.
        
        Args:
            image: PIL Image object
            format: Target format (JPEG, PNG, WebP)
            quality: Quality for lossy formats (1-100)
            
        Returns:
            Image data as bytes
        """
        output = io.BytesIO()
        
        if format.upper() == 'JPEG':
            # Convert to RGB if necessary for JPEG
            if image.mode in ('RGBA', 'LA'):
                # Create white background
                background = Image.new('RGB', image.size, (255, 255, 255))
                background.paste(image, mask=image.split()[-1] if image.mode == 'RGBA' else None)
                image = background
            
            image.save(output, format='JPEG', quality=quality, optimize=True)
        
        elif format.upper() == 'PNG':
            image.save(output, format='PNG', optimize=True)
        
        elif format.upper() == 'WEBP':
            image.save(output, format='WebP', quality=quality, optimize=True)
        
        else:
            raise ValueError(f"Unsupported format: {format}")
        
        return output.getvalue()
    
    def create_thumbnail(self, image: Image.Image, size: Tuple[int, int] = (150, 150)) -> Image.Image:
        """
        Create a thumbnail of the image.
        
        Args:
            image: PIL Image object
            size: Thumbnail size as (width, height)
            
        Returns:
            Thumbnail image
        """
        thumbnail = image.copy()
        thumbnail.thumbnail(size, Image.Resampling.LANCZOS)
        return thumbnail
    
    def detect_image_quality(self, image: Image.Image) -> Dict[str, Any]:
        """
        Analyze image quality for recognition suitability.
        
        Args:
            image: PIL Image object
            
        Returns:
            Dictionary with quality metrics
        """
        img_array = np.array(image)
        
        # Convert to grayscale for analysis
        if len(img_array.shape) == 3:
            gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
        else:
            gray = img_array
        
        # Calculate quality metrics
        quality_metrics = {
            'brightness': self._calculate_brightness(img_array),
            'contrast': self._calculate_contrast(gray),
            'sharpness': self._calculate_sharpness(gray),
            'noise_level': self._estimate_noise(gray),
            'overall_quality': 'Unknown'
        }
        
        # Determine overall quality
        quality_score = self._calculate_quality_score(quality_metrics)
        if quality_score >= 80:
            quality_metrics['overall_quality'] = 'Excellent'
        elif quality_score >= 65:
            quality_metrics['overall_quality'] = 'Good'
        elif quality_score >= 50:
            quality_metrics['overall_quality'] = 'Fair'
        else:
            quality_metrics['overall_quality'] = 'Poor'
        
        quality_metrics['quality_score'] = quality_score
        
        return quality_metrics
    
    def _calculate_brightness(self, img_array: np.ndarray) -> float:
        """Calculate image brightness."""
        return float(np.mean(img_array))
    
    def _calculate_contrast(self, gray_image: np.ndarray) -> float:
        """Calculate image contrast using standard deviation."""
        return float(np.std(gray_image))
    
    def _calculate_sharpness(self, gray_image: np.ndarray) -> float:
        """Calculate image sharpness using Laplacian variance."""
        laplacian = cv2.Laplacian(gray_image, cv2.CV_64F)
        return float(laplacian.var())
    
    def _estimate_noise(self, gray_image: np.ndarray) -> float:
        """Estimate noise level in the image."""
        # Use standard deviation of Laplacian as noise estimate
        laplacian = cv2.Laplacian(gray_image, cv2.CV_64F)
        # Type ignore for compatibility with different numpy versions
        return float(laplacian.std())  # type: ignore
    
    def _calculate_quality_score(self, metrics: Dict[str, Any]) -> float:
        """Calculate overall quality score from individual metrics."""
        brightness = metrics['brightness']
        contrast = metrics['contrast']
        sharpness = metrics['sharpness']
        noise_level = metrics['noise_level']
        
        # Normalize metrics to 0-100 scale
        brightness_score = max(0, min(100, 100 - abs(brightness - 128) / 128 * 100))
        contrast_score = min(100, contrast / 50 * 100)
        sharpness_score = min(100, sharpness / 1000 * 100)
        noise_score = max(0, 100 - noise_level / 20 * 100)
        
        # Weighted average
        quality_score = (
            brightness_score * 0.2 +
            contrast_score * 0.3 +
            sharpness_score * 0.3 +
            noise_score * 0.2
        )
        
        return round(quality_score, 1)
    
    def apply_auto_enhancement(self, image: Image.Image) -> Image.Image:
        """
        Apply automatic enhancement to improve image for recognition.
        
        Args:
            image: PIL Image object
            
        Returns:
            Enhanced image
        """
        # Analyze current quality
        quality_metrics = self.detect_image_quality(image)
        
        enhanced_image = image.copy()
        
        # Adjust brightness if needed
        brightness = quality_metrics['brightness']
        if brightness < 100:
            brightness_enhancer = ImageEnhance.Brightness(enhanced_image)
            enhanced_image = brightness_enhancer.enhance(1.2)
        elif brightness > 180:
            brightness_enhancer = ImageEnhance.Brightness(enhanced_image)
            enhanced_image = brightness_enhancer.enhance(0.9)
        
        # Enhance contrast if low
        contrast = quality_metrics['contrast']
        if contrast < 40:
            contrast_enhancer = ImageEnhance.Contrast(enhanced_image)
            enhanced_image = contrast_enhancer.enhance(1.3)
        
        # Enhance sharpness if low
        sharpness = quality_metrics['sharpness']
        if sharpness < 500:
            sharpness_enhancer = ImageEnhance.Sharpness(enhanced_image)
            enhanced_image = sharpness_enhancer.enhance(1.2)
        
        # Apply noise reduction if high noise
        noise_level = quality_metrics['noise_level']
        if noise_level > 15:
            enhanced_image = enhanced_image.filter(ImageFilter.GaussianBlur(radius=0.8))
        
        return enhanced_image
    
    def batch_process_images(self, image_paths: List[str], output_dir: str) -> List[Dict[str, Any]]:
        """
        Process multiple images in batch.
        
        Args:
            image_paths: List of image file paths
            output_dir: Directory to save processed images
            
        Returns:
            List of processing results
        """
        results = []
        
        for i, image_path in enumerate(image_paths):
            try:
                # Process image
                processed_image = self.preprocess_image(image_path)
                
                # Generate output filename
                import os
                filename = os.path.basename(image_path)
                name, ext = os.path.splitext(filename)
                output_path = os.path.join(output_dir, f"{name}_processed{ext}")
                
                # Save processed image
                processed_image.save(output_path, quality=95, optimize=True)
                
                results.append({
                    'input_path': image_path,
                    'output_path': output_path,
                    'status': 'success',
                    'size': processed_image.size
                })
                
            except Exception as e:
                results.append({
                    'input_path': image_path,
                    'output_path': None,
                    'status': 'error',
                    'error': str(e)
                })
        
        return results