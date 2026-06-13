# Eduora AI - Technical Specifications & Component Interfaces

**Document Version:** 1.0  
**Date:** June 13, 2026

---

## 1. TYPE DEFINITIONS (Core Data Models)

### 1.1 Enumerations

```python
# src/eduora/core/enums.py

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

class NotificationFrequency(str, Enum):
    DAILY = "daily"
    WEEKLY = "weekly"
    BI_WEEKLY = "bi-weekly"
    MONTHLY = "monthly"
    NEVER = "never"

class ExperienceLevel(str, Enum):
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"
```

### 1.2 Data Models (Pydantic)

```python
# src/eduora/core/types.py

from pydantic import BaseModel, Field, EmailStr, HttpUrl
from typing import Optional, List, Dict, Any
from datetime import datetime, date

class EligibilityCriteria(BaseModel):
    """Eligibility requirements for an opportunity"""
    education_level: Optional[List[EducationLevel]] = None
    fields_of_study: Optional[List[str]] = None
    minimum_gpa: Optional[float] = Field(None, ge=0, le=4.0)
    age_range: Optional[Dict[str, int]] = None  # {"min": 18, "max": 30}
    citizenship: Optional[List[str]] = None  # Country codes: ["ZA", "BW"]
    work_experience_required: Optional[bool] = None
    language_requirements: Optional[List[str]] = None
    other_requirements: Optional[List[str]] = None

class OpportunityRecord(BaseModel):
    """Canonical opportunity representation"""
    
    # Identity
    id: Optional[int] = None  # DB primary key
    canonical_hash: Optional[str] = None  # MD5(title + org + deadline)
    
    # Core
    title: str = Field(..., min_length=5, max_length=200)
    description: Optional[str] = None
    opportunity_type: OpportunityType
    category: Optional[str] = None
    
    # Dates
    posted_date: Optional[date] = None
    application_deadline: date
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    
    # Organization
    organization_name: str = Field(..., min_length=2, max_length=200)
    organization_url: Optional[HttpUrl] = None
    organization_type: Optional[OrganizationType] = None
    
    # Eligibility
    eligibility: Optional[EligibilityCriteria] = None
    target_demographics: Optional[Dict[str, Any]] = None
    geographic_scope: Optional[str] = None  # local, national, continental, global
    
    # Compensation
    stipend_amount: Optional[float] = Field(None, ge=0)
    stipend_currency: Optional[str] = None  # ISO code: ZAR, USD, GBP
    value_description: Optional[str] = None
    
    # Application
    application_url: HttpUrl
    application_method: Optional[str] = None
    required_documents: Optional[List[str]] = None
    
    # Source Tracking
    source_url: str  # Original source URL
    source_id: Optional[int] = None
    original_data: Optional[Dict[str, Any]] = None
    
    # Deduplication
    is_duplicate: bool = False
    duplicate_of_id: Optional[int] = None
    
    # Classification
    confidence_scores: Optional[Dict[str, float]] = None  # {type_confidence: 0.95}
    data_quality_score: Optional[float] = Field(None, ge=0, le=1)
    
    # Enrichment
    summary: Optional[str] = None  # AI-generated summary
    key_benefits: Optional[List[str]] = None
    why_relevant: Optional[str] = None
    
    # Audit
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "title": "Google Summer of Code 2024",
                "opportunity_type": "internship",
                "organization_name": "Google",
                "application_deadline": "2024-04-30",
                "application_url": "https://summerofcode.withgoogle.com",
                "source_url": "https://careers.google.com/programs/",
                "stipend_amount": 6000,
                "stipend_currency": "USD"
            }
        }

class UserProfile(BaseModel):
    """User preferences and matching profile"""
    
    id: Optional[int] = None
    email: EmailStr
    
    # Profile
    full_name: Optional[str] = None
    education_level: Optional[EducationLevel] = None
    field_of_study: Optional[List[str]] = None  # ["Computer Science", "AI"]
    skills: Optional[List[str]] = None
    experience_level: Optional[ExperienceLevel] = None
    
    # Preferences
    notification_frequency: NotificationFrequency = NotificationFrequency.WEEKLY
    notification_enabled: bool = True
    preferred_opportunity_types: Optional[List[OpportunityType]] = None
    preferred_categories: Optional[List[str]] = None
    location_preference: str = "ZA"  # Country code
    
    # Matching
    min_stipend: Optional[float] = None
    max_application_time_minutes: int = 30
    
    # Consent
    gdpr_consent: bool = False
    marketing_consent: bool = False
    
    # Status
    is_active: bool = True
    is_verified: bool = False
    
    # Audit
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

class OpportunityUserMatch(BaseModel):
    """Matching record between opportunity and user"""
    
    id: Optional[int] = None
    opportunity_id: int
    user_id: int
    
    # Scores
    relevance_score: float = Field(..., ge=0, le=100)
    type_match_score: Optional[float] = Field(None, ge=0, le=1)
    eligibility_match_score: Optional[float] = Field(None, ge=0, le=1)
    field_match_score: Optional[float] = Field(None, ge=0, le=1)
    semantic_similarity_score: Optional[float] = Field(None, ge=0, le=1)
    
    # Ranking
    priority_rank: Optional[int] = None
    
    # Engagement
    created_at: Optional[datetime] = None
    sent_in_digest_at: Optional[datetime] = None
    user_clicked_at: Optional[datetime] = None
    user_applied_at: Optional[datetime] = None

class DeliveryLog(BaseModel):
    """Email delivery tracking"""
    
    id: Optional[int] = None
    user_id: int
    digest_id: Optional[str] = None  # UUID
    
    # Email
    recipient_email: EmailStr
    subject: Optional[str] = None
    opportunity_count: Optional[int] = None
    
    # Status
    status: str = Field(default="pending", regex="^(pending|sent|failed|bounced)$")
    sent_at: Optional[datetime] = None
    error_message: Optional[str] = None
    
    # Engagement
    opened_at: Optional[datetime] = None
    clicked_at: Optional[datetime] = None
    
    # Audit
    created_at: Optional[datetime] = None
```

