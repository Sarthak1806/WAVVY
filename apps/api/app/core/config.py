from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

API_ROOT = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    PROJECT_NAME: str = "WAVYY API"
    VERSION: str = "0.1.0"
    API_V1_STR: str = "/api/v1"
    DATABASE_URL: str = "postgresql+psycopg://postgres:postgres@localhost:5432/wavyy"

    model_config = SettingsConfigDict(
        env_file=str(API_ROOT / ".env"),
        case_sensitive=True,
        extra="ignore",
    )


settings = Settings()
