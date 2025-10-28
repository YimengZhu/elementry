from pydantic_settings import BaseSettings
from typing import Optional
import os
from pathlib import Path

# Get the base directory
BASE_DIR = Path(__file__).resolve().parent.parent.parent


class Settings(BaseSettings):
    # Project
    PROJECT_NAME: str = "Elementary"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"

    # Server
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    DEBUG: bool = True

    # Database - MySQL
    DATABASE_URL: str = "mysql+pymysql://root:password@localhost:3306/Elementary_db"
    DATABASE_ECHO: bool = False  # Set to True for SQL logging

    # Redis
    REDIS_URL: str = "redis://localhost:6379/0"
    REDIS_CACHE_DB: int = 0
    REDIS_CELERY_DB: int = 1

    # Celery
    CELERY_BROKER_URL: str = "redis://localhost:6379/1"
    CELERY_RESULT_BACKEND: str = "redis://localhost:6379/1"

    # File Upload
    UPLOAD_DIR: str = str(BASE_DIR / "uploads")
    MAX_UPLOAD_SIZE_MB: int = 100
    MAX_UPLOAD_SIZE_BYTES: int = 100 * 1024 * 1024
    ALLOWED_EXTENSIONS: set = {".csv", ".xlsx", ".xls", ".pkl", ".joblib"}

    # Storage Directories
    RESULTS_DIR: str = str(BASE_DIR / "results")
    MODELS_DIR: str = str(BASE_DIR / "saved_models")
    TEMP_DIR: str = str(BASE_DIR / "temp")
    VISUALIZATIONS_DIR: str = str(BASE_DIR / "visualizations")

    # PubChem API
    PUBCHEM_API_BASE: str = "https://pubchem.ncbi.nlm.nih.gov/rest/pug"
    PUBCHEM_RATE_LIMIT: int = 5  # requests per second
    PUBCHEM_CACHE_TTL: int = 2592000  # 30 days in seconds

    # Security
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    # CORS
    CORS_ORIGINS: list = [
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ]

    # Pagination
    DEFAULT_PAGE_SIZE: int = 20
    MAX_PAGE_SIZE: int = 100

    # Rate Limiting
    RATE_LIMIT_PER_MINUTE: int = 60

    # Background Tasks
    MAX_CONCURRENT_TRAINING_JOBS: int = 5
    MAX_CONCURRENT_ANALYSIS_JOBS: int = 10
    TASK_TIMEOUT_SECONDS: int = 3600  # 1 hour

    # ML Settings
    DEFAULT_TRAIN_TEST_SPLIT: float = 0.8
    DEFAULT_CV_FOLDS: int = 5
    RANDOM_STATE: int = 42

    # Visualization
    DEFAULT_IMAGE_FORMAT: str = "png"
    DEFAULT_IMAGE_SIZE: int = 300
    DEFAULT_DPI: int = 100

    class Config:
        env_file = ".env"
        case_sensitive = False


# Create settings instance
settings = Settings()


# Create required directories on import
def create_directories():
    """Create necessary directories if they don't exist"""
    directories = [
        settings.UPLOAD_DIR,
        settings.RESULTS_DIR,
        settings.MODELS_DIR,
        settings.TEMP_DIR,
        settings.VISUALIZATIONS_DIR,
    ]
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)


# Create directories on import
create_directories()