# Eduora AI - Implementation Roadmap & Development Plan

**Document Version:** 1.0  
**Date:** June 13, 2026  
**Target Launch:** 12 weeks (3 months)

---

## 1. PROJECT TIMELINE OVERVIEW

```
PHASE 1: FOUNDATION          | PHASE 2: INTELLIGENCE       | PHASE 3: DELIVERY
(Weeks 1-4)                  | (Weeks 5-8)                 | (Weeks 9-12)
                             |                             |
Week 1: Setup                | Week 5: LangGraph          | Week 9: Reporting
Week 2: Database             | Week 6: Ranking            | Week 10: Email
Week 3: Discovery            | Week 7: Enrichment         | Week 11: Scheduling
Week 4: Extraction           | Week 8: Integration        | Week 12: Testing & Launch

MVP Ready for Beta: End of Week 12
```

---

## 2. PHASE 1: FOUNDATION (Weeks 1-4)

### 2.1 Week 1: Project Infrastructure

**Objective**: Set up development environment, CI/CD, and foundational tooling

**Deliverables**:
- [ ] GitHub repository initialized with proper structure
- [ ] `.env.example` template
- [ ] `pyproject.toml` with all dependencies
- [ ] Virtual environment setup guide
- [ ] GitHub Actions workflow templates (dry-run)
- [ ] Logging configuration (rotating file handler)
- [ ] `.gitignore` configured
- [ ] Basic pytest setup
- [ ] Pre-commit hooks (black, flake8, mypy)

**Key Files to Create**:
```
eduora_ai/
├── README.md
├── SETUP_GUIDE.md
├── pyproject.toml
├── requirements.txt
├── requirements-dev.txt
├── .env.example
├── .gitignore
├── .pre-commit-config.yaml
│
└── src/eduora/
    ├── __init__.py
    ├── config.py              # Configuration management
    └── utils/logging.py       # Structured logging setup
```

**Dependencies**:
```
# Core
python-dotenv==1.0.0
pydantic==2.0.0
typing-extensions==4.7.0

# Development
pytest==7.4.0
pytest-cov==4.1.0
black==23.7.0
flake8==6.0.0
mypy==1.4.0
pytest-asyncio==0.21.0
```

**Completion Criteria**:
- Repository is cloneable and setup works
- `pytest` discovers all test directories
- Code formatting and linting passes
- Logging outputs to file

---

### 2.2 Week 2: Database Layer

**Objective**: Design and implement SQLite schema with migration system

**Deliverables**:
- [ ] SQLite schema design complete (all tables)
- [ ] Migration system (V001, V002, V003)
- [ ] Database models (SQLAlchemy ORM or raw SQL)
- [ ] Repository classes (opinionated data access layer)
- [ ] Database seeding scripts
- [ ] Backup/restore utilities
- [ ] Database tests (fixtures)

**Key Files to Create**:
```
src/eduora/
├── core/
│   ├── types.py              # Pydantic models (OpportunityRecord, UserProfile)
│   ├── enums.py              # OpportunityType, EducationLevel, etc.
│   └── exceptions.py         # Custom exceptions
│
├── persistence/
│   ├── database.py           # SQLite connection & management
│   ├── models.py             # ORM models (if using SQLAlchemy)
│   ├── migrations/
│   │   ├── V001_init_schema.sql
│   │   ├── V002_add_indexes.sql
│   │   └── V003_add_views.sql
│   └── repositories/
│       ├── base_repo.py      # Abstract base repository
│       ├── opportunity_repo.py
│       ├── user_repo.py
│       └── source_repo.py
│
data/
└── migrations/
    └── (migration files)

tests/
└── fixtures/
    ├── sample_opportunities.json
    └── conftest.py
```

**Completion Criteria**:
- Database schema passes `sqlite3` validation
- All tables create without errors
- Repositories can CRUD all entity types
- Tests achieve 80%+ coverage

---

### 2.3 Week 3: Discovery Module

**Objective**: Build scraper infrastructure and fetch from initial sources

**Deliverables**:
- [ ] Source registry (JSON format)
- [ ] Base scraper class (abstract)
- [ ] Website scraper (Scrapy)
- [ ] API scraper
- [ ] RSS/Feed scraper
- [ ] 5-10 initial sources configured
- [ ] Error handling & retry logic
- [ ] Rate limiting
- [ ] Source health tracking