---

## 2. LANGGRAPH WORKFLOW SPECIFICATION

### 2.1 Workflow State Type

```python
# src/eduora/processing/langgraph_workflow.py

from typing_extensions import TypedDict
from typing import List, Optional, Dict, Any

class WorkflowState(TypedDict):
    """State object passed through all LangGraph nodes"""
    
    # Input
    raw_data: List[Dict[str, Any]]  # Raw scraped/API data
    source_id: int
    batch_id: str  # UUID for tracking
    
    # Processing tracking
    processing_stage: str  # "fetch", "extract", "normalize", etc.
    processed_count: int
    error_count: int
    
    # Extracted opportunities (partially structured)
    extracted_opportunities: List[Dict[str, Any]]
    
    # Normalized opportunities (structured)
    normalized_opportunities: List[OpportunityRecord]
    
    # Deduplication
    canonical_hashes: Dict[str, int]  # {hash: opportunity_id}
    duplicate_ids: List[int]
    
    # Classification
    classified_opportunities: List[OpportunityRecord]
    
    # Saved records
    saved_opportunity_ids: List[int]
    
    # Enrichment
    enriched_opportunities: List[OpportunityRecord]
    
    # Matching
    user_matches: List[OpportunityUserMatch]
    
    # Errors & logging
    errors: List[Dict[str, Any]]  # {stage, error, record_id, timestamp}
    warnings: List[str]
    execution_times: Dict[str, float]  # {node_name: seconds}
    
    # Final status
    status: str  # "success", "partial", "failed"
    completion_percentage: int
```

### 2.2 Node Specifications

#### Node 1: Fetch Opportunities

```python
def fetch_opportunities_node(state: WorkflowState) -> WorkflowState:
    """
    Fetch raw opportunities from all active sources
    
    Input:
    - state.source_id (optional, if None fetch all sources)
    
    Output:
    - state.raw_data populated
    - state.processed_count = number of records fetched
    - state.error_count = failed sources
    
    Errors Handled:
    - Network timeout → Log warning, skip source
    - Rate limit → Exponential backoff
    - Invalid response → Log error, skip source
    
    Performance:
    - Parallel fetching (asyncio)
    - Timeout: 30 seconds per source
    - Expected: 100-500 records in <30 seconds
    """
    pass
```

#### Node 2: Extract Fields

