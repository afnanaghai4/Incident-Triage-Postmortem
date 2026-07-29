from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Incident Triage & Postmortem Agent"
    api_v1_prefix: str = "/api/v1"
    environment: str = "local"

    database_url: str = (
        "postgresql+asyncpg://incident_triage:local_password"
        "@localhost:5432/incident_triage"
    )

    openai_api_key: str | None = None

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()
