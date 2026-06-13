# Eduora AI - Opportunity Intelligence Agent
## Comprehensive Architecture Design

**Document Version:** 1.0  
**Date:** June 13, 2026  
**Status:** Architecture Design (Pre-Implementation)  
**Target Audience:** Technical Team, Product Leads, Stakeholders

---

## 1. EXECUTIVE SUMMARY

### Project Vision
Eduora AI is an automated opportunity discovery and delivery system that continuously identifies, evaluates, and delivers curated opportunities (scholarships, internships, hackathons, etc.) to South African students, graduates, entrepreneurs, and researchers.

### Core Value Proposition
- **Automated Discovery**: Continuously scan 100+ sources without manual intervention
- **Intelligent Ranking**: Score and rank opportunities based on user relevance
- **Personalized Delivery**: Email reports tailored to user profiles
- **Zero Maintenance Alerts**: Set and forget - users receive weekly curated reports
- **Regional Focus**: South African-centric opportunities with actionable insights

### Architecture Philosophy
- **MVP First**: Launch with SQLite, email delivery, basic LangGraph workflows
- **Modular Design**: Each component independently testable and replaceable
- **Scalability Built-In**: PostgreSQL, distributed processing, API layers prepared
- **Cost Optimized**: Zero monthly cost at launch (GitHub Actions, free-tier services)
- **Maintainability**: Clear separation of concerns, minimal dependencies

### Target Launch: 12 weeks (3 phases of 4 weeks each)

---

## 2. HIGH-LEVEL SYSTEM ARCHITECTURE

### 2.1 System Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                        EDUORA AI SYSTEM                          │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │              SOURCE DISCOVERY LAYER                       │  │
│  │  ┌──────────┐ ┌────────┐ ┌──────────┐ ┌─────────────┐  │  │
│  │  │ Scrapy   │ │Playwright│ RSSFeeds │ │ APIs/JSON  │  │  │
│  │  └──────────┘ └────────┘ └──────────┘ └─────────────┘  │  │
│  └──────────────────────────────────────────────────────────┘  │
│                             ↓                                    │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │          DATA PIPELINE LAYER (LangGraph)                 │  │
│  │  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌───────────┐  │  │
│  │  │ Extract  │→│ Normalize│→│Deduplicate→│ Classify  │  │  │
│  │  └──────────┘ └──────────┘ └──────────┘ └───────────┘  │  │
│  └──────────────────────────────────────────────────────────┘  │
│                             ↓                                    │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │         INTELLIGENCE LAYER (LLM + ChromaDB)              │  │
│  │  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌───────────┐  │  │
│  │  │  Ranking │→│ Relevance│→│ Summary  │→│ Generate  │  │  │
│  │  │  System  │ │Matching  │ │ Synthesis│ │ Reports   │  │  │
│  │  └──────────┘ └──────────┘ └──────────┘ └───────────┘  │  │
│  └──────────────────────────────────────────────────────────┘  │
│                             ↓                                    │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │         PERSISTENCE LAYER                                │  │
│  │  ┌──────────────────┐  ┌──────────────────────────────┐  │  │
│  │  │    SQLite (MVP)  │  │  PostgreSQL (Production)     │  │  │
│  │  └──────────────────┘  └──────────────────────────────┘  │  │
│  └──────────────────────────────────────────────────────────┘  │
│                             ↓                                    │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │         DELIVERY LAYER                                   │  │
│  │  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌───────────┐  │  │
│  │  │ Email    │ │  Slack   │ │   SMS    │ │   API     │  │  │
│  │  │ (Gmail)  │ │ (future) │ │(future)  │ │ (future)  │  │  │
│  │  └──────────┘ └──────────┘ └──────────┘ └───────────┘  │  │
│  └──────────────────────────────────────────────────────────┘  │
│                             ↓                                    │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │         ORCHESTRATION & SCHEDULING                       │  │
│  │  ┌──────────────────────────────────────────────────┐   │  │
│  │  │  GitHub Actions + APScheduler (local)           │   │  │
│  │  └──────────────────────────────────────────────────┘   │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                   │
└─────────────────────────────────────────────────────────────────┘
```

### 2.2 Core Workflow (Discover → Deliver)

```
1. DISCOVER
   └─→ Source Registry → Scrapy/Playwright → Raw HTML/JSON

2. EXTRACT
   └─→ LLM-based extraction → Unstructured opportunity data

3. NORMALIZE
   └─→ Standardize fields → Unified data format

4. DEDUPLICATE
   └─→ ChromaDB embeddings → Remove duplicates

5. CLASSIFY
   └─→ ML classification → Assign opportunity type

6. RANK
   └─→ Scoring engine → Relevance-based ranking

7. SUMMARIZE
   └─→ LLM synthesis → User-friendly descriptions

8. REPORT
   └─→ PDF/HTML generation → WeasyPrint formatting

9. DELIVER
   └─→ Gmail SMTP → User inboxes (weekly digest)
```

### 2.3 Data Flow Architecture

```
┌──────────────────────────────────────────────────────────────┐
│ Raw Data Sources (HTML, JSON, RSS)                           │
│ • University websites                                         │
│ • Job boards (LinkedIn, Indeed)                             │
│ • Competition platforms                                      │
│ • Government grants portals                                  │
│ • Industry-specific boards                                   │
└──────────────────────────────────────────────────────────────┘
                           ↓
┌──────────────────────────────────────────────────────────────┐
│ Data Ingestion (Multi-protocol)                              │
│ • HTTP Scrapers (Scrapy)                                     │
│ • Browser Automation (Playwright)                            │
│ • RSS/Atom Feeds                                             │
│ • Direct JSON APIs                                           │
└──────────────────────────────────────────────────────────────┘
                           ↓
┌──────────────────────────────────────────────────────────────┐
│ Raw Opportunity Records (Volatile Storage)                   │
│ • Temporary SQLite table                                     │
│ • TTL: 24 hours                                             │
└──────────────────────────────────────────────────────────────┘
                           ↓
┌──────────────────────────────────────────────────────────────┐
│ LangGraph Processing Pipeline                                │
│ • Field Extraction (LLM)                                     │
│ • Data Validation                                            │
│ • Normalization                                              │
│ • Deduplication (ChromaDB similarity search)                │
│ • Classification (LLM or ML model)                          │
└──────────────────────────────────────────────────────────────┘
                           ↓
┌──────────────────────────────────────────────────────────────┐
│ Canonical Opportunity Records (Persistent)                   │
│ • SQLite/PostgreSQL                                          │
│ • Deduped, normalized, classified                           │
│ • ChromaDB embeddings maintained                            │
└──────────────────────────────────────────────────────────────┘
                           ↓
┌──────────────────────────────────────────────────────────────┐
│ User Matching & Ranking                                      │
│ • User profile matching                                      │
│ • Relevance scoring                                          │
│ • Personalization engine                                     │
└──────────────────────────────────────────────────────────────┘
                           ↓
┌──────────────────────────────────────────────────────────────┐
│ Digest Generation                                            │
│ • Top-N opportunities selection                              │
│ • PDF report generation                                      │
│ • Personalized summaries                                     │
└──────────────────────────────────────────────────────────────┘
                           ↓
