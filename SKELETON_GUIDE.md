# Eduora AI - Project Skeleton Setup Guide

This document explains the complete project skeleton structure, how each component fits into the overall architecture, and how to navigate and extend the codebase.

## 🗂️ Complete Directory Structure

```
Eduora_AI/
├── docs/                           # Documentation files
│   └── (Add: API_REFERENCE.md, SETUP_GUIDE.md, etc.)
│
├── src/                            # Main source code
│   ├── __init__.py                # Package initialization
│   │
│   ├── discovery/                 # MODULE 1: Opportunity Discovery
│   │   ├── __init__.py
│   │   ├── scrapers.py           # Web scraping implementation
│   │   └── sources.py            # Source management and scheduling
│   │
│   ├── normalization/             # MODULE 2: Data Normalization
│   │   ├── __init__.py
│   │   ├── standardizer.py       # Data format standardization
│   │   └── validators.py         # Data quality validation
│   │
│   ├── classification/            # MODULE 3: AI Classification
│   │   ├── __init__.py
│   │   └── classifier.py         # LangGraph-based classification
│   │
│   ├── ranking/                   # MODULE 4: Opportunity Ranking
│   │   ├── __init__.py
│   │   └── ranker.py             # Relevance scoring and ranking
│   │
│   ├── reporting/                 # MODULE 5: Report Generation
│   │   ├── __init__.py
│   │   └── report_generator.py   # PDF, HTML, JSON report generation
│   │
│   ├── delivery/                  # MODULE 6: Opportunity Delivery
│   │   ├── __init__.py
│   │   └── dispatcher.py         # Multi-channel delivery management
│   │
│   ├── database/                  # MODULE 7: Data Persistence
│   │   ├── __init__.py
│   │   ├── models.py             # SQLite ORM models
│   │   └── queries.py            # Database query interface
│   │
│   └── utils/                     # MODULE 8: Shared Utilities
│       ├── __init__.py
│       ├── helpers.py            # Common utility functions
│       └── constants.py          # Configuration constants
│
├── tests/                         # Test suite
│   ├── __init__.py
│   ├── unit/                     # Unit tests
│   │   ├── __init__.py
│   │   ├── test_discovery.py     # (Create: Discovery module tests)
│   │   ├── test_normalization.py # (Create: Normalization tests)
│   │   ├── test_classification.py# (Create: Classification tests)
│   │   ├── test_ranking.py       # (Create: Ranking tests)
│   │   ├── test_reporting.py     # (Create: Reporting tests)
│   │   ├── test_delivery.py      # (Create: Delivery tests)
│   │   ├── test_database.py      # (Create: Database tests)
│   │   └── test_utils.py         # (Create: Utils tests)
│   │
│   └── integration/              # Integration tests
│       ├── __init__.py
│       ├── test_discovery_to_ranking.py     # (Create: Pipeline tests)
│       ├── test_ranking_to_delivery.py      # (Create: End-to-end tests)
│       └── test_database_integration.py     # (Create: Integration tests)
│
├── config/                       # Configuration management
│   ├── __init__.py
│   └── settings.py              # Environment-specific settings
│
├── data/                         # Data storage
│   ├── raw/                     # Raw scraped data
│   ├── processed/               # Processed and normalized data
│   └── cache/                   # Temporary cache data
│
├── logs/                         # Application logs
│   └── (Created at runtime)
│
├── reports/                      # Generated reports
│   └── (Created at runtime)
│
├── .gitignore                   # Git ignore rules
├── requirements.txt             # Python dependencies
├── setup.py                     # Package installation script
├── main.py                      # Application entry point
├── README.md                    # Main project README (Architecture overview)
└── SKELETON_GUIDE.md           # This file
```

## 🔄 Data Processing Pipeline

The system processes opportunities through 8 modules in sequence:

```
┌─────────────────────────────────────────────────────────────────┐
│                      OPPORTUNITY PROCESSING PIPELINE             │
└─────────────────────────────────────────────────────────────────┘

1. DISCOVERY (src/discovery/)
   ↓ Raw Data
   Input: Web sources, APIs
   Output: Raw opportunity HTML/JSON
   Purpose: Find opportunities from multiple sources
   Uses: Scrapy, Playwright

2. NORMALIZATION (src/normalization/)
   ↓ Normalized Data
   Input: Raw opportunity data
   Output: Standardized opportunity objects
   Purpose: Convert disparate formats to uniform schema
   Uses: Text processing, data cleaning

3. CLASSIFICATION (src/classification/)
   ↓ Classified Data
   Input: Normalized opportunities
   Output: Opportunities with extracted entities (deadline, eligibility, etc.)
   Purpose: Extract key information using AI
   Uses: LangGraph, LLM APIs

4. RANKING (src/ranking/)
   ↓ Ranked Data
   Input: Classified opportunities + user profile
   Output: Scored and ranked opportunities
   Purpose: Personalize by relevance to user
   Uses: ChromaDB semantic search, scoring algorithms

5. REPORTING (src/reporting/)
   ↓ Formatted Reports
   Input: Ranked opportunities
   Output: PDF, HTML, or JSON reports
   Purpose: Format opportunities for user consumption
   Uses: WeasyPrint, Jinja2 templates

6. DELIVERY (src/delivery/)
   ↓ Delivered
   Input: Reports and user contact info
   Output: Email sent, API available, etc.
   Purpose: Send opportunities to users
   Uses: SMTP, HTTP, message queues

7. DATABASE (src/database/)
   ↓ Persisted Data
   Input: Opportunities at any stage
   Output: Stored in SQLite + ChromaDB
   Purpose: Store and retrieve data efficiently
   Uses: SQLAlchemy ORM, ChromaDB vectors

8. UTILS (src/utils/)
   ↓ Cross-cutting utilities
   Purpose: Support all modules
   Uses: Logging, retries, date parsing, constants
```

## 📚 Module Details

### 1. Discovery Module (`src/discovery/`)

**Purpose**: Discovers opportunities from various web sources

**Key Components**:
- `OpportunityScraper`: Base scraper class for web crawling
- `SourceManager`: Manages source registry, scheduling, and health

**Responsibilities**:
- Register and manage opportunity sources
- Schedule periodic scraping tasks
- Handle rate limiting and authentication
- Monitor source health and availability
- Cache scraping results

**Integration Points**:
- ↓ Sends raw data to Normalization module
- ↑ Receives configuration from Config module
- ↔ Logs to shared logging system

**Future Implementation Notes**:
- Implement Scrapy spiders for each source type
- Use Playwright for JavaScript-heavy websites
- Add session management and cookie handling
- Implement caching to reduce bandwidth

---

### 2. Normalization Module (`src/normalization/`)

**Purpose**: Standardizes raw data into unified format

**Key Components**:
- `DataStandardizer`: Converts raw data to standardized schema
- `DataValidator`: Validates standardized data

**Responsibilities**:
- Parse diverse data formats
- Extract and map fields
- Normalize dates, times, URLs
- Clean text and remove HTML
- Handle missing or malformed data
- Detect and flag data quality issues

**Integration Points**:
- ↑ Receives raw data from Discovery module
- ↓ Sends normalized data to Classification module
- ↔ Uses Database for reference data

**Future Implementation Notes**:
- Define standard Opportunity data model
- Handle date format variations (multiple locales)
- Implement field mapping rules engine
- Add data quality scoring

---

### 3. Classification Module (`src/classification/`)

**Purpose**: Extracts structured information using AI

**Key Components**:
- `OpportunityClassifier`: LangGraph-based classification workflow

**Responsibilities**:
- Classify opportunity type (if not already known)
- Extract eligibility requirements
- Extract benefits and prizes
- Identify key deadlines
- Parse descriptions and requirements
- Generate confidence scores

**Integration Points**:
- ↑ Receives normalized data from Normalization module
- ↓ Sends classified data to Ranking module
- ↔ Uses LangGraph for multi-step workflows
- ↔ Calls LLM APIs (OpenAI, Anthropic, etc.)

**Future Implementation Notes**:
- Design LangGraph workflow for classification
- Implement entity extraction prompts
- Add confidence scoring mechanism
- Cache classification results

---

### 4. Ranking Module (`src/ranking/`)

**Purpose**: Personalizes opportunities for users

**Key Components**:
- `OpportunityRanker`: Scores and ranks opportunities

**Responsibilities**:
- Match user profile to opportunities
- Calculate relevance scores
- Apply personalization rules
- Consider deadline urgency
- Generate ranking scores
- Explain ranking reasons

**Integration Points**:
- ↑ Receives classified data from Classification module
- ↑ Receives user profile from Database module
- ↓ Sends ranked data to Reporting module
- ↔ Uses ChromaDB for semantic similarity
- ↔ Reads user profiles from Database

