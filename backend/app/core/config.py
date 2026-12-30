
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict
# backend directory
BASE_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    app_name: str = "ezy-connect"
    app_version: str = "1.0.0"
    debug: bool = True

    api_v1_prefix: str = "/api/v1"

    database_url: str
    secret_key: str

    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )


settings = Settings()
