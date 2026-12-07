import pytest
from app.providers.doubao_asr import normalize_transcription
from app.providers.doubao_tts import DoubaoTTS
from app.providers.seedance import Seedance

def test_asr_utterances_and_word_timestamps_are_normalized():
    result = normalize_transcription({
        "body": {
            "audio_info": {"duration": 2400},
            "result": {
                "text": "你好。",
                "utterances": [{
                    "text": "你好。",
                    "start_time": 100,
                    "end_time": 900,
                    "additions": {"speaker": "1"},
                    "words": [{"text": "你", "start_time": 100, "end_time": 400, "confidence": 90}],
                }],
            },
        }
    })
    assert result["status"] == "complete"
    assert result["duration_seconds"] == 2.4
    assert result["segments"][0]["start_seconds"] == 0.1
    assert result["segments"][0]["words"][0]["end_seconds"] == 0.4

def test_asr_pending_response_is_not_misreported_as_complete():
    assert normalize_transcription({"body": {}})["status"] == "pending"

def test_tts_rejects_empty_text(monkeypatch):
    import app.providers.doubao_tts as module
    monkeypatch.setattr(module.settings, "doubao_tts_api_key", "test")
    monkeypatch.setattr(module.settings, "doubao_tts_speaker_id", "voice-test")
    with pytest.raises(ValueError):
        DoubaoTTS().synthesize("  ", "/tmp/unused.mp3")

def test_seedance_requires_authorized_asset(monkeypatch):
    import app.providers.seedance as module
    monkeypatch.setattr(module.settings, "seedance_api_key", "test")
    monkeypatch.setattr(module.settings, "seedance_avatar_asset_id", "")
    with pytest.raises(RuntimeError, match="authorized"):
        Seedance().create_task("test prompt")