```python
def extract_fields_node(state: WorkflowState) -> WorkflowState:
    """
    Extract structured fields from raw data using LLM
    
    Input:
    - state.raw_data (raw HTML/JSON)
    
    Output:
    - state.extracted_opportunities (partially structured)
    
    Process:
    1. For each raw record:
       a. Prepare LLM extraction prompt
       b. Call Claude API with rate limiting
       c. Parse JSON response
       d. Validate required fields
       e. Cache response (same content → same extraction)
    
    Errors Handled:
    - LLM error → Fallback to rule-based extraction
    - Invalid JSON → Log error, skip record
    - Missing fields → Add to validation_errors
    - Rate limit → Queue for retry
    
    Performance:
    - Batch LLM calls (10 records per request)
    - Cost tracking (tokens used)
    - Timeout: 60 seconds per batch
    - Expected: 100 records in <3 minutes
    """
    pass
```

#### Node 3: Normalize Data

```python
def normalize_data_node(state: WorkflowState) -> WorkflowState:
    """
    Normalize extracted data to canonical format
    
    Input:
    - state.extracted_opportunities (unstructured)
    
    Output:
    - state.normalized_opportunities (OpportunityRecord)
    
    Normalizations:
    1. Dates: Parse various formats to ISO YYYY-MM-DD
    2. Text: Strip whitespace, remove HTML entities
    3. URLs: Validate, decode, normalize
    4. Organization names: Consistent capitalization
    5. Categories: Map to predefined list
    6. Amounts: Parse currency, convert if needed
    
    Errors Handled:
    - Invalid date → Log error, skip record
    - Invalid URL → Log warning, use as-is
    - Unmapped category → Use "other"
    
    Performance:
    - Linear processing (no parallelization needed)
    - Expected: 100 records in <10 seconds
    """
    pass
```

#### Node 4: Generate Hash

```python
def generate_hash_node(state: WorkflowState) -> WorkflowState:
    """
    Generate canonical hash for deduplication
    
    Input:
    - state.normalized_opportunities
    
    Output:
    - state.canonical_hashes = {hash: opportunity_id}
    
    Hash Algorithm:
    canonical_hash = MD5(f"{title}|{org_name}|{deadline}")
    
    Rationale:
    - Title + org + deadline = unique enough
    - MD5 is fast and sufficient for MVP
    - Deterministic (same input → same hash)
    
    Performance:
    - O(n) where n = number of opportunities
    - Expected: 500 records in <1 second
    """
    pass
```

#### Node 5: Check Duplicates

```python
def check_duplicates_node(state: WorkflowState) -> WorkflowState:
    """
    Detect duplicate opportunities
    
    Input:
    - state.canonical_hashes
    
    Output:
    - state.duplicate_ids (list of records to skip)
    
    Deduplication Strategy:
    1. Query DB for existing hashes
    2. If hash exists: mark as duplicate_of_id
    3. If hash not exists: continue
    4. Optional: ChromaDB semantic similarity check
    
    Errors Handled:
    - DB query error → Log error, continue anyway
    
    Performance:
    - Batch DB queries (500 hashes at once)
    - Expected: <5 seconds for 500 records
    
    Notes:
    - Deduplication happens BEFORE save
    - Duplicates still processed (for enrichment)
    - But not saved as new records
    """
    pass
```

#### Node 6: Classify Type

```python
def classify_type_node(state: WorkflowState) -> WorkflowState:
    """
    Classify opportunity type using LLM
    
    Input:
    - state.normalized_opportunities (title + description)
    
    Output:
    - state.classified_opportunities (with opportunity_type)
    
    Process:
    1. Prepare classification prompt:
       "Is this a [scholarship|internship|hackathon|...]?"
    2. Call Claude API
    3. Extract type + confidence score
    4. Validate against OpportunityType enum
    
    Errors Handled:
    - LLM error → Use "other"
    - Confidence < 0.5 → Mark for manual review
    - Invalid type → Log and use "other"
    
    Performance:
    - Batch calls (10 records per request)
    - Expected: 100 records in <2 minutes
    - Cost: ~100 tokens per 10 records
    """
    pass
```

#### Node 7: Save Canonical