┌──────────────────────────────────────────────────────────────┐
│ Delivery (Email, API, Future: Slack, SMS)                    │
│ • Gmail SMTP sending                                         │
│ • Delivery tracking                                          │
│ • User feedback collection                                   │
└──────────────────────────────────────────────────────────────┘
```

---

## 3. PROJECT FOLDER STRUCTURE

### 3.1 Complete Directory Layout

```
eduora_ai/
├── README.md                           # Project overview
├── ARCHITECTURE.md                     # This document
├── SETUP_GUIDE.md                      # Installation & setup
├── CONTRIBUTING.md                     # Contribution guidelines
├── LICENSE                             # MIT or Apache 2.0
│
├── .github/
│   └── workflows/
│       ├── discovery.yml               # GitHub Action for discovery
│       ├── processing.yml              # GitHub Action for processing
│       ├── delivery.yml                # GitHub Action for delivery
│       ├── tests.yml                   # Automated testing
│       └── security.yml                # Security scanning
│
├── .env.example                        # Environment template
├── .gitignore                          # Git ignore rules
├── pyproject.toml                      # Python project config
├── requirements.txt                    # Production dependencies
├── requirements-dev.txt                # Development dependencies
│
├── src/
│   └── eduora/
│       ├── __init__.py
│       ├── config.py                   # Configuration management
│       ├── main.py                     # Entry point
│       │
│       ├── core/
│       │   ├── __init__.py
│       │   ├── types.py                # Data models & TypedDicts
│       │   ├── enums.py                # Enumerations
│       │   └── exceptions.py           # Custom exceptions
│       │
│       ├── discovery/
│       │   ├── __init__.py
│       │   ├── registry.py             # Source registry management
│       │   ├── scrapers/
│       │   │   ├── __init__.py
│       │   │   ├── base_scraper.py     # Base scraper class
│       │   │   ├── university_scraper.py
│       │   │   ├── job_board_scraper.py
│       │   │   ├── grants_scraper.py
│       │   │   └── feeds_scraper.py    # RSS/Atom feeds
│       │   └── orchestrator.py         # Discovery orchestration
│       │
│       ├── extraction/
│       │   ├── __init__.py
│       │   ├── llm_extractor.py        # LLM-based extraction
│       │   ├── parser.py               # HTML/JSON parsing
│       │   └── validators.py           # Data validation
│       │
│       ├── processing/
│       │   ├── __init__.py
│       │   ├── normalizer.py           # Field normalization
│       │   ├── deduplicator.py         # Duplicate detection
│       │   ├── classifier.py           # Opportunity classification
│       │   ├── enricher.py             # Data enrichment
│       │   └── langgraph_workflow.py   # Main LangGraph workflow
│       │
│       ├── ranking/
│       │   ├── __init__.py
│       │   ├── scorer.py               # Scoring engine
│       │   ├── ranker.py               # Ranking logic
│       │   ├── matcher.py              # User-opportunity matching
│       │   └── profiles.py             # User profile management
│       │
│       ├── intelligence/
│       │   ├── __init__.py
│       │   ├── llm_service.py          # LLM integration (Claude, GPT)
│       │   ├── embeddings.py           # ChromaDB integration
│       │   ├── summarizer.py           # Opportunity summarization
│       │   └── relevance_engine.py     # Relevance scoring
│       │
│       ├── persistence/
│       │   ├── __init__.py
│       │   ├── database.py             # DB connection & management
│       │   ├── migrations/
│       │   │   ├── __init__.py
│       │   │   ├── V001_init_schema.sql
│       │   │   ├── V002_add_embeddings.sql
│       │   │   └── ...
│       │   ├── models.py               # SQLAlchemy/Pydantic models
│       │   └── repositories/
│       │       ├── __init__.py
│       │       ├── opportunity_repo.py
│       │       ├── user_repo.py
│       │       ├── source_repo.py
│       │       └── delivery_repo.py
│       │
│       ├── reporting/
│       │   ├── __init__.py
│       │   ├── report_generator.py     # Report orchestration
│       │   ├── templates/
│       │   │   ├── html/
│       │   │   │   ├── digest_template.html
│       │   │   │   ├── opportunity_card.html
│       │   │   │   └── footer.html
│       │   │   └── css/
│       │   │       └── styles.css
│       │   ├── pdf_renderer.py         # WeasyPrint rendering
│       │   └── filters.py              # Jinja2 filters
│       │
│       ├── delivery/
│       │   ├── __init__.py
│       │   ├── email_service.py        # Gmail SMTP service
│       │   ├── notification_service.py # Notification abstraction
│       │   ├── providers/
│       │   │   ├── __init__.py
│       │   │   ├── email_provider.py
│       │   │   ├── slack_provider.py   # Future
│       │   │   └── sms_provider.py     # Future
│       │   └── delivery_tracker.py     # Delivery status tracking
│       │
│       ├── scheduler/
│       │   ├── __init__.py
│       │   ├── task_scheduler.py       # APScheduler wrapper
│       │   ├── jobs.py                 # Scheduled job definitions
│       │   └── triggers.py             # Custom trigger definitions
│       │
│       └── utils/
│           ├── __init__.py
│           ├── logging.py              # Structured logging
│           ├── helpers.py              # Utility functions
│           ├── cache.py                # Caching utilities
│           └── rate_limiter.py         # Rate limiting
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py                    # Pytest fixtures
│   ├── unit/
│   │   ├── test_extraction.py
│   │   ├── test_deduplication.py
│   │   ├── test_classification.py
│   │   ├── test_ranking.py
│   │   └── test_email_service.py
│   ├── integration/
│   │   ├── test_pipeline.py
│   │   ├── test_database.py
│   │   └── test_email_delivery.py
│   └── fixtures/
│       ├── sample_opportunities.json
│       └── mock_responses.py
│
├── data/
│   ├── sources/
│   │   └── sources_registry.json       # Source definitions
│   ├── templates/
│   │   └── email_templates.json        # Email templates
│   └── migrations/
│       └── *.sql                       # Database migrations
│
├── docs/
│   ├── API.md                          # API documentation
│   ├── DATABASE.md                     # Database schema docs
│   ├── DEPLOYMENT.md                   # Deployment guide
│   ├── TROUBLESHOOTING.md              # Common issues
│   └── examples/
│       ├── basic_usage.py
│       └── advanced_workflows.py
│
├── logs/
│   └── .gitkeep                        # Log directory
│
└── docker/                             # Future: containerization
    ├── Dockerfile
    ├── docker-compose.yml
    └── .dockerignore
