"""
Celery worker for processing financial document analysis tasks asynchronously.
Uses Redis as the message broker and result backend.

Usage:
    celery -A celery_worker worker --loglevel=info
"""
import os
from datetime import datetime
from celery import Celery
from crewai import Crew, Process

from agents import financial_analyst, verifier, investment_advisor, risk_assessor
from task import analyze_financial_document, investment_analysis, risk_assessment, verification
from database import SessionLocal, AnalysisResult

# Celery configuration
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

celery_app = Celery(
    "financial_analyzer",
    broker=REDIS_URL,
    backend=REDIS_URL
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    task_track_started=True,
    task_acks_late=True,
    worker_prefetch_multiplier=1,  # Process one task at a time per worker
)


@celery_app.task(bind=True, name="analyze_document_task")
def analyze_document_task(self, task_id: str, query: str, file_path: str):
    """
    Celery task that runs the CrewAI financial analysis pipeline.
    Updates the database with progress and results.
    """
    db = SessionLocal()
    try:
        # Update status to processing
        record = db.query(AnalysisResult).filter(AnalysisResult.task_id == task_id).first()
        if record:
            record.status = "processing"
            db.commit()

        # Run the CrewAI pipeline
        financial_crew = Crew(
            agents=[financial_analyst, verifier, investment_advisor, risk_assessor],
            tasks=[verification, analyze_financial_document, investment_analysis, risk_assessment],
            process=Process.sequential,
            verbose=True,
        )

        result = financial_crew.kickoff({"query": query, "file_path": file_path})

        # Update with results
        if record:
            record.status = "completed"
            record.analysis = str(result)
            record.completed_at = datetime.utcnow()
            db.commit()

        # Clean up the uploaded file
        if os.path.exists(file_path):
            try:
                os.remove(file_path)
            except OSError:
                pass

        return {"status": "completed", "task_id": task_id, "analysis": str(result)}

    except Exception as e:
        # Record failure
        if record:
            record.status = "failed"
            record.error = str(e)
            db.commit()
        
        # Clean up
        if os.path.exists(file_path):
            try:
                os.remove(file_path)
            except OSError:
                pass

        return {"status": "failed", "task_id": task_id, "error": str(e)}

    finally:
        db.close()
