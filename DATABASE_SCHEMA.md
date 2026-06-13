# Eduora AI - Database Schema & ER Diagram

**Document Version:** 1.0  
**Date:** June 13, 2026

---

## 1. DATABASE ENTITY RELATIONSHIP DIAGRAM

```
┌──────────────────┐
│    sources       │
├──────────────────┤
│ id (PK)          │
│ name             │
│ url              │
│ category         │
│ frequency        │
│ is_active        │
│ last_crawled_at  │
└──────────────────┘
        │
        ├──────────────────────────┐
        │                          │
┌───────▼────────────────┐  ┌─────▼──────────────────┐
│ raw_opportunities      │  │ opportunities (Canonical)
├────────────────────────┤  ├────────────────────────┤
│ id (PK)                │  │ id (PK)                │
│ source_id (FK)         │  │ source_id (FK)         │
│ raw_data (JSON)        │  │ title                  │
│ url                    │  │ description            │
│ extracted_at           │  │ opportunity_type       │
│ expires_at (TTL)       │  │ organization_name      │
└────────────────────────┘  │ application_deadline   │
                            │ application_url        │
                            │ canonical_hash (UNQ)   │
                            │ embedding_vector       │
                            │ is_duplicate           │
                            │ duplicate_of_id (FK)   │
                            │ created_at             │
                            │ updated_at             │
                            └────────────────────────┘
                                    │
                    ┌───────────────┴───────────────┐
                    │                               │
        ┌───────────▼────────────────┐  ┌──────────▼──────────────────┐
        │ opportunity_user_matches   │  │ users                       │
        ├────────────────────────────┤  ├─────────────────────────────┤
        │ id (PK)                    │  │ id (PK)                     │
        │ opportunity_id (FK)        │  │ email (UNQ)                 │
        │ user_id (FK)               │  │ password_hash               │
        │ relevance_score            │  │ full_name                   │
        │ type_match_score           │  │ education_level             │
        │ eligibility_match_score    │  │ field_of_study (JSONB)     │
        │ priority_rank              │  │ skills (JSONB)              │
        │ sent_in_digest_at          │  │ notification_frequency      │
        │ user_clicked_at            │  │ preferred_opportunity_types │
        │ user_applied_at            │  │ created_at                  │
        │ created_at                 │  │ updated_at                  │
        └────────────────────────────┘  └─────────────────────────────┘
                    │
        ┌───────────┘
        │
        ├──────────────────────────────────────┐
        │                                       │
        ▼                                       │
┌──────────────────────────┐                  │
│ delivery_logs            │                  │
├──────────────────────────┤                  │
│ id (PK)                  │                  │
│ user_id (FK) ────────────┼──────────────────┘
│ recipient_email          │
│ status                   │
│ sent_at                  │
│ opened_at                │
│ clicked_at               │
│ bounce_type              │
└──────────────────────────┘

┌──────────────────────────┐
│ system_logs              │
├──────────────────────────┤
│ id (PK)                  │
│ log_level                │
│ component                │
│ message                  │
│ error_details            │
│ created_at               │
└──────────────────────────┘
```

---

## 2. TABLE DEFINITIONS (SQL)

### 2.1 Sources Table

```sql
CREATE TABLE sources (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    description TEXT,
    source_type TEXT NOT NULL CHECK(source_type IN ('website', 'api', 'rss', 'csv')),
    url TEXT UNIQUE,
    category TEXT NOT NULL,
    region TEXT DEFAULT 'ZA',
    frequency TEXT DEFAULT 'weekly' CHECK(frequency IN ('hourly', 'daily', 'weekly', 'monthly')),
    is_active BOOLEAN DEFAULT TRUE,
    priority INTEGER DEFAULT 5,  -- 1 (high) to 10 (low) for scheduling
    
    -- Tracking
    last_crawled_at TIMESTAMP,
    last_successful_crawl TIMESTAMP,
    last_error TEXT,
    error_count INTEGER DEFAULT 0,
    success_count INTEGER DEFAULT 0,
    consecutive_failures INTEGER DEFAULT 0,
    
    -- Configuration (JSON)
    scraper_config TEXT,  -- JSON with selectors, timeout, rate_limit
    
    -- Audit
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE UNIQUE INDEX idx_sources_name ON sources(name);
CREATE INDEX idx_sources_active ON sources(is_active);
CREATE INDEX idx_sources_category ON sources(category);
CREATE INDEX idx_sources_last_crawled ON sources(last_crawled_at);
```

### 2.2 Raw Opportunities Table (Volatile)