**Key Files to Create**:
```
src/eduora/discovery/
├── registry.py              # Load/manage sources_registry.json
├── orchestrator.py          # Parallel scraper execution
├── scrapers/
│   ├── base_scraper.py      # Abstract base
│   ├── website_scraper.py   # Scrapy-based
│   ├── api_scraper.py       # REST API
│   └── rss_scraper.py       # RSS/Atom feeds
│
data/sources/
└── sources_registry.json    # Source definitions
```

**Initial Sources (Phase 1)**:
```
Scholarships:
1. UCT Scholarships (website scraper)
2. Wits Scholarships (website scraper)
3. Stellenbosch Scholarships (website scraper)
4. Gov grants portal (API)

Internships:
5. LinkedIn Jobs API (API)
6. Indeed South Africa (website scraper)

Hackathons:
7. Devpost (RSS feed)
8. MLH.io (website scraper)

Competitions:
9. Hacker Earth (API)
10. Innovation Exchange ZA (website scraper)
```

**Completion Criteria**:
- All 10 sources return data successfully
- Error handling doesn't crash pipeline
- Rate limiting respected
- Raw data stored to `raw_opportunities` table

---

### 2.4 Week 4: Extraction Module

**Objective**: Extract structured fields from raw data

**Deliverables**:
- [ ] LLM extraction service (Claude API)
- [ ] HTML parser
- [ ] JSON parser
- [ ] Field validation
- [ ] Extraction error handling
- [ ] Caching of extraction prompts
- [ ] Fallback to rule-based extraction

**Key Files to Create**:
```
src/eduora/extraction/
├── llm_extractor.py         # Claude API calls
├── parser.py                # HTML/JSON parsing
├── validators.py            # Field validation rules
└── prompts/
    └── extraction_prompt.txt # LLM prompt template

tests/unit/
└── test_extraction.py
```

**LLM Extraction Strategy**:
```python
# Example extraction prompt
"""
Extract the following fields from this opportunity:
- title
- organization_name
- application_deadline (ISO format YYYY-MM-DD)
- opportunity_type (one of: scholarship, internship, etc.)
- eligibility_criteria (JSON)
- application_url
- stipend_amount (if available)

Return as JSON.

Raw data:
{raw_html}
"""
```

**Completion Criteria**:
- 80%+ fields extracted correctly
- Extraction costs tracked
- Fallback extraction works for failures
- Validated output matches OpportunityRecord schema

---

## 3. PHASE 2: INTELLIGENCE (Weeks 5-8)

### 3.1 Week 5: LangGraph Pipeline

**Objective**: Build the orchestration DAG for the entire workflow

**Deliverables**:
- [ ] LangGraph StateGraph setup
- [ ] Node implementations (all 10 nodes)
- [ ] Conditional routing
- [ ] Error handling per node
- [ ] Batch processing logic
- [ ] State persistence

**Key Files to Create**:
```
src/eduora/processing/
├── langgraph_workflow.py    # Main workflow DAG
├── normalizer.py            # Node: normalize data
├── deduplicator.py          # Node: check duplicates
├── classifier.py            # Node: classify type
├── enricher.py              # Node: enrich data
│
tests/integration/
└── test_pipeline.py
```

**LangGraph DAG Structure**:
```python
from langgraph.graph import StateGraph

workflow = StateGraph(WorkflowState)

# Add nodes
workflow.add_node("fetch_opportunities", fetch_opportunities_node)
workflow.add_node("extract_fields", extract_fields_node)
workflow.add_node("normalize_data", normalize_data_node)
# ... 10 nodes total

# Add edges
workflow.add_edge("fetch_opportunities", "extract_fields")
workflow.add_edge("extract_fields", "normalize_data")
# ... remaining edges

# Compile
graph = workflow.compile()
```

**Completion Criteria**:
- All 10 nodes execute in sequence
- State flows correctly through pipeline
- Error handling works without crashing
- Integration tests pass

---

### 3.2 Week 6: Ranking & Matching

**Objective**: Score and rank opportunities for users

**Deliverables**:
- [ ] Scoring algorithm implementation
- [ ] User profile management
- [ ] Opportunity-user matching logic
- [ ] Relevance score calculation
- [ ] Top-N selection algorithm
- [ ] Diversity filter

**Key Files to Create**:
```
src/eduora/ranking/
├── scorer.py                # Scoring logic
├── ranker.py                # Ranking logic
├── matcher.py               # User matching
├── profiles.py              # User profiles
│
tests/unit/
└── test_ranking.py
```

**Scoring Formula**:
```python
# Implemented in scorer.py
RELEVANCE_SCORE = (
    W_TYPE * type_match +
    W_ELIG * eligibility_match +
    W_FIELDS * field_match +
    W_RECENCY * recency_boost +
    W_QUALITY * quality_score
)
```

