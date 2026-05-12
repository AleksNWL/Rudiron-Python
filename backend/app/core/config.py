from functools import lru_cache

from pydantic import computed_field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Rudiron API"
    app_env: str = "development"
    debug: bool = False
    api_v1_prefix: str = "/api"
    database_url: str
    # Comma-separated origins in env (not JSON). pydantic-settings would json-decode list fields
    # and fail on values like "http://localhost:3000".
    backend_cors_origins: str = ""
    yandex_client_id: str | None = None
    yandex_client_secret: str | None = None
    sync_secret: str | None = None

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @field_validator("backend_cors_origins", mode="before")
    @classmethod
    def normalize_cors_origins(cls, value: object) -> str:
        if value is None:
            return ""
        if isinstance(value, str):
            return value.strip()
        if isinstance(value, list):
            return ",".join(str(item).strip() for item in value if str(item).strip())
        return str(value).strip()

    @field_validator("sync_secret", mode="before")
    @classmethod
    def empty_sync_secret_to_none(cls, value: object) -> str | None:
        if value is None or value == "":
            return None
        if isinstance(value, str):
            stripped = value.strip()
            return stripped or None
        return str(value)

    @computed_field
    @property
    def cors_allowed_origins(self) -> list[str]:
        return [
            origin.strip()
            for origin in self.backend_cors_origins.split(",")
            if origin.strip()
        ]


@lru_cache
def get_settings() -> Settings:
    return Settings()