```python
def save_canonical_node(state: WorkflowState) -> WorkflowState:
    """
    Save deduplicated opportunities to DB
    
    Input:
    - state.classified_opportunities
    - state.duplicate_ids (to skip)
    
    Output:
    - state.saved_opportunity_ids
    
    Process:
    1. For each opportunity (not duplicate):
       a. Check if hash already exists in DB
       b. If yes: mark duplicate_of_id
       c. If no: insert new record
       d. Collect saved ID
    2. Commit transaction
    3. Update source.last_successful_crawl
    
    Errors Handled:
    - DB constraint violation → Log, skip record
    - DB connection error → Retry 3x, then fail batch
    
    Performance:
    - Batch insert (100 records per transaction)
    - Expected: 500 records in <5 seconds
    
    Transactions:
    - ACID compliant
    - Rollback on critical errors
    """
    pass
```

#### Node 8: Generate Embeddings

```python
def generate_embeddings_node(state: WorkflowState) -> WorkflowState:
    """
    Generate semantic embeddings for ChromaDB
    
    Input:
    - state.saved_opportunity_ids
    - Fetch full records from DB
    
    Output:
    - ChromaDB indexed with embeddings
    
    Process:
    1. For each saved opportunity:
       a. Combine: title + description + benefits
       b. Encode with SentenceTransformers
       c. Store in ChromaDB
       d. Update opportunities.embedding_vector (optional)
    
    Performance:
    - Batch processing (all records at once)
    - Model: all-MiniLM-L6-v2 (384 dims, fast)
    - Expected: 500 records in <10 seconds
    - GPU optional (CPU acceptable for MVP)
    
    Notes:
    - Non-blocking (async if available)
    - Failure here doesn't fail pipeline
    """
    pass
```

#### Node 9: Enrich Data

```python
def enrich_data_node(state: WorkflowState) -> WorkflowState:
    """
    Add AI-generated summaries and benefits
    
    Input:
    - state.saved_opportunity_ids
    
    Output:
    - Saved enriched data to DB
    
    Enrichments:
    1. Summary: 1-2 sentence description
    2. Benefits: 3-5 key benefits extracted
    3. Why_relevant: Potential matching context
    
    Process:
    1. Fetch each opportunity from DB
    2. Prepare enrichment prompt
    3. Call Claude API
    4. Parse response (structured JSON)
    5. Update opportunities.ai_summary + key_benefits
    
    Errors Handled:
    - LLM error → Skip enrichment (non-critical)
    - DB error → Log, continue
    
    Performance:
    - Can run async (non-blocking)
    - Expected: 500 records in <10 minutes
    - Cost: ~300 tokens per record
    
    Notes:
    - Optional for MVP (nice-to-have)
    - Can be queued for background processing
    """
    pass
```

#### Node 10: Match Users

```python
def match_users_node(state: WorkflowState) -> WorkflowState:
    """
    Score opportunities against all user profiles
    
    Input:
    - state.saved_opportunity_ids
    
    Output:
    - state.user_matches (list of OpportunityUserMatch)
    
    Process:
    1. Fetch all active users from DB
    2. For each saved opportunity:
       a. For each user:
          i. Calculate relevance_score
          ii. Calculate component scores (type, elig, field, etc.)
          iii. If score > threshold (0), save match record
       b. Save top matches to opportunity_user_matches
    
    Scoring Algorithm:
    RELEVANCE = (
        0.25 * type_match +
        0.20 * eligibility_match +
        0.20 * field_match +
        0.10 * recency +
        0.10 * quality +
        0.15 * semantic_similarity
    )
    
    Performance:
    - O(n_opportunities * n_users) = O(500 * 1000) = 500K scoring ops
    - Expected: <30 seconds with vectorized operations
    - Use NumPy/Pandas for vectorization
    
    Notes:
    - Insert/update opportunity_user_matches
    - Priority_rank = dense_rank by relevance_score per user
    """
    pass
```

### 2.3 Workflow Compilation