```

### 3.2 Key Folder Purposes

| Folder | Purpose | Owner | Scale |
|--------|---------|-------|-------|
| `src/eduora/core/` | Type definitions, enums, exceptions | Architect | Small |
| `src/eduora/discovery/` | Source detection & fetching | Data Engineer | Growing |
| `src/eduora/extraction/` | Data extraction from raw content | ML Engineer | Growing |
| `src/eduora/processing/` | LangGraph pipeline, normalization | Pipeline Engineer | Medium |
| `src/eduora/ranking/` | Scoring, ranking, matching | ML Engineer | Medium |
| `src/eduora/intelligence/` | LLM integration, embeddings | AI Engineer | Medium |
| `src/eduora/persistence/` | Database access layer | Backend Engineer | Growing |
| `src/eduora/reporting/` | Report generation | Frontend Engineer | Small |
| `src/eduora/delivery/` | Email/notification sending | Backend Engineer | Small |
| `src/eduora/scheduler/` | Job scheduling & orchestration | DevOps Engineer | Small |

---

## 4. DATABASE SCHEMA (SQLite MVP)

### 4.1 Core Tables

#### Table: `sources`
```sql
CREATE TABLE sources (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    description TEXT,
    source_type TEXT NOT NULL,  -- 'website', 'api', 'rss', 'csv'
    url TEXT,
    category TEXT NOT NULL,  -- 'scholarship', 'internship', 'hackathon', etc.
    region TEXT DEFAULT 'ZA',
    frequency TEXT DEFAULT 'weekly',  -- 'daily', 'weekly', 'monthly'
    is_active BOOLEAN DEFAULT TRUE,
    last_crawled_at TIMESTAMP,
    last_error TEXT,
    error_count INTEGER DEFAULT 0,
    success_count INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

#### Table: `raw_opportunities` (Volatile)
```sql
CREATE TABLE raw_opportunities (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    source_id INTEGER NOT NULL,
    raw_data JSON NOT NULL,  -- Original scraped data
    url TEXT,
    title TEXT,
    extracted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    expires_at TIMESTAMP,  -- Auto-delete after 24 hours
    FOREIGN KEY (source_id) REFERENCES sources(id)
);
```

#### Table: `opportunities` (Canonical)
```sql
CREATE TABLE opportunities (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    
    -- Core fields (standardized)
    title TEXT NOT NULL,
    description TEXT,
    opportunity_type TEXT NOT NULL,  -- 'scholarship', 'internship', etc.
    category TEXT,  -- More specific categorization
    
    -- Dates
    posted_date DATE,
    application_deadline DATE NOT NULL,
    start_date DATE,
    end_date DATE,
    
    -- Organization
    organization_name TEXT,
    organization_url TEXT,
    organization_type TEXT,  -- 'university', 'company', 'ngo', 'government'
    
    -- Eligibility & Scope
    eligibility_criteria JSONB,  -- {education_level, fields, age, gpa_min, citizenship}
    target_demographics JSONB,  -- {student_type, regions, sectors}
    geographic_scope TEXT,  -- 'local', 'national', 'continental', 'global'
    
    -- Compensation & Value
    stipend_amount REAL,
    stipend_currency TEXT,
    value_description TEXT,  -- 'Covers accommodation and meals'
    
    -- Application
    application_url TEXT,
    application_method TEXT,  -- 'online_form', 'email', 'custom'
    required_documents JSONB,  -- ['cv', 'transcript', 'essay']
    
    -- Tracking
    source_url TEXT UNIQUE,  -- Original source URL
    source_id INTEGER,
    original_data JSONB,  -- Original parsed structure
    
    -- Deduplication
    canonical_hash TEXT UNIQUE,  -- MD5 of normalized title + org + deadline
    embedding_vector BLOB,  -- ChromaDB embedding (optional for MVP)
    
    -- Classification
    confidence_scores JSONB,  -- {'type_confidence': 0.95, 'category_confidence': 0.89}
    
    -- Status
    is_active BOOLEAN DEFAULT TRUE,
    is_duplicate BOOLEAN DEFAULT FALSE,
    duplicate_of_id INTEGER,  -- If duplicate, reference original
    data_quality_score REAL DEFAULT 0.5,  -- 0-1
    
    -- Audit
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_verified_at TIMESTAMP,
    
    FOREIGN KEY (source_id) REFERENCES sources(id),
    FOREIGN KEY (duplicate_of_id) REFERENCES opportunities(id)
);

CREATE INDEX idx_opportunities_deadline ON opportunities(application_deadline);
CREATE INDEX idx_opportunities_type ON opportunities(opportunity_type);
CREATE INDEX idx_opportunities_status ON opportunities(is_active, is_duplicate);
CREATE INDEX idx_opportunities_source ON opportunities(source_id);
CREATE INDEX idx_opportunities_org ON opportunities(organization_name);
CREATE UNIQUE INDEX idx_opportunities_canonical_hash ON opportunities(canonical_hash);
```

#### Table: `users`
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    
    -- Authentication
    email TEXT NOT NULL UNIQUE,
    password_hash TEXT,  -- Hashed if local auth needed
    is_verified BOOLEAN DEFAULT FALSE,
    verification_token TEXT,
    
    -- Profile
    full_name TEXT,
    profile_picture_url TEXT,
    bio TEXT,
    
    -- Preferences
    notification_frequency TEXT DEFAULT 'weekly',  -- 'daily', 'weekly', 'bi-weekly'
    notification_enabled BOOLEAN DEFAULT TRUE,
    preferred_opportunity_types JSONB,  -- ['scholarship', 'internship', 'hackathon']
    preferred_categories JSONB,  -- ['STEM', 'Humanities', 'Business']
    
    -- Profile for matching
    education_level TEXT,  -- 'high_school', 'undergraduate', 'postgraduate'
    field_of_study JSONB,  -- ['Computer Science', 'Engineering']
    skills JSONB,  -- ['Python', 'Machine Learning', 'Leadership']
    experience_level TEXT,  -- 'beginner', 'intermediate', 'advanced'
    location_preference TEXT DEFAULT 'ZA',
    
    -- Consent
    gdpr_consent BOOLEAN DEFAULT FALSE,
    marketing_consent BOOLEAN DEFAULT FALSE,
    
    -- Status
    is_active BOOLEAN DEFAULT TRUE,
    last_login_at TIMESTAMP,
    
    -- Audit
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_users_email ON users(email);
```

#### Table: `opportunity_user_matches`
```sql
CREATE TABLE opportunity_user_matches (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    
    opportunity_id INTEGER NOT NULL,
    user_id INTEGER NOT NULL,
    
    -- Matching metrics
    relevance_score REAL,  -- 0-100
    type_match_score REAL,  -- Does user want this type?
    eligibility_match_score REAL,  -- Is user eligible?
    priority_rank INTEGER,  -- 1 = highest priority for this user
    
    -- Tracking
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    sent_in_digest_at TIMESTAMP,
    user_clicked_at TIMESTAMP,
    user_applied_at TIMESTAMP,
    
    FOREIGN KEY (opportunity_id) REFERENCES opportunities(id),
    FOREIGN KEY (user_id) REFERENCES users(id),
    UNIQUE(opportunity_id, user_id)
);

CREATE INDEX idx_matches_user ON opportunity_user_matches(user_id);
CREATE INDEX idx_matches_opportunity ON opportunity_user_matches(opportunity_id);
CREATE INDEX idx_matches_relevance ON opportunity_user_matches(user_id, relevance_score DESC);
```

#### Table: `delivery_logs`
```sql
CREATE TABLE delivery_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    
    user_id INTEGER NOT NULL,
    digest_id TEXT,  -- UUID for batch digest
    
    -- Email details
    recipient_email TEXT NOT NULL,
    subject TEXT,
    opportunity_count INTEGER,
    
    -- Status tracking
    status TEXT DEFAULT 'pending',  -- 'pending', 'sent', 'failed', 'bounced'
    sent_at TIMESTAMP,
    error_message TEXT,
    retry_count INTEGER DEFAULT 0,
    last_retry_at TIMESTAMP,
    
    -- Engagement tracking
    opened_at TIMESTAMP,
    clicked_at TIMESTAMP,
    bounce_type TEXT,  -- 'permanent', 'temporary'
    
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    FOREIGN KEY (user_id) REFERENCES users(id)
);

