import json
import re
import shutil
import subprocess
from pathlib import Path

def ensure_ffmpeg():
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        raise RuntimeError("ffmpeg and ffprobe must be installed")

def probe_video(path: str) -> dict:
    ensure_ffmpeg()
    result = subprocess.run(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", path], check=True, capture_output=True, text=True)
    return json.loads(result.stdout)

def detect_scene_changes(video_path: str, threshold: float = 0.35, max_scenes: int = 300) -> list[float]:
    ensure_ffmpeg()
    if not 0.05 <= threshold <= 0.95:
        raise ValueError("threshold must be between 0.05 and 0.95")
    cmd = ["ffmpeg", "-hide_banner", "-i", video_path, "-vf", f"select='gt(scene,{threshold})',showinfo", "-an", "-f", "null", "-"]
    result = subprocess.run(cmd, check=False, capture_output=True, text=True)
    if result.returncode not in (0, 255):
        raise RuntimeError("FFmpeg scene detection failed")
    stamps = []
    for value in re.findall(r"pts_time:([0-9]+(?:\.[0-9]+)?)", result.stderr):
        t = float(value)
        if not stamps or t - stamps[-1] >= 0.25:
            stamps.append(t)
        if len(stamps) >= max_scenes:
            break
    return stamps

def extract_frame(video_path: str, timestamp: float, output_path: str):
    ensure_ffmpeg()
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-ss", str(timestamp), "-i", video_path, "-frames:v", "1", output_path], check=True, capture_output=True)

def extract_audio(video_path: str, output_path: str, sample_rate: int = 16000):
    ensure_ffmpeg()
    if sample_rate not in (16000, 24000, 44100, 48000):
        raise ValueError("Unsupported sample rate")
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-i", video_path, "-vn", "-ac", "1", "-ar", str(sample_rate), "-c:a", "pcm_s16le", output_path], check=True, capture_output=True)

def build_scene_segments(duration: float, scene_changes: list[float]) -> list[dict]:
    if duration <= 0:
        return []
    points = [0.0, *sorted({round(float(t), 3) for t in scene_changes if 0 < t < duration}), float(duration)]
    return [{"scene_id": i + 1, "start_seconds": a, "end_seconds": b, "duration_seconds": round(b-a, 3)} for i, (a,b) in enumerate(zip(points, points[1:])) if b > a]
