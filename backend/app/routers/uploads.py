import uuid
from pathlib import Path
from fastapi import APIRouter, File, HTTPException, UploadFile
from app.config import settings

router = APIRouter(prefix="/uploads", tags=["uploads"])
ALLOWED = {".mp4", ".mov", ".mkv", ".webm"}

@router.post("")
async def upload_video(file: UploadFile = File(...)):
    suffix = Path(file.filename or "").suffix.lower()
    if suffix not in ALLOWED:
        raise HTTPException(415, "Unsupported video extension")
    root = Path(settings.storage_root).resolve()
    root.mkdir(parents=True, exist_ok=True)
    target = (root / f"{uuid.uuid4().hex}{suffix}").resolve()
    if root not in target.parents:
        raise HTTPException(400, "Invalid upload path")
    total = 0
    try:
        with target.open("wb") as out:
            while chunk := await file.read(1024 * 1024):
                total += len(chunk)
                if total > settings.max_upload_bytes:
                    raise HTTPException(413, "Upload exceeds configured size limit")
                out.write(chunk)
    except Exception:
        target.unlink(missing_ok=True)
        raise
    finally:
        await file.close()
    return {"upload_id": target.stem, "filename": file.filename, "size_bytes": total}
