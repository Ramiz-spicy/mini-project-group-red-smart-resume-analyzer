from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from together import Together
import PyPDF2
import json
import re
from werkzeug.utils import secure_filename
from dotenv import load_dotenv
from pathlib import Path

# Load environment variables from .env file
# Get the directory where this file is located
BASE_DIR = Path(__file__).resolve().parent
env_path = BASE_DIR / '.env'
load_dotenv(dotenv_path=env_path)

app = Flask(__name__)
CORS(app)

# Initialize Together AI client
api_key = os.getenv('TOGETHER_API_KEY')
if not api_key:
    raise ValueError(f"TOGETHER_API_KEY not found! Please set it in {env_path} or as environment variable.")
together_client = Together(api_key=api_key)

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'pdf', 'txt', 'docx'}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def extract_text_from_pdf(file):
    """Extract text from PDF file"""
    try:
        pdf_reader = PyPDF2.PdfReader(file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text() + "\n"
        return text
    except Exception as e:
        raise Exception(f"Error reading PDF: {str(e)}")

def extract_text_from_file(file, filename):
    """Extract text from uploaded file"""
    if filename.endswith('.pdf'):
        return extract_text_from_pdf(file)
    elif filename.endswith('.txt'):
        return file.read().decode('utf-8')
    else:
        raise Exception("Unsupported file type")

def analyze_resume_with_ai(resume_text, job_description):
    """Use Together AI to analyze resume against job description"""
    
    prompt = f"""You are an expert career advisor and resume analyst. Analyze the following resume against the job description and provide a comprehensive analysis.

RESUME:
{resume_text}

JOB DESCRIPTION:
{job_description}

Please provide a detailed analysis in the following JSON format:
{{
    "fit_score": <number between 0-100>,
    "strengths": ["strength1", "strength2", ...],
    "gaps": ["gap1", "gap2", ...],
    "improvements": ["improvement1", "improvement2", ...],
    "career_advice": "detailed career advice paragraph",
    "summary": "brief summary of the analysis"
}}

Be specific, actionable, and constructive in your feedback."""

    try:
        response = together_client.chat.completions.create(
            model="meta-llama/Meta-Llama-3.1-70B-Instruct-Turbo",
            messages=[
                {"role": "system", "content": "You are an expert career advisor and resume analyst. Always respond with valid JSON."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=2000
        )
        
        result = response.choices[0].message.content
        
        # Try to extract JSON from the response
        import json
        import re
        
        # Try to find JSON block (may be wrapped in markdown code blocks)
        json_match = re.search(r'```(?:json)?\s*(\{.*?\})\s*```', result, re.DOTALL)
        if not json_match:
            # Try without code blocks
            json_match = re.search(r'\{.*\}', result, re.DOTALL)
        
        if json_match:
            try:
                parsed = json.loads(json_match.group(1) if json_match.groups() else json_match.group())
                # Validate required fields
                required_fields = ['fit_score', 'strengths', 'gaps', 'improvements', 'career_advice', 'summary']
                for field in required_fields:
                    if field not in parsed:
                        raise ValueError(f"Missing field: {field}")
                return parsed
            except json.JSONDecodeError as e:
                # If JSON parsing fails, try to extract what we can
                pass
        
        # Fallback: return structured response with raw content
        return {
            "fit_score": 75,
            "strengths": ["Analysis completed - see career advice for details"],
            "gaps": ["Unable to parse structured response"],
            "improvements": ["Review the analysis below"],
            "career_advice": result[:1000] if len(result) > 1000 else result,
            "summary": "AI analysis completed. Structured parsing encountered issues, but analysis is available."
        }
    except Exception as e:
        raise Exception(f"AI analysis error: {str(e)}")

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy"})

@app.route('/api/analyze', methods=['POST'])
def analyze_resume():
    try:
        # Check if files are present
        if 'resume' not in request.files:
            return jsonify({"error": "No resume file provided"}), 400
        
        resume_file = request.files['resume']
        job_description = request.form.get('job_description', '')
        
        if resume_file.filename == '':
            return jsonify({"error": "No file selected"}), 400
        
        if not job_description:
            return jsonify({"error": "Job description is required"}), 400
        
        if not allowed_file(resume_file.filename):
            return jsonify({"error": "File type not allowed. Please upload PDF or TXT"}), 400
        
        # Extract text from resume
        resume_text = extract_text_from_file(resume_file, resume_file.filename)
        
        if not resume_text or len(resume_text.strip()) < 50:
            return jsonify({"error": "Resume text is too short or could not be extracted"}), 400
        
        # Analyze with AI
        analysis = analyze_resume_with_ai(resume_text, job_description)
        
        return jsonify({
            "success": True,
            "analysis": analysis
        })
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
