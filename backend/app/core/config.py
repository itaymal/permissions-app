"""
Configuration management using Pydantic Settings
"""

from pydantic import BaseSettings, Field
from typing import List
import os


class Settings(BaseSettings):
    """Application settings"""
    
    # App settings
    APP_NAME: str = "IAM Platform"
    DEBUG: bool = Field(default=False, env="DEBUG")
    VERSION: str = "1.0.0"
    
    # Server settings
    HOST: str = Field(default="0.0.0.0", env="HOST")
    PORT: int = Field(default=8000, env="PORT")
    ALLOWED_HOSTS: List[str] = Field(default=["http://localhost:3000", "http://127.0.0.1:3000"], env="ALLOWED_HOSTS")
    
    # Database settings - PostgreSQL
    DATABASE_URL: str = Field(
        default="postgresql+asyncpg://iam_user:iam_password@localhost:5432/iam_platform",
        env="DATABASE_URL"
    )
    
    # Security settings
    SECRET_KEY: str = Field(default="your-secret-key-change-in-production", env="SECRET_KEY")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    
    # Google OAuth settings
    GOOGLE_CLIENT_ID: str = Field(default="", env="GOOGLE_CLIENT_ID")
    GOOGLE_CLIENT_SECRET: str = Field(default="", env="GOOGLE_CLIENT_SECRET")
    GOOGLE_REDIRECT_URI: str = Field(default="http://localhost:3000/auth/callback", env="GOOGLE_REDIRECT_URI")
    
    # GCP settings - Use Application Default Credentials (ADC) for local development
    GCP_PROJECT_ID: str = Field(default="", env="GCP_PROJECT_ID")
    USE_LOCAL_CREDENTIALS: bool = Field(default=True, env="USE_LOCAL_CREDENTIALS")
    GCP_SERVICE_ACCOUNT_KEY: str = Field(default="", env="GCP_SERVICE_ACCOUNT_KEY")  # For production
    
    # Slack settings
    SLACK_BOT_TOKEN: str = Field(default="", env="SLACK_BOT_TOKEN")
    SLACK_SIGNING_SECRET: str = Field(default="", env="SLACK_SIGNING_SECRET")
    SLACK_APPROVAL_CHANNEL: str = Field(default="#access-requests", env="SLACK_APPROVAL_CHANNEL")
    
    # Redis settings (for background tasks)
    REDIS_URL: str = Field(default="redis://localhost:6379/0", env="REDIS_URL")
    
    # Logging
    LOG_LEVEL: str = Field(default="INFO", env="LOG_LEVEL")
    
    class Config:
        env_file = ".env"
        case_sensitive = True


# Global settings instance
settings = Settings()
