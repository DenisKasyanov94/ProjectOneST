from minio import Minio

from src.core.config import get_settings


def ensure_buckets() -> int:
    settings = get_settings()
    client = Minio(
        settings.minio_endpoint,
        access_key=settings.minio_access_key,
        secret_key=settings.minio_secret_key.get_secret_value(),
        secure=settings.minio_secure,
    )
    buckets = (
        settings.minio_bucket_reports,
        settings.minio_bucket_exports,
        settings.minio_bucket_imports,
    )
    for name in buckets:
        if client.bucket_exists(name):
            print(f"exists {name}")
            continue
        client.make_bucket(name)
        print(f"created {name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(ensure_buckets())
