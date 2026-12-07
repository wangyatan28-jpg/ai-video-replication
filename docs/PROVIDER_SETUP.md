# Provider setup

Keep provider credentials server-side only.

## Doubao voice

Set DOUBAO_TTS_API_KEY and the exact approved DOUBAO_TTS_SPEAKER_ID for the voice profile “老王揭秘”. The adapter remains intentionally disabled until the current account-specific API contract and speaker permissions are verified.

## Seedance avatar

Set SEEDANCE_API_KEY, SEEDANCE_MODEL_ID, and the authorized SEEDANCE_AVATAR_ASSET_ID for “王亚檀数字人”. A display name is not an asset identifier. Use only provider-supported and authorized avatar assets.

Do not commit credentials or private asset IDs. The current provider classes are safety boundaries, not functioning API clients.
