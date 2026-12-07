from celery import Celery
from app.config import settings

celery = Celery("video_replication", broker=settings.redis_url, backend=settings.redis_url)
celery.conf.update(task_track_started=True, result_expires=86400)
