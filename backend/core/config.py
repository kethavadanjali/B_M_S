from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

class Settings(BaseSettings):
    PROJECT_NAME: str = "Bank Management System"
    PROJECT_VERSION: str = "1.0.0"
    
    # Security
    JWT_SECRET_KEY: str = "supersecretkey" # Change this in .env
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    
    # Database
    DATABASE_URL: str = "sqlite:///./bank.db"

    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()
