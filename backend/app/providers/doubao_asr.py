import uuid
import httpx

BASE_URL = "https://openspeech.bytedance.com/api/v3/auc/bigmodel"

def normalize_transcription(payload: dict) -> dict:
    body = payload.get("body", payload)
    result = body.get("result") or {}
    utterances = result.get("utterances") or []
    segments = []
    for index, item in enumerate(utterances):
        start_ms = int(item.get("start_time", 0) or 0)
        end_ms = int(item.get("end_time", 0) or 0)
        if end_ms < start_ms:
            continue
        segments.append({
            "segment_id": index + 1,
            "start_seconds": round(start_ms / 1000, 3),
            "end_seconds": round(end_ms / 1000, 3),
            "text": item.get("text", ""),
            "speaker": (item.get("additions") or {}).get("speaker"),
            "words": [
                {
                    "text": word.get("text", ""),
                    "start_seconds": round(int(word.get("start_time", 0) or 0) / 1000, 3),
                    "end_seconds": round(int(word.get("end_time", 0) or 0) / 1000, 3),
                    "confidence": word.get("confidence"),
                }
                for word in item.get("words", [])
            ],
        })
    return {
        "text": result.get("text", ""),
        "segments": segments,
        "duration_seconds": round(int((body.get("audio_info") or {}).get("duration", 0) or 0) / 1000, 3),
        "status": "complete" if result else "pending",
    }

class DoubaoASR:
    def __init__(self, api_key: str, resource_id: str = "volc.seedasr.auc", timeout: float = 45):
        if not api_key:
            raise RuntimeError("Configure DOUBAO_ASR_API_KEY on the server")
        self.api_key = api_key
        self.resource_id = resource_id
        self.timeout = timeout

    def _headers(self, request_id: str) -> dict:
        return {
            "X-Api-Key": self.api_key,
            "X-Api-Resource-Id": self.resource_id,
            "X-Api-Request-Id": request_id,
            "Content-Type": "application/json",
        }

    def submit_url(self, audio_url: str, language: str = "zh-CN") -> dict:
        if not audio_url.startswith("https://"):
            raise ValueError("ASR audio_url must be an HTTPS URL accessible to Volcengine")
        request_id = str(uuid.uuid4())
        payload = {
            "audio": {"url": audio_url, "format": "wav", "codec": "raw", "rate": 16000, "bits": 16, "channel": 1},
            "request": {
                "model_name": "bigmodel",
                "enable_itn": True,
                "enable_punc": True,
                "show_utterances": True,
                "enable_speaker_info": True,
            },
        }
        if language:
            payload["audio"]["language"] = language
        response = httpx.post(
            f"{BASE_URL}/submit",
            headers={**self._headers(request_id), "X-Api-Sequence": "-1"},
            json=payload,
            timeout=self.timeout,
        )
        response.raise_for_status()
        status = response.headers.get("X-Api-Status-Code", "")
        if status and status != "20000000":
            raise RuntimeError(f"Doubao ASR submit failed: {response.headers.get('X-Api-Message', status)}")
        return {"request_id": request_id, "status": "submitted", "resource_id": self.resource_id}

    def get_result(self, request_id: str) -> dict:
        response = httpx.post(
            f"{BASE_URL}/query",
            headers=self._headers(request_id),
            json={},
            timeout=self.timeout,
        )
        response.raise_for_status()
        payload = response.json()
        status_code = response.headers.get("X-Api-Status-Code") or payload.get("X-Api-Status-Code")
        if status_code and status_code not in {"20000000", "20000001"}:
            message = response.headers.get("X-Api-Message") or payload.get("X-Api-Message") or status_code
            raise RuntimeError(f"Doubao ASR query failed: {message}")
        return normalize_transcription(payload)
