"""
Cattle & Domestic Animal Recognition System Backend
==================================================

This Flask application provides AI-powered animal breed recognition
and comprehensive care information for farmers and caretakers.

Features:
- Image-based breed identification
- Detailed care recommendations
- Feeding plans and shelter requirements
- Health maintenance tips
- Multiple animal types support (cattle, buffalo, goats, etc.)
"""

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from werkzeug.utils import secure_filename
import os
import uuid
from datetime import datetime
import logging
from PIL import Image
import io
import base64

from services.animal_recognition import AnimalRecognitionService
from services.recognition_enhanced import EnhancedAnimalRecognition
from services.yolo_recognition import YOLOAnimalRecognition
from services.care_information import CareInformationService
from utils.image_processing import ImageProcessor
from database.animal_database import AnimalDatabase

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize Flask app
app = Flask(__name__)
app.config['SECRET_KEY'] = 'cattle-ai-recognition-system-2024'
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024  # 100MB max file size

# Enable CORS for frontend integration
CORS(app, resources={
    r"/api/*": {
        "origins": ["http://localhost:*", "http://127.0.0.1:*"],
        "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
        "allow_headers": ["Content-Type", "Authorization"]
    }
})

# Configure upload settings
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'webp'}

# Ensure upload directory exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Initialize services
animal_db = AnimalDatabase()
recognition_service = AnimalRecognitionService(animal_db)
enhanced_recognition = EnhancedAnimalRecognition(animal_db)
yolo_recognition = YOLOAnimalRecognition()
care_service = CareInformationService(animal_db)
image_processor = ImageProcessor()

def allowed_file(filename):
    """Check if uploaded file has allowed extension."""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def validate_image(file_content):
    """Validate uploaded image file."""
    try:
        image = Image.open(io.BytesIO(file_content))
        # Check image dimensions
        width, height = image.size
        if width < 100 or height < 100:
            return False, "Image too small (minimum 100x100 pixels)"
        if width > 10000 or height > 10000:
            return False, "Image too large (maximum 10000x10000 pixels)"
        return True, None
    except Exception as e:
        return False, f"Invalid image file: {str(e)}"

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    return jsonify({
        'status': 'healthy',
        'service': 'Cattle Recognition System',
        'version': '2.0.0',
        'timestamp': datetime.utcnow().isoformat()
    })

@app.route('/api/supported-animals', methods=['GET'])
def get_supported_animals():
    """Get list of all supported animal types and breeds."""
    try:
        animals = animal_db.get_all_animals()
        return jsonify({
            'success': True,
            'data': animals,
            'total_breeds': len(animals)
        })
    except Exception as e:
        logger.error(f"Error getting supported animals: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'Failed to retrieve supported animals'
        }), 500

@app.route('/api/analyze', methods=['POST'])
def analyze_image():
    """
    Analyze uploaded image and return breed identification with care information.
    
    Expected input:
    - image file in multipart/form-data
    
    Returns:
    - Animal breed identification
    - Confidence score
    - Care recommendations
    - Feeding plans
    - Shelter requirements
    - Health tips
    """
    try:
        # Check if file is present
        if 'image' not in request.files:
            return jsonify({
                'success': False,
                'error': 'No image file provided'
            }), 400
        
        file = request.files['image']
        
        if file.filename == '':
            return jsonify({
                'success': False,
                'error': 'No file selected'
            }), 400
        
        if not allowed_file(file.filename):
            return jsonify({
                'success': False,
                'error': 'Invalid file type. Allowed: PNG, JPG, JPEG, GIF, BMP, WebP'
            }), 400
        
        # Read and validate image
        file_content = file.read()
        file.seek(0)  # Reset file pointer
        
        is_valid, error_msg = validate_image(file_content)
        if not is_valid:
            return jsonify({
                'success': False,
                'error': error_msg
            }), 400
        
        # Generate unique filename
        filename = secure_filename(file.filename or 'unknown.jpg')
        unique_filename = f"{uuid.uuid4()}_{filename}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
        
        # Save uploaded file
        file.save(filepath)
        
        # Process image for analysis with enhanced preprocessing
        processed_image = image_processor.preprocess_image(filepath)
        
        # Try YOLOv8 recognition first (most advanced), with fallbacks
        recognition_result = None
        recognition_method = "unknown"
        
        try:
            # Primary: YOLOv8-based recognition
            recognition_result = yolo_recognition.identify_animal(processed_image, filepath)
            if 'error' not in recognition_result and not recognition_result.get('fallback_required', False):
                recognition_method = "yolo_v8"
                logger.info("Successfully used YOLOv8 recognition")
            else:
                raise Exception(recognition_result.get('error', 'YOLOv8 fallback required'))
        except Exception as yolo_error:
            logger.warning(f"YOLOv8 recognition failed: {str(yolo_error)}, trying enhanced")
            
            try:
                # Fallback 1: Enhanced recognition
                recognition_result = enhanced_recognition.identify_animal_enhanced(processed_image, filepath)
                if 'error' not in recognition_result:
                    recognition_method = "enhanced"
                    logger.info("Using enhanced recognition as fallback")
                else:
                    raise Exception(recognition_result.get('error', 'Enhanced recognition failed'))
            except Exception as enhanced_error:
                logger.warning(f"Enhanced recognition failed: {str(enhanced_error)}, using standard")
                
                # Fallback 2: Standard recognition (always works)
                recognition_result = recognition_service.identify_animal(processed_image, filepath)
                recognition_method = "standard"
        
        # Get comprehensive care information
        care_info = care_service.get_care_information(
            recognition_result['animal_type'],
            recognition_result['breed']
        )
        
        # Prepare response
        response_data = {
            'success': True,
            'analysis_id': str(uuid.uuid4()),
            'timestamp': datetime.utcnow().isoformat(),
            'image_info': {
                'filename': filename,
                'size': len(file_content),
                'dimensions': f"{processed_image.width}x{processed_image.height}"
            },
            'recognition': recognition_result,
            'recognition_method': recognition_method,
            'care_information': care_info,
            'processing_time_ms': recognition_result.get('processing_time_ms', 0)
        }
        
        # Clean up uploaded file (optional - you might want to keep for history)
        try:
            os.remove(filepath)
        except:
            pass
        
        logger.info(f"Successfully analyzed image: {filename}")
        return jsonify(response_data)
        
    except Exception as e:
        logger.error(f"Error analyzing image: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'Internal server error occurred during analysis'
        }), 500