**Completion Criteria**:
- Scores calculated for 100% of matches
- Top-10 opportunities per user identified
- Scores stored to DB
- Unit tests validate scoring logic

---

### 3.3 Week 7: Enrichment & Summaries

**Objective**: Add AI-generated summaries and benefits

**Deliverables**:
- [ ] LLM summarization service
- [ ] Key benefits extraction
- [ ] Relevance explanations
- [ ] Async enrichment (non-blocking)
- [ ] Caching of summaries
- [ ] Enrichment error handling

**Key Files to Create**:
```
src/eduora/intelligence/
├── llm_service.py           # LLM integration (Claude, GPT)
├── summarizer.py            # Summary generation
├── relevance_engine.py      # Why-is-this-relevant
│
tests/unit/
└── test_summarizer.py
```

**Example Enrichment**:
```
Input:
{
  title: "Google Summer of Code 2024",
  description: "Join Google's summer internship program...",
  organization: "Google",
  stipend: 6000
}

Output:
{
  summary: "3-month paid internship with Google working on open-source projects. Covers accommodation and meals.",
  benefits: [
    "Competitive stipend (6000/month)",
    "Mentorship from Google engineers",
    "Global community of developers",
    "Resume boost"
  ],
  why_relevant: "Matches your interest in software development and international experience"
}
```

**Completion Criteria**:
- Summaries generated for all opportunities
- Benefits extracted automatically
- Quality reviewed manually (10-20 samples)
- Performance acceptable (<5 min for 500 opps)

---

### 3.4 Week 8: Integration Testing

**Objective**: Full end-to-end testing of Phase 1-2 components

**Deliverables**:
- [ ] Integration tests (discovery → enrichment)
- [ ] Database integrity tests
- [ ] Performance benchmarks
- [ ] Load testing (1000 opportunities)
- [ ] Error recovery tests
- [ ] Data quality validation

**Key Tests**:
```python
def test_full_pipeline():
    """Fetch → Extract → Normalize → Dedup → Classify → Rank → Enrich"""
    # Load sample sources
    # Run full pipeline
    # Verify results in database
    # Check data quality scores
    
def test_deduplication():
    """Same opportunity from 2 sources → marked duplicate"""
    
def test_ranking():
    """User with preferences → top-10 match their profile"""
    
def test_performance():
    """Process 1000 opportunities in <2 minutes"""
```

**Completion Criteria**:
- All integration tests pass
- Database has 500+ test opportunities
- No data corruption after pipeline runs
- Performance meets targets

---

## 4. PHASE 3: DELIVERY (Weeks 9-12)

### 4.1 Week 9: Reporting Module

**Objective**: Generate user-friendly reports and PDFs

**Deliverables**:
- [ ] HTML report templates (Jinja2)
- [ ] CSS styling
- [ ] WeasyPrint PDF rendering
- [ ] Report generation orchestration
- [ ] Report storage/archival
- [ ] Attachments handling

**Key Files to Create**:
```
src/eduora/reporting/
├── report_generator.py      # Orchestration
├── pdf_renderer.py          # WeasyPrint
├── templates/
│   ├── digest_template.html
│   ├── opportunity_card.html
│   ├── footer.html
│   └── css/styles.css
│
tests/unit/
└── test_reporting.py
```

**Report Template Structure**:
```html
<html>
  <head>
    <style>/* CSS styles */</style>
  </head>
  <body>
    <header><!-- User greeting, date --></header>
    
    {% for opp in opportunities %}
    <div class="opportunity-card">
      <h2>{{ opp.title }}</h2>
      <p>{{ opp.organization_name }}</p>
      <p class="deadline">Deadline: {{ opp.deadline }}</p>
      <p>{{ opp.summary }}</p>
      <ul>
        {% for benefit in opp.benefits %}
        <li>{{ benefit }}</li>
        {% endfor %}
      </ul>
      <a href="{{ opp.application_url }}" class="btn">Apply Now</a>
    </div>
    {% endfor %}
    
    <footer><!-- Unsubscribe, preferences --></footer>
  </body>
</html>
```

**Completion Criteria**:
- PDF generated for sample digest
- PDF visual quality acceptable
- Size <2 MB per report
- Rendering time <30 seconds per report

---

### 4.2 Week 10: Email Delivery

**Objective**: Send digests to users via Gmail

**Deliverables**:
- [ ] Gmail SMTP integration
- [ ] Email template abstraction
- [ ] User registration flow
- [ ] Subscription management
- [ ] Bounce/complaint handling
- [ ] Retry logic
- [ ] Delivery tracking

