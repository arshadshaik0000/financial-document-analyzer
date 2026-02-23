from fastapi import FastAPI, File, UploadFile, Form, HTTPException, Depends
from sqlalchemy.orm import Session
import os
import uuid
import asyncio
from datetime import datetime

from crewai import Crew, Process
from agents import financial_analyst, verifier, investment_advisor, risk_assessor
from task import analyze_financial_document, investment_analysis, risk_assessment, verification
from database import init_db, get_db, AnalysisResult

app = FastAPI(
    title="Financial Document Analyzer",
    description="AI-powered financial document analysis system using CrewAI agents",
    version="1.0.0"
)

# Initialize database on startup
@app.on_event("startup")
def startup_event():
    init_db()


def run_crew(query: str, file_path: str = "data/sample.pdf"):
    """Run the full financial analysis crew pipeline."""
    financial_crew = Crew(
        agents=[financial_analyst, verifier, investment_advisor, risk_assessor],
        tasks=[verification, analyze_financial_document, investment_analysis, risk_assessment],
        process=Process.sequential,
        verbose=True,
    )
    
    result = financial_crew.kickoff({'query': query, 'file_path': file_path})
    return result


@app.get("/")
async def root():
    """Health check endpoint"""
    return {"message": "Financial Document Analyzer API is running"}


@app.post("/analyze")
async def analyze_document_endpoint(
    file: UploadFile = File(...),
    query: str = Form(default="Analyze this financial document for investment insights"),
    db: Session = Depends(get_db)
):
    """Analyze financial document and provide comprehensive investment recommendations."""
    
    file_id = str(uuid.uuid4())
    file_path = f"data/financial_document_{file_id}.pdf"
    
    try:
        # Ensure data directory exists
        os.makedirs("data", exist_ok=True)
        
        # Save uploaded file
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)
        
        # Validate query
        if query == "" or query is None:
            query = "Analyze this financial document for investment insights"
            
        # Process the financial document with all analysts
        response = run_crew(query=query.strip(), file_path=file_path)
        
        # Save result to database
        analysis_record = AnalysisResult(
            task_id=file_id,
            filename=file.filename,
            query=query,
            status="completed",
            analysis=str(response),
            completed_at=datetime.utcnow()
        )
        db.add(analysis_record)
        db.commit()
        
        return {
            "status": "success",
            "task_id": file_id,
            "query": query,
            "analysis": str(response),
            "file_processed": file.filename
        }
        
    except Exception as e:
        # Save failure to database
        error_record = AnalysisResult(
            task_id=file_id,
            filename=file.filename,
            query=query,
            status="failed",
            error=str(e)
        )
        db.add(error_record)
        db.commit()
        raise HTTPException(status_code=500, detail=f"Error processing financial document: {str(e)}")
    
    finally:
        # Clean up uploaded file
        if os.path.exists(file_path):
            try:
                os.remove(file_path)
            except:
                pass


@app.post("/analyze/async")
async def analyze_document_async_endpoint(
    file: UploadFile = File(...),
    query: str = Form(default="Analyze this financial document for investment insights"),
    db: Session = Depends(get_db)
):
    """Submit a financial document for asynchronous analysis via Celery queue.
    
    Returns a task_id that can be used to poll for results at /analysis/{task_id}.
    Requires Redis and Celery worker to be running.
    """
    file_id = str(uuid.uuid4())
    file_path = f"data/financial_document_{file_id}.pdf"
    
    try:
        os.makedirs("data", exist_ok=True)
        
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)
        
        if query == "" or query is None:
            query = "Analyze this financial document for investment insights"
        
        # Save pending record to database
        analysis_record = AnalysisResult(
            task_id=file_id,
            filename=file.filename,
            query=query,
            status="pending"
        )
        db.add(analysis_record)
        db.commit()
        
        # Submit to Celery queue
        from celery_worker import analyze_document_task
        analyze_document_task.delay(task_id=file_id, query=query.strip(), file_path=file_path)
        
        return {
            "status": "queued",
            "task_id": file_id,
            "message": "Document submitted for analysis. Poll /analysis/{task_id} for results."
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error queuing document: {str(e)}")


@app.get("/analysis/{task_id}")
async def get_analysis_result(task_id: str, db: Session = Depends(get_db)):
    """Retrieve the analysis result for a given task ID."""
    record = db.query(AnalysisResult).filter(AnalysisResult.task_id == task_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="Analysis not found")
    
    return {
        "task_id": record.task_id,
        "filename": record.filename,
        "query": record.query,
        "status": record.status,
        "analysis": record.analysis,
        "error": record.error,
        "created_at": str(record.created_at),
        "completed_at": str(record.completed_at) if record.completed_at else None
    }


@app.get("/analyses")
async def list_analyses(
    skip: int = 0,
    limit: int = 20,
    db: Session = Depends(get_db)
):
    """List all past analysis results with pagination."""
    records = db.query(AnalysisResult).order_by(
        AnalysisResult.created_at.desc()
    ).offset(skip).limit(limit).all()
    
    return {
        "count": len(records),
        "results": [
            {
                "task_id": r.task_id,
                "filename": r.filename,
                "query": r.query,
                "status": r.status,
                "created_at": str(r.created_at),
                "completed_at": str(r.completed_at) if r.completed_at else None
            }
            for r in records
        ]
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)