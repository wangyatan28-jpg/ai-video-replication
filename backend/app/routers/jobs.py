import re
from pathlib import Path
from celery.result import AsyncResult
from fastapi import APIRouter, HTTPException
from app.config import settings
from app.worker.celery_app import celery
from app.worker.tasks import analyze_reference_video

router = APIRouter(prefix="/jobs", tags=["jobs"])
ALLOWED = {".mp4", ".mov", ".mkv", ".webm"}

@router.post("/analyze")
def create_analysis_job(upload_id: str):
    if not re.fullmatch(r"[0-9a-f]{32}", upload_id):
        raise HTTPException(400, "Invalid upload id")
    root = Path(settings.storage_root).resolve()
    matches = [p for ext in ALLOWED if (p := (root / f"{upload_id}{ext}")).is_file()]
    if len(matches) != 1:
        raise HTTPException(404, "Uploaded video not found")
    task = analyze_reference_video.delay(str(matches[0]))
    return {"job_id": task.id, "status": "queued"}

@router.get("/{job_id}")
def get_job(job_id: str):
    if not re.fullmatch(r"[a-f0-9-]{20,64}", job_id):
        raise HTTPException(400, "Invalid job id")
    result = AsyncResult(job_id, app=celery)
    response = {"job_id": job_id, "status": result.status.lower()}
    if result.successful():
        response["result"] = result.result
    elif result.failed():
        response["error"] = "analysis_failed"
    return response