**Key Files to Create**:
```
src/eduora/delivery/
├── email_service.py         # Gmail SMTP wrapper
├── notification_service.py  # Abstract interface
├── delivery_tracker.py      # Status tracking
├── providers/
│   └── email_provider.py
│
tests/unit/
└── test_email_service.py
```

**Email Service Interface**:
```python
class EmailService:
    def send_digest(
        user: User,
        opportunities: List[Opportunity],
        pdf_path: str
    ) -> DeliveryLog:
        """Send digest with PDF attachment"""
        
    def handle_bounce(email: str, bounce_type: str):
        """Mark email invalid, unsubscribe user"""
        
    def track_opens() -> Dict[str, int]:
        """Track email open rates"""
```

**Completion Criteria**:
- Email sends successfully
- PDF attaches correctly
- Bounce handling works
- Delivery logged to DB

---

### 4.3 Week 11: Scheduling & Orchestration

**Objective**: Schedule automated job execution

**Deliverables**:
- [ ] GitHub Actions workflows
- [ ] Job definitions
- [ ] APScheduler for local testing
- [ ] Error alerts (Discord webhook)
- [ ] Job monitoring
- [ ] Execution logs

**Key Files to Create**:
```
.github/workflows/
├── discovery.yml            # Weekly discovery job
├── processing.yml           # Weekly processing job
├── delivery.yml             # Weekly delivery job
├── tests.yml                # Run tests on push
│
src/eduora/scheduler/
├── task_scheduler.py        # APScheduler wrapper
├── jobs.py                  # Job definitions
└── triggers.py              # Custom triggers

.github/
└── CODEOWNERS
```

**GitHub Actions Workflow Example**:
```yaml
name: Weekly Opportunity Discovery

on:
  schedule:
    - cron: '0 2 * * 1'  # Every Monday 2 AM UTC

jobs:
  discover:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: '3.12'
      - run: pip install -r requirements.txt
      - run: python -m eduora.discovery.orchestrator
      - run: python -m eduora.processing.langgraph_workflow
      - run: python -m eduora.ranking.ranker
      - name: Notify on failure
        if: failure()
        run: |
          curl -X POST ${{ secrets.DISCORD_WEBHOOK }} \
            -d "Discovery pipeline failed"
```

**Completion Criteria**:
- Workflows execute on schedule
- Jobs complete without hanging
- Alerts sent on failure
- Execution time < 60 minutes

---

### 4.4 Week 12: Testing & Launch

**Objective**: Comprehensive testing and beta launch

**Deliverables**:
- [ ] Unit tests (70%+ coverage)
- [ ] Integration tests
- [ ] End-to-end tests
- [ ] Load tests
- [ ] Security review
- [ ] Documentation complete
- [ ] Beta user onboarding (10 testers)
- [ ] Metrics dashboard

**Testing Checklist**:
```
Unit Tests:
- [ ] Extraction (80%+ correct fields)
- [ ] Deduplication (0 false negatives)
- [ ] Ranking (scores reasonable)
- [ ] Email service (mock SMTP)

Integration Tests:
- [ ] Full pipeline end-to-end
- [ ] Database transactions
- [ ] API endpoints (future)

E2E Tests:
- [ ] User registration → digest receipt
- [ ] Email open/click tracking
- [ ] Bounce handling

Load Tests:
- [ ] 1000 opportunities in <2 min
- [ ] 100 email sends in <5 min
- [ ] 1000 scoring operations in <1 min
```

**Documentation**:
- README with quick start
- API documentation (if applicable)
- Deployment guide
- Troubleshooting guide
- Contributing guide

**Beta Launch**:
- Invite 10 test users
- Collect feedback weekly
- Track metrics:
  - Email delivery rate
  - Open rate
  - User satisfaction
  - Data quality scores

**Completion Criteria**:
- 70%+ unit test coverage
- All critical paths tested
- Documentation complete
- 10 beta users onboarded
- No critical bugs

---

## 5. KEY MILESTONES & GO/NO-GO GATES

### Milestone 1: Database Ready (End of Week 2)
**Gate**: Can we CRUD all entity types?
- [ ] Schema migrates cleanly
- [ ] Sample data insertable/queryable
- [ ] Repositories working

**Decision**: Go → Week 3 | No-Go → Iterate Week 2

### Milestone 2: Discovery Working (End of Week 3)
**Gate**: Can we fetch from 10 sources?
- [ ] 10 sources configured
- [ ] 100+ raw opportunities fetched
- [ ] Error rate <5%

