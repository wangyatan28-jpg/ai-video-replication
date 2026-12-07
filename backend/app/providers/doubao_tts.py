from app.config import settings

class DoubaoTTS:
    def synthesize(self, text: str, output_path: str) -> None:
        if not settings.doubao_tts_api_key or not settings.doubao_tts_speaker_id:
            raise RuntimeError("Configure DOUBAO_TTS_API_KEY and DOUBAO_TTS_SPEAKER_ID on the server")
        raise NotImplementedError("Verify the current Doubao TTS API contract before enabling provider calls")
