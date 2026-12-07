from pathlib import Path
from urllib.parse import quote

from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    db_username: str
    db_password: str
    db_host: str
    db_port: int
    db_name: str

    secret_key: str
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 15

    @property
    def db_url(self) -> str:
        encode_password = quote(self.db_password, safe="")
        return (
            f"postgresql+asyncpg://"
            f"{self.db_username}:{encode_password}"
            f"@{self.db_host}:{self.db_port}"
            f"/{self.db_name}"
        )

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
