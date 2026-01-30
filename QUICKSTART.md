# Quick Start Guide

## Prerequisites
- Python 3.8+ installed
- Node.js 14+ and npm installed
- Together AI API key ([Get one here](https://api.together.ai))

## Step 1: Get Your API Key
1. Go to https://api.together.ai
2. Sign up or log in
3. Navigate to Settings → API Keys
4. Copy your API key

## Step 2: Setup Backend

### Option A: Using the setup script (Windows)
```bash
setup_backend.bat
```

### Option B: Manual setup
```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
# or: source venv/bin/activate  # macOS/Linux
pip install -r requirements.txt
```

## Step 3: Set API Key

### Windows (PowerShell)
```powershell
$env:TOGETHER_API_KEY="your-api-key-here"
```

### Windows (Command Prompt)
```cmd
set TOGETHER_API_KEY=your-api-key-here
```

### macOS/Linux
```bash
export TOGETHER_API_KEY="your-api-key-here"
```

## Step 4: Start Backend Server

### Option A: Using the start script (Windows)
```bash
start_backend.bat
```

### Option B: Manual start
```bash
cd backend
venv\Scripts\activate  # Windows
# or: source venv/bin/activate  # macOS/Linux
python app.py
```

The backend should now be running on http://localhost:5000

## Step 5: Setup Frontend

### Option A: Using the setup script (Windows)
```bash
setup_frontend.bat
```

### Option B: Manual setup
```bash
cd frontend
npm install
```

## Step 6: Start Frontend

Open a new terminal window:
```bash
cd frontend
npm start
```

The frontend should open automatically in your browser at http://localhost:3000

## Step 7: Use the Application

1. Upload your resume (PDF or TXT format)
2. Paste the job description
3. Click "Analyze Resume"
4. Review your personalized analysis!

## Troubleshooting

### "Module not found" errors
- Make sure you activated the virtual environment
- Run `pip install -r requirements.txt` again

### "TOGETHER_API_KEY not found"
- Make sure you set the environment variable in the same terminal where you're running the backend
- Check that the API key is correct (no extra spaces)

### Port already in use
- Backend: Change port in `backend/app.py` (line 143)
- Frontend: React will ask to use a different port automatically

### CORS errors
- Make sure the backend is running before starting the frontend
- Check that backend is on port 5000

## Need Help?

Check the main README.md for more detailed information.
