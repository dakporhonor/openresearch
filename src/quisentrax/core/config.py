from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import URL


class Settings(BaseSettings):
    app_name: str = "Quisentrax"
    description: str = "Open Intelligence. Evidence-Driven Discovery."
    version: str = "0.1.0"
    environment: str = "development"
    debug: bool = False
    postgres_host: str = "localhost"
    postgres_port: int = 5434
    postgres_db: str = "quisentrax"
    postgres_user: str = "quisentrax"
    postgres_password: str = Field(repr=False)

    @property
    def database_url(self) -> URL:
        return URL.create(
            drivername="postgresql+psycopg",
            username=self.postgres_user,
            password=self.postgres_password,
            host=self.postgres_host,
            port=self.postgres_port,
            database=self.postgres_db,
        )

    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", case_sensitive=False, extra="ignore"
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()  # type: ignore[call-arg]
