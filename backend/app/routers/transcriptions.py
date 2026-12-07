import re
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, HttpUrl, field_validator
from app.config import settings
from app.providers.doubao_asr import DoubaoASR

router = APIRouter(prefix="/transcriptions", tags=["transcriptions"])

class TranscriptionRequest(BaseModel):
    audio_url: HttpUrl
    language: str = "zh-CN"

    @field_validator("audio_url")
    @classmethod
    def require_https(cls, value):
        if value.scheme != "https":
            raise ValueError("audio_url must use HTTPS")
        return value

def _client():
    try:
        return DoubaoASR(settings.doubao_asr_api_key, settings.doubao_asr_resource_id)
    except RuntimeError as exc:
        raise HTTPException(503, str(exc)) from exc

@router.post("")
def submit_transcription(request: TranscriptionRequest):
    try:
        return _client().submit_url(str(request.audio_url), request.language)
    except (ValueError, RuntimeError) as exc:
        raise HTTPException(400, str(exc)) from exc
    except Exception as exc:
        raise HTTPException(502, "ASR provider request failed") from exc

@router.get("/{request_id}")
def get_transcription(request_id: str):
    if not re.fullmatch(r"[a-f0-9-]{36}", request_id):
        raise HTTPException(400, "Invalid transcription request id")
    try:
        return _client().get_result(request_id)
    except RuntimeError as exc:
        raise HTTPException(502, str(exc)) from exc
    except Exception as exc:
        raise HTTPException(502, "ASR provider query failed") from exc
