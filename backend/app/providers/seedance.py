import httpx
from app.config import settings

BASE_URL = "https://ark.cn-beijing.volces.com/api/v3"

class Seedance:
    def _headers(self):
        if not settings.seedance_api_key:
            raise RuntimeError("Configure SEEDANCE_API_KEY on the server")
        return {"Authorization": f"Bearer {settings.seedance_api_key}", "Content-Type": "application/json"}

    def create_task(self, prompt: str) -> dict:
        asset_id = settings.seedance_avatar_asset_id
        if not asset_id:
            raise RuntimeError("Configure the authorized SEEDANCE_AVATAR_ASSET_ID for the intended avatar")
        if not prompt.strip():
            raise ValueError("Prompt cannot be empty")
        payload = {
            "model": settings.seedance_model_id,
            "content": [
                {"type": "text", "text": prompt},
                {"type": "image_url", "image_url": {"url": f"asset://{asset_id}", "role": "reference_image"}},
            ],
        }
        response = httpx.post(f"{BASE_URL}/contents/generations/tasks", headers=self._headers(), json=payload, timeout=60)
        response.raise_for_status()
        return response.json()

    def get_task(self, task_id: str) -> dict:
        if not task_id or "/" in task_id:
            raise ValueError("Invalid Seedance task id")
        response = httpx.get(f"{BASE_URL}/contents/generations/tasks/{task_id}", headers=self._headers(), timeout=30)
        response.raise_for_status()
        return response.json()
