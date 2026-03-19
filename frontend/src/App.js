import React, { useState } from 'react';
import './App.css';

function App() {
  const [file, setFile] = useState(null);
  const [fileName, setFileName] = useState('');
  const [question, setQuestion] = useState('');
  const [response, setResponse] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0];
    if (selectedFile && selectedFile.name.endsWith('.csv')) {
      setFile(selectedFile);
      setError('');
    } else {
      setError('Please select a valid CSV file');
      setFile(null);
    }
  };

  const handleUpload = async () => {
    if (!file) {
      setError('Please select a file first');
      return;
    }

    setLoading(true);
    setError('');

    const formData = new FormData();
    formData.append('file', file);

    try {
      const res = await fetch('http://localhost:8000/upload', {
        method: 'POST',
        body: formData,
      });

      const data = await res.json();

      if (res.ok) {
        setFileName(data.filename);
        setError('');
        alert('File uploaded successfully!');
      } else {
        setError(data.detail || 'Upload failed');
      }
    } catch (err) {
      setError('Failed to connect to server. Make sure backend is running.');
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = async () => {
    if (!fileName) {
      setError('Please upload a file first');
      return;
    }

    if (!question.trim()) {
      setError('Please enter a question');
      return;
    }

    setLoading(true);
    setError('');
    setResponse('');

    try {
      const res = await fetch('http://localhost:8000/query', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          filename: fileName,
          question: question,
        }),
      });

      const data = await res.json();

      if (res.ok) {
        setResponse(data.response);
        setError('');
      } else {
        setError(data.detail || 'Query failed');
      }
    } catch (err) {
      setError('Failed to connect to server. Make sure backend is running.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="App">
      <div className="container">
        <h1>AI Data Analyst</h1>
        <p className="subtitle">Upload your CSV file and ask questions about your data</p>

        <div className="section">
          <h2>Upload CSV File</h2>
          <input
            type="file"
            accept=".csv"
            onChange={handleFileChange}
            className="file-input"
          />
          <button onClick={handleUpload} disabled={!file || loading} className="btn">
            {loading ? 'Uploading...' : 'Upload'}
          </button>
          {fileName && <p className="success">✓ File uploaded: {fileName}</p>}
        </div>

        <div className="section">
          <h2>Ask a Question</h2>
          <textarea
            placeholder="e.g., What is the average sales?"
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            rows="4"
            disabled={!fileName}
            className="textarea"
          />
          <button onClick={handleSubmit} disabled={!fileName || !question || loading} className="btn">
            {loading ? 'Processing...' : 'Submit'}
          </button>
        </div>

        {error && <div className="error">{error}</div>}

        {response && (
          <div className="section response-section">
            <h2>Response:</h2>
            <pre className="response">{response}</pre>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;
