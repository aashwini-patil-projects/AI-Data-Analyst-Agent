# 🤖 AI Data Analyst Agent

An intelligent data analysis application that allows users to upload CSV files and ask questions about their data using natural language. Built with FastAPI backend and React frontend, powered by Azure OpenAI.

![AI Data Analyst](https://img.shields.io/badge/AI-Data%20Analyst-blue)
![Python](https://img.shields.io/badge/Python-3.8+-green)
![React](https://img.shields.io/badge/React-18.2-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Latest-teal)

## ✨ Features

- 📊 **CSV File Upload** - Upload and analyze CSV files with multiple encoding support
- 💬 **Natural Language Queries** - Ask questions about your data in plain English
- 🔍 **Smart Analysis** - Get statistical summaries, aggregations, and insights
- 🎨 **Clean UI** - Simple and intuitive React interface
- ⚡ **Fast Processing** - Quick responses powered by pandas and AI
- 🔒 **Error Handling** - Robust error handling for all scenarios

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Node.js 14+
- Azure OpenAI API access

### Backend Setup

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/ai-data-analyst.git
cd ai-data-analyst
```

2. **Install Python dependencies**
```bash
pip install -r requirements.txt
```

3. **Configure environment variables**

Create a `.env` file in the root directory:
```env
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_KEY=your-api-key-here
AZURE_OPENAI_DEPLOYMENT_NAME=your-deployment-name
```

4. **Start the backend server**
```bash
uvicorn app:app --reload
```

Backend will run on `http://localhost:8000`

### Frontend Setup

1. **Navigate to frontend directory**
```bash
cd frontend
```

2. **Install dependencies**
```bash
npm install
```

3. **Start the development server**
```bash
npm start
```

Frontend will run on `http://localhost:3000`

## 📖 Usage

1. **Upload CSV File**
   - Click on the upload area or drag and drop your CSV file
   - Click "Upload" button
   - Wait for confirmation message

2. **Ask Questions**
   - Type your question in the text area
   - Click "Submit" button
   - View the analysis results

### Example Questions

- "What is the average sales?"
- "Show me total revenue by region"
- "What's the maximum price?"
- "How many records are there?"
- "Give me a summary of the data"
- "What is the minimum value?"

## 🏗️ Project Structure

```
ai-data-analyst/
├── backend/
│   ├── app.py              # FastAPI application
│   ├── agent.py            # AI agent logic
│   ├── tools.py            # CSV analysis tools
│   ├── requirements.txt    # Python dependencies
│   └── .env               # Environment variables
├── frontend/
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── App.js         # Main React component
│   │   ├── App.css        # Styles
│   │   ├── index.js       # Entry point
│   │   └── index.css
│   └── package.json       # Node dependencies
├── data/                  # Uploaded CSV files
└── README.md
```

## 🔌 API Endpoints

### POST /upload
Upload a CSV file for analysis.

**Request:**
- Content-Type: `multipart/form-data`
- Body: `file` (CSV file)

**Response:**
```json
{
  "message": "File uploaded successfully",
  "filename": "sales.csv",
  "path": "data/sales.csv"
}
```

### POST /query
Query the uploaded CSV data.

**Request:**
```json
{
  "filename": "sales.csv",
  "question": "What is the average sales?"
}
```

**Response:**
```json
{
  "question": "What is the average sales?",
  "response": "The mean of sales is: 1234.56",
  "filename": "sales.csv"
}
```

### GET /
Health check endpoint.

**Response:**
```json
{
  "status": "ok",
  "message": "AI Data Analyst Agent API"
}
```

## 🛠️ Technologies Used

### Backend
- **FastAPI** - Modern web framework for building APIs
- **Pandas** - Data analysis and manipulation
- **Azure OpenAI** - AI-powered language model
- **LangChain** - LLM application framework
- **Python-dotenv** - Environment variable management

### Frontend
- **React** - UI library
- **Fetch API** - HTTP requests
- **CSS3** - Styling

## 📝 Supported Analysis Types

- Statistical summaries (mean, median, max, min)
- Total and sum calculations
- Group by operations
- Count and unique value analysis
- Data overview and exploration
- Custom aggregations

## 🔧 Configuration

### Encoding Support
The application automatically handles multiple CSV encodings:
- UTF-8
- Latin-1
- ISO-8859-1
- CP1252

### CORS Configuration
CORS is enabled for `http://localhost:3000` by default. Update `app.py` to add more origins:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "https://yourdomain.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

## 🐛 Troubleshooting

### Backend Issues

**Error: Missing credentials**
- Ensure `.env` file exists with correct Azure OpenAI credentials

**Error: Module not found**
- Run `pip install -r requirements.txt`

### Frontend Issues

**Error: Cannot connect to server**
- Ensure backend is running on `http://localhost:8000`
- Check CORS settings in `app.py`

**Error: Module not found**
- Run `npm install` in the frontend directory

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License.

## 👤 Author

Your Name - [@yourhandle](https://github.com/yourusername)

## 🙏 Acknowledgments

- Azure OpenAI for AI capabilities
- FastAPI for the excellent web framework
- React community for the UI library
- Pandas for data analysis tools

---

⭐ Star this repo if you find it helpful!
