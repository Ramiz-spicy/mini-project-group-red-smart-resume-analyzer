# Smart Resume Analyzer and Career Advisor - Project Manual

## Table of Contents
1. [Project Overview](#project-overview)
2. [System Architecture](#system-architecture)
3. [Technology Stack](#technology-stack)
4. [Project Structure](#project-structure)
5. [Installation and Setup](#installation-and-setup)
6. [Configuration](#configuration)
7. [Backend Implementation](#backend-implementation)
8. [Frontend Implementation](#frontend-implementation)
9. [API Documentation](#api-documentation)
10. [AI Integration](#ai-integration)
11. [File Processing](#file-processing)
12. [Deployment](#deployment)
13. [Troubleshooting](#troubleshooting)
14. [Development Workflow](#development-workflow)

---

## Project Overview

The Smart Resume Analyzer and Career Advisor is an AI-powered web application designed to help job seekers optimize their resumes for specific job positions. The system analyzes uploaded resumes against job descriptions using Together AI's Meta Llama 3.1 70B model to provide comprehensive feedback including fit scores, identified strengths, skill gaps, improvement suggestions, and personalized career advice.

### Key Features

- **Resume Upload**: Supports PDF and TXT file formats with automatic text extraction
- **AI-Powered Analysis**: Leverages Together AI's large language model for intelligent resume analysis
- **Fit Score Calculation**: Provides a 0-100 numerical score indicating resume-job compatibility
- **Strengths Identification**: Highlights positive aspects and matching qualifications
- **Gap Analysis**: Identifies missing skills, experiences, or qualifications
- **Improvement Suggestions**: Offers actionable recommendations to enhance resume effectiveness
- **Career Advice**: Provides personalized guidance based on the analysis

### Use Cases

- Job seekers preparing applications for specific positions
- Career counselors assisting clients with resume optimization
- Recruiters evaluating candidate resumes
- Students preparing for internship applications

---

## System Architecture

The application follows a client-server architecture with clear separation between frontend and backend components.

### Architecture Diagram

```
+-----------------+         HTTP/REST API         +-----------------+
|                 | <===========================> |                 |
|   Frontend      |                                 |    Backend      |
|   (React/HTML)  |                                 |   (Flask API)   |
|                 |                                 |                 |
+-----------------+                                 +--------+--------+
                                                             |
                                                             | API Calls
                                                             v
                                                     +-----------------+
                                                     |   Together AI   |
                                                     |  (Meta Llama)   |
                                                     +-----------------+
```

### Component Interaction Flow

1. **User Upload**: User uploads resume file and provides job description through frontend
2. **File Processing**: Backend extracts text from uploaded file (PDF or TXT)
3. **AI Analysis**: Backend sends resume text and job description to Together AI API
4. **Response Processing**: Backend parses AI response and structures the analysis
5. **Result Display**: Frontend receives and displays formatted analysis results

---

## Technology Stack

### Backend Technologies

- **Python 3.8+**: Core programming language
- **Flask 3.0.0**: Web framework for API development
- **Flask-CORS 4.0.0**: Cross-Origin Resource Sharing support
- **Together AI SDK 1.5.35**: Python client for Together AI API
- **PyPDF2 3.0.1**: PDF text extraction library
- **python-docx 1.1.0**: Word document processing (for future DOCX support)
- **python-dotenv 1.0.0**: Environment variable management
- **Uvicorn 0.40.0**: ASGI server for production deployment
- **Gunicorn 24.0.0**: WSGI HTTP server (optional, for production)
- **asgiref 3.7.0**: WSGI-to-ASGI adapter

### Frontend Technologies

- **React 18.2.0**: JavaScript library for building user interfaces
- **Axios 1.6.0**: HTTP client for API communication
- **CSS3**: Styling and responsive design

### AI/ML Services

- **Together AI**: Cloud-based AI service
- **Model**: Meta Llama 3.1 70B Instruct Turbo
- **API Type**: Chat completions API

### Development Tools

- **Node.js 14+**: JavaScript runtime (for React development)
- **npm**: Node package manager
- **Python venv**: Virtual environment management

---

## Project Structure

```
Mini Project 5/
├── backend/
│   ├── app.py                 # Main Flask application
│   ├── asgi_app.py            # ASGI wrapper for Uvicorn
│   ├── wsgi.py                # WSGI entry point
│   ├── requirements.txt       # Python dependencies
│   ├── .env                   # Environment variables (API key)
│   ├── .env.example           # Example environment file
│   ├── venv/                  # Python virtual environment (generated)
│   └── uploads/               # Temporary file storage (auto-created)
│
├── frontend/
│   ├── public/
│   │   └── index.html         # HTML template
│   ├── src/
│   │   ├── App.js             # Main React component
│   │   ├── App.css            # Component styles
│   │   ├── index.js           # React entry point
│   │   └── index.css          # Global styles
│   ├── package.json           # Node.js dependencies
│   └── build/                 # Production build (generated)
│
├── test.html                  # Standalone HTML test interface
│
├── setup_backend.bat          # Windows backend setup script
├── setup_frontend.bat         # Windows frontend setup script
├── start_backend.bat          # Windows backend start script
│
├── .gitignore                 # Git ignore rules
├── README.md                  # Basic project documentation
├── QUICKSTART.md              # Quick start guide
└── PROJECT_MANUAL.md          # This comprehensive manual
```

### File Descriptions

#### Backend Files

- **app.py**: Contains the main Flask application logic, API endpoints, file processing functions, and AI integration code
- **asgi_app.py**: Wraps the Flask WSGI app in an ASGI adapter for Uvicorn compatibility
- **wsgi.py**: Standard WSGI entry point for traditional WSGI servers
- **requirements.txt**: Lists all Python package dependencies with specific versions
- **.env**: Stores sensitive configuration (API keys) - not committed to version control

#### Frontend Files

- **App.js**: Main React component handling user interface, form submission, and result display
- **App.css**: Stylesheet for the main application component
- **index.js**: React application entry point that renders the App component
- **index.css**: Global CSS styles and resets
- **package.json**: Defines React dependencies and build scripts

#### Utility Files

- **test.html**: Standalone HTML file for testing the API without React setup
- **setup_*.bat**: Windows batch scripts for automated setup
- **start_backend.bat**: Script to start the backend server with proper configuration

---

## Installation and Setup

### Prerequisites

Before installing the application, ensure you have the following installed:

1. **Python 3.8 or higher**
   - Download from: https://www.python.org/downloads/
   - Verify installation: `python --version`

2. **Node.js 14 or higher** (for React frontend)
   - Download from: https://nodejs.org/
   - Verify installation: `node --version` and `npm --version`

3. **Together AI API Key**
   - Sign up at: https://api.together.ai
   - Navigate to Settings → API Keys
   - Generate and copy your API key

### Backend Installation

#### Method 1: Automated Setup (Windows)

1. Run the setup script:
   ```bash
   setup_backend.bat
   ```

2. The script will:
   - Create a Python virtual environment
   - Activate the virtual environment
   - Install all required dependencies

#### Method 2: Manual Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

3. Activate the virtual environment:
   - **Windows (Command Prompt)**:
     ```bash
     venv\Scripts\activate
     ```
   - **Windows (PowerShell)**:
     ```bash
     venv\Scripts\Activate.ps1
     ```
   - **macOS/Linux**:
     ```bash
     source venv/bin/activate
     ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Frontend Installation

#### Method 1: Automated Setup (Windows)

1. Run the setup script:
   ```bash
   setup_frontend.bat
   ```

#### Method 2: Manual Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

This will install all React dependencies listed in `package.json`.

---

## Configuration

### Environment Variables

The application requires the Together AI API key to be configured. This can be done in two ways:

#### Option 1: Using .env File (Recommended)

1. Create a `.env` file in the `backend` directory:
   ```bash
   cd backend
   ```

2. Add your API key:
   ```
   TOGETHER_API_KEY=your-actual-api-key-here
   ```

3. The application will automatically load this file on startup.

#### Option 2: Environment Variable

Set the environment variable in your terminal before starting the server:

- **Windows (PowerShell)**:
  ```powershell
  $env:TOGETHER_API_KEY="your-api-key-here"
  ```

- **Windows (Command Prompt)**:
  ```cmd
  set TOGETHER_API_KEY=your-api-key-here
  ```

- **macOS/Linux**:
  ```bash
  export TOGETHER_API_KEY="your-api-key-here"
  ```

### Application Configuration

The following configuration constants are defined in `backend/app.py`:

```python
UPLOAD_FOLDER = 'uploads'              # Directory for temporary file storage
ALLOWED_EXTENSIONS = {'pdf', 'txt', 'docx'}  # Supported file types
MAX_FILE_SIZE = 10 * 1024 * 1024      # Maximum file size: 10MB
```

### Server Configuration

#### Development Server (Flask)

The Flask development server runs on port 5000 by default. To change the port, modify `app.py`:

```python
if __name__ == '__main__':
    app.run(debug=True, port=5000)  # Change port number here
```

#### Production Server (Uvicorn)

Uvicorn is configured in `start_backend.bat`:

```bash
uvicorn asgi_app:asgi_app --host 0.0.0.0 --port 5000 --reload
```

- `--host 0.0.0.0`: Makes server accessible from all network interfaces
- `--port 5000`: Server port number
- `--reload`: Enables auto-reload on code changes (development only)

---

## Backend Implementation

### Application Entry Point

The main Flask application is defined in `backend/app.py`. The application follows this initialization sequence:

1. **Environment Setup**: Loads environment variables from `.env` file
2. **Flask App Creation**: Initializes Flask application instance
3. **CORS Configuration**: Enables cross-origin requests
4. **AI Client Initialization**: Creates Together AI client with API key
5. **Directory Creation**: Creates uploads directory if it doesn't exist

### Core Functions

#### `allowed_file(filename)`

Validates file extensions to ensure only supported formats are accepted.

```python
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS
```

**Parameters:**
- `filename` (str): Name of the uploaded file

**Returns:**
- `bool`: True if file extension is allowed, False otherwise

#### `extract_text_from_pdf(file)`

Extracts text content from PDF files using PyPDF2.

```python
def extract_text_from_pdf(file):
    pdf_reader = PyPDF2.PdfReader(file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text() + "\n"
    return text
```

**Parameters:**
- `file`: File object containing PDF data

**Returns:**
- `str`: Extracted text content

**Raises:**
- `Exception`: If PDF reading fails

#### `extract_text_from_file(file, filename)`

Main file extraction function that routes to appropriate extractor based on file type.

```python
def extract_text_from_file(file, filename):
    if filename.endswith('.pdf'):
        return extract_text_from_pdf(file)
    elif filename.endswith('.txt'):
        return file.read().decode('utf-8')
    else:
        raise Exception("Unsupported file type")
```

**Parameters:**
- `file`: File object
- `filename` (str): Name of the file

**Returns:**
- `str`: Extracted text content

#### `analyze_resume_with_ai(resume_text, job_description)`

Core AI analysis function that communicates with Together AI API.

**Function Flow:**

1. Constructs a detailed prompt with resume text and job description
2. Sends request to Together AI using the chat completions API
3. Parses the JSON response from the AI
4. Validates required fields in the response
5. Returns structured analysis data

**Parameters:**
- `resume_text` (str): Extracted text from resume
- `job_description` (str): Job description text

**Returns:**
- `dict`: Analysis results containing:
  - `fit_score` (int): 0-100 compatibility score
  - `strengths` (list): List of identified strengths
  - `gaps` (list): List of identified gaps
  - `improvements` (list): List of improvement suggestions
  - `career_advice` (str): Personalized career advice
  - `summary` (str): Brief analysis summary

**AI Model Configuration:**

```python
model="meta-llama/Meta-Llama-3.1-70B-Instruct-Turbo"
temperature=0.7
max_tokens=2000
```

- **Model**: Meta Llama 3.1 70B Instruct Turbo - optimized for instruction following
- **Temperature**: 0.7 - balances creativity and consistency
- **Max Tokens**: 2000 - sufficient for detailed analysis

**Error Handling:**

The function includes robust error handling:
- JSON parsing with fallback to regex extraction
- Markdown code block detection
- Field validation
- Fallback response structure if parsing fails

### API Endpoints

#### GET `/api/health`

Health check endpoint to verify server status.

**Request:**
```
GET http://localhost:5000/api/health
```

**Response:**
```json
{
  "status": "healthy"
}
```

**Status Codes:**
- `200 OK`: Server is running

#### POST `/api/analyze`

Main analysis endpoint that processes resume and job description.

**Request:**

- **Method**: POST
- **Content-Type**: multipart/form-data
- **Body Parameters**:
  - `resume` (file): Resume file (PDF or TXT)
  - `job_description` (string): Job description text

**Example using curl:**
```bash
curl -X POST http://localhost:5000/api/analyze \
  -F "resume=@resume.pdf" \
  -F "job_description=Software Engineer position..."
```

**Response (Success):**
```json
{
  "success": true,
  "analysis": {
    "fit_score": 85,
    "strengths": [
      "Strong Python programming experience",
      "Relevant project portfolio"
    ],
    "gaps": [
      "Missing cloud computing experience",
      "No mention of agile methodologies"
    ],
    "improvements": [
      "Add cloud certifications",
      "Highlight teamwork experience"
    ],
    "career_advice": "Based on your background...",
    "summary": "Your resume shows strong technical skills..."
  }
}
```

**Response (Error):**
```json
{
  "error": "Error message description"
}
```

**Status Codes:**
- `200 OK`: Analysis completed successfully
- `400 Bad Request`: Missing file, invalid file type, or missing job description
- `500 Internal Server Error`: Server-side processing error

**Validation Steps:**

1. Checks if resume file is present in request
2. Validates file is not empty
3. Validates job description is provided
4. Validates file extension is allowed
5. Validates extracted text meets minimum length (50 characters)
6. Processes analysis through AI
7. Returns structured results

### Error Handling

The backend implements comprehensive error handling:

- **File Validation Errors**: Returns 400 with descriptive error message
- **AI Processing Errors**: Catches exceptions and returns 500 with error details
- **JSON Parsing Errors**: Falls back to structured response with raw content
- **Missing Configuration**: Raises ValueError on startup if API key is missing

---

## Frontend Implementation

### React Component Structure

The frontend is built as a single-page React application with the following component structure:

```
App (Main Component)
├── Header Section
├── Upload Form
│   ├── File Input
│   ├── Job Description Textarea
│   └── Submit Button
├── Error Display
└── Analysis Results
    ├── Fit Score Circle
    ├── Summary Section
    ├── Strengths Card
    ├── Gaps Card
    ├── Improvements Card
    └── Career Advice Section
```

### State Management

The component uses React hooks for state management:

```javascript
const [resumeFile, setResumeFile] = useState(null);
const [jobDescription, setJobDescription] = useState('');
const [analysis, setAnalysis] = useState(null);
const [loading, setLoading] = useState(false);
const [error, setError] = useState(null);
```

**State Variables:**
- `resumeFile`: Stores the selected file object
- `jobDescription`: Stores the job description text
- `analysis`: Stores the analysis results from API
- `loading`: Boolean flag for loading state
- `error`: Stores error messages

### Event Handlers

#### `handleFileChange(e)`

Handles file input changes and updates state.

```javascript
const handleFileChange = (e) => {
  const file = e.target.files[0];
  if (file) {
    setResumeFile(file);
    setError(null);
  }
};
```

#### `handleAnalyze(e)`

Main form submission handler that:
1. Validates input
2. Creates FormData object
3. Sends POST request to API
4. Updates state with results or errors

```javascript
const handleAnalyze = async (e) => {
  e.preventDefault();
  
  // Validation
  if (!resumeFile) {
    setError('Please upload a resume file');
    return;
  }
  
  if (!jobDescription.trim()) {
    setError('Please enter a job description');
    return;
  }

  // API call
  const formData = new FormData();
  formData.append('resume', resumeFile);
  formData.append('job_description', jobDescription);

  try {
    const response = await axios.post('/api/analyze', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
    // Handle response...
  } catch (err) {
    // Handle error...
  }
};
```

### UI Features

#### Fit Score Display

The fit score is displayed in a circular indicator with color coding:

```javascript
const getScoreColor = (score) => {
  if (score >= 80) return '#10b981'; // green
  if (score >= 60) return '#f59e0b'; // yellow
  return '#ef4444'; // red
};
```

- **Green (80-100)**: Strong match
- **Yellow (60-79)**: Moderate match
- **Red (0-59)**: Weak match

#### Responsive Design

The application uses CSS Grid and Flexbox for responsive layout:
- Desktop: Three-column grid for result cards
- Mobile: Single column layout
- Adaptive font sizes and spacing

### API Integration

The frontend uses Axios for HTTP requests with the following configuration:

```javascript
axios.post('/api/analyze', formData, {
  headers: {
    'Content-Type': 'multipart/form-data',
  },
})
```

The `package.json` includes a proxy configuration:
```json
"proxy": "http://localhost:5000"
```

This allows the React development server to proxy API requests to the backend.

---

## AI Integration

### Together AI Service

The application uses Together AI's cloud-based API to access the Meta Llama 3.1 70B Instruct Turbo model.

### API Client Initialization

```python
from together import Together

api_key = os.getenv('TOGETHER_API_KEY')
together_client = Together(api_key=api_key)
```

### Chat Completions API

The application uses the chat completions endpoint:

```python
response = together_client.chat.completions.create(
    model="meta-llama/Meta-Llama-3.1-70B-Instruct-Turbo",
    messages=[
        {"role": "system", "content": "You are an expert career advisor..."},
        {"role": "user", "content": prompt}
    ],
    temperature=0.7,
    max_tokens=2000
)
```

### Prompt Engineering

The system prompt defines the AI's role:
```
"You are an expert career advisor and resume analyst. Always respond with valid JSON."
```

The user prompt includes:
1. Resume text (full content)
2. Job description (full content)
3. JSON format specification
4. Instructions for analysis type

### Response Processing

The AI response is processed through multiple parsing strategies:

1. **Markdown Code Block Detection**: Looks for JSON in markdown code blocks
2. **Direct JSON Extraction**: Extracts JSON from response text
3. **Field Validation**: Ensures all required fields are present
4. **Fallback Handling**: Provides structured response if parsing fails

### Model Selection Rationale

**Meta Llama 3.1 70B Instruct Turbo** was chosen because:
- Large model size (70B parameters) provides high-quality analysis
- Instruct-tuned for following complex instructions
- Turbo variant offers faster response times
- Good balance between cost and quality

---

## File Processing

### Supported Formats

- **PDF**: Extracted using PyPDF2 library
- **TXT**: Read directly as UTF-8 text
- **DOCX**: Support added but requires additional processing (future enhancement)

### PDF Processing

PDF files are processed using PyPDF2's `PdfReader`:

```python
pdf_reader = PyPDF2.PdfReader(file)
text = ""
for page in pdf_reader.pages:
    text += page.extract_text() + "\n"
```

**Limitations:**
- Scanned PDFs (images) are not supported
- Complex layouts may not extract perfectly
- Tables and formatted text may lose structure

### Text Processing

TXT files are read directly:

```python
text = file.read().decode('utf-8')
```

**Encoding**: UTF-8 is assumed for text files.

### File Validation

Files are validated at multiple stages:

1. **Extension Check**: Validates file extension against allowed list
2. **Size Check**: Enforces 10MB maximum file size
3. **Content Check**: Ensures extracted text meets minimum length (50 characters)

### Storage

Uploaded files are temporarily stored in the `uploads/` directory. Files are not permanently stored - they are processed and discarded after analysis.

---

## Deployment

### Development Deployment

For local development, use the provided scripts:

**Backend:**
```bash
start_backend.bat  # Windows
# or
python backend/app.py  # Direct Flask server
```

**Frontend:**
```bash
cd frontend
npm start
```

### Production Deployment Considerations

#### Backend Deployment

1. **Server Selection**:
   - Use Uvicorn with Gunicorn workers for production
   - Or deploy on platforms like Heroku, AWS, DigitalOcean

2. **Environment Variables**:
   - Set `TOGETHER_API_KEY` as environment variable
   - Never commit `.env` file to version control

3. **Security**:
   - Enable HTTPS
   - Implement rate limiting
   - Add authentication if needed
   - Validate and sanitize all inputs

4. **Performance**:
   - Use production WSGI/ASGI server
   - Enable caching where appropriate
   - Monitor API usage and costs

#### Frontend Deployment

1. **Build Production Version**:
   ```bash
   cd frontend
   npm run build
   ```

2. **Deployment Options**:
   - Static hosting (Netlify, Vercel, GitHub Pages)
   - CDN distribution
   - Serve from backend (Flask static files)

3. **Configuration**:
   - Update API endpoint URLs for production
   - Configure CORS for production domain
   - Enable production optimizations

### Docker Deployment (Future Enhancement)

A Docker setup could include:
- Multi-stage build for optimization
- Separate containers for frontend and backend
- Environment variable management
- Volume mounting for uploads

---

## Troubleshooting

### Common Issues and Solutions

#### Backend Issues

**Issue: "TOGETHER_API_KEY not found"**

*Solution:*
- Verify `.env` file exists in `backend/` directory
- Check API key is correctly formatted (no extra spaces)
- Ensure `python-dotenv` is installed
- Try setting environment variable directly in terminal

**Issue: "Port 5000 already in use"**

*Solution:*
- Find process using port: `netstat -ano | findstr :5000` (Windows)
- Kill process or change port in `app.py`
- Use different port: `app.run(debug=True, port=5001)`

**Issue: "PDF reading error"**

*Solution:*
- Verify PyPDF2 is installed: `pip install PyPDF2`
- Check PDF is not corrupted
- Ensure PDF is not password-protected
- Try converting PDF to TXT manually

**Issue: "Module not found" errors**

*Solution:*
- Activate virtual environment: `venv\Scripts\activate`
- Reinstall dependencies: `pip install -r requirements.txt`
- Verify Python version: `python --version` (should be 3.8+)

#### Frontend Issues

**Issue: "CORS error"**

*Solution:*
- Verify backend is running
- Check backend CORS is enabled: `CORS(app)` in `app.py`
- Verify frontend proxy configuration in `package.json`
- Check backend URL is correct

**Issue: "Connection refused"**

*Solution:*
- Ensure backend server is running
- Verify backend is on correct port (5000)
- Check firewall settings
- Verify `proxy` setting in `package.json`

**Issue: "npm install fails"**

*Solution:*
- Clear npm cache: `npm cache clean --force`
- Delete `node_modules` and `package-lock.json`
- Reinstall: `npm install`
- Verify Node.js version: `node --version` (should be 14+)

#### AI Integration Issues

**Issue: "AI analysis error"**

*Solution:*
- Verify API key is valid and has credits
- Check Together AI service status
- Verify internet connection
- Check API rate limits
- Review error message for specific details

**Issue: "Invalid JSON response"**

*Solution:*
- This is handled by fallback parsing
- Check AI model is responding correctly
- Verify prompt format is correct
- Review Together AI API documentation

### Debugging Tips

1. **Enable Debug Mode**: Flask debug mode shows detailed error messages
2. **Check Logs**: Review terminal output for error messages
3. **Test API Directly**: Use `test.html` or curl to test backend independently
4. **Verify Environment**: Check all environment variables are set
5. **Test Components Separately**: Test file upload, AI call, and response parsing individually

---

## Development Workflow

### Setting Up Development Environment

1. **Clone/Download Project**: Get project files
2. **Backend Setup**: Follow backend installation steps
3. **Frontend Setup**: Follow frontend installation steps
4. **Configure API Key**: Set up `.env` file
5. **Start Servers**: Run both backend and frontend

### Development Process

1. **Make Changes**: Edit code files as needed
2. **Test Locally**: Verify changes work in development
3. **Check Errors**: Review console and terminal output
4. **Iterate**: Make improvements based on testing

### Code Organization

- **Backend**: All API logic in `app.py`
- **Frontend**: Component logic in `App.js`, styles in `App.css`
- **Configuration**: Environment variables in `.env`
- **Dependencies**: Managed through `requirements.txt` and `package.json`

### Testing

**Manual Testing:**
- Use `test.html` for quick API testing
- Test with various resume formats
- Test with different job descriptions
- Verify error handling

**API Testing:**
- Use curl or Postman for endpoint testing
- Test health endpoint: `GET /api/health`
- Test analysis endpoint with sample data

### Version Control

The `.gitignore` file excludes:
- Virtual environments (`venv/`)
- Node modules (`node_modules/`)
- Environment files (`.env`)
- Uploaded files (`uploads/`)
- Build artifacts (`build/`)

**Best Practices:**
- Never commit `.env` files
- Commit `requirements.txt` and `package.json`
- Use meaningful commit messages
- Keep dependencies up to date

---

## Additional Resources

### Documentation Links

- **Together AI**: https://docs.together.ai
- **Flask**: https://flask.palletsprojects.com
- **React**: https://react.dev
- **Uvicorn**: https://www.uvicorn.org
- **PyPDF2**: https://pypdf2.readthedocs.io

### API Reference

- **Together AI API**: https://docs.together.ai/reference
- **Flask API**: https://flask.palletsprojects.com/api/
- **Axios**: https://axios-http.com/docs

### Support

For issues or questions:
1. Check this manual's troubleshooting section
2. Review error messages carefully
3. Consult official documentation
4. Check Together AI service status

---

## Conclusion

This manual provides comprehensive documentation for the Smart Resume Analyzer and Career Advisor project. The application demonstrates integration of modern web technologies with AI services to create a practical tool for resume optimization.

The system is designed to be:
- **Modular**: Clear separation between frontend and backend
- **Extensible**: Easy to add new features or modify existing ones
- **Maintainable**: Well-organized code structure and documentation
- **User-Friendly**: Intuitive interface and clear error messages

For additional support or feature requests, refer to the project repository or contact the development team.

---

*Last Updated: Based on current project implementation*
*Version: 1.0*
