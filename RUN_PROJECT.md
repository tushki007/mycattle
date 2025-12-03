# 🚀 How to Run the Complete Cattle Recognition System

## Prerequisites

Before running the project, ensure you have:

- **Python 3.8+** installed on your system
- **pip** (Python package installer)
- A modern web browser (Chrome, Firefox, Safari, Edge)
- Basic command line knowledge

## Project Structure

```
cattle-recognition-system-main/
├── backend/                          # Backend API server
│   ├── app.py                       # Main Flask application
│   ├── requirements.txt             # Python dependencies
│   ├── services/                    # Business logic services
│   ├── database/                    # Animal breed database
│   └── utils/                       # Utility functions
├── cattle-recognition-system-main/   # Frontend web application
│   ├── index.html                   # Main web page
│   ├── css/                         # Stylesheets
│   └── js/                          # JavaScript files
├── README.md                        # Detailed documentation
└── RUN_PROJECT.md                   # This file
```

## Step-by-Step Setup & Run Guide

### Step 1: Open Command Prompt/Terminal

**Windows:**
- Press `Win + R`, type `cmd`, press Enter
- Or search "Command Prompt" in Start menu

**Mac/Linux:**
- Press `Cmd + Space` (Mac) or `Ctrl + Alt + T` (Linux)
- Type "Terminal" and press Enter

### Step 2: Navigate to Project Directory

```bash
# Replace with your actual project path
cd "d:\AI\Jarvis\cattle-recognition-system-main"

# Verify you're in the right directory
dir  # Windows
ls   # Mac/Linux
```

You should see the `backend` folder and `cattle-recognition-system-main` folder.

### Step 3: Start the Backend Server

#### 3.1 Navigate to Backend Directory
```bash
cd backend
```

#### 3.2 Install Python Dependencies
```bash
# Install required packages
pip install flask flask-cors pillow numpy opencv-python

# OR install from requirements file
pip install -r requirements.txt
```

**If you encounter permission errors:**
```bash
# Use --user flag
pip install --user flask flask-cors pillow numpy opencv-python
```

#### 3.3 Start the Backend Server
```bash
python app.py
```

**Expected Output:**
```
INFO:__main__:Starting Cattle Recognition System Backend...
INFO:__main__:Available endpoints:
INFO:__main__:  GET  /health - Health check
INFO:__main__:  POST /api/analyze - Analyze animal image
 * Running on http://127.0.0.1:5000
```

✅ **Backend is now running on:** `http://localhost:5000`

**Keep this terminal window open!** The backend must stay running.

### Step 4: Start the Frontend Web Server

#### 4.1 Open a NEW Terminal/Command Prompt
- Don't close the backend terminal
- Open a second terminal window

#### 4.2 Navigate to Frontend Directory
```bash
# From project root
cd "d:\AI\Jarvis\cattle-recognition-system-main\cattle-recognition-system-main"
```

#### 4.3 Start Frontend Server
```bash
# Start a simple HTTP server
python -m http.server 8080
```

**Expected Output:**
```
Serving HTTP on :: port 8080 (http://[::]:8080/) ...
```

✅ **Frontend is now running on:** `http://localhost:8080`

### Step 5: Access the Application

1. **Open your web browser**
2. **Navigate to:** `http://localhost:8080`
3. **You should see:** The Cattle Recognition System interface

## 🎯 Using the Application

### Upload and Analyze Images

1. **Upload an Image:**
   - Click the upload area or drag & drop an image
   - Supported formats: JPG, PNG, WebP, BMP
   - Maximum size: 100MB

2. **View Results:**
   - Breed identification with confidence score
   - Alternative breed predictions
   - Comprehensive care information

3. **Explore Care Information:**
   - **Feeding Tab:** Daily requirements, feed types
   - **Shelter Tab:** Housing specifications
   - **Health Tab:** Vaccination schedules, disease prevention
   - **Breeding Tab:** Reproductive information

## 🧪 Testing the System

### Test Backend API
Open a third terminal and test:

```bash
# Test health endpoint (Windows PowerShell)
Invoke-WebRequest -Uri "http://localhost:5000/health" -Method GET

# Test supported animals
Invoke-WebRequest -Uri "http://localhost:5000/api/supported-animals" -Method GET
```

### Test with Sample Images
- Use clear, well-lit images of cattle, buffalo, goats, or sheep
- Avoid blurry or cluttered images for best results

## 🔧 Troubleshooting

### Backend Issues

#### Problem: "ModuleNotFoundError"
```bash
# Solution: Install missing packages
pip install flask flask-cors pillow numpy opencv-python
```

#### Problem: "Port 5000 already in use"
```bash
# Solution: Kill process using port 5000
# Windows:
netstat -ano | findstr :5000
taskkill /PID <process_id> /F

# Or use different port in app.py
```

#### Problem: "Permission denied"
```bash
# Solution: Use --user flag
pip install --user flask flask-cors pillow numpy opencv-python
```

### Frontend Issues

#### Problem: "Can't access localhost:8080"
```bash
# Solution: Check if server is running
# Try different port:
python -m http.server 8081
# Then access: http://localhost:8081
```

#### Problem: "API connection failed"
- Ensure backend is running on port 5000
- Check browser console for errors (F12)
- Verify no firewall blocking connections

### Image Upload Issues

#### Problem: "Upload fails"
- Check file size (max 100MB)
- Verify file format (JPG, PNG, WebP, BMP)
- Ensure backend server is running

#### Problem: "Low recognition accuracy"
- Use high-quality, well-lit images
- Ensure animal is clearly visible
- Avoid cluttered backgrounds

## 🎚️ Advanced Options

### Running on Different Ports

**Backend (modify app.py):**
```python
# Change the last line in app.py
app.run(host='0.0.0.0', port=5001, debug=True)  # Use port 5001
```

**Frontend:**
```bash
python -m http.server 8081  # Use port 8081
```

### Running for Network Access

**Backend:** Already configured to accept network connections

**Frontend:** Access from other devices on same network:
```bash
# Find your IP address
ipconfig  # Windows
ifconfig  # Mac/Linux

# Access from other devices: http://YOUR_IP:8080
```

## 🛑 Stopping the Application

1. **Stop Backend:** Press `Ctrl+C` in backend terminal
2. **Stop Frontend:** Press `Ctrl+C` in frontend terminal

## 📱 Alternative Access Methods

### Option 1: Direct File Access
- Navigate to `cattle-recognition-system-main` folder
- Double-click `index.html`
- **Note:** Some features may not work without HTTP server

### Option 2: Using Live Server (VS Code)
- Install "Live Server" extension in VS Code
- Right-click `index.html` → "Open with Live Server"

## 🆘 Getting Help

### Check Logs
- **Backend logs:** Check the terminal running `python app.py`
- **Frontend logs:** Open browser console (F12)

### Common Commands
```bash
# Check Python version
python --version

# Check if ports are in use
netstat -an | findstr :5000  # Windows
netstat -an | grep :5000     # Mac/Linux

# List installed packages
pip list
```

### Contact Support
- Check main [README.md](README.md) for detailed documentation
- Review error messages in terminal/console
- Ensure all prerequisites are installed

## 🎉 Success Indicators

You know the system is running correctly when:

✅ Backend terminal shows "Running on http://127.0.0.1:5000"  
✅ Frontend terminal shows "Serving HTTP on :: port 8080"  
✅ Browser loads the application at http://localhost:8080  
✅ You can upload images and see recognition results  
✅ Care information tabs display detailed information  

---

**🐄 Happy Animal Recognition!**

*The system is now ready to help identify animal breeds and provide comprehensive care information for farmers and caretakers.*