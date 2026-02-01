from pydantic_settings import BaseSettings
from pathlib import Path


MEDIA_ROOT = Path("media")
MEDIA_ROOT.mkdir(exist_ok=True)

class Settings(BaseSettings):
    app_name: str = "microblog"
    env: str = "dev"

    postgres_user: str
    postgres_password: str
    postgres_db: str
    postgres_host: str = "db"
    postgres_port: int = 5432

    database_url: str

    media_path: Path = Path("/app/media")

    class Config:
        env_file = ".env"
        extra = "ignore"


settings = Settings()
