from flask import Flask, render_template, request, jsonify
import keras
from keras.models import load_model
from keras.preprocessing import image
import numpy as np
import os
from deepface import DeepFace
import cv2

app = Flask(__name__)

# Configuration
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# For cloud deployment portability
MODEL_PATH = os.path.join(BASE_DIR, 'train_model', 'deepfake_model.keras')
if not os.path.exists(MODEL_PATH):
    # Fallback for flat structure
    MODEL_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'train_model', 'deepfake_model.keras')
UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'uploads')
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# Global model variable (load on first request or startup)
model = None

def get_model():
    global model
    if model is None:
        if os.path.exists(MODEL_PATH):
            model = load_model(MODEL_PATH)
        else:
            print("Warning: deepfake_model.keras not found. Using dummy prediction.")
    return model

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if file:
        filepath = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(filepath)
        
        try:
            # 1. Image Preprocessing for DeepFake Model
            img = image.load_img(filepath, target_size=(128, 128))
            img_array = image.img_to_array(img)
            img_array = np.expand_dims(img_array, axis=0)
            img_array /= 255.0  # Rescale to match training
            
            # 2. DeepFake Prediction
            m = get_model()
            if m:
                prediction = m.predict(img_array)[0][0]
            else:
                # If model is not found, return an error instead of a biased dummy
                return jsonify({'error': 'DeepFake model (deepfake_model.keras) not found in train_model folder. Please train the model first.'}), 500
            
            is_real = prediction > 0.5
            status = "REAL" if is_real else "FAKE (AI)"
            confidence = float(prediction if is_real else (1 - prediction)) * 100
            
            result = {
                'status': status,
                'confidence': f"{confidence:.2f}%",
                'is_real': bool(is_real)
            }
            
            # 3. Emotion Detection (If REAL)
            if is_real:
                try:
                    # Detect emotion using DeepFace
                    # enforce_detection=False to avoid error if face is not perfectly detected
                    emotion_analysis = DeepFace.analyze(img_path=filepath, actions=['emotion'], enforce_detection=False)
                    # DeepFace returns a list of results (if multiple faces are found)
                    result['emotion'] = emotion_analysis[0]['dominant_emotion'].capitalize()
                except Exception as e:
                    print(f"Emotion detection error: {e}")
                    result['emotion'] = "Unknown"
            
            return jsonify(result)
            
        except Exception as e:
            return jsonify({'error': str(e)}), 500
        finally:
            # Clean up uploaded file if needed (optional)
            # os.remove(filepath)
            pass

if __name__ == '__main__':
    port = int(os.environ.get('FLASK_PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