```sql
CREATE TABLE raw_opportunities (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    source_id INTEGER NOT NULL,
    
    -- Raw data
    raw_data TEXT NOT NULL,  -- JSON blob
    url TEXT UNIQUE,
    title TEXT,
    
    -- Lifecycle
    extracted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    expires_at TIMESTAMP,  -- Automatically delete after 24 hours
    
    -- Tracking
    extraction_attempt_count INTEGER DEFAULT 0,
    last_extraction_attempt TIMESTAMP,
    extraction_status TEXT DEFAULT 'pending',  -- 'pending', 'success', 'failed'
    extraction_error TEXT,
    
    FOREIGN KEY (source_id) REFERENCES sources(id),
    CONSTRAINT fk_source_exists CHECK (source_id > 0)
);

CREATE INDEX idx_raw_extracted_at ON raw_opportunities(extracted_at);
CREATE INDEX idx_raw_expires_at ON raw_opportunities(expires_at);
CREATE INDEX idx_raw_source_id ON raw_opportunities(source_id);
CREATE INDEX idx_raw_extraction_status ON raw_opportunities(extraction_status);
```

### 2.3 Canonical Opportunities Table

```sql
CREATE TABLE opportunities (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    
    -- CORE FIELDS (required)
    title TEXT NOT NULL,
    description TEXT,
    opportunity_type TEXT NOT NULL CHECK(opportunity_type IN (
        'scholarship', 'fellowship', 'internship', 'graduate_programme',
        'science_fair', 'hackathon', 'startup_competition', 'innovation_challenge',
        'grant', 'research_opportunity', 'holiday_job'
    )),
    category TEXT,
    
    -- DATES
    posted_date DATE,
    application_deadline DATE NOT NULL,
    start_date DATE,
    end_date DATE,
    
    -- ORGANIZATION
    organization_name TEXT NOT NULL,
    organization_url TEXT,
    organization_type TEXT CHECK(organization_type IN (
        'university', 'company', 'ngo', 'government', 'foundation', 'startup', 'other'
    )),
    
    -- ELIGIBILITY (JSON)
    eligibility_criteria TEXT,  -- JSON
    target_demographics TEXT,  -- JSON
    geographic_scope TEXT,  -- 'local', 'national', 'continental', 'global'
    
    -- COMPENSATION
    stipend_amount REAL,
    stipend_currency TEXT,
    value_description TEXT,
    
    -- APPLICATION
    application_url TEXT NOT NULL,
    application_method TEXT,
    required_documents TEXT,  -- JSON array
    
    -- SOURCE TRACKING
    source_url TEXT UNIQUE NOT NULL,
    source_id INTEGER,
    original_data TEXT,  -- JSON of original parsed structure
    
    -- DEDUPLICATION
    canonical_hash TEXT UNIQUE NOT NULL,  -- MD5(normalized_title + org + deadline)
    embedding_vector BLOB,  -- ChromaDB embedding (optional MVP)
    
    -- CLASSIFICATION
    confidence_scores TEXT,  -- JSON: {type_confidence, category_confidence}
    
    -- STATUS
    is_active BOOLEAN DEFAULT TRUE,
    is_duplicate BOOLEAN DEFAULT FALSE,
    duplicate_of_id INTEGER,
    data_quality_score REAL DEFAULT 0.5 CHECK(data_quality_score BETWEEN 0 AND 1),
    
    -- AI ENRICHMENT
    ai_summary TEXT,  -- LLM-generated summary
    key_benefits TEXT,  -- JSON array
    why_relevant TEXT,  -- Why this opportunity matters
    
    -- AUDIT
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_verified_at TIMESTAMP,
    
    FOREIGN KEY (source_id) REFERENCES sources(id),
    FOREIGN KEY (duplicate_of_id) REFERENCES opportunities(id),
    CONSTRAINT fk_application_deadline CHECK (application_deadline >= DATE('now'))
);

-- Indexes for query optimization
CREATE INDEX idx_opportunities_deadline ON opportunities(application_deadline);
CREATE INDEX idx_opportunities_type ON opportunities(opportunity_type);
CREATE INDEX idx_opportunities_status ON opportunities(is_active, is_duplicate);
CREATE INDEX idx_opportunities_source ON opportunities(source_id);
CREATE INDEX idx_opportunities_org ON opportunities(organization_name);
CREATE INDEX idx_opportunities_created ON opportunities(created_at DESC);
CREATE INDEX idx_opportunities_quality ON opportunities(data_quality_score DESC);
CREATE UNIQUE INDEX idx_opportunities_hash ON opportunities(canonical_hash);
```

