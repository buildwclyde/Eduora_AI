"""
Constants
Application-wide constants and configuration values.

Defines:
- Opportunity types
- Delivery channels
- Status codes
- Environment configurations
"""

# Opportunity Types
OPPORTUNITY_TYPES = {
    "SCHOLARSHIP": "scholarship",
    "HACKATHON": "hackathon",
    "INTERNSHIP": "internship",
    "STARTUP_COMPETITION": "startup_competition",
    "SCIENCE_FAIR": "science_fair",
    "RESEARCH_OPPORTUNITY": "research_opportunity",
}

# Delivery Channels
DELIVERY_CHANNELS = {
    "EMAIL": "email",
    "WEB": "web",
    "API": "api",
    "SMS": "sms",
    "PUSH": "push",
}

# Log Levels
LOG_LEVELS = {
    "DEBUG": "DEBUG",
    "INFO": "INFO",
    "WARNING": "WARNING",
    "ERROR": "ERROR",
    "CRITICAL": "CRITICAL",
}

# Default Timeouts (seconds)
DEFAULT_SCRAPE_TIMEOUT = 30
DEFAULT_API_TIMEOUT = 10
DEFAULT_DB_TIMEOUT = 5

# Retry Configuration
DEFAULT_MAX_RETRIES = 3
DEFAULT_BACKOFF_FACTOR = 2

# Database Configuration
DEFAULT_DB_PATH = "data/eduora.db"
CHROMA_DB_PATH = "data/chroma"

# Pagination
DEFAULT_PAGE_SIZE = 50
MAX_PAGE_SIZE = 200

# Cache Configuration
CACHE_EXPIRY_HOURS = 24
SCRAPE_CACHE_DIR = "data/cache"

# Feature Flags
ENABLE_SEMANTIC_SEARCH = True
ENABLE_EMAIL_DELIVERY = False  # Enable in production
ENABLE_NOTIFICATIONS = False  # Enable in production
