# AI Video Replication

A standalone application for reference-video analysis and script-driven video production. The intended fixed assets are the approved Doubao voice profile “老王揭秘” and the authorized Seedance avatar “王亚檀数字人”.

> This repository is independent. It must not reuse code, credentials, configuration, or media assets from unrelated projects.

## Current implementation

- FastAPI service, upload endpoint and health endpoint
- Celery worker with Redis broker
- FFmpeg/ffprobe media inspection, approximate scene-cut detection and keyframe extraction
- Mono 16 kHz WAV extraction
- Optional frame-level OCR through Tesseract (Chinese Simplified + English)
- Doubao ASR standard-v2 submit/query adapter with sentence and word timestamps
- Doubao TTS 3.0 streaming adapter with optional alignment events
- Seedance task create/query adapter using an authorized asset URI
- GitHub Actions for backend tests and Docker image build

## Run locally

```bash
cp .env.example .env
docker compose up --build
```

API docs: http://localhost:8000/docs

## ASR and subtitles

POST /transcriptions with an HTTPS audio URL accessible to Volcengine, then GET /transcriptions/{request_id}. See docs/ASR_AND_SUBTITLES.md. Local uploads are not yet automatically published to object storage, so the extracted WAV needs an HTTPS signed URL before ASR submission.

## Provider configuration

Set credentials and private asset IDs only in server environment variables. Never commit API keys, tokens, speaker IDs or private avatar asset IDs.

The TTS adapter targets Doubao TTS 3.0. Confirm the “老王揭秘” voice ID is compatible with TTS 3.0; older 2.0/1.0 voice IDs are not interchangeable. The Seedance adapter requires the authorized virtual-human asset ID, not just its display name. See docs/PROVIDER_SETUP.md.

## Current limitations

No object storage or signed URL service, authentication/authorization, persistent project database, visual semantic understanding, subtitle style/persistence tracking, music/SFX classification, automated final video assembly, or frontend UI. Provider API credentials and account-specific asset permissions have not been live-tested.

This is a development scaffold, not production-hardened software.
