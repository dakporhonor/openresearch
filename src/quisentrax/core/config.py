from functools import lru_cache
from typing import Annotated

from fastapi.params import Depends
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Quisentrax"
    description: str = "Open Intelligence. Evidence-Driven Discovery."
    version: str = "0.1.0"
    environment: str = "development"
    debug: bool = False
    database_url: str = Field(validation_alias="DATABASE_URL")

    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", case_sensitive=False, extra="ignore"
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()  # type: ignore[call-arg]


SettingsDep = Annotated[Settings, Depends(get_settings)]
