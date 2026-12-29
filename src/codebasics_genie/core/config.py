from functools import lru_cache

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "Codebasics Genie"
    groq_api_key: SecretStr = Field(min_length=1)
    groq_base_url: str = Field(min_length=1)
    groq_model: str = Field(min_length=1)
    groq_timeout_seconds: float = 30.0


@lru_cache
def get_settings() -> Settings:
    # Mandatory fields are populated from the environment, which mypy can't see.
    return Settings()  # type: ignore[call-arg]
