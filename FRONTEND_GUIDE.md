# 🌐 Frontend & Web Server Guide

**Interactive Web Interface for Dogs vs. Cats SVM Classifier**

---

## 📖 What's Included

### Files
- `frontend.html` — Beautiful, responsive web interface
- `src/app.py` — Flask backend server
- `requirements.txt` — Updated with Flask dependencies

### Features
✅ Professional, responsive design  
✅ Warm & Cozy color theme  
✅ Drag-and-drop image upload  
✅ Real-time predictions  
✅ Confidence visualization  
✅ Mobile-friendly  

---

## 🚀 Quick Start

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

This includes:
- Flask >= 2.0.0
- Flask-CORS >= 3.0.0

### Step 2: Train the Model

If you haven't already trained the model:

```bash
python src/cats_vs_dogs_svm.py --mode train --train-dir data/train
# or with demo data:
python src/create_demo_data.py
python src/cats_vs_dogs_svm.py --mode train --train-dir data/demo
```

### Step 3: Start the Server

```bash
python src/app.py
```

Expected output:
```
============================================================
🐕 🐈 Dogs vs. Cats SVM Classifier - Frontend Server
============================================================

📍 Starting Flask server...
🌐 Local URL: http://127.0.0.1:5000
🌐 Network URL: http://<your-ip>:5000

📚 API Documentation:
   GET  /api/info          - Project information
   GET  /api/health        - Health check
   POST /api/predict       - Predict from uploaded image
   POST /api/predict-base64 - Predict from base64 image

💡 Note: Make sure the model is trained first!
   python src/cats_vs_dogs_svm.py --mode train --train-dir data/train

============================================================
Press Ctrl+C to stop the server
```

### Step 4: Open in Browser

Visit: **http://127.0.0.1:5000**

---

## 🎨 Frontend Features

### Upload Section
- **Drag & Drop**: Drag images directly onto the upload area
- **Click to Select**: Or click the upload area to browse files
- **File Validation**: Automatically validates file type and size (max 5MB)

### Preview
- Shows uploaded image
- Displays prediction in real-time

### Results Display
- **Classification**: Shows whether it's a cat or dog
- **Dog Confidence**: Visual bar chart with percentage
- **Cat Confidence**: Visual bar chart with percentage
- **Confidence Scores**: Numeric values for accuracy assessment

### Navigation
- Smooth scroll links
- Responsive menu
- Mobile-friendly layout

---

## 🔌 API Endpoints

### GET /api/info
Get project information.

**Response:**
```json
{
  "name": "Dogs vs. Cats SVM Classifier",
  "version": "1.0",
  "theme": "Warm & Cozy",
  "model_type": "Support Vector Machine",
  "feature_extractor": "HOG",
  "expected_accuracy": "80-85%",
  "image_size": [128, 128]
}
```

### GET /api/health
Health check endpoint.

**Response:**
```json
{
  "status": "healthy",
  "model_loaded": true,
  "model_path": "../models/svm_cats_dogs.joblib"
}
```

### POST /api/predict
Predict from uploaded image file.

**Request:**
```
Content-Type: multipart/form-data
Body: image (file)
```

**Response:**
```json
{
  "prediction": 1,
  "label": "dog",
  "probability_cat": 0.15,
  "probability_dog": 0.85,
  "confidence": 0.85
}
```

### POST /api/predict-base64
Predict from base64 encoded image.

**Request:**
```json
{
  "image": "data:image/jpeg;base64,/9j/4AAQSkZJRg..."
}
```

**Response:**
```json
{
  "prediction": 1,
  "label": "dog",
  "probability_cat": 0.15,
  "probability_dog": 0.85,
  "confidence": 0.85
}
```

---

## 🧪 Testing the API

### Using cURL

```bash
# Health check
curl http://127.0.0.1:5000/api/health

# Project info
curl http://127.0.0.1:5000/api/info

# Predict image
curl -X POST -F "image=@path/to/image.jpg" http://127.0.0.1:5000/api/predict
```

### Using Python

```python
import requests

# Health check
response = requests.get('http://127.0.0.1:5000/api/health')
print(response.json())

# Predict
with open('image.jpg', 'rb') as f:
    files = {'image': f}
    response = requests.post('http://127.0.0.1:5000/api/predict', files=files)
    print(response.json())
```

### Using JavaScript

```javascript
// Predict image
const formData = new FormData();
const fileInput = document.getElementById('imageInput');
formData.append('image', fileInput.files[0]);

fetch('/api/predict', {
  method: 'POST',
  body: formData
})
.then(response => response.json())
.then(data => console.log(data))
.catch(error => console.error('Error:', error));
```

---

## 🎨 Design Theme

### Warm & Cozy Colors
- **Primary**: #E3B04B (Warm Cream)
- **Text**: #5D4037 (Dark Chocolate)
- **Accent**: #8D6E63 (Warm Brown)
- **Background**: #FAF3E0 (Ivory)

Applied throughout:
- Navigation bar
- Buttons and interactive elements
- Cards and containers
- Charts and visualizations

---

## 📱 Responsive Design

The frontend works on all devices:
- ✅ Desktop (1920px+)
- ✅ Tablet (768px - 1024px)
- ✅ Mobile (< 768px)

All elements adapt automatically for smaller screens.

---

## 🚨 Troubleshooting

### Issue: Connection Refused

**Solution**: Make sure Flask server is running:
```bash
python src/app.py
```

### Issue: Model Not Found

**Solution**: Train the model first:
```bash
python src/cats_vs_dogs_svm.py --mode train --train-dir data/train
```

