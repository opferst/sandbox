from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    redis_url: str = "redis://localhost:6379/0"
    postgres_dsn: str = "postgresql+psycopg2://app:app@localhost:5432/market_neutral"
    minio_bucket: str = "artifacts"
    kill_switch_default: bool = False


settings = Settings()