**Decision**: Go → Week 4 | No-Go → Debug Week 3

### Milestone 3: Extraction Working (End of Week 4)
**Gate**: Can we extract fields correctly?
- [ ] 80%+ extraction success
- [ ] LLM costs tracked
- [ ] Validation rules working

**Decision**: Go → Week 5 | No-Go → Refine Week 4

### Milestone 4: Pipeline End-to-End (End of Week 8)
**Gate**: Can we process 500 opportunities?
- [ ] No crashes
- [ ] Data quality >0.6
- [ ] Performance acceptable

**Decision**: Go → Week 9 | No-Go → Fix Week 8

### Milestone 5: Email Delivery Working (End of Week 10)
**Gate**: Can users receive digests?
- [ ] Email sends successfully
- [ ] PDF attaches
- [ ] Bounce handling works

**Decision**: Go → Week 11 | No-Go → Debug Week 10

### Milestone 6: Beta Ready (End of Week 12)
**Gate**: Is it production-ready?
- [ ] 70%+ test coverage
- [ ] No critical bugs
- [ ] Documentation complete
- [ ] 10 beta users enrolled

**Decision**: Launch Beta → Month 4 | Iterate → Weeks 13-14

---

## 6. RESOURCE ALLOCATION

### Recommended Team Structure

For accelerated development:
```
1 Senior Backend Engineer (2.0 FTE)
  ├─ Database design & implementation
  ├─ Discovery module
  ├─ Processing pipeline
  └─ Integration testing

1 ML/Data Engineer (1.5 FTE)
  ├─ LLM extraction
  ├─ Scoring algorithm
  ├─ Ranking system
  └─ Embeddings integration

1 Fullstack Engineer (1.0 FTE)
  ├─ Reporting module
  ├─ Email delivery
  ├─ GitHub Actions
  └─ Testing

Total: 4.5 FTE (3-4 people on staggered schedule)
```

### Alternative: Solo Developer (Extended Timeline)

```
Week 1-2: Setup + Database
Week 3-4: Discovery
Week 5-6: Extraction
Week 7-8: Processing
Week 9-10: Ranking + Delivery
Week 11-12: Reporting + Testing
Week 13-14: Refinement + Launch

Timeline: 14 weeks (3.5 months)
```

---

## 7. RISK MITIGATION DURING IMPLEMENTATION

### High-Risk Areas

| Risk | Phase | Mitigation |
|------|-------|-----------|
| LLM API costs exceed budget | 2 | Monitor daily, implement caching, fallback |
| Source websites break | 1-2 | Version control selectors, weekly health checks |
| Deduplication false positives | 2 | Manual review weekly, adjust thresholds |
| Email deliverability | 3 | Test early, use spam checkers, warmup |
| Database scaling issues | 2 | Load test early, index strategy |

### Contingency Plans

**If LLM costs are high** → Use OpenAI instead (potentially cheaper)
**If discovery fails** → Skip source, log alert, continue pipeline
**If email delivery fails** → Queue for retry, manual investigation
**If performance issues** → Pre-compute scores nightly, cache results

---

## 8. POST-LAUNCH (Months 4+)

### Month 2: Production Hardening
- Migrate to PostgreSQL
- Deploy to AWS Lambda
- Implement monitoring (CloudWatch, DataDog)
- Scale to 100 sources

### Month 3: Feature Expansion
- User dashboard (web)
- Advanced filters
- Slack integration
- Mobile app foundation

### Month 6+: Enterprise Features
- Admin portal
- Advanced analytics
- API for partners
- Multi-language support

---

## 9. SUCCESS METRICS

### MVP Success Criteria (Month 1)

✅ **Technical**:
- 500+ unique opportunities discovered weekly
- <3% data quality score average
- 98% email delivery rate
- <60 minute pipeline execution
- 70%+ test coverage

✅ **User Experience**:
- 100% of beta users receive weekly digests
- >50% email open rate
- >30% click-through rate
- >20% application completion (estimated)

✅ **Operational**:
- System uptime: 95%
- No data loss incidents
- <$50/month operational cost
- Complete documentation

### MVP Launch Decision

Launch to beta if:
- ✅ All technical criteria met
- ✅ No critical bugs
- ✅ Documentation complete
- ✅ Team confidence >80%

---

**Next Steps**:
1. Review this roadmap with team
2. Adjust timelines based on team size
3. Set up project management (GitHub Projects)
4. Begin Week 1 infrastructure setup
5. Weekly sync-ups to track progress

