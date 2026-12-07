from pathlib import Path
from app.config import settings
from app.media.ffmpeg import probe_video, detect_scene_changes, extract_frame, extract_audio, build_scene_segments
from app.media.ocr import ocr_frame

def inspect_reference_video(path: str) -> dict:
    source = Path(path).resolve()
    metadata = probe_video(str(source))
    streams = metadata.get("streams", [])
    video = next((s for s in streams if s.get("codec_type") == "video"), {})
    audio = next((s for s in streams if s.get("codec_type") == "audio"), {})
    duration = float(metadata.get("format", {}).get("duration", 0) or 0)
    cuts = detect_scene_changes(str(source)) if duration > 0 else []
    scenes = build_scene_segments(duration, cuts)
    root = Path(settings.storage_root).resolve()
    out = root / "analysis" / source.stem
    frames, ocr_results = [], []
    for i, ts in enumerate(sorted(set([0.0, *cuts]))[:120]):
        frame = out / f"frame_{i:04d}.jpg"
        extract_frame(str(source), ts, str(frame))
        frames.append({"timestamp_seconds": round(ts, 3), "storage_key": str(frame.relative_to(root))})
        ocr_results.append(ocr_frame(str(frame), ts))
    audio_asset = None
    if audio:
        wav = out / "audio_16khz_mono.wav"
        extract_audio(str(source), str(wav))
        audio_asset = {"storage_key": str(wav.relative_to(root)), "format": "wav", "sample_rate_hz": 16000, "channels": 1}
    return {
        "filename": source.name, "duration_seconds": duration,
        "format_name": metadata.get("format", {}).get("format_name"),
        "video": {"codec": video.get("codec_name"), "width": video.get("width"), "height": video.get("height"), "fps": video.get("r_frame_rate")},
        "has_audio": bool(audio), "audio_codec": audio.get("codec_name"),
        "scene_change_count": len(cuts), "scene_change_timestamps_seconds": [round(x, 3) for x in cuts],
        "scene_segments": scenes, "keyframes": frames,
        "ocr": {"status": "complete" if any(x["status"] == "complete" for x in ocr_results) else "unavailable", "frames": ocr_results, "detected_text_count": sum(len(x["items"]) for x in ocr_results)},
        "audio_asset": audio_asset,
        "analysis_status": "technical_assets_ready_semantic_pending",
        "pending_steps": ["subtitle_tracking_and_style", "audio_transcription", "visual_semantics", "sound_effect_and_music_classification", "multimodal_timeline"]
    }
