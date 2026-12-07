from app.worker.celery_app import celery
from app.services.video_analysis import inspect_reference_video

@celery.task(name="analyze_reference_video")
def analyze_reference_video(path: str) -> dict:
    return inspect_reference_video(path)
