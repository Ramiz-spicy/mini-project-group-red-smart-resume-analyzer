# Smart Resume Analyzer and Career Advisor

An AI-powered application that analyzes resumes against job descriptions, providing fit scores, improvement suggestions, gap analysis, and personalized career advice.

## Features

- 📄 **Resume Upload**: Support for PDF and TXT file formats
- 🤖 **AI-Powered Analysis**: Uses Together AI to analyze resume-job fit
- 📊 **Fit Score**: Get a 0-100 score indicating how well your resume matches the job
- ✅ **Strengths Identification**: Highlights your resume's strong points
- ⚠️ **Gap Analysis**: Identifies missing skills or experiences
- 💡 **Improvement Suggestions**: Actionable recommendations to enhance your resume
- 🎯 **Career Advice**: Personalized guidance for your career path

## Prerequisites

- Python 3.8 or higher
- Node.js 14 or higher
- npm or yarn
- Together AI API key ([Get one here](https://api.together.ai))

## Setup Instructions

### 1. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Set your Together API key as environment variable
# On Windows (PowerShell):
$env:TOGETHER_API_KEY="your-api-key-here"
# On macOS/Linux:
export TOGETHER_API_KEY="your-api-key-here"

# Run the Flask server
python app.py
```

The backend will run on `http://localhost:5000`

### 2. Frontend Setup

Open a new terminal window:

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start the React development server
npm start
```

The frontend will run on `http://localhost:3000`

## Usage

1. Open your browser and navigate to `http://localhost:3000`
2. Upload your resume (PDF or TXT format)
3. Paste the job description in the text area
4. Click "Analyze Resume"
5. Review the analysis results including:
   - Fit score (0-100)
   - Summary
   - Strengths
   - Gaps
   - Suggested improvements
   - Career advice

## Project Structure

```
Mini Project 5/
├── backend/
│   ├── app.py              # Flask API server
│   ├── requirements.txt    # Python dependencies
│   └── uploads/            # Temporary file storage (created automatically)
├── frontend/
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── App.js          # Main React component
│   │   ├── App.css         # Styles
│   │   ├── index.js        # React entry point
│   │   └── index.css       # Global styles
│   └── package.json        # Node dependencies
├── .gitignore
└── README.md
```

## API Endpoints

### POST `/api/analyze`
Analyzes a resume against a job description.

**Request:**
- `resume`: File (PDF or TXT)
- `job_description`: String (form data)

**Response:**
```json
{
  "success": true,
  "analysis": {
    "fit_score": 85,
    "strengths": ["...", "..."],
    "gaps": ["...", "..."],
    "improvements": ["...", "..."],
    "career_advice": "...",
    "summary": "..."
  }
}
```

### GET `/api/health`
Health check endpoint.

## Configuration

### Environment Variables

- `TOGETHER_API_KEY`: Your Together AI API key (required)

### File Upload Limits

- Maximum file size: 10MB
- Supported formats: PDF, TXT

## Troubleshooting

### Backend Issues

- **API Key Error**: Make sure `TOGETHER_API_KEY` is set correctly
- **Port Already in Use**: Change the port in `app.py` (default: 5000)
- **PDF Reading Error**: Ensure PyPDF2 is installed correctly

### Frontend Issues

- **CORS Error**: Make sure the backend is running and CORS is enabled
- **Connection Refused**: Verify backend is running on port 5000

## Technologies Used

- **Backend**: Python, Flask, Together AI SDK, PyPDF2
- **Frontend**: React, Axios, CSS3
- **AI Model**: Meta Llama 3.1 70B (via Together AI)

## License

This project is open source and available for personal and commercial use.

## Support

For issues or questions, please check:
- Together AI Documentation: https://docs.together.ai
- Flask Documentation: https://flask.palletsprojects.com
- React Documentation: https://react.dev
