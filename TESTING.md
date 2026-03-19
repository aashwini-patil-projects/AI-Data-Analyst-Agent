# Testing Guide: React Frontend ↔ FastAPI Backend Connection

## Setup Instructions

### 1. Start Backend (Terminal 1)
```bash
cd "d:\AI\AI Data Analyst Agent"
uvicorn app:app --reload
```

Expected output:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete.
```

### 2. Start Frontend (Terminal 2)
```bash
cd "d:\AI\AI Data Analyst Agent\frontend"
npm install
npm start
```

Expected output:
```
Compiled successfully!
You can now view ai-data-analyst-frontend in the browser.
Local: http://localhost:3000
```

## API Endpoints

### POST /upload
- **Purpose**: Upload CSV file
- **Method**: POST
- **Content-Type**: multipart/form-data
- **Body**: FormData with 'file' field
- **Success Response**: 
  ```json
  {
    "message": "File uploaded successfully",
    "filename": "data.csv",
    "path": "data/data.csv"
  }
  ```
- **Error Response**:
  ```json
  {
    "detail": "Only CSV files are allowed"
  }
  ```

### POST /query
- **Purpose**: Query uploaded CSV data
- **Method**: POST
- **Content-Type**: application/json
- **Body**:
  ```json
  {
    "filename": "data.csv",
    "question": "What is the average sales?"
  }
  ```
- **Success Response**:
  ```json
  {
    "question": "What is the average sales?",
    "response": "The mean of sales is: 1234.56",
    "filename": "data.csv"
  }
  ```
- **Error Response**:
  ```json
  {
    "detail": "File 'data.csv' not found. Please upload it first."
  }
  ```

### GET /
- **Purpose**: Health check
- **Method**: GET
- **Response**:
  ```json
  {
    "status": "ok",
    "message": "AI Data Analyst Agent API"
  }
  ```

## Error Handling

### Frontend Error Handling
1. **Network Errors**: Catches fetch failures and shows user-friendly message
2. **Validation Errors**: Validates file type, question input before sending
3. **Backend Errors**: Displays error messages from backend response
4. **Health Check**: Checks backend status on app load

### Backend Error Handling
1. **File Validation**: Checks CSV file type
2. **File Existence**: Verifies file exists before querying
3. **Input Validation**: Validates question and filename
4. **Exception Handling**: Catches and returns detailed error messages

## Testing Checklist

- [ ] Backend starts successfully on port 8000
- [ ] Frontend starts successfully on port 3000
- [ ] Health check shows backend is connected
- [ ] Can select CSV file
- [ ] Upload button is enabled after file selection
- [ ] File uploads successfully
- [ ] Success message appears after upload
- [ ] Question textarea is enabled after upload
- [ ] Can type question
- [ ] Get Answer button works
- [ ] Response displays correctly
- [ ] Error messages show for invalid inputs
- [ ] Loading spinners appear during operations
- [ ] Can upload different file and query again

## Common Issues

### Issue: "Backend server is not running"
**Solution**: Start the FastAPI backend with `uvicorn app:app --reload`

### Issue: "Failed to connect to server"
**Solution**: 
1. Check if backend is running on port 8000
2. Check CORS settings in app.py
3. Verify no firewall blocking

### Issue: "Only CSV files are allowed"
**Solution**: Select a file with .csv extension

### Issue: "File not found"
**Solution**: Upload the file first before querying

## Sample CSV for Testing

Create a file named `sales.csv`:
```csv
region,product,sales,price
North,Widget,100,25.50
South,Gadget,150,30.00
East,Widget,200,25.50
West,Gadget,120,30.00
```

## Sample Questions
- "What is the average sales?"
- "Show me total sales by region"
- "What's the maximum price?"
- "How many records are there?"
- "Give me a summary of the data"