### 2.4 Users Table

```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    
    -- AUTHENTICATION
    email TEXT NOT NULL UNIQUE,
    password_hash TEXT,  -- NULL if social login only
    is_verified BOOLEAN DEFAULT FALSE,
    verification_token TEXT,
    verification_token_expires_at TIMESTAMP,
    
    -- PROFILE
    full_name TEXT,
    profile_picture_url TEXT,
    bio TEXT,
    
    -- PREFERENCES
    notification_frequency TEXT DEFAULT 'weekly' CHECK(notification_frequency IN ('daily', 'weekly', 'bi-weekly', 'monthly', 'never')),
    notification_enabled BOOLEAN DEFAULT TRUE,
    preferred_opportunity_types TEXT,  -- JSON array
    preferred_categories TEXT,  -- JSON array
    
    -- PROFILE FOR MATCHING
    education_level TEXT CHECK(education_level IN ('high_school', 'undergraduate', 'postgraduate', 'professional', 'other')),
    field_of_study TEXT,  -- JSON array
    skills TEXT,  -- JSON array
    experience_level TEXT CHECK(experience_level IN ('beginner', 'intermediate', 'advanced')),
    location_preference TEXT DEFAULT 'ZA',  -- Country code
    
    -- MATCHING PREFERENCES
    min_stipend REAL,  -- Only show opportunities with stipend >= this
    max_application_time_minutes INTEGER DEFAULT 30,
    preferred_organization_types TEXT,  -- JSON array
    
    -- CONSENT
    gdpr_consent BOOLEAN DEFAULT FALSE,
    marketing_consent BOOLEAN DEFAULT FALSE,
    unsubscribed_at TIMESTAMP,  -- When user opted out
    
    -- STATUS
    is_active BOOLEAN DEFAULT TRUE,
    is_banned BOOLEAN DEFAULT FALSE,
    ban_reason TEXT,
    last_login_at TIMESTAMP,
    last_digest_sent_at TIMESTAMP,
    
    -- AUDIT
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE UNIQUE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_active ON users(is_active);
CREATE INDEX idx_users_verified ON users(is_verified);
CREATE INDEX idx_users_notification_enabled ON users(notification_enabled);
CREATE INDEX idx_users_education_level ON users(education_level);
```

### 2.5 Opportunity-User Matches Table

```sql
CREATE TABLE opportunity_user_matches (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    
    opportunity_id INTEGER NOT NULL,
    user_id INTEGER NOT NULL,
    
    -- MATCHING METRICS (0-100)
    relevance_score REAL NOT NULL CHECK(relevance_score BETWEEN 0 AND 100),
    type_match_score REAL CHECK(type_match_score BETWEEN 0 AND 1),
    eligibility_match_score REAL CHECK(eligibility_match_score BETWEEN 0 AND 1),
    field_match_score REAL CHECK(field_match_score BETWEEN 0 AND 1),
    semantic_similarity_score REAL CHECK(semantic_similarity_score BETWEEN 0 AND 1),
    
    -- RANKING
    priority_rank INTEGER,  -- 1 = highest priority for this user
    
    -- ENGAGEMENT TRACKING
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    sent_in_digest_at TIMESTAMP,  -- When was it included in an email?
    user_clicked_at TIMESTAMP,  -- When did user click the apply link?
    user_applied_at TIMESTAMP,  -- Approximate (tracked via email open)
    
    -- FEEDBACK
    user_feedback TEXT,  -- JSON: {is_relevant: true/false, reason: '...'}
    
    FOREIGN KEY (opportunity_id) REFERENCES opportunities(id) ON DELETE CASCADE,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    UNIQUE(opportunity_id, user_id)
);

CREATE INDEX idx_matches_user ON opportunity_user_matches(user_id);
CREATE INDEX idx_matches_opportunity ON opportunity_user_matches(opportunity_id);
CREATE INDEX idx_matches_relevance ON opportunity_user_matches(user_id, relevance_score DESC);
CREATE INDEX idx_matches_sent_at ON opportunity_user_matches(sent_in_digest_at);
```

### 2.6 Delivery Logs Table

