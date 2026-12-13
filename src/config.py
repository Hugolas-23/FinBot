from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    telegram_token: str
    telegram_user_id: int
    groq_api_key: str
    database_url: str = "sqlite:///./dev.db"

@lru_cache
def get_settings() -> Settings:
    return Settings()