from pydantic import BaseSettings

class Settings(BaseSettings):
    ENV: str = "development"
    SECRET_KEY: str = "replace-me"
    LOG_LEVEL: str = "INFO"

    APP_HOST: str = "127.0.0.1"
    APP_PORT: int = 8000

    DATABASE_HOST: str
    DATABASE_PORT: int = 5432
    DATABASE_NAME: str
    DATABASE_USER: str
    DATABASE_PASSWORD: str
    # optional
    DATABASE_URL: str | None = None

    N_SEG: int = 5
    SLA_SEG: int = 3600

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