```sql
CREATE TABLE delivery_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    
    user_id INTEGER NOT NULL,
    digest_id TEXT UNIQUE,  -- UUID for batch digest
    
    -- EMAIL DETAILS
    recipient_email TEXT NOT NULL,
    subject TEXT,
    opportunity_count INTEGER,
    
    -- ATTACHMENT
    pdf_filename TEXT,
    pdf_size_bytes INTEGER,
    
    -- STATUS TRACKING
    status TEXT DEFAULT 'pending' CHECK(status IN ('pending', 'sent', 'failed', 'bounced', 'complained')),
    sent_at TIMESTAMP,
    error_message TEXT,
    retry_count INTEGER DEFAULT 0,
    last_retry_at TIMESTAMP,
    max_retries INTEGER DEFAULT 4,
    
    -- BOUNCE HANDLING
    bounce_type TEXT CHECK(bounce_type IN ('permanent', 'temporary', 'complaint')),
    bounce_feedback TEXT,
    
    -- ENGAGEMENT TRACKING
    opened_at TIMESTAMP,
    first_click_at TIMESTAMP,
    click_count INTEGER DEFAULT 0,
    
    -- AUDIT
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    FOREIGN KEY (user_id) REFERENCES users(id)
);

CREATE INDEX idx_delivery_logs_user ON delivery_logs(user_id);
CREATE INDEX idx_delivery_logs_status ON delivery_logs(status);
CREATE INDEX idx_delivery_logs_sent_at ON delivery_logs(sent_at DESC);
CREATE INDEX idx_delivery_logs_email ON delivery_logs(recipient_email);
```

### 2.7 System Logs Table

```sql
CREATE TABLE system_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    
    log_level TEXT NOT NULL CHECK(log_level IN ('DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL')),
    component TEXT NOT NULL,  -- e.g., 'discovery', 'extraction', 'delivery'
    message TEXT NOT NULL,
    error_details TEXT,
    
    -- CONTEXT
    execution_time_ms INTEGER,
    record_count INTEGER,
    batch_id TEXT,  -- UUID for related logs
    
    -- METADATA
    context_json TEXT,  -- JSON: {source_id, user_id, etc.}
    
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_system_logs_level ON system_logs(log_level);
CREATE INDEX idx_system_logs_component ON system_logs(component);
CREATE INDEX idx_system_logs_created_at ON system_logs(created_at DESC);
CREATE INDEX idx_system_logs_batch_id ON system_logs(batch_id);
```

---

## 3. DATABASE VIEWS (For Common Queries)

### 3.1 Active Opportunities View

```sql
CREATE VIEW v_active_opportunities AS
SELECT
    o.id,
    o.title,
    o.opportunity_type,
    o.organization_name,
    o.application_deadline,
    o.stipend_amount,
    o.source_id,
    s.name AS source_name,
    CASE
        WHEN o.application_deadline < DATE('now') THEN 'expired'
        WHEN o.application_deadline <= DATE('now', '+7 days') THEN 'urgent'
        ELSE 'active'
    END AS status,
    o.data_quality_score,
    o.created_at
FROM opportunities o
LEFT JOIN sources s ON o.source_id = s.id
WHERE
    o.is_active = TRUE
    AND o.is_duplicate = FALSE
    AND o.application_deadline >= DATE('now')
ORDER BY o.application_deadline ASC;
```

### 3.2 User Recommendation View

```sql
CREATE VIEW v_user_recommendations AS
SELECT
    u.id AS user_id,
    u.email,
    COUNT(DISTINCT m.opportunity_id) AS matching_opportunities_count,
    AVG(m.relevance_score) AS avg_relevance_score,
    MAX(m.relevance_score) AS highest_relevance_score
FROM users u
LEFT JOIN opportunity_user_matches m ON u.id = m.user_id
WHERE
    u.is_active = TRUE
    AND u.notification_enabled = TRUE
    AND u.unsubscribed_at IS NULL
GROUP BY u.id
ORDER BY avg_relevance_score DESC;
```

### 3.3 Delivery Status View

```sql
CREATE VIEW v_delivery_status AS
SELECT
    user_id,
    COUNT(*) AS total_deliveries,
    SUM(CASE WHEN status = 'sent' THEN 1 ELSE 0 END) AS sent,
    SUM(CASE WHEN status = 'failed' THEN 1 ELSE 0 END) AS failed,
    SUM(CASE WHEN status = 'bounced' THEN 1 ELSE 0 END) AS bounced,
    SUM(CASE WHEN opened_at IS NOT NULL THEN 1 ELSE 0 END) AS opened,
    ROUND(100.0 * SUM(CASE WHEN opened_at IS NOT NULL THEN 1 ELSE 0 END) / COUNT(*), 2) AS open_rate
FROM delivery_logs
WHERE created_at >= DATE('now', '-30 days')
GROUP BY user_id;
```

---

## 4. MIGRATION STRATEGY

### 4.1 Migration Files Structure