```python
from langgraph.graph import StateGraph, END

def build_workflow() -> StateGraph:
    """Build the complete LangGraph workflow"""
    
    workflow = StateGraph(WorkflowState)
    
    # Add all nodes
    workflow.add_node("fetch_opportunities", fetch_opportunities_node)
    workflow.add_node("extract_fields", extract_fields_node)
    workflow.add_node("normalize_data", normalize_data_node)
    workflow.add_node("generate_hash", generate_hash_node)
    workflow.add_node("check_duplicates", check_duplicates_node)
    workflow.add_node("classify_type", classify_type_node)
    workflow.add_node("save_canonical", save_canonical_node)
    workflow.add_node("generate_embeddings", generate_embeddings_node)
    workflow.add_node("enrich_data", enrich_data_node)
    workflow.add_node("match_users", match_users_node)
    
    # Add edges (linear pipeline)
    workflow.add_edge("fetch_opportunities", "extract_fields")
    workflow.add_edge("extract_fields", "normalize_data")
    workflow.add_edge("normalize_data", "generate_hash")
    workflow.add_edge("generate_hash", "check_duplicates")
    workflow.add_edge("check_duplicates", "classify_type")
    workflow.add_edge("classify_type", "save_canonical")
    workflow.add_edge("save_canonical", "generate_embeddings")
    workflow.add_edge("generate_embeddings", "enrich_data")
    workflow.add_edge("enrich_data", "match_users")
    workflow.add_edge("match_users", END)
    
    # Set entry point
    workflow.set_entry_point("fetch_opportunities")
    
    return workflow.compile()
```

---

## 3. SERVICE INTERFACES

### 3.1 Discovery Service

```python
# src/eduora/discovery/orchestrator.py

class DiscoveryOrchestrator:
    """Orchestrate scraping from all sources"""
    
    async def fetch_all_sources(
        self,
        source_ids: Optional[List[int]] = None
    ) -> Dict[int, List[Dict[str, Any]]]:
        """
        Fetch from active sources (or specific sources)
        
        Args:
            source_ids: Optional list of source IDs to fetch
                       If None, fetch all active sources
        
        Returns:
            {source_id: [raw_records]}
        
        Raises:
            DiscoveryException: If critical error (no sources available)
        
        Examples:
            >>> orchestrator = DiscoveryOrchestrator()
            >>> results = await orchestrator.fetch_all_sources()
            >>> print(results[1])  # Records from source 1
        """
    
    async def fetch_source(
        self,
        source_id: int
    ) -> List[Dict[str, Any]]:
        """Fetch from specific source with error handling"""
```

### 3.2 Extraction Service

```python
# src/eduora/extraction/llm_extractor.py

class LLMExtractor:
    """Extract structured fields using Claude API"""
    
    def extract(
        self,
        raw_data: str,  # HTML or JSON
        data_type: str = "html"  # "html", "json", "text"
    ) -> Dict[str, Any]:
        """
        Extract fields from raw data
        
        Args:
            raw_data: HTML, JSON, or text content
            data_type: Type of input data
        
        Returns:
            {title, org_name, deadline, app_url, type, ...}
        
        Raises:
            ExtractionException: If extraction fails
        
        Notes:
            - Results cached (same input → same output)
            - Fallback to rule-based if LLM fails
        """
    
    def extract_batch(
        self,
        records: List[Dict[str, Any]],
        batch_size: int = 10
    ) -> List[Dict[str, Any]]:
        """Extract from multiple records efficiently"""
```

### 3.3 Ranking Service

```python
# src/eduora/ranking/ranker.py

class Ranker:
    """Score and rank opportunities for users"""
    
    def calculate_relevance_score(
        self,
        opportunity: OpportunityRecord,
        user: UserProfile
    ) -> float:
        """
        Calculate relevance score (0-100)
        
        Args:
            opportunity: Opportunity to score
            user: User profile
        
        Returns:
            Float 0-100 (higher = more relevant)
        
        Formula:
            RELEVANCE = (
                25% * type_match +
                20% * eligibility_match +
                20% * field_match +
                10% * recency +
                10% * quality +
                15% * semantic_similarity
            )
        """
    
    def get_top_opportunities_for_user(
        self,
        user: UserProfile,
        n: int = 10
    ) -> List[OpportunityRecord]:
        """Get top N opportunities for user"""
```

### 3.4 Email Service

