document.addEventListener('DOMContentLoaded', () => {
    const dropZone = document.getElementById('drop-zone');
    const fileInput = document.getElementById('file-input');
    const processingSection = document.getElementById('processing');
    const uploadSection = document.querySelector('.upload-section');
    const resultCard = document.getElementById('result-card');
    const resultStatus = document.getElementById('result-status');
    const confidenceRate = document.getElementById('confidence-rate');
    const emotionDisplay = document.getElementById('emotion-display');
    const emotionName = document.getElementById('emotion-name');
    const resetBtn = document.getElementById('reset-btn');

    // Drag and Drop Effects
    dropZone.addEventListener('dragover', (e) => {
        e.preventDefault();
        dropZone.classList.add('drop-zone--over');
    });

    ['dragleave', 'dragend'].forEach(type => {
        dropZone.addEventListener(type, () => {
            dropZone.classList.remove('drop-zone--over');
        });
    });

    dropZone.addEventListener('click', () => {
        fileInput.click();
    });

    dropZone.addEventListener('drop', (e) => {
        e.preventDefault();
        dropZone.classList.remove('drop-zone--over');
        if (e.dataTransfer.files.length) {
            handleFileUpload(e.dataTransfer.files[0]);
        }
    });

    fileInput.addEventListener('change', () => {
        if (fileInput.files.length) {
            handleFileUpload(fileInput.files[0]);
        }
    });

    resetBtn.addEventListener('click', () => {
        resultCard.classList.add('hidden');
        uploadSection.classList.remove('hidden');
        fileInput.value = '';
    });

    function handleFileUpload(file) {
        if (!file.type.startsWith('image/')) {
            alert('Please upload an image file.');
            return;
        }

        // Show processing
        uploadSection.classList.add('hidden');
        processingSection.classList.remove('hidden');

        const formData = new FormData();
        formData.append('file', file);

        fetch('/predict', {
            method: 'POST',
            body: formData
        })
            .then(response => response.json())
            .then(data => {
                processingSection.classList.add('hidden');

                if (data.error) {
                    alert('Error: ' + data.error);
                    uploadSection.classList.remove('hidden');
                    return;
                }

                displayResult(data);
            })
            .catch(err => {
                console.error(err);
                alert('Analysis failed. Check console for details.');
                processingSection.classList.add('hidden');
                uploadSection.classList.remove('hidden');
            });
    }

    function displayResult(data) {
        resultCard.classList.remove('hidden');

        resultStatus.textContent = data.status;
        resultStatus.className = data.is_real ? 'status-real' : 'status-fake';
        confidenceRate.textContent = `Confidence: ${data.confidence}`;

        if (data.is_real && data.emotion) {
            emotionDisplay.classList.remove('hidden');
            emotionName.textContent = data.emotion;
        } else {
            emotionDisplay.classList.add('hidden');
        }
    }
});
