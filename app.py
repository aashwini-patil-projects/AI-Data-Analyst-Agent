from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
import os
import shutil
from agent import process_query

app = FastAPI(title="AI Data Analyst Agent")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DATA_DIR = "data"
os.makedirs(DATA_DIR, exist_ok=True)

class QueryRequest(BaseModel):
    question: str
    filename: str

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    """Upload a CSV file for analysis."""
    try:
        # Validate file type
        if not file.filename.endswith('.csv'):
            raise HTTPException(status_code=400, detail="Only CSV files are allowed")
        
        if not file.filename:
            raise HTTPException(status_code=400, detail="No filename provided")
        
        # Save file to data folder
        filepath = os.path.join(DATA_DIR, file.filename)
        with open(filepath, "wb") as f:
            shutil.copyfileobj(file.file, f)
        
        return JSONResponse(
            status_code=200,
            content={
                "message": "File uploaded successfully",
                "filename": file.filename,
                "path": filepath
            }
        )
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to upload file: {str(e)}")
    finally:
        file.file.close()

@app.post("/query")
async def query_data(request: QueryRequest):
    """Query the uploaded CSV file using AI agent."""
    try:
        # Validate request
        if not request.question or not request.question.strip():
            raise HTTPException(status_code=400, detail="Question cannot be empty")
        
        if not request.filename:
            raise HTTPException(status_code=400, detail="Filename is required")
        
        # Check if file exists
        filepath = os.path.join(DATA_DIR, request.filename)
        if not os.path.exists(filepath):
            raise HTTPException(
                status_code=404,
                detail=f"File '{request.filename}' not found. Please upload it first."
            )
        
        # Process query with agent
        response = process_query(request.question, filepath)
        
        return JSONResponse(
            status_code=200,
            content={
                "question": request.question,
                "response": response,
                "filename": request.filename
            }
        )
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to process query: {str(e)}")

@app.get("/")
async def root():
    """Health check endpoint."""
    return {"status": "ok", "message": "AI Data Analyst Agent API"}
