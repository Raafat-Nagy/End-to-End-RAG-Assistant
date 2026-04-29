from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str
    APP_DESCRIPTION: str
    APP_VERSION: str
    DEBUG: bool

    HOST: str
    PORT: int

    GROQ_API_KEY: str
    GROQ_MODEL: str

    EMBEDDING_MODEL: str
    EMBEDDING_DIR: Path

    FAISS_DIR: Path
    UPLOAD_DIR: Path

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


@lru_cache
def get_settings():
    settings = Settings()
    settings.EMBEDDING_DIR.mkdir(parents=True, exist_ok=True)
    settings.FAISS_DIR.mkdir(parents=True, exist_ok=True)
    settings.UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

    return settings


settings = get_settings()
