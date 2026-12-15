from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "TaskFlow API"
    environment: str = "development"
    database_url: str = "sqlite+aiosqlite:///./taskflow.db"
    secret_key: str = "change-this-secret-key-in-production"
    access_token_expire_minutes: int = 60


settings = Settings()

