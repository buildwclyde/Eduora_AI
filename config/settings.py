"""
Application Settings
Environment-specific configuration management.

Supports:
- Development environment
- Production environment
- Testing environment
"""

import os
from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).parent.parent


class Config:
    """
    Base configuration class with common settings.
    """
    
    # Database
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///data/eduora.db")
    CHROMA_DB_PATH = os.getenv("CHROMA_DB_PATH", "data/chroma")
    
    # Logging
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    LOG_DIR = str(BASE_DIR / "logs")
    
    # Data
    DATA_DIR = str(BASE_DIR / "data")
    RAW_DATA_DIR = str(BASE_DIR / "data" / "raw")
    PROCESSED_DATA_DIR = str(BASE_DIR / "data" / "processed")
    CACHE_DIR = str(BASE_DIR / "data" / "cache")
    REPORTS_DIR = str(BASE_DIR / "reports")
    
    # Scraping
    SCRAPE_TIMEOUT = int(os.getenv("SCRAPE_TIMEOUT", "30"))
    MAX_RETRIES = int(os.getenv("MAX_RETRIES", "3"))
    USER_AGENT = os.getenv(
        "USER_AGENT",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    )
    
    # API
    API_TIMEOUT = int(os.getenv("API_TIMEOUT", "10"))
    API_RATE_LIMIT = int(os.getenv("API_RATE_LIMIT", "100"))
    
    # Features
    ENABLE_SEMANTIC_SEARCH = os.getenv("ENABLE_SEMANTIC_SEARCH", "true").lower() == "true"
    ENABLE_EMAIL_DELIVERY = os.getenv("ENABLE_EMAIL_DELIVERY", "false").lower() == "true"
    ENABLE_NOTIFICATIONS = os.getenv("ENABLE_NOTIFICATIONS", "false").lower() == "true"
    
    # Email (for delivery)
    EMAIL_SENDER = os.getenv("EMAIL_SENDER", "opportunities@eduora.ai")
    SMTP_SERVER = os.getenv("SMTP_SERVER", "")
    SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
    SMTP_USERNAME = os.getenv("SMTP_USERNAME", "")
    SMTP_PASSWORD = os.getenv("SMTP_PASSWORD", "")


class DevelopmentConfig(Config):
    """
    Development environment configuration.
    """
    
    DEBUG = True
    TESTING = False
    LOG_LEVEL = "DEBUG"
    ENABLE_EMAIL_DELIVERY = False
    DATABASE_URL = "sqlite:///data/eduora_dev.db"


class ProductionConfig(Config):
    """
    Production environment configuration.
    """
    
    DEBUG = False
    TESTING = False
    LOG_LEVEL = "WARNING"
    ENABLE_EMAIL_DELIVERY = True
    ENABLE_NOTIFICATIONS = True


class TestingConfig(Config):
    """
    Testing environment configuration.
    """
    
    DEBUG = True
    TESTING = True
    LOG_LEVEL = "DEBUG"
    DATABASE_URL = "sqlite:///:memory:"
    ENABLE_EMAIL_DELIVERY = False
    SCRAPE_TIMEOUT = 5


def get_config():
    """
    Get configuration based on environment variable.
    
    Returns:
        Configuration class instance
    """
    env = os.getenv("EDUORA_ENV", "development").lower()
    
    if env == "production":
        return ProductionConfig()
    elif env == "testing":
        return TestingConfig()
    else:
        return DevelopmentConfig()