CREATE INDEX idx_delivery_logs_user ON delivery_logs(user_id);
CREATE INDEX idx_delivery_logs_status ON delivery_logs(status);
CREATE INDEX idx_delivery_logs_sent_at ON delivery_logs(sent_at);
```

#### Table: `system_logs`
```sql
CREATE TABLE system_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    
    log_level TEXT NOT NULL,  -- 'DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL'
    component TEXT,  -- 'discovery', 'extraction', 'delivery', etc.
    message TEXT,
    error_details TEXT,
    
    -- Context
    execution_time_ms INTEGER,
    record_count INTEGER,
    
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_system_logs_level ON system_logs(log_level);
CREATE INDEX idx_system_logs_component ON system_logs(component);
```

### 4.2 Key Design Decisions

1. **JSON/JSONB columns**: Store flexible data (eligibility, demographics) without schema changes
2. **Dual opportunity tables**: `raw_opportunities` (volatile) + `opportunities` (canonical)
3. **Canonical hash**: Enables efficient deduplication before ChromaDB
4. **Separation of concerns**: User matching happens in application layer, not DB
5. **Audit trail**: All timestamps tracked for compliance and debugging

---

## 5. OPPORTUNITY DATA MODEL

### 5.1 Unified Data Structure

```python
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum

class OpportunityType(str, Enum):
    SCHOLARSHIP = "scholarship"
    FELLOWSHIP = "fellowship"
    INTERNSHIP = "internship"
    GRADUATE_PROGRAMME = "graduate_programme"
    SCIENCE_FAIR = "science_fair"
    HACKATHON = "hackathon"
    STARTUP_COMPETITION = "startup_competition"
    INNOVATION_CHALLENGE = "innovation_challenge"
    GRANT = "grant"
    RESEARCH_OPPORTUNITY = "research_opportunity"
    HOLIDAY_JOB = "holiday_job"

class EducationLevel(str, Enum):
    HIGH_SCHOOL = "high_school"
    UNDERGRADUATE = "undergraduate"
    POSTGRADUATE = "postgraduate"
    PROFESSIONAL = "professional"
    ANY = "any"

class OrganizationType(str, Enum):
    UNIVERSITY = "university"
    COMPANY = "company"
    NGO = "ngo"
    GOVERNMENT = "government"
    FOUNDATION = "foundation"
    STARTUP = "startup"
    OTHER = "other"

class EligibilityCriteria:
    education_level: Optional[List[EducationLevel]]
    fields_of_study: Optional[List[str]]
    minimum_gpa: Optional[float]
    age_range: Optional[Dict[str, int]]  # {"min": 18, "max": 30}
    citizenship: Optional[List[str]]  # ["ZA", "SADC", "Any"]
    work_experience_required: Optional[bool]
    language_requirements: Optional[List[str]]
    other_requirements: Optional[List[str]]

class OpportunityRecord:
    # Identity
    id: str  # UUID
    canonical_hash: str  # MD5 for deduplication
    
    # Core Information
    title: str  # Required, normalized
    description: str  # Cleaned, deduplicated
    opportunity_type: OpportunityType  # Classified
    category: str  # More specific categorization
    
    # Organization
    organization_name: str
    organization_url: Optional[str]
    organization_type: OrganizationType
    
    # Dates (all parsed to ISO format)
    posted_date: Optional[datetime]
    application_deadline: datetime  # CRITICAL - used for filtering
    start_date: Optional[datetime]
    end_date: Optional[datetime]
    
    # Scope
    geographic_scope: str  # 'local', 'national', 'continental', 'global'
    target_regions: Optional[List[str]]  # ['ZA', 'ZW', 'BW']
    
    # Eligibility
    eligibility: EligibilityCriteria
    
    # Compensation
    stipend_amount: Optional[float]
    stipend_currency: Optional[str]
    value_description: Optional[str]  # "Covers accommodation, meals, and R5000 monthly"
    
    # Application
    application_url: str  # Required for user action
    application_method: str  # 'online_form', 'email', 'portal'
    required_documents: List[str]  # ['cv', 'transcript', 'motivation_letter']
    estimated_application_time_minutes: Optional[int]
    
    # Source Tracking
    source_url: str  # Original URL (unique)
    source_id: str  # Reference to sources table
    scraped_at: datetime
    
    # Quality & Classification
    data_quality_score: float  # 0-1 (completeness + accuracy)
    confidence_scores: Dict[str, float]  # type: 0.95, category: 0.89
    
    # Enrichment
    summary: Optional[str]  # AI-generated 1-2 sentence summary
    key_benefits: Optional[List[str]]  # ["International exposure", "R50k stipend"]
    why_relevant: Optional[str]  # Why this might matter to users
    
    # Deduplication
    is_duplicate: bool
    duplicate_of: Optional[str]  # Reference to canonical record
    
    # Audit
    created_at: datetime
    updated_at: datetime
    last_verified_at: Optional[datetime]

class UserProfile:
    id: str  # UUID
    email: str  # Unique
    
    # Preferences
    notification_frequency: str  # 'daily', 'weekly', 'bi-weekly'
    preferred_opportunity_types: List[OpportunityType]
    preferred_categories: List[str]
    
    # Profile
    education_level: EducationLevel
    field_of_study: List[str]
    skills: List[str]
    experience_level: str  # 'beginner', 'intermediate', 'advanced'
    location_preference: str  # Primary country code
    
    # Preferences
    min_stipend: Optional[float]
    max_application_time_minutes: int = 30  # Won't apply to anything longer
    
    created_at: datetime
    updated_at: datetime
```

### 5.2 Data Quality Scoring

```
Quality Score = (
    (completeness_score * 0.3) +
    (data_accuracy_score * 0.4) +
    (relevance_score * 0.3)
)

Where:
- Completeness: % of fields populated (title, deadline, eligibility)
- Accuracy: Correctness of key fields (deadline parseable, URL accessible)
- Relevance: How many users could this match
```

---

## 6. SOURCE REGISTRY ARCHITECTURE

### 6.1 Source Registry Design

```json
{
  "sources": [
    {
      "id": "source_001",
      "name": "University of Cape Town - Scholarships",
      "description": "Scholarship opportunities from UCT",
      "source_type": "website",
      "category": "scholarship",
      "region": "ZA",
      "url": "https://www.uct.ac.za/scholarships",
      
      "scraper_config": {
        "type": "scrapy",
        "selectors": {
          "listings": ".scholarship-item",
          "title": ".scholarship-title",
          "deadline": ".deadline",
          "link": "a.apply-link"
        },
        "pagination": {
          "enabled": true,
          "next_button": ".next-page"
        },
        "rate_limit": 2,
        "timeout_seconds": 30
      },
      
      "frequency": "weekly",
      "last_crawled_at": "2026-06-13T10:00:00Z",
      "is_active": true
    },
    
    {
      "id": "source_002",
      "name": "LinkedIn Jobs (via API)",
      "description": "Internship opportunities from LinkedIn",
      "source_type": "api",
      "category": "internship",
      "region": "ZA",
      "url": "https://api.linkedin.com/v2/jobs",
      
      "scraper_config": {
        "type": "api",
        "method": "GET",
        "authentication": {
          "type": "bearer_token",
          "token_env_var": "LINKEDIN_API_KEY"
        },
        "params": {
          "country": "ZA",
          "employment_type": "internship",
          "keyword": "internship"
        },
        "rate_limit": 10,
        "timeout_seconds": 30
      },
      
      "frequency": "daily",
      "is_active": true
    },
    
    {
      "id": "source_003",
      "name": "DST NRF Grants",
      "description": "Government research grants",
      "source_type": "rss",
      "category": "grant",
      "region": "ZA",
      "url": "https://www.nrf.ac.za/feed",
      
      "scraper_config": {
        "type": "rss",
        "item_selector": "item",
        "rate_limit": 1,
        "timeout_seconds": 30
      },
      
      "frequency": "weekly",
      "is_active": true
    }
  ]
}
```

### 6.2 Source Registry Management

- **Centralized Registry**: JSON file in `data/sources/sources_registry.json`
- **Dynamic Loading**: Load at startup, reload on demand
- **Health Checking**: Track success/error rates per source
- **Prioritization**: Active sources prioritized in scheduling
- **Versioning**: Registry versioned in git for rollback capability

### 6.3 Source Discovery Strategy

```
Phase 1 MVP (15 sources):
├── Scholarships (5 sources)
│   ├── Department of Higher Education portal
│   ├── University of Cape Town
│   ├── University of the Witwatersrand
│   ├── Stellenbosch University
│   └── LinkedIn Learning scholarships
├── Internships (4 sources)
│   ├── LinkedIn Jobs (API)
│   ├── Indeed South Africa
│   ├── Seek Southern Africa
│   └── Internz.com
├── Hackathons (3 sources)
│   ├── Devpost
│   ├── MLH.io
│   └── Hacker Earth
└── Competitions (3 sources)
    ├── Shell Eco-Marathon
    ├── Microsoft Imagine Cup
    └── Google Science Fair

