from app.config import settings

class Seedance:
    def generate(self, prompt: str, output_path: str) -> None:
        if not settings.seedance_api_key or not settings.seedance_avatar_asset_id:
            raise RuntimeError("Configure SEEDANCE_API_KEY and authorized SEEDANCE_AVATAR_ASSET_ID on the server")
        raise NotImplementedError("Verify the current Seedance API contract and avatar asset workflow before enabling calls")
