from __future__ import annotations

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    FLASK_ENV: str = "development"
    SECRET_KEY: str = "change-me"
    JWT_SECRET_KEY: str = "change-me-too"
    DATABASE_URL: str = "sqlite+pysqlite:///:memory:"
    TEST_DATABASE_URL: str = "sqlite+pysqlite:///:memory:"
    RATE_LIMIT: str = "200/hour"
    LOG_LEVEL: str = "INFO"


@lru_cache
def get_settings() -> Settings:
    return Settings()