@app.route('/api/breed-info/<animal_type>/<breed_name>', methods=['GET'])
def get_breed_info(animal_type, breed_name):
    """Get detailed information about a specific breed."""
    try:
        breed_info = animal_db.get_breed_info(animal_type, breed_name)
        if not breed_info:
            return jsonify({
                'success': False,
                'error': 'Breed not found'
            }), 404
        
        care_info = care_service.get_care_information(animal_type, breed_name)
        
        return jsonify({
            'success': True,
            'breed_info': breed_info,
            'care_information': care_info
        })
        
    except Exception as e:
        logger.error(f"Error getting breed info: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'Failed to retrieve breed information'
        }), 500

@app.route('/api/care-tips/<animal_type>', methods=['GET'])
def get_care_tips(animal_type):
    """Get general care tips for an animal type."""
    try:
        tips = care_service.get_general_care_tips(animal_type)
        return jsonify({
            'success': True,
            'care_tips': tips
        })
        
    except Exception as e:
        logger.error(f"Error getting care tips: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'Failed to retrieve care tips'
        }), 500

@app.route('/api/stats', methods=['GET'])
def get_system_stats():
    """Get system statistics."""
    try:
        # Get YOLOv8 model info
        yolo_info = yolo_recognition.get_model_info()
        
        stats = {
            'total_breeds_supported': len(animal_db.get_all_animals()),
            'supported_animal_types': list(animal_db.animal_data.keys()),
            'api_version': '2.0.0',
            'recognition_methods': {
                'primary': 'YOLOv8',
                'fallback_1': 'Enhanced Recognition',
                'fallback_2': 'Standard Recognition'
            },
            'yolo_model_info': yolo_info,
            'last_updated': datetime.utcnow().isoformat()
        }
        
        return jsonify({
            'success': True,
            'stats': stats
        })
        
    except Exception as e:
        logger.error(f"Error getting stats: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'Failed to retrieve statistics'
        }), 500

@app.route('/api/model-info', methods=['GET'])
def get_model_info():
    """Get detailed information about the YOLOv8 model."""
    try:
        yolo_info = yolo_recognition.get_model_info()
        
        return jsonify({
            'success': True,
            'model_info': yolo_info,
            'capabilities': {
                'real_time_detection': True,
                'multiple_animal_detection': True,
                'breed_classification': True,
                'confidence_scoring': True
            }
        })
        
    except Exception as e:
        logger.error(f"Error getting model info: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'Failed to retrieve model information'
        }), 500

@app.errorhandler(413)
def file_too_large(error):
    """Handle file size too large error."""
    return jsonify({
        'success': False,
        'error': 'File too large. Maximum size is 100MB.'
    }), 413

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({
        'success': False,
        'error': 'Endpoint not found'
    }), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    logger.error(f"Internal server error: {str(error)}")
    return jsonify({
        'success': False,
        'error': 'Internal server error'
    }), 500

if __name__ == '__main__':
    logger.info("Starting Cattle Recognition System Backend with YOLOv8...")
    logger.info("Available endpoints:")
    logger.info("  GET  /health - Health check")
    logger.info("  GET  /api/supported-animals - List all supported animals")
    logger.info("  POST /api/analyze - Analyze animal image (YOLOv8 + fallbacks)")
    logger.info("  GET  /api/breed-info/<type>/<breed> - Get breed information")
    logger.info("  GET  /api/care-tips/<type> - Get care tips")
    logger.info("  GET  /api/stats - Get system statistics")
    logger.info("  GET  /api/model-info - Get YOLOv8 model information")
    
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True,
        threaded=True
    )