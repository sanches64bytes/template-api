import os

from pydantic_settings import BaseSettings, SettingsConfigDict

from pydantic import SecretStr


class Settings(BaseSettings):
    debug: bool = True
    database_url: SecretStr = SecretStr("sqlite+aiosqlite:///database.db")
    language_code: str = "pt-br"

    model_config = SettingsConfigDict(
        env_file=os.getenv("ENV_FILE", ".env")
    )


settings = Settings()