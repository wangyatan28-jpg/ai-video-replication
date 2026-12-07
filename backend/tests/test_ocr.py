from app.media.ocr import ocr_frame

def test_ocr_is_gracefully_unavailable_without_tesseract(monkeypatch, tmp_path):
    import app.media.ocr as module
    monkeypatch.setattr(module.shutil, "which", lambda _: None)
    result = ocr_frame(str(tmp_path / "missing.jpg"), 1.25)
    assert result["status"] == "unavailable"
    assert result["timestamp_seconds"] == 1.25
    assert result["items"] == []