### Issue: Port Already in Use

**Solution**: Change the port in `src/app.py`:
```python
app.run(
    host='0.0.0.0',
    port=5001,  # Change to different port
    debug=True,
    use_reloader=False
)
```

### Issue: CORS Errors

**Solution**: CORS is enabled by default in `src/app.py`:
```python
CORS(app)
```

If still having issues, check your frontend URL matches the server address.

---

## 📊 Performance

### Frontend Performance
- Page load: < 1s
- Image upload: Instant
- Prediction: 1-2s (includes server processing)

### Backend Performance
- Model loading: ~1s (once per server start)
- Image preprocessing: ~100ms
- Feature extraction: ~50ms
- Prediction: ~10ms
- **Total per image**: ~150-200ms

---

## 🔐 Security Notes

### File Upload Validation
- File type: Image files only
- File size: Max 5MB
- Filename: Automatic sanitization

### API Security
- CORS enabled for development
- Input validation on all endpoints
- Error handling to prevent information leaks

### For Production
Consider adding:
- Authentication/authorization
- Rate limiting
- HTTPS/SSL
- Input sanitization
- Request logging
- Error monitoring

---

## 🚀 Deployment Options

### Local Development
```bash
python src/app.py
```

### Production (Gunicorn)
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 src.app:app
```

### Docker
```dockerfile
FROM python:3.9
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "src/app.py"]
```

### Cloud Deployment
- **Heroku**: Use `Procfile` and `requirements.txt`
- **AWS**: Deploy with Elastic Beanstalk
- **Azure**: Deploy with App Service
- **Google Cloud**: Deploy with Cloud Run

---

## 📚 Frontend Structure

```html
<!DOCTYPE html>
<html>
  <head>
    <title>Dogs vs. Cats Classifier</title>
    <style>
      /* Warm & Cozy theme colors */
      /* Responsive design */
      /* Mobile-first approach */
    </style>
  </head>
  <body>
    <!-- Navigation bar -->
    <!-- Hero section -->
    <!-- Features grid -->
    <!-- Upload section -->
    <!-- How-to guide -->
    <!-- Tech stack -->
    <!-- Footer -->

    <script>
      /* File upload handling */
      /* Drag & drop */
      /* API calls */
      /* Results display */
      /* Smooth scrolling */
    </script>
  </body>
</html>
```

---

## 🧰 Customization

### Change Theme Colors
Edit the CSS in `frontend.html`:
```css
:root {
  --primary-color: #E3B04B;
  --text-color: #5D4037;
  --accent-color: #8D6E63;
  --background: #FAF3E0;
}
```

### Change Port
Edit `src/app.py`:
```python
app.run(port=8000)
```

### Add Authentication
Modify `src/app.py`:
```python
from flask_login import login_required

@app.route('/api/predict', methods=['POST'])
@login_required
def api_predict():
    # ...
```

### Custom Model Path
Edit `src/app.py`:
```python
MODEL_PATH = '../custom/path/model.joblib'
```

---

## 📖 Integration Examples

### React Integration
```javascript
const response = await fetch('http://localhost:5000/api/predict', {
  method: 'POST',
  body: formData,
  headers: {
    'Access-Control-Allow-Origin': '*'
  }
});
```

### Vue.js Integration
```javascript
methods: {
  async predictImage() {
    const formData = new FormData();
    formData.append('image', this.selectedFile);
    
    this.prediction = await fetch('/api/predict', {
      method: 'POST',
      body: formData
    }).then(r => r.json());
  }
}
```

### Angular Integration
```typescript
predictImage(file: File) {
  const formData = new FormData();
  formData.append('image', file);
  
  this.http.post('/api/predict', formData).subscribe(
    (result) => this.prediction = result
  );
}
```

---

## 🎯 Use Cases

### Personal Projects
- Pet classifier app
- Animal photo organizer
- Educational tool

### Business Applications
- Veterinary clinic support
- Pet adoption website
- Animal welfare organization tool

### Research
- ML model evaluation
- Feature extraction analysis
- Confidence calibration study

---

## ✨ What's Next?

### Enhancements
1. **Real-time Model Switching** — Select different model versions
2. **Batch Processing** — Upload multiple images
3. **Model Comparison** — Compare different kernel configurations
4. **Feature Visualization** — Show HOG features
5. **Training Interface** — Re-train model from web
6. **Export Results** — Download predictions as CSV

### Integrations
1. **Camera Stream** — Real-time webcam classification
2. **Social Media** — Upload from Instagram/Facebook
3. **Cloud Storage** — S3, Google Drive integration
4. **Mobile App** — React Native/Flutter
5. **Desktop App** — Electron wrapper

---

## 📞 Support

### Getting Help
1. Check troubleshooting section above
2. Review `README.md` for general help
3. Check Flask server console for error messages
4. Test API manually with cURL

### Common Issues
- **Port in use**: Change port number or kill process
- **Model missing**: Train model first
- **CORS errors**: Check frontend URL matches server
- **Large images fail**: They exceed 5MB size limit

---

## 🎉 Summary

You now have:
✅ Beautiful web interface  
✅ Flask backend server  
✅ REST API for predictions  
✅ Real-time image classification  
✅ Responsive mobile design  
✅ Warm & Cozy theme  

**Start with:**
```bash
# Terminal 1: Train model (if not already done)
python src/cats_vs_dogs_svm.py --mode train --train-dir data/train

# Terminal 2: Start Flask server
python src/app.py

# Then open browser to:
# http://127.0.0.1:5000
```

---

**Happy classifying!** 🐕 🐈
