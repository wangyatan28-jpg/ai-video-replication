# Provider setup

Keep credentials and private resource identifiers in server environment variables only.

## Doubao ASR

Set DOUBAO_ASR_API_KEY. The default resource ID is volc.seedasr.auc (recording-file recognition model 2.0). The ASR API accepts an HTTPS audio URL that Volcengine can fetch. This project currently does not create signed object-storage URLs; see docs/ASR_AND_SUBTITLES.md.

## Doubao voice “老王揭秘”

Set DOUBAO_TTS_API_KEY and the exact account-authorized DOUBAO_TTS_SPEAKER_ID. The current adapter targets the TTS 3.0 HTTP streaming API and requests word alignment. Verify in the console that this exact voice ID is a TTS 3.0-compatible voice. The TTS 3.0 endpoint does not accept TTS 2.0/1.0 voice IDs. If the named voice is an older model, its matching API adapter must be implemented instead; do not substitute a different voice silently.

The official voice query endpoint can verify training/activation status for a cloned speaker. A custom speaker uses the provider's documented custom_speaker_id convention where applicable.

## Seedance avatar “王亚檀数字人”

Set SEEDANCE_API_KEY, SEEDANCE_MODEL_ID, and the authorized SEEDANCE_AVATAR_ASSET_ID. The adapter sends the asset as asset://ASSET_ID in a reference-image content item. Obtain this ID from the Volcengine Assets & Virtual Humans library and confirm the asset is usable by the selected model and account. A display name is not an asset identifier.

Seedance 2.0 models restrict direct real-person face reference inputs. Use only a provider-supported virtual-human asset or other expressly permitted and authorized asset route.

## Live verification

GitHub CI tests local code contracts only; it does not call paid provider endpoints. Live verification requires account credentials, enabled services, the exact compatible voice ID, and authorized avatar asset ID.
