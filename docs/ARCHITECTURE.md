# Architecture

- FastAPI exposes upload and job polling endpoints.
- Celery + Redis run long media jobs.
- FFmpeg/ffprobe provide technical media inspection, approximate scene cuts, keyframes and audio extraction.
- Tesseract performs optional frame-level OCR.
- Doubao TTS and Seedance are isolated behind explicit provider adapters.

PostgreSQL is provisioned in compose but persistence models/migrations are not yet implemented. Job state is stored by Celery's Redis result backend. Local filesystem storage is for development only.
