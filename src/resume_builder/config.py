from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    secret_key: str = "dev-only-secret-change-me"
    access_token_expire_minutes: int = 30
    database_url: str = "sqlite:///./resume_builder.db"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()