Phase 2 (30+ sources)
├── Add government grants databases
├── Add startup accelerators
├── Add innovation platforms
└── Add international opportunities
```

---

## 7. LangGraph WORKFLOW DESIGN

### 7.1 Workflow DAG (Directed Acyclic Graph)

```
START
  ↓
┌─────────────────────────────────────┐
│ FETCH_OPPORTUNITIES                 │ (Parallelizable)
│ • Query all sources                 │
│ • Scrape/API calls                  │
│ • Store to raw_opportunities        │
└─────────────────────────────────────┘
  ↓
┌─────────────────────────────────────┐
│ EXTRACT_FIELDS                      │ (Parallelizable)
│ • LLM extraction                    │
│ • Field mapping                     │
│ • Validation                        │
└─────────────────────────────────────┘
  ↓
┌─────────────────────────────────────┐
│ NORMALIZE_DATA                      │ (Serialized)
│ • Date formatting                  │
│ • Text cleaning                     │
│ • Field standardization             │
└─────────────────────────────────────┘
  ↓
┌─────────────────────────────────────┐
│ GENERATE_HASH                       │ (Serialized)
│ • Create canonical hash             │
│ • Prepare for deduplication         │
└─────────────────────────────────────┘
  ↓
┌─────────────────────────────────────┐
│ CHECK_DUPLICATES                    │ (Serialized)
│ • Query existing hashes             │
│ • ChromaDB similarity check         │
│ • Mark duplicates                   │
└─────────────────────────────────────┘
  ↓
┌─────────────────────────────────────┐
│ CLASSIFY_TYPE                       │ (Parallelizable)
│ • LLM classification                │
│ • Confidence scoring                │
└─────────────────────────────────────┘
  ↓
┌─────────────────────────────────────┐
│ SAVE_CANONICAL                      │ (Serialized)
│ • Upsert to opportunities table     │
│ • Update indexes                    │
└─────────────────────────────────────┘
  ↓
┌─────────────────────────────────────┐
│ GENERATE_EMBEDDINGS                 │ (Parallelizable)
│ • SentenceTransformers              │
│ • ChromaDB indexing                 │
└─────────────────────────────────────┘
  ↓
┌─────────────────────────────────────┐
│ ENRICH_DATA                         │ (Parallelizable)
│ • Generate summaries                │
│ • Extract benefits                  │
│ • Sentiment analysis                │
└─────────────────────────────────────┘
  ↓
┌─────────────────────────────────────┐
│ MATCH_USERS                         │ (Parallelizable)
│ • Score against all users           │
│ • Save to opportunity_user_matches  │
└─────────────────────────────────────┘
  ↓
END
```

### 7.2 LangGraph Node Definitions

```python
# Pseudocode for LangGraph nodes

nodes = {
    "fetch_opportunities": FetchOpportunitiesNode,
    "extract_fields": ExtractFieldsNode,
    "normalize_data": NormalizeDataNode,
    "generate_hash": GenerateHashNode,
    "check_duplicates": CheckDuplicatesNode,
    "classify_type": ClassifyTypeNode,
    "save_canonical": SaveCanonicalNode,
    "generate_embeddings": GenerateEmbeddingsNode,
    "enrich_data": EnrichDataNode,
    "match_users": MatchUsersNode,
}

edges = [
    ("fetch_opportunities", "extract_fields"),
    ("extract_fields", "normalize_data"),
    ("normalize_data", "generate_hash"),
    ("generate_hash", "check_duplicates"),
    ("check_duplicates", "classify_type"),
    ("classify_type", "save_canonical"),
    ("save_canonical", "generate_embeddings"),
    ("generate_embeddings", "enrich_data"),
    ("enrich_data", "match_users"),
]

# Conditional routing
def should_continue(state):
    if state.get("is_duplicate"):
        return "match_users"  # Skip enrichment for duplicates
    return "enrich_data"
```

### 7.3 State Management

```python
class WorkflowState(TypedDict):
    # Input
    raw_data: List[Dict]  # Raw scraped/API data
    source_id: str
    
    # Processing state
    extracted_opportunities: List[OpportunityRecord]
    normalized_opportunities: List[OpportunityRecord]
    canonical_hash: str
    is_duplicate: bool
    duplicate_of_id: Optional[str]
    
    # Classification
    opportunity_type: OpportunityType
    classification_confidence: float
    
    # Enrichment
    summary: str
    key_benefits: List[str]
    
    # Matching
    user_matches: List[Dict[str, Any]]
    
    # Errors
    errors: List[str]
    retry_count: int
```

### 7.4 Error Handling Strategy

```
For each node:
1. Try/Catch wrapper
2. Log error with context
3. Decide: Retry, Skip, Fail
4. Update state.errors

Retry logic:
- Network errors: exponential backoff (2, 4, 8 seconds)
- Validation errors: no retry, mark for manual review
- LLM errors: retry with fallback model
- DB errors: retry up to 3 times

