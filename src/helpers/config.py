from pydantic_settings import BaseSettings, SettingsConfigDict
import os
class Settings(BaseSettings):
    APP_NAME: str
    APP_VERSION: str #Type Hinting
    OPEN_API_KEY: str
    FILE_ALLOWED_TYPES: list
    FILE_MAX_SIZE: int
    FILE_DEFAULT_CHUNK_SIZE: int
    class Config:
        env_file = os.path.join(os.path.dirname(os.path.dirname(__file__)),".env")

def get_settings() -> Settings:
    return Settings()
