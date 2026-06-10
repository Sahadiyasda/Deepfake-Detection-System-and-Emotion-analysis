# Software Requirements Specification (SRS)
## Project: Deepfake Detection & Emotion Analysis System

---

## 1. Introduction
### 1.1 Overview
The Deepfake Detection & Emotion Analysis system is a web-based platform designed to identify manipulated facial imagery (Deepfakes) and analyze the primary emotion of individuals in real images. The system leverages state-of-the-art Deep Learning models to ensure high accuracy and provides a modern, user-friendly interface for seamless interaction.

### 1.2 Objective
To provide a robust tool for digital authenticity verification and psychological insight through facial analysis.

---

## 2. System Architecture
The project follows a typical Client-Server architecture:
- **Frontend**: HTML5, CSS3, and JavaScript (Vanilla) for a dynamic, dark-themed UI with drag-and-drop capabilities.
- **Backend**: Flask (Python) serving as the API and model inference engine.
- **Models**: TensorFlow/Keras for Deepfake detection and DeepFace for emotion analysis.
- **Deployment**: Dockerized container hosted on Hugging Face Spaces.

---

## 3. Technical Specifications
### 3.1 Deepfake Detection Model
- **Architecture**: **MobileNetV2** (Pre-trained on ImageNet).
- **Reasoning**: MobileNetV2 was selected for its efficiency and low latency, making it ideal for systems with limited resources (like 8GB RAM).
- **Methodology**: Transfer Learning. The base model's weights were frozen, and a custom head (GlobalAveragePooling2D, Dense, Dropout, and Sigmoid output) was added for binary classification (REAL vs. FAKE).
- **Performance**: Achieved **99.22% training accuracy** and **99.50% validation accuracy**.

### 3.2 Emotion Analysis Model
- **Library**: **DeepFace**.
- **Integration**: Leverages the "VGG-Face" model internally to predict emotions such as Happy, Sad, Neutral, Angry, etc., specifically for images classified as "REAL".

---

## 4. Code Integration & Workflow
- **`app.py` (Backend)**: Initializes the Flask server, loads the `.keras` model, handles image processing (resizing to 128x128), and coordinates between Deepfake classification and Emotion detection.
- **`index.html` & `style.css` (UI)**: Provides a "Glassmorphism" styled interface with intuitive feedback.
- **`script.js` (Frontend Logic)**: Manages the asynchronous `fetch` requests to the Flask `/predict` endpoint, ensuring no page refresh is needed during analysis.

---

## 5. Development History & Problem Solving

### 5.1 Challenge: Model Incompatibility (Keras 2 vs Keras 3)
- **Problem**: The project originally had difficulty loading `.h5` files and encountered errors when moving between older Keras versions and the modern Keras 3 environment.
- **Solution**: We retrained the model using the native **Keras 3 (.keras)** format and switched the training script to use the `.keras` extension, ensuring future-proof compatibility and better serialization.

### 5.2 Challenge: Deserialization Error (Import Conflict)
- **Problem**: Encountered `Could not deserialize class 'Functional'` because of a conflict between `tensorflow.keras` and the standalone `keras` package.
- **Solution**: Refactored the imports in `app.py` and `train.py` to use `import keras` directly. This bypassed the redirection logic of TensorFlow 2.x and allowed the model to load correctly.

### 5.3 Challenge: Deployment Environment
- **Problem**: The Hugging Face server (Debian-based) had different system package names than the local Windows environment, causing `libgl1-mesa-glx` build errors.
- **Solution**: Updated the **Dockerfile** to use `libgl1`, which is the correct and supported package for modern cloud environments.

---

## 6. Resources & References
- **Papers**: 
  - *MobileNetV2: Inverted Residuals and Linear Bottlenecks* (Sandler et al., 2018).
  - *DeepFace: Closing the Gap to Human-Level Performance in Face Verification* (Taigman et al., 2014).
- **Libraries**:
  - [TensorFlow/Keras Documentation](https://www.tensorflow.org/guide/keras)
  - [DeepFace Repository](https://github.com/serengil/deepface)
  - [Flask Documentation](https://flask.palletsprojects.com/)

---

## 7. Submission Checklist
- [x] Trained Model (`deepfake_model.keras`)
- [x] Source Code (`app.py`, `train.py`, templates, static)
- [x] Deployment Config (`Dockerfile`, `requirements.txt`)
- [x] Live Prototype ([Hugging Face Space](https://huggingface.co/spaces/Sahadiya9567/Deepfake-detection))