Failure handling:
- Log to system_logs
- Alert if >10% of batch fails
- Create incident ticket if critical source fails
```

---

## 8. COMPONENT RESPONSIBILITIES

### 8.1 Module Breakdown

#### Discovery Module (`src/eduora/discovery/`)
**Responsibility**: Find and fetch raw opportunities from external sources

| Component | Responsibility |
|-----------|-----------------|
| `registry.py` | Load/manage source definitions from JSON |
| `base_scraper.py` | Abstract base for all scrapers |
| `website_scraper.py` | Scrapy-based HTML scraping |
| `api_scraper.py` | RESTful API data fetching |
| `rss_scraper.py` | RSS/Atom feed parsing |
| `orchestrator.py` | Parallel execution of scrapers |

**Key Decisions**:
- Scrapers are stateless, immutable
- No data validation at this layer
- Raw data stored immediately to DB
- Failures trigger alerts but don't block pipeline

#### Extraction Module (`src/eduora/extraction/`)
**Responsibility**: Extract structured fields from raw data

| Component | Responsibility |
|-----------|-----------------|
| `llm_extractor.py` | LLM-based field extraction |
| `parser.py` | HTML/JSON parsing logic |
| `validators.py` | Field validation rules |

**Key Decisions**:
- Use LLM for flexible extraction (handles unstructured data)
- Fallback to rule-based parsing for common patterns
- Validate all fields before passing downstream

#### Processing Module (`src/eduora/processing/`)
**Responsibility**: Transform raw data into canonical records

| Component | Responsibility |
|-----------|-----------------|
| `normalizer.py` | Date, text, category standardization |
| `deduplicator.py` | Hash + ChromaDB dedup logic |
| `classifier.py` | Opportunity type classification |
| `enricher.py` | Add summaries, benefits, insights |
| `langgraph_workflow.py` | Orchestrate entire pipeline |

**Key Decisions**:
- Normalization before deduplication
- Dedup happens before save to avoid duplicates in DB
- Enrichment (summaries) done post-save (asyncio)

#### Ranking Module (`src/eduora/ranking/`)
**Responsibility**: Score and rank opportunities

| Component | Responsibility |
|-----------|-----------------|
| `scorer.py` | Calculate relevance scores |
| `ranker.py` | Sort opportunities by score |
| `matcher.py` | Match opportunities to user profiles |
| `profiles.py` | User profile management |

**Key Decisions**:
- Scoring separated from ranking (composable)
- User matching happens after deduplication
- Scores stored in DB for query optimization

#### Intelligence Module (`src/eduora/intelligence/`)
**Responsibility**: LLM integration and semantic understanding

| Component | Responsibility |
|-----------|-----------------|
| `llm_service.py` | LLM API calls (Claude, GPT) |
| `embeddings.py` | ChromaDB integration |
| `summarizer.py` | Generate summaries + key points |
| `relevance_engine.py` | Semantic relevance matching |

**Key Decisions**:
- LLM service abstracted (easy to switch providers)
- Embeddings async (doesn't block pipeline)
- Caching of common prompts

#### Delivery Module (`src/eduora/delivery/`)
**Responsibility**: Send notifications to users

| Component | Responsibility |
|-----------|-----------------|
| `email_service.py` | Gmail SMTP wrapper |
| `notification_service.py` | Abstract notification layer |
| `delivery_tracker.py` | Track delivery status |

**Key Decisions**:
- Abstracted delivery layer (swap Gmail for Mailgun, etc.)
- Async sending (doesn't block report generation)
- Retry logic with exponential backoff

#### Reporting Module (`src/eduora/reporting/`)
**Responsibility**: Generate user-friendly reports

| Component | Responsibility |
|-----------|-----------------|
| `report_generator.py` | Orchestrate report creation |
| `pdf_renderer.py` | WeasyPrint rendering |
| `templates/` | Jinja2 HTML templates |

**Key Decisions**:
- HTML generation (easy to preview + print to PDF)
- CSS-based styling (easier to maintain)
- Async rendering (doesn't block other processes)

### 8.2 Module Dependencies

```
Core Types (core/types.py)
  ↓
Discovery → Extraction → Processing → Ranking → Intelligence
  ↓
Persistence (all modules)
  ↓
Reporting → Delivery
  ↓
Scheduler
```

---

## 9. SCORING & RANKING SYSTEM

### 9.1 Ranking Algorithm

```
For each (User, Opportunity) pair:

RELEVANCE_SCORE = (
    W_TYPE * TypeMatch(user.types, opp.type) +
    W_ELIG * EligibilityMatch(user.profile, opp.eligibility) +
    W_FIELDS * FieldMatch(user.fields, opp.fields) +
    W_RECENCY * RecencyBoost(opp.posted_date) +
    W_QUALITY * QualityScore(opp.data_quality) +
    W_SEMANTIC * SemanticSimilarity(user.interests, opp.description)
)

