import re
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from app.providers.seedance import Seedance

router = APIRouter(prefix="/generations", tags=["generations"])

class GenerationRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=20000)

@router.post("")
def create_generation(request: GenerationRequest):
    try:
        return Seedance().create_task(request.prompt)
    except RuntimeError as exc:
        raise HTTPException(503, str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(400, str(exc)) from exc
    except Exception as exc:
        raise HTTPException(502, "Seedance task submission failed") from exc

@router.get("/{task_id}")
def get_generation(task_id: str):
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,128}", task_id):
        raise HTTPException(400, "Invalid Seedance task id")
    try:
        return Seedance().get_task(task_id)
    except RuntimeError as exc:
        raise HTTPException(503, str(exc)) from exc
    except Exception as exc:
        raise HTTPException(502, "Seedance task query failed") from exc
