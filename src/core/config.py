from functools import lru_cache
from typing import ClassVar

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config: ClassVar[SettingsConfigDict] = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_env: str = "local"
    debug: bool = False
    allow_http_webhooks: bool = False

    database_url: str = (
        "postgresql+asyncpg://production_control:production_control"
        "@postgres:5432/production_control"
    )
    redis_url: str = "redis://redis:6379/0"

    celery_broker_url: str = (
        "amqp://production_control:production_control@rabbitmq:5672//"
    )
    celery_result_backend: str = "redis://redis:6379/1"

    minio_endpoint: str = "minio:9000"
    minio_access_key: str = "minioadmin"
    minio_secret_key: SecretStr = SecretStr("minioadmin")
    minio_secure: bool = False
    minio_bucket_reports: str = "reports"
    minio_bucket_exports: str = "exports"
    minio_bucket_imports: str = "imports"

    smtp_host: str = "mailhog"
    smtp_port: int = 1025
    smtp_user: str = ""
    smtp_password: SecretStr = SecretStr("")
    smtp_from: str = "noreply@production-control.local"
    smtp_timeout: int = 10
    smtp_use_tls: bool = False

    api_port: int = 8010
    flower_basic_auth: SecretStr = SecretStr("flower:flower-dev-5f2a")


@lru_cache
def get_settings() -> Settings:
    return Settings()
