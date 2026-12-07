# MVP scope

Implemented: video upload with extension and byte-size checks, async analysis jobs, FFmpeg metadata, approximate shot boundaries, keyframe images, WAV extraction, optional Tesseract OCR, Doubao ASR submit/query adapter with timestamp normalization, Doubao TTS 3.0 streaming adapter, Seedance task create/query adapter, GitHub Actions CI.

Not implemented: object storage and signed URL generation, automatic handoff of extracted WAV to ASR, authentication/authorization, persistent relational project model, visual semantic understanding, subtitle persistence/style tracking, music/SFX classification, full script-to-video orchestration, final FFmpeg assembly, web UI.

Live provider calls remain unverified until private credentials, account permissions, the exact compatible voice ID, and authorized avatar asset ID are configured.
