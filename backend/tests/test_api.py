from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_transcription_route_is_registered():
    response = client.post("/transcriptions", json={"audio_url": "http://example.com/audio.wav"})
    assert response.status_code == 422
