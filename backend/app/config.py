from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "AI Video Replication"
    environment: str = "development"
    storage_root: str = "./storage"
    max_upload_bytes: int = 1_073_741_824
    redis_url: str = "redis://localhost:6379/0"
    doubao_asr_api_key: str = ""
    doubao_asr_resource_id: str = "volc.seedasr.auc"
    doubao_tts_api_key: str = ""
    doubao_tts_speaker_id: str = ""
    seedance_api_key: str = ""
    seedance_model_id: str = "doubao-seedance-2-0-mini-260615"
    seedance_avatar_asset_id: str = ""
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
