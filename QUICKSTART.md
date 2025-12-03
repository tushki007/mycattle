# Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Step 1: Start the Backend
```bash
cd backend
pip install -r requirements.txt
python app.py
```

### Step 2: Open Frontend
```bash
cd cattle-recognition-system-main
# Open index.html in your browser
# OR use a local server:
python -m http.server 8080
```

### Step 3: Upload & Analyze
1. Open the web interface
2. Drag & drop an animal image
3. Get instant breed identification
4. View comprehensive care information

## 📱 Test the System

### Sample Images
Use clear, well-lit images of:
- Cattle (cows, bulls)
- Buffalo
- Goats
- Sheep

### Expected Results
- **Breed identification** with confidence score
- **Animal type** classification
- **Care recommendations** including:
  - Daily feeding requirements
  - Shelter specifications
  - Health management tips
  - Breeding guidance

## 🔧 API Testing

Test the backend API:
```bash
curl -X POST -F "image=@your_image.jpg" http://localhost:5000/api/analyze
```

## 📞 Need Help?

- Check the main [README.md](README.md) for detailed documentation
- Ensure both backend (port 5000) and frontend are running
- Use high-quality images for best results