```python
# src/eduora/delivery/email_service.py

class EmailService:
    """Send email digests to users"""
    
    async def send_digest(
        self,
        user: UserProfile,
        opportunities: List[OpportunityRecord],
        pdf_path: Optional[str] = None
    ) -> DeliveryLog:
        """
        Send digest email to user
        
        Args:
            user: Recipient user
            opportunities: List of opportunities to include
            pdf_path: Optional PDF attachment path
        
        Returns:
            DeliveryLog with status
        
        Raises:
            EmailException: If sending fails
        
        Behavior:
            - Renders HTML from template
            - Attaches PDF if provided
            - Sends via Gmail SMTP
            - Logs delivery status
            - Retries on failure (up to 3x)
        """
    
    async def handle_bounce(
        self,
        email: str,
        bounce_type: str  # "permanent", "temporary"
    ):
        """Handle bounced emails"""
```

---

## 4. CONFIGURATION SPECIFICATION

### 4.1 Environment Variables

```bash
# .env.example

# Application
ENVIRONMENT=development  # development, staging, production
DEBUG=True
LOG_LEVEL=INFO

# Database
DATABASE_URL=sqlite:///./eduora.db  # Or postgresql://...
DATABASE_BACKUP_PATH=./backups

# LLM
LLM_PROVIDER=anthropic  # anthropic, openai
CLAUDE_API_KEY=sk-ant-...
GPT_API_KEY=sk-...

# Email
GMAIL_USER=eduora@gmail.com
GMAIL_PASSWORD=app-specific-password
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587

# Logging
LOG_FILE_PATH=./logs/eduora.log
LOG_MAX_BYTES=10485760  # 10MB
LOG_BACKUP_COUNT=7

# Monitoring
DISCORD_WEBHOOK_URL=https://discordapp.com/api/webhooks/...
ALERT_EMAIL=alerts@example.com

# Scraping
SCRAPER_TIMEOUT_SECONDS=30
SCRAPER_MAX_RETRIES=3
SCRAPER_USER_AGENT=Mozilla/5.0...

# API Keys
LINKEDIN_API_KEY=...
INDEED_API_KEY=...
```

### 4.2 Configuration Management

```python
# src/eduora/config.py

from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    """Application configuration (from env vars)"""
    
    environment: str = "development"
    debug: bool = False
    log_level: str = "INFO"
    
    database_url: str
    database_backup_path: str = "./backups"
    
    llm_provider: str = "anthropic"
    claude_api_key: Optional[str] = None
    gpt_api_key: Optional[str] = None
    
    gmail_user: str
    gmail_password: str  # App-specific password
    
    discord_webhook_url: Optional[str] = None
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

# Load configuration
settings = Settings()
```

---

## 5. ERROR HANDLING SPECIFICATION

### 5.1 Custom Exceptions

```python
# src/eduora/core/exceptions.py

class EduoraException(Exception):
    """Base exception for all Eduora errors"""
    pass

class DiscoveryException(EduoraException):
    """Raised during discovery phase"""
    pass

class ExtractionException(EduoraException):
    """Raised during extraction phase"""
    pass

class ProcessingException(EduoraException):
    """Raised during processing phase"""
    pass

class RankingException(EduoraException):
    """Raised during ranking phase"""
    pass

class DeliveryException(EduoraException):
    """Raised during delivery phase"""
    pass

class DatabaseException(EduoraException):
    """Raised for database errors"""
    pass
```

### 5.2 Error Recovery Strategy

```python
# Error recovery per node

def node_with_error_handling(state: WorkflowState) -> WorkflowState:
    """Template for nodes with error handling"""
    try:
        # Execute node logic
        result = execute_node_logic()
        return update_state(state, result)
    
    except NetworkError as e:
        # Network errors: retry with backoff
        state["errors"].append({
            "stage": "node_name",
            "error_type": "network",
            "message": str(e),
            "retry_count": state.get("retry_count", 0) + 1
        })
        
        if state["retry_count"] < 3:
            await asyncio.sleep(2 ** state["retry_count"])
            return node_with_error_handling(state)
        else:
            state["status"] = "failed"
            return state
    
    except ValidationError as e:
        # Validation errors: log and skip
        state["errors"].append({
            "stage": "node_name",
            "error_type": "validation",
            "message": str(e)
        })
        state["error_count"] += 1
        return state
    
    except Exception as e:
        # Unexpected errors: alert and fail
        state["errors"].append({
            "stage": "node_name",
            "error_type": "unexpected",
            "message": str(e),
            "traceback": traceback.format_exc()
        })
        alert_error(e)  # Send Discord alert
        state["status"] = "failed"
        return state
```