Where:
- W_TYPE = 0.25        (Does user want this type?)
- W_ELIG = 0.20        (Is user eligible?)
- W_FIELDS = 0.20      (Does this match user's field?)
- W_RECENCY = 0.10     (Fresh opportunities ranked higher)
- W_QUALITY = 0.10     (Data quality matters)
- W_SEMANTIC = 0.15    (ChromaDB relevance)
```

### 9.2 Matching Functions

#### TypeMatch
```python
def TypeMatch(user_types: List[str], opp_type: str) -> float:
    if opp_type in user_types:
        return 1.0  # Perfect match
    elif is_similar_type(opp_type, user_types):
        return 0.7  # Similar match
    else:
        return 0.0  # No match
```

#### EligibilityMatch
```python
def EligibilityMatch(user_profile, opp_eligibility) -> float:
    scores = []
    
    if matches_education_level(user_profile.education, opp_eligibility.education):
        scores.append(1.0)
    else:
        return 0.0  # Hard blocker
    
    if field_match := field_similarity(user_profile.fields, opp_eligibility.fields):
        scores.append(field_match)  # 0-1
    
    if age_match := age_range_check(user_profile.age, opp_eligibility.age_range):
        scores.append(age_match)  # 0-1
    
    return mean(scores)  # Average all scores
```

#### SemanticSimilarity
```python
def SemanticSimilarity(user_interests: str, opp_description: str) -> float:
    user_embedding = embedder.encode(user_interests)
    opp_embedding = embedder.encode(opp_description)
    
    similarity = cosine_similarity(user_embedding, opp_embedding)
    return similarity  # 0-1
```

### 9.3 Top-N Selection

```python
def select_top_opportunities(user_id: str, n: int = 10) -> List[Opportunity]:
    """
    Select top N opportunities for user digest
    """
    # Query all matches for user, ordered by relevance
    matches = db.query(OpportunityUserMatch) \
        .filter_by(user_id=user_id) \
        .order_by(OpportunityUserMatch.relevance_score.desc()) \
        .limit(n)
    
    # Apply diversity: don't send all scholarships
    opportunities = apply_diversity_filter(matches)
    
    return opportunities[:n]
```

---

## 10. REPORTING & DELIVERY PIPELINE

### 10.1 Report Generation Flow

```
For each user:
  1. Fetch top 10 opportunities (ranked)
  2. Generate summary for each opportunity
  3. Render HTML template with opportunities
  4. Generate PDF via WeasyPrint
  5. Create email with PDF attachment
  6. Send via Gmail SMTP
  7. Track delivery status
  8. Update user.last_digest_sent_at
```

### 10.2 Email Template Structure

```
┌────────────────────────────────────┐
│ Email Header                        │
│ • Branded logo                      │
│ • Week/Date                         │
│ • User greeting                     │
└────────────────────────────────────┘
│
│ ┌────────────────────────────────┐
│ │ Opportunity Card (x10)         │
│ │ ┌──────────────────────────────┤
│ │ │ Title (+ Type badge)         │
│ │ │ Organization name            │
│ │ │ Deadline (highlighted)       │
│ │ │ 2-3 sentence summary         │
│ │ │ Key benefits (bullets)       │
│ │ │ [Apply Now Button]           │
│ │ └──────────────────────────────┤
│ │
│ └────────────────────────────────┘
│
│ ┌────────────────────────────────┐
│ │ Footer                         │
│ │ • Unsubscribe link             │
│ │ • Preference center            │
│ │ • Social media                 │
│ └────────────────────────────────┘
```

### 10.3 Delivery Reliability

```
Retry Strategy:
- 1st attempt: Immediate
- 2nd attempt: +2 minutes
- 3rd attempt: +5 minutes
- 4th attempt: +10 minutes
- After 4 failures: Manual review

Bounce Handling:
- Permanent bounce: Mark email invalid, unsubscribe user
- Temporary bounce: Retry (already handled above)
- Complaint: Unsubscribe user immediately

Tracking:
- Record sent_at timestamp
- Track open (pixel in email)
- Track clicks (URL rewriting)
- Record bounce/complaint via Gmail API
```

---

## 11. LOGGING, MONITORING, ERROR HANDLING

### 11.1 Logging Strategy

```
Levels:
- DEBUG: Detailed flow (extraction field mappings)
- INFO: Key milestones (pipeline started, X opportunities found)
- WARNING: Recoverable issues (1 source failed, 1 retry successful)
- ERROR: Component failures (LLM error, DB connection failed)
- CRITICAL: System-wide failures (all sources down, out of memory)

Structure:
{
  "timestamp": "2026-06-13T10:30:45.123Z",
  "level": "INFO",
  "component": "processing.deduplicator",
  "message": "Deduplicated 15 opportunities, marked 3 as duplicates",
  "execution_time_ms": 245,
  "context": {
    "batch_id": "uuid-xxx",
    "opportunities_checked": 42,
    "duplicates_found": 3
  }
}

Storage:
- Local: rotating file handler (daily rotation, 7-day retention)
- System: SQLite system_logs table (indexed by timestamp + level)
- Alert: ERROR/CRITICAL logs trigger Discord webhook
```

### 11.2 Error Categories & Handling

| Category | Example | Handling |
|----------|---------|----------|
| **Network** | Source unavailable, API rate limit | Exponential backoff, skip source |
| **Data** | Missing deadline, invalid email | Log, skip record, quality score -= 0.2 |
| **LLM** | Model error, token limit exceeded | Fallback to rule-based, log |
| **Database** | Connection timeout, deadlock | Retry 3x, alert if persistent |
| **Email** | SMTP failure, invalid recipient | Retry 4x, mark email as invalid |
| **System** | Out of memory, file system full | Alert immediately, stop pipeline |

### 11.3 Monitoring & Alerts

```
Key Metrics:
- Pipeline duration (minutes)
- Opportunities discovered (count)
- Opportunities deduplicated (%)
- Data quality score (average)
- Emails sent (count)
- Email open rate (%)
- Delivery success rate (%)
- System errors (count)

Alerting:
- Slack webhook for ERROR/CRITICAL
- Email alert for system-wide failures
- Dashboard (future: Grafana)

SLOs:
- Pipeline availability: 95% weekly
- Email delivery success: 98%
- Response time: <60 minutes (discovery to delivery)
```

---

## 12. PRODUCTION SCALABILITY PATHS

### 12.1 MVP → Production Roadmap

#### MVP (Phase 1-3) - Zero Cost
- **Database**: SQLite (local file)
- **Hosting**: GitHub Actions (free tier)
- **LLM**: Claude API (pay-per-token)
- **Embeddings**: SentenceTransformers local
- **Email**: Gmail SMTP (free tier)
- **Storage**: GitHub repo (versioned)
- **Scaling**: 1000 users, 50 sources

**Architecture**:
```
GitHub Actions (trigger weekly)
    ↓
Run Python script
    ↓
SQLite (local)
    ↓
Send email
```

#### Production Phase 1 - $100-200/month
- **Database**: PostgreSQL (managed, AWS RDS)
- **Hosting**: AWS Lambda (containerized)
- **LLM**: Claude API (higher quota)
- **Embeddings**: SentenceTransformers + Pinecone
- **Email**: Mailgun (reliable deliverability)
- **Storage**: S3 (PDF backups)
- **Scaling**: 10,000 users, 100 sources

**Architecture**:
```
GitHub Actions → AWS Lambda
    ↓
    ├→ PostgreSQL (RDS)
    ├→ Pinecone (embeddings)
    ├→ S3 (storage)
    └→ Mailgun (email)
```

#### Production Phase 2 - $500-1000/month
- **Distributed Scraping**: Apify or custom crawlers (multi-region)
- **Queue System**: RabbitMQ/Celery for async jobs
- **Caching**: Redis (fast user queries)
- **API**: REST/GraphQL API for integrations
- **Frontend**: Web dashboard + mobile app
- **Analytics**: Datadog/NewRelic monitoring
- **Scaling**: 100,000+ users, 200+ sources

**Architecture**:
```
Web/Mobile → API Gateway
    ↓
├→ Redis Cache
├→ PostgreSQL
├→ Pinecone
├→ RabbitMQ
│   ├→ Crawler Workers
│   ├→ Processing Workers
│   └→ Email Workers
├→ S3 Storage
└→ Monitoring (DataDog)
```

### 12.2 Database Upgrade Path

```
SQLite (MVP)
    ↓ (1000 users)
PostgreSQL (Single node)
    ↓ (10,000 users)
PostgreSQL (Read replicas)
    ↓ (50,000 users)
PostgreSQL (Sharded) + Citus
    ↓ (500,000+ users)
Multi-region (Geo-distributed)
```

### 12.3 Feature Scaling

```
MVP Features:
- Weekly email digest
- Basic relevance scoring
- SQLite storage
- Manual source management

Production Features:
- Daily/custom frequency
- Advanced ML ranking
- User preference learning
- Multi-channel (email, Slack, SMS)
- Admin dashboard
- API for integrations

Post-Production:
- Mobile app
- Real-time notifications
- Personalized recommendations
- Integration marketplace
- Enterprise features
```

---

## 13. TECHNICAL RISKS & MITIGATION

### 13.1 Risk Register

| Risk | Impact | Likelihood | Mitigation |
|------|--------|------------|-----------|
| **Source websites change structure** | Lost data | High | Version control HTML selectors, LLM fallback, daily health checks |
| **LLM API rate limiting** | Pipeline delays | Medium | Queueing system, local fallback, batching |
| **Email deliverability issues** | Users miss opportunities | Medium | SPF/DKIM setup, Mailgun fallback, bounce handling |
| **Database corruption** | Data loss | Low | Regular backups, transaction logging, replicas |
| **Duplicate detection fails** | Spam to users | Medium | Manual review queue, confidence thresholds, weekly audit |
| **User data privacy breach** | Legal liability | Low | Encryption at rest, access controls, audit logs |
| **Cost explosion** | Budget overrun | Medium | Cap LLM calls, monitor quota, rate limiting |
| **Scraper IP blocked** | No data collection | Medium | Proxy rotation, request throttling, alternative sources |

### 13.2 Mitigation Strategies

#### Source Reliability
- Monitor source HTTP response codes
- Alert if source returns 404 or changes structure
- Maintain fallback sources (e.g., "if UCT fails, use LinkedIn scholar search")
- Version control all selectors

#### LLM Resilience
- Implement retry with exponential backoff
- Cache LLM responses (same prompt → same answer)
- Fallback to rule-based extraction
- Cost monitoring dashboard

#### Email Deliverability
- Proper DNS records (SPF, DKIM, DMARC)
- Warm up sending IP (gradual ramp-up)
- Monitor bounce rates
- Use reputation service (SendGrid compliance, Mailgun)

#### Data Integrity
- Daily SQLite backups (S3)
- Transaction logging
- Deduplication validation (manual spot checks)
- Data quality scoring

#### Scalability Planning
- Avoid N+1 queries (pre-load relationships)
- Index database strategically
- Archive old opportunities (>6 months)
- Implement pagination for large result sets

---

## 14. MVP SCOPE vs FUTURE STATE

### 14.1 MVP Feature Set (12 weeks)

**Core Features**:
- ✅ Discover opportunities from 15 sources
- ✅ Extract, normalize, deduplicate
- ✅ Classify by opportunity type
- ✅ Rank by relevance to user profile
- ✅ Generate weekly email digests
- ✅ SQLite database
- ✅ User registration (email only)
- ✅ Preference management (types, fields)
- ✅ GitHub Actions scheduling

**Excluded**:
- ❌ Mobile app
- ❌ Real-time notifications
- ❌ Slack integration
- ❌ Admin dashboard
- ❌ User authentication (beyond email)
- ❌ Personalized feed/homepage
- ❌ Analytics
- ❌ API
- ❌ Multi-language support

**Technical Stack (MVP)**:
- Python 3.12
- FastAPI (for email service only)
- SQLite
- Scrapy + Playwright
- SentenceTransformers
- ChromaDB (local)
- LangGraph
- Gmail SMTP
- GitHub Actions
- WeasyPrint

### 14.2 Phase 2: Production (Months 4-6)

**Features**:
- PostgreSQL migration
- AWS Lambda deployment
- Mailgun integration
- Embedding service (Pinecone)
- REST API
- Admin dashboard (basic)
- Source health monitoring
- Analytics dashboard

### 14.3 Phase 3: Enterprise (Months 7-12)

**Features**:
- Mobile app (React Native)
- Slack integration
- SMS notifications
- Advanced ML ranking
- Partner integrations
- Custom opportunities
- Premium features

---

## 15. RECOMMENDED IMPLEMENTATION ORDER

### Phase 1: Foundation (Weeks 1-4)

1. **Week 1: Project Setup**
   - [ ] Repository initialization
   - [ ] Folder structure
   - [ ] Dependencies & virtual environment
   - [ ] GitHub Actions CI/CD basic setup
   - [ ] Logging infrastructure

2. **Week 2: Data Layer**
   - [ ] SQLite schema design & migration system
   - [ ] Core data models (OpportunityRecord, UserProfile)
   - [ ] Repository classes (ORM)
   - [ ] Database seeding scripts

3. **Week 3: Discovery & Extraction**
   - [ ] Source registry (JSON-based)
   - [ ] Base scraper class
   - [ ] Website scraper (Scrapy)
   - [ ] API scraper
   - [ ] RSS/Feed scraper
   - [ ] 5 initial sources implemented

4. **Week 4: Basic Processing**
   - [ ] LLM field extraction (Claude API)
   - [ ] Data normalization
   - [ ] Deduplication logic (hash-based)
   - [ ] Opportunity type classification

### Phase 2: Intelligence (Weeks 5-8)

5. **Week 5: LangGraph Pipeline**
   - [ ] LangGraph workflow setup
   - [ ] Node implementations
   - [ ] State management
   - [ ] Error handling framework

6. **Week 6: Ranking & Matching**
   - [ ] Scoring algorithm
   - [ ] User profile management
   - [ ] Opportunity-user matching
   - [ ] ChromaDB embeddings integration

7. **Week 7: Enrichment & Summaries**
   - [ ] LLM-based summarization
   - [ ] Key benefits extraction
   - [ ] Relevance scoring refinement
   - [ ] Data quality scoring

8. **Week 8: Persistence Integration**
   - [ ] Full pipeline to database
   - [ ] Transaction management
   - [ ] Concurrent processing
   - [ ] Performance optimization

### Phase 3: Delivery (Weeks 9-12)

9. **Week 9: Reporting**
   - [ ] Report generator
   - [ ] HTML template system (Jinja2)
   - [ ] CSS styling
   - [ ] WeasyPrint PDF rendering

10. **Week 10: Email Delivery**
    - [ ] Gmail SMTP integration
    - [ ] User registration flow
    - [ ] Subscription management
    - [ ] Bounce/complaint handling

11. **Week 11: Scheduling & Orchestration**
    - [ ] GitHub Actions workflows
    - [ ] APScheduler (local testing)
    - [ ] Job definitions
    - [ ] Error alerts (Discord webhook)

12. **Week 12: Testing & Launch**
    - [ ] Unit tests (70%+ coverage)
    - [ ] Integration tests
    - [ ] End-to-end testing
    - [ ] Documentation
    - [ ] Beta launch (10 testers)

---

## 16. RECOMMENDATIONS

### 16.1 Architecture Recommendations

1. **Separation of Concerns**: Each module has ONE responsibility. Mixing concerns (e.g., scraping + normalization) leads to tight coupling.

2. **Async Processing**: Use asyncio for I/O-bound operations:
   - Parallel source fetching
   - Batch LLM calls
   - Concurrent database writes
   - Email sending

3. **Idempotency**: Every operation should be idempotent:
   - Rerun discovery → same results (no duplicates)
   - Rerun pipeline → no side effects
   - Retry email → only 1 email sent

4. **Data Validation at Boundaries**: Validate:
   - Raw data entering extraction
   - Extracted fields before normalization
   - Normalized data before save

5. **Caching Strategy**:
   - Cache LLM responses (same extraction prompt)
   - Cache user profiles
   - Cache embedding vectors (in ChromaDB)
   - TTL: 24 hours for most data

### 16.2 Technology Recommendations

1. **LLM Choice**: Start with Claude (via Anthropic API)
   - Good at flexible extraction
   - Reasonable token limits
   - Affordable
   - Fallback to GPT-4 if needed

2. **Database**: SQLite (MVP) → PostgreSQL (production)
   - SQLite is fine for <10K records/second
   - PostgreSQL better for concurrent writes
   - Citus for horizontal scaling

3. **Embeddings**: SentenceTransformers (local) + ChromaDB
   - Free, runs locally
   - No API calls needed
   - Good quality (all-MiniLM-L6-v2)
   - Upgrade to Pinecone if scale demands

4. **Scraping**: Scrapy (websites) + Playwright (JS-heavy)
   - Scrapy: efficient, powerful
   - Playwright: handles dynamic content
   - Combine based on source type

5. **Reporting**: Jinja2 (templates) + WeasyPrint (PDF)
   - Jinja2: simple, fast rendering
   - WeasyPrint: good PDF quality
   - Alternative: use HTML email (simpler)

### 16.3 Process Recommendations

1. **Version Control for Data**:
   - Keep source registry in git
   - Version database migrations
   - Track opportunity data snapshots (weekly)

2. **Testing Strategy**:
   - Unit tests for all business logic
   - Integration tests for pipeline
   - E2E tests (mock sources)
   - Load tests (benchmark ranking performance)

3. **Documentation**:
   - Architecture decisions (ADR format)
   - API contracts
   - Database schema with ER diagram
   - Deployment runbooks

4. **Security**:
   - Environment variables for API keys
   - No credentials in code/git
   - Encrypt user emails at rest (future)
   - Rate limiting on API (future)

### 16.4 Cost Optimization

**Zero-cost MVP**:
- GitHub Actions: free tier
- SQLite: free (local)
- SentenceTransformers: free (local)
- Gmail SMTP: free (personal account)
- Claude API: ~$10/month for extraction calls

**Reduce Claude costs**:
- Batch similar extraction prompts
- Cache responses
- Use prompt templates (consistent output)
- Consider switching to cheaper models post-MVP

**Reduce scraping costs**:
- Cache raw HTML
- Respect robots.txt + crawl delays
- Use RSS feeds (cheaper than HTTP scraping)

---

## CONCLUSION

Eduora AI is designed as a **modular, scalable, cost-optimized system** that starts simple (SQLite + GitHub Actions) and grows into a distributed platform. The architecture emphasizes:

- **Maintainability**: Clear separation of concerns
- **Reliability**: Comprehensive error handling and monitoring
- **Scalability**: Path from MVP to enterprise
- **Simplicity**: Avoid over-engineering

The 12-week implementation plan is realistic and achievable with a small team (1-2 engineers). The MVP focuses on core functionality; production enhancements come in later phases.

---

**Document prepared by**: Senior Software Architect  
**Review status**: Ready for technical review
**Next steps**: Architect Review → Implementation Kickoff