**Future Implementation Notes**:
- Implement user profile matching
- Use ChromaDB embeddings for semantic search
- Add learning from user feedback
- Support filtering by opportunity type

---

### 5. Reporting Module (`src/reporting/`)

**Purpose**: Generates user-friendly reports

**Key Components**:
- `ReportGenerator`: Generates PDF, HTML, JSON reports

**Responsibilities**:
- Format opportunities for display
- Generate PDF documents with WeasyPrint
- Create HTML reports for web display
- Export data as JSON for APIs
- Include summary statistics
- Personalize for each user
- Support multiple languages (future)

**Integration Points**:
- ↑ Receives ranked data from Ranking module
- ↓ Sends reports to Delivery module
- ↔ Reads templates from docs/templates/

**Future Implementation Notes**:
- Create report templates (PDF, HTML)
- Add PDF styling and branding
- Implement summary statistics
- Add export formats (XLSX, CSV)

---

### 6. Delivery Module (`src/delivery/`)

**Purpose**: Sends opportunities to users

**Key Components**:
- `DeliveryDispatcher`: Manages multi-channel delivery

**Responsibilities**:
- Send email deliveries
- Publish to API endpoints
- Update web dashboards
- Send notifications
- Handle delivery errors
- Track delivery status
- Manage delivery preferences

**Integration Points**:
- ↑ Receives reports from Reporting module
- ↔ Reads user preferences from Database
- ↔ Logs delivery events to Database
- ↔ Integrates with external services (Email, SMS, Push)

**Future Implementation Notes**:
- Implement email sending with templates
- Add SMS and push notification support
- Implement delivery scheduling
- Add delivery analytics

---

### 7. Database Module (`src/database/`)

**Purpose**: Persists and retrieves all data

**Key Components**:
- `OpportunityModel`: ORM for opportunity records
- `UserProfileModel`: ORM for user profiles
- `DatabaseQueries`: Query interface

**Responsibilities**:
- Store opportunities in SQLite
- Store user profiles and preferences
- Store delivery logs and tracking
- Store scraping logs and metrics
- Enable efficient searching and filtering
- Maintain data integrity
- Support transactions

**Integration Points**:
- ↔ Receives data from all modules
- ↔ Provides data to Ranking, Delivery modules
- ↔ Integrates ChromaDB for vector search

**Future Implementation Notes**:
- Implement database migrations
- Add connection pooling
- Implement backup/restore procedures
- Add data retention policies

---

### 8. Utils Module (`src/utils/`)

**Purpose**: Shared utilities across all modules

**Key Components**:
- `helpers.py`: Common utility functions
- `constants.py`: Configuration constants

**Utilities**:
- `format_text()`: Text standardization
- `parse_date()`: Flexible date parsing
- `retry_with_backoff()`: Retry decorator for resilience
- `sanitize_url()`: URL normalization
- `generate_unique_id()`: Unique ID generation

**Constants**:
- `OPPORTUNITY_TYPES`: Scholarship, Hackathon, Internship, etc.
- `DELIVERY_CHANNELS`: Email, Web, API, SMS, Push
- `LOG_LEVELS`: DEBUG, INFO, WARNING, ERROR, CRITICAL

**Integration Points**:
- Used by all modules
- No dependencies on other modules

---

## ⚙️ Configuration (`config/settings.py`)

The application supports three environments:

### Development
- Database: SQLite (dev database)
- Logging: DEBUG level
- Email: Disabled
- Features: All enabled for testing

### Production
- Database: SQLite (production database)
- Logging: WARNING level
- Email: Enabled
- Features: Notifications and delivery enabled

### Testing
- Database: In-memory SQLite
- Logging: DEBUG level
- Email: Disabled
- Features: Optimized for test speed

## 🧪 Testing Structure

### Unit Tests (`tests/unit/`)

Test individual modules in isolation:
- `test_discovery.py`: Discovery module functionality
- `test_normalization.py`: Data standardization and validation
- `test_classification.py`: Classification workflow
- `test_ranking.py`: Ranking algorithms
- `test_reporting.py`: Report generation
- `test_delivery.py`: Delivery mechanisms
- `test_database.py`: Database operations
- `test_utils.py`: Utility functions

### Integration Tests (`tests/integration/`)

