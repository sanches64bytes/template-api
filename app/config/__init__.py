import os

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    debug: bool = True

    model_config = SettingsConfigDict(
        env_file=os.getenv("ENV_FILE", ".env")
    )


settings = Settings()