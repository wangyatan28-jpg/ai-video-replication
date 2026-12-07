# AI Video Replication

A standalone application for reference-video analysis and script-driven video production. The intended fixed assets are the approved Doubao voice profile “老王揭秘” and the authorized Seedance avatar “王亚檀数字人”.

> This repository is independent. It must not reuse code, credentials, configuration, or media assets from unrelated projects.

## Current implementation

- FastAPI service and health endpoint
- Celery worker with Redis broker
- FFmpeg/ffprobe media inspection
- Approximate scene-cut detection and keyframe extraction
- Mono 16 kHz WAV extraction
- Optional frame-level OCR through Tesseract (Chinese Simplified + English)
- Explicit provider adapter stubs; no fabricated API calls or asset IDs

Not yet implemented: speech transcription, visual semantic understanding, subtitle temporal/style tracking, music/SFX classification, real Doubao/Seedance calls, and final video assembly.

## Run locally

```bash
cp .env.example .env
docker compose up --build
```

API docs: http://localhost:8000/docs

## Configuration

Set credentials and private asset IDs only in server environment variables. Never commit API keys, tokens, private speaker IDs, or private avatar asset IDs.

## Analysis pipeline

Upload a reference video, then submit an analysis task. The worker extracts technical metadata, approximate shot intervals, representative frames, OCR results when Tesseract is available, and an ASR-ready WAV. OCR is frame-level only; it does not infer subtitle persistence, animation, typography, or exact display intervals.

## Provider status

The Doubao TTS and Seedance adapters intentionally fail with a clear configuration/not-implemented error until their current API contracts and authorized asset identifiers are configured and verified. A display name alone does not bind an API asset.

## Security notes

- Keep uploaded media under the configured storage root.
- Do not expose the API publicly without authentication, rate limits, upload scanning, and object-storage access controls.
- This is a development scaffold, not production-hardened software.
