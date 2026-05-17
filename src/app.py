#!/usr/bin/env python3
"""
Flask backend for Dogs vs. Cats SVM Classifier.

This server connects the frontend to the trained SVM model, enabling
real-time predictions through a REST API.

Usage:
    python src/app.py
    
Then visit: http://localhost:5000
"""

import os
import json
import base64
from io import BytesIO
from pathlib import Path

import numpy as np
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from PIL import Image
from skimage import color, feature, transform

# Import classifier functions
from cats_vs_dogs_svm import load_model, extract_hog_features

# Initialize Flask app
app = Flask(__name__, template_folder='..', static_folder='..', static_url_path='')
CORS(app)

# Configuration
MODEL_PATH = '../models/svm_cats_dogs.joblib'
IMAGE_SIZE = (128, 128)

# Global model cache
model = None
scaler = None


def load_trained_model():
    """Load the trained SVM model."""
    global model, scaler
    
    if model is None:
        if not Path(MODEL_PATH).exists():
            raise FileNotFoundError(
                f"Model not found at {MODEL_PATH}. "
                "Please train the model first: "
                "python src/cats_vs_dogs_svm.py --mode train --train-dir data/train"
            )
        
        model, scaler = load_model(MODEL_PATH)
        print(f"✅ Model loaded from {MODEL_PATH}")
    
    return model, scaler


def preprocess_image(image_data):
    """Preprocess image for prediction."""
    try:
        # Decode base64 or load from file
        if isinstance(image_data, str):
            # Base64 encoded
            image_bytes = base64.b64decode(image_data.split(',')[1])
            image = Image.open(BytesIO(image_bytes))
        else:
            # File upload
            image = Image.open(image_data)
        
        # Convert to numpy array
        image_array = np.array(image)
        
        # Convert to grayscale if RGB
        if len(image_array.shape) == 3:
            image_array = color.rgb2gray(image_array)
        
        # Resize
        image_resized = transform.resize(
            image_array,
            IMAGE_SIZE,
            anti_aliasing=True,
            mode='reflect'
        )
        
        return image_resized.astype(np.float32)
    
    except Exception as e:
        raise ValueError(f"Error preprocessing image: {str(e)}")


def predict_image(image_array):
    """Make prediction on image."""
    try:
        model, scaler = load_trained_model()
        
        # Extract HOG features
        hog_features = feature.hog(
            image_array,
            orientations=9,
            pixels_per_cell=(16, 16),
            cells_per_block=(2, 2),
            block_norm='L2-Hys',
            feature_vector=True,
        )
        
        # Reshape and scale
        X = hog_features.reshape(1, -1)
        X_scaled = scaler.transform(X)
        
        # Predict
        prediction = model.predict(X_scaled)[0]
        probabilities = model.predict_proba(X_scaled)[0]
        
        return {
            'prediction': int(prediction),
            'label': 'dog' if prediction == 1 else 'cat',
            'probability_cat': float(probabilities[0]),
            'probability_dog': float(probabilities[1]),
            'confidence': float(max(probabilities))
        }
    
    except Exception as e:
        raise ValueError(f"Error during prediction: {str(e)}")


# Routes

@app.route('/')
def index():
    """Serve the main frontend page."""
    return app.send_static_file('frontend.html')


@app.route('/api/predict', methods=['POST'])
def api_predict():
    """API endpoint for image prediction."""
    try:
        # Check if model is loaded
        if model is None:
            load_trained_model()
        
        # Get image data
        if 'image' not in request.files:
            return jsonify({'error': 'No image provided'}), 400
        
        image_file = request.files['image']
        
        if image_file.filename == '':
            return jsonify({'error': 'No image selected'}), 400
        
        # Preprocess image
        image_array = preprocess_image(image_file.stream)
        
        # Make prediction
        result = predict_image(image_array)
        
        return jsonify(result), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/predict-base64', methods=['POST'])
def api_predict_base64():
    """API endpoint for base64 encoded image prediction."""
    try:
        # Check if model is loaded
        if model is None:
            load_trained_model()
        
        data = request.get_json()
        
        if not data or 'image' not in data:
            return jsonify({'error': 'No image data provided'}), 400
        
        # Preprocess image
        image_array = preprocess_image(data['image'])
        
        # Make prediction
        result = predict_image(image_array)
        
        return jsonify(result), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/health', methods=['GET'])
def api_health():
    """Health check endpoint."""
    try:
        model_loaded = model is not None or Path(MODEL_PATH).exists()
        return jsonify({
            'status': 'healthy',
            'model_loaded': model_loaded,
            'model_path': MODEL_PATH
        }), 200
    except Exception as e:
        return jsonify({
            'status': 'unhealthy',
            'error': str(e)
        }), 500


@app.route('/api/info', methods=['GET'])
def api_info():
    """Get project information."""
    return jsonify({
        'name': 'Dogs vs. Cats SVM Classifier',
        'version': '1.0',
        'theme': 'Warm & Cozy',
        'model_type': 'Support Vector Machine',
        'feature_extractor': 'HOG (Histogram of Oriented Gradients)',
        'expected_accuracy': '80-85%',
        'training_data': '25,000 images',
        'image_size': IMAGE_SIZE,
        'endpoints': {
            'predict': '/api/predict (POST)',
            'predict_base64': '/api/predict-base64 (POST)',
            'health': '/api/health (GET)',
            'info': '/api/info (GET)'
        }
    }), 200


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({'error': 'Endpoint not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    return jsonify({'error': 'Internal server error'}), 500


def main():
    """Run the Flask application."""
    print("=" * 60)
    print("🐕 🐈 Dogs vs. Cats SVM Classifier - Frontend Server")
    print("=" * 60)
    print("\n📍 Starting Flask server...")
    print("🌐 Local URL: http://127.0.0.1:5000")
    print("🌐 Network URL: http://<your-ip>:5000")
    print("\n📚 API Documentation:")
    print("   GET  /api/info          - Project information")
    print("   GET  /api/health        - Health check")
    print("   POST /api/predict       - Predict from uploaded image")
    print("   POST /api/predict-base64 - Predict from base64 image")
    print("\n💡 Note: Make sure the model is trained first!")
    print("   python src/cats_vs_dogs_svm.py --mode train --train-dir data/train")
    print("\n" + "=" * 60)
    
    # Try to load model on startup
    try:
        load_trained_model()
        print("\n✅ Model loaded successfully!")
    except FileNotFoundError as e:
        print(f"\n⚠️  Warning: {e}")
        print("   The model will be loaded on first prediction request.")
    
    print("\n" + "=" * 60)
    print("Press Ctrl+C to stop the server\n")
    
    app.run(
        debug=True,
        host='0.0.0.0',
        port=5000,
        use_reloader=False
    )


if __name__ == '__main__':
    main()
