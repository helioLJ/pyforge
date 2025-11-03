from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    app_name: str = "Pyforge"
    debug: bool = False
    database_url: str = "sqlite+aiosqlite:///./pyforge.db"


settings = Settings()