```
data/migrations/
├── V001_init_schema.sql         -- Initial schema
├── V002_add_ai_fields.sql       -- Add AI enrichment fields
├── V003_add_indexes.sql         -- Performance indexes
├── V004_add_views.sql           -- Create views
└── V005_archive_old_records.sql -- Archive opportunities >6 months old
```

### 4.2 Migration Execution

```python
# Pseudocode: manage migrations
def run_migrations(db_path):
    executed = get_executed_migrations(db_path)
    pending = get_pending_migrations('data/migrations/')
    
    for migration in sorted(pending):
        if migration not in executed:
            execute_migration(db_path, migration)
            record_migration(db_path, migration)
```

---

## 5. DATA BACKUP & ARCHIVAL

### 5.1 Backup Strategy

```
Daily backups (local):
- Time: 2 AM (UTC+2)
- Retention: 7 days
- Size: ~10 MB (MVP)

Weekly backups (S3):
- Time: Sunday 2 AM
- Retention: 4 weeks
- Compressed

Monthly snapshots:
- Full export to CSV
- Retention: 12 months
```

### 5.2 Archival Strategy

```sql
-- Archive opportunities older than 6 months
INSERT INTO opportunities_archive
SELECT * FROM opportunities
WHERE created_at < DATE('now', '-180 days');

DELETE FROM opportunities
WHERE id IN (SELECT id FROM opportunities_archive);
```

---

## 6. DATA QUALITY METRICS

### 6.1 Quality Score Calculation

```python
def calculate_quality_score(opportunity):
    scores = {
        'completeness': completeness_score(opportunity),  # 0-1
        'accuracy': accuracy_score(opportunity),          # 0-1
        'freshness': freshness_score(opportunity),        # 0-1
    }
    
    # Weighted average
    quality = (
        scores['completeness'] * 0.40 +
        scores['accuracy'] * 0.35 +
        scores['freshness'] * 0.25
    )
    
    return round(quality, 2)

def completeness_score(opp):
    """% of required fields populated"""
    required = ['title', 'org_name', 'deadline', 'app_url', 'type']
    populated = sum(1 for f in required if getattr(opp, f))
    return populated / len(required)

def accuracy_score(opp):
    """Is data correct & actionable?"""
    checks = [
        deadline_is_future(opp),
        url_is_valid(opp.application_url),
        org_name_valid(opp.organization_name),
    ]
    return sum(checks) / len(checks)

def freshness_score(opp):
    """How recent is the opportunity?"""
    days_old = (datetime.now() - opp.posted_date).days
    if days_old < 7: return 1.0
    elif days_old < 30: return 0.8
    elif days_old < 90: return 0.5
    else: return 0.0
```

---

## 7. PERFORMANCE CONSIDERATIONS

### 7.1 Query Optimization

```sql
-- Good (indexed)
SELECT * FROM opportunities
WHERE is_active = TRUE
  AND is_duplicate = FALSE
  AND application_deadline >= DATE('now')
ORDER BY application_deadline ASC;

-- Bad (full table scan)
SELECT * FROM opportunities
WHERE data_quality_score > 0.5;
-- Add index: CREATE INDEX idx_opportunities_quality ON opportunities(data_quality_score);
```

### 7.2 Expected Database Size (MVP)

```
Assumptions:
- 1000 users
- 500 opportunities
- 2-3 emails per user per week

Raw opportunities: ~50 MB (raw_data is JSON)
  - TTL: 24 hours, auto-deleted

Canonical opportunities: ~5 MB
  - 500 records * 10 KB average

Matches: ~2 MB
  - 1000 users * 500 opportunities / 250 avg relevance

Delivery logs: ~3 MB
  - 1000 users * 52 weeks * 2 emails / year

Total: ~60 MB (comfortable for SQLite)

Scaling considerations:
- PostgreSQL when >100K records
- Partitioning by date when >1M records
- Archive old records monthly
```

---

## 8. DATABASE SECURITY

### 8.1 Access Control

```
For MVP:
- Single SQLite file with restricted file permissions
- No public access (runs locally via GitHub Actions)

For Production:
- PostgreSQL with SSL/TLS
- Role-based access (app user, admin user, read-only user)
- Encrypted passwords (bcrypt)
- Audit logging for all writes
```

### 8.2 Data Protection

```
Personally Identifiable Information (PII):
- User emails: hashed for matching, stored plaintext for delivery
- User password: bcrypt(password)
- User profile: no sensitive data stored

Compliance:
- GDPR: Right to deletion (user can request data deletion)
- POPIA: Data retention policy (delete after 12 months inactivity)
- Encryption at rest (future: AES-256)
```