---

## 6. TESTING SPECIFICATIONS

### 6.1 Unit Test Templates

```python
# tests/unit/test_extraction.py

import pytest
from eduora.extraction.llm_extractor import LLMExtractor

class TestLLMExtractor:
    
    @pytest.fixture
    def extractor(self):
        return LLMExtractor()
    
    def test_extract_valid_html(self, extractor):
        """Extract fields from valid HTML"""
        html = "<h1>Google Summer of Code</h1>..."
        result = extractor.extract(html, data_type="html")
        
        assert result["title"] == "Google Summer of Code"
        assert result["opportunity_type"] == "internship"
        assert result["application_url"] is not None
    
    def test_extract_missing_fields(self, extractor):
        """Handle HTML with missing fields"""
        html = "<h1>No details here</h1>"
        result = extractor.extract(html, data_type="html")
        
        # Should return partial data with warnings
        assert "title" in result or "warnings" in result
    
    def test_extract_batch(self, extractor):
        """Batch extraction is efficient"""
        records = [{"content": "..."} for _ in range(10)]
        results = extractor.extract_batch(records, batch_size=10)
        
        assert len(results) == 10
        # Should be faster than serial extraction
```

### 6.2 Integration Test Templates

```python
# tests/integration/test_pipeline.py

@pytest.mark.asyncio
async def test_full_pipeline():
    """Full pipeline: discover → extract → rank → deliver"""
    
    # Setup
    db = setup_test_database()
    workflow = build_workflow()
    
    # Execute
    initial_state = {
        "raw_data": SAMPLE_DATA,
        "source_id": 1,
        "errors": []
    }
    final_state = workflow.invoke(initial_state)
    
    # Verify
    assert final_state["status"] == "success"
    assert final_state["error_count"] == 0
    assert len(final_state["saved_opportunity_ids"]) > 0
    assert len(final_state["user_matches"]) > 0
    
    # Cleanup
    cleanup_test_database(db)
```

---

## 7. PERFORMANCE TARGETS

### 7.1 Per-Node Targets

| Node | Input | Duration | Notes |
|------|-------|----------|-------|
| fetch_opportunities | 15 sources | <30s | Parallel HTTP calls |
| extract_fields | 500 records | <3 min | Batch LLM calls (10/batch) |
| normalize_data | 500 records | <10s | Linear processing |
| generate_hash | 500 records | <1s | MD5 hashing |
| check_duplicates | 500 hashes | <5s | Batch DB query |
| classify_type | 500 records | <2 min | Batch LLM calls |
| save_canonical | 500 records | <5s | Batch insert |
| generate_embeddings | 500 records | <10s | Batch model inference |
| enrich_data | 500 records | <10 min | Async (non-blocking) |
| match_users | 500×1000 | <30s | Vectorized scoring |

**Total Pipeline Duration**: ~30 minutes (end-to-end)

### 7.2 Resource Targets

| Metric | Target | Notes |
|--------|--------|-------|
| Memory | <1 GB | MVP on single machine |
| CPU | <50% | Single core acceptable |
| Disk | <100 MB | SQLite database |
| Network | 50 Mbps | For parallel scraping |
| LLM Cost | <$1/day | ~1000 tokens/opportunity |

---

## 8. DEPLOYMENT SPECIFICATION

### 8.1 Environment Setup

```bash
# Development
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements-dev.txt
pytest  # Run tests

# Staging/Production
pip install -r requirements.txt
python -m eduora.main
```

### 8.2 GitHub Actions Workflow

```yaml
name: Weekly Discovery Pipeline

on:
  schedule:
    - cron: '0 2 * * 1'  # Monday 2 AM UTC

jobs:
  pipeline:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: '3.12'
      - run: pip install -r requirements.txt
      - run: python -m eduora.main
      - name: Alert on failure
        if: failure()
        run: |
          curl -X POST ${{ secrets.DISCORD_WEBHOOK }} \
            -d '{"content": "Eduora pipeline failed"}'
```

---

**End of Technical Specifications**

This document provides detailed interfaces for all components. Use these specifications as the contract during implementation.

