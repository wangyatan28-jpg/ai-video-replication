import csv
import io
import shutil
import subprocess
from pathlib import Path

def ocr_frame(image_path: str, timestamp_seconds: float, languages: str = "chi_sim+eng") -> dict:
    exe = shutil.which("tesseract")
    if not exe:
        return {"timestamp_seconds": round(timestamp_seconds, 3), "status": "unavailable", "reason": "tesseract_not_installed", "items": []}
    result = subprocess.run([exe, str(Path(image_path)), "stdout", "-l", languages, "tsv"], capture_output=True, text=True, check=False)
    if result.returncode:
        return {"timestamp_seconds": round(timestamp_seconds, 3), "status": "error", "reason": "ocr_process_failed", "items": []}
    items = []
    for row in csv.DictReader(io.StringIO(result.stdout), delimiter="\t"):
        value = (row.get("text") or "").strip()
        try:
            conf = float(row.get("conf", "-1"))
            x, y, w, h = (int(row[k]) for k in ("left", "top", "width", "height"))
        except (ValueError, TypeError, KeyError):
            continue
        if value and conf >= 35 and w > 0 and h > 0:
            items.append({"text": value, "confidence": round(conf / 100, 3), "bbox_pixels": {"x": x, "y": y, "width": w, "height": h}})
    return {"timestamp_seconds": round(timestamp_seconds, 3), "status": "complete", "items": items}
