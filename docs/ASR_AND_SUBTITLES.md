# ASR and subtitle timeline

The API uses Doubao file recognition standard edition v2 (resource ID: volc.seedasr.auc).

1. POST /transcriptions with an HTTPS audio_url that Volcengine can fetch.
2. Poll GET /transcriptions/{request_id}.
3. The normalized response contains sentence segments and word-level timestamps in seconds.

The request enables utterance output and speaker information. Provider utterance timestamps are milliseconds and are converted to seconds.

Important: the current video upload endpoint stores files on the local filesystem. Volcengine's documented standard ASR submit API requires an audio URL, so the extracted WAV must first be uploaded to an HTTPS-accessible object store or signed URL service. This repository does not yet implement object storage or signed URL generation. Do not expose the local storage directory publicly as a workaround.

The provider's documented file limits and supported audio formats apply. For long-running ASR, query the request ID until the provider returns the completed result.
