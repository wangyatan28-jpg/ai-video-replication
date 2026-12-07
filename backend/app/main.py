from fastapi import FastAPI
from app.config import settings
from app.routers import jobs, uploads, transcriptions, generations

app = FastAPI(title=settings.app_name, version="0.3.0")
app.include_router(uploads.router)
app.include_router(jobs.router)
app.include_router(transcriptions.router)
app.include_router(generations.router)

@app.get("/health")
def health():
    return {"status": "ok", "service": settings.app_name}
