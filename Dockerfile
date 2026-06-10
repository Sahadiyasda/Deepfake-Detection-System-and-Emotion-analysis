FROM python:3.11-slim

# Install system dependencies for OpenCV and DeepFace
RUN apt-get update && apt-get install -y \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copy requirements and install
COPY web_app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY web_app/ .
RUN mkdir -p train_model
COPY train_model/deepfake_model.keras ./train_model/

# Create uploads directory
RUN mkdir -p uploads && chmod 777 uploads

# Hugging Face Spaces uses port 7860
ENV FLASK_PORT=7860
EXPOSE 7860

# Run the application
CMD ["python", "app.py"]
