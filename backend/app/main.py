from fastapi import FastAPI
from app.config import settings
from app.routers import jobs, uploads

app = FastAPI(title=settings.app_name, version="0.2.0")
app.include_router(uploads.router)
app.include_router(jobs.router)

@app.get("/health")
def health():
    return {"status": "ok", "service": settings.app_name}
