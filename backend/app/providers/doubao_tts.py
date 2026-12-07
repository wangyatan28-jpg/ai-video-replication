import base64
import json
from pathlib import Path
from urllib.parse import quote
import httpx
from app.config import settings

class DoubaoTTS:
    def synthesize(self, text: str, output_path: str) -> dict:
        if not settings.doubao_tts_api_key or not settings.doubao_tts_speaker_id:
            raise RuntimeError("Configure DOUBAO_TTS_API_KEY and DOUBAO_TTS_SPEAKER_ID on the server")
        if not text.strip() or len(text) > 10000:
            raise ValueError("TTS text must contain 1 to 10000 characters")
        voice_id = quote(settings.doubao_tts_speaker_id, safe="")
        url = f"https://voice.cn-beijing.volces.com/api/v3/text-to-speech/{voice_id}/streaming"
        headers = {"X-Api-Key": settings.doubao_tts_api_key, "Content-Type": "application/json"}
        payload = {
            "text": text,
            "model_id": "doubao-seed-tts-3.0",
            "language_code": "zh",
            "output_format": {"format": "mp3", "sample_rate": 24000},
            "similarity_boost": True,
            "enable_subtitle": True,
        }
        target = Path(output_path)
        target.parent.mkdir(parents=True, exist_ok=True)
        alignment, audio_bytes = [], bytearray()
        final_seen = False
        with httpx.stream("POST", url, headers=headers, json=payload, timeout=120) as response:
            response.raise_for_status()
            for line in response.iter_lines():
                if not line:
                    continue
                event = json.loads(line)
                kind = event.get("event")
                if kind == "audio":
                    audio_bytes.extend(base64.b64decode(event["audio"], validate=True))
                elif kind == "alignment":
                    alignment.append({"text": event.get("text", ""), "words": event.get("words", [])})
                elif kind == "error":
                    detail = event.get("error", {})
                    raise RuntimeError(f"Doubao TTS failed: {detail.get('message', 'provider error')}")
                elif kind == "final" and event.get("reason") == "TTS_STREAM_FINAL_REASON_CLOSED":
                    final_seen = True
                    break
        if not final_seen or not audio_bytes:
            raise RuntimeError("Doubao TTS stream ended without a complete audio result")
        target.write_bytes(audio_bytes)
        return {"output_path": str(target), "format": "mp3", "alignment": alignment}
