import React, { useState } from 'react';
import './App.css';
import axios from 'axios';

function App() {
  const [resumeFile, setResumeFile] = useState(null);
  const [jobDescription, setJobDescription] = useState('');
  const [analysis, setAnalysis] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleFileChange = (e) => {
    const file = e.target.files[0];
    if (file) {
      setResumeFile(file);
      setError(null);
    }
  };

  const handleAnalyze = async (e) => {
    e.preventDefault();
    
    if (!resumeFile) {
      setError('Please upload a resume file');
      return;
    }
    
    if (!jobDescription.trim()) {
      setError('Please enter a job description');
      return;
    }

    setLoading(true);
    setError(null);
    setAnalysis(null);

    const formData = new FormData();
    formData.append('resume', resumeFile);
    formData.append('job_description', jobDescription);

    try {
      const response = await axios.post('/api/analyze', formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      });

      if (response.data.success) {
        setAnalysis(response.data.analysis);
      } else {
        setError(response.data.error || 'Analysis failed');
      }
    } catch (err) {
      setError(err.response?.data?.error || 'An error occurred during analysis');
    } finally {
      setLoading(false);
    }
  };

  const getScoreColor = (score) => {
    if (score >= 80) return '#10b981'; // green
    if (score >= 60) return '#f59e0b'; // yellow
    return '#ef4444'; // red
  };

  return (
    <div className="App">
      <div className="container">
        <header className="header">
          <h1>Smart Resume Analyzer and Career Advisor</h1>
          <p>Upload your resume and job description to get AI-powered insights</p>
        </header>

        <div className="main-content">
          <form onSubmit={handleAnalyze} className="upload-form">
            <div className="form-group">
              <label htmlFor="resume">Upload Resume (PDF or TXT)</label>
              <input
                type="file"
                id="resume"
                accept=".pdf,.txt"
                onChange={handleFileChange}
                className="file-input"
              />
              {resumeFile && (
                <p className="file-name">Selected: {resumeFile.name}</p>
              )}
            </div>

            <div className="form-group">
              <label htmlFor="job-description">Job Description</label>
              <textarea
                id="job-description"
                value={jobDescription}
                onChange={(e) => setJobDescription(e.target.value)}
                placeholder="Paste the job description here..."
                rows="8"
                className="textarea-input"
              />
            </div>

            <button
              type="submit"
              disabled={loading}
              className="analyze-button"
            >
              {loading ? 'Analyzing...' : 'Analyze Resume'}
            </button>
          </form>

          {error && (
            <div className="error-message">
              {error}
            </div>
          )}

          {analysis && (
            <div className="analysis-results">
              <h2>Analysis Results</h2>
              
              <div className="score-section">
                <div className="score-circle" style={{ borderColor: getScoreColor(analysis.fit_score) }}>
                  <div className="score-value" style={{ color: getScoreColor(analysis.fit_score) }}>
                    {analysis.fit_score}
                  </div>
                  <div className="score-label">Fit Score</div>
                </div>
              </div>

              <div className="summary-section">
                <h3>Summary</h3>
                <p>{analysis.summary}</p>
              </div>

              <div className="results-grid">
                <div className="result-card strengths">
                  <h3>✅ Strengths</h3>
                  <ul>
                    {analysis.strengths?.map((strength, idx) => (
                      <li key={idx}>{strength}</li>
                    ))}
                  </ul>
                </div>

                <div className="result-card gaps">
                  <h3>⚠️ Gaps</h3>
                  <ul>
                    {analysis.gaps?.map((gap, idx) => (
                      <li key={idx}>{gap}</li>
                    ))}
                  </ul>
                </div>

                <div className="result-card improvements">
                  <h3>💡 Suggested Improvements</h3>
                  <ul>
                    {analysis.improvements?.map((improvement, idx) => (
                      <li key={idx}>{improvement}</li>
                    ))}
                  </ul>
                </div>
              </div>

              <div className="career-advice-section">
                <h3>🎯 Career Advice</h3>
                <p>{analysis.career_advice}</p>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

export default App;