Test interactions between modules:
- `test_discovery_to_ranking.py`: Full pipeline discovery to ranking
- `test_ranking_to_delivery.py`: Ranking through delivery
- `test_database_integration.py`: Database with other modules

## 📊 Data Models

### Opportunity Object (Normalized)
```python
{
    "id": "opp_123456",
    "type": "scholarship",
    "title": "XYZ Scholarship",
    "description": "Full scholarship for undergraduates...",
    "amount": 50000.00,
    "deadline": "2024-12-31T23:59:59Z",
    "url": "https://example.com/scholarship",
    "eligibility": {
        "age_range": "18-25",
        "education_level": "undergraduate",
        "location": "South Africa"
    },
    "benefits": ["Tuition", "Accommodation", "Stipend"],
    "source": "scholarship_website",
    "discovered_at": "2024-01-01T10:00:00Z",
    "status": "active"
}
```

### User Profile
```python
{
    "id": "user_123",
    "email": "user@example.com",
    "interests": ["tech", "entrepreneurship"],
    "location": "Cape Town",
    "education_level": "undergraduate",
    "preferences": {
        "delivery_frequency": "weekly",
        "preferred_channels": ["email"],
        "opportunity_types": ["hackathon", "internship"]
    }
}
```

## 🚀 Getting Started with Development

### 1. Initial Setup
```bash
# Clone and setup
git clone [repo-url]
cd Eduora_AI
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Environment Setup
```bash
# Create .env file
cp .env.example .env

# Edit .env with your configuration
export EDUORA_ENV=development
export LOG_LEVEL=DEBUG
```

### 3. Database Setup
```bash
# Initialize database tables
python -c "from src.database import DatabaseQueries; db = DatabaseQueries(); db.init_db()"
```

### 4. Run Application
```bash
# Run main application
python main.py

# Or run specific module
python -c "from src.discovery import SourceManager; sm = SourceManager(); print('Discovery initialized')"
```

### 5. Run Tests
```bash
# Run all tests
pytest

# Run with coverage report
pytest --cov=src tests/

# Run specific test module
pytest tests/unit/test_utils.py -v
```

## 🔧 Implementing a New Feature

### Example: Adding Email Delivery

1. **Implement in delivery/dispatcher.py**:
```python
def deliver_email(self, user_email, opportunities, report_format="html"):
    # Implementation here
    pass
```

2. **Add unit tests** in tests/unit/test_delivery.py:
```python
def test_deliver_email():
    dispatcher = DeliveryDispatcher()
    result = dispatcher.deliver_email("test@example.com", opportunities)
    assert result is not None
```

3. **Add integration tests** in tests/integration/:
```python
def test_ranking_to_email_delivery():
    # Test full pipeline through email delivery
    pass
```

4. **Update database** if needed for tracking:
```python
# In database/models.py
class EmailDeliveryLog:
    pass
```

## 📖 Module Implementation Checklist

When implementing each module:

- [ ] Create placeholder methods with pass statements
- [ ] Add comprehensive docstrings
- [ ] Define public API (\_\_all\_\_)
- [ ] Create unit tests
- [ ] Add integration tests
- [ ] Handle errors and edge cases
- [ ] Add logging
- [ ] Document assumptions
- [ ] Add type hints

## 🎯 Next Steps

1. **Implement Unit Tests**: Create test files for each module
2. **Create Database Models**: Implement SQLAlchemy models in database/models.py
3. **Implement Discovery Module**: Create Scrapy spiders and Playwright handlers
4. **Implement Normalization**: Build data standardization logic
5. **Implement Classification**: Create LangGraph workflows
6. **Implement Ranking**: Add semantic search and scoring
7. **Implement Reporting**: Create PDF/HTML templates
8. **Implement Delivery**: Add email and API endpoints
9. **Integration Testing**: Build end-to-end test suites
10. **Documentation**: Complete API and development docs

## 📚 Additional Resources

- [Architecture Documentation](ARCHITECTURE.md)
- [Database Schema](DATABASE_SCHEMA.md)
- [Implementation Roadmap](IMPLEMENTATION_ROADMAP.md)
- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [Scrapy Documentation](https://docs.scrapy.org/)
- [Playwright Documentation](https://playwright.dev/python/)
- [ChromaDB Documentation](https://docs.trychroma.com/)

---

**Last Updated**: 2024-01-XX  
**Maintainer**: Eduora AI Team
