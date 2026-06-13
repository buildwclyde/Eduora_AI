# Eduora AI - Design Summary & Quick Reference

**Document Version:** 1.0  
**Date:** June 13, 2026  
**Prepared by**: Senior Software Architect

---

## EXECUTIVE SUMMARY

### Project Overview
**Eduora AI** is an automated opportunity discovery and delivery system that continuously identifies, evaluates, and delivers curated opportunities (scholarships, internships, hackathons, etc.) to South African students, graduates, entrepreneurs, and researchers via email digests.

### Core Value Proposition
- **Automated Discovery**: Scan 100+ sources weekly without manual intervention
- **Intelligent Ranking**: Score and rank opportunities based on relevance to user profile
- **Personalized Delivery**: Weekly email digests with top 10 opportunities per user
- **Zero Maintenance**: Set and forget - users receive curated opportunities
- **Regional Focus**: South African opportunities with actionable insights

### Launch Timeline
- **MVP Completion**: 12 weeks (3 phases × 4 weeks)
- **Beta Launch**: End of Week 12
- **Beta Duration**: Weeks 13-16 (10 testers)
- **Production Launch**: Month 4

### Budget & Cost
**MVP (0 months)**: ~$10-20/month
- GitHub Actions: Free tier
- SQLite: Free (local)
- Claude API: ~$10-20 for extraction calls
- Gmail SMTP: Free

**Production (Month 4+)**: ~$100-200/month
- PostgreSQL (AWS RDS): $40-60
- Lambda/Compute: $20-30
- Mailgun (email): $10-20
- Monitoring & tools: $20-30

### Team Requirements
**Recommended**: 3-4 engineers
- 1 Backend Engineer (full-time)
- 1 ML/Data Engineer (1.5x)
- 1 Fullstack Engineer (part-time)

**Minimum**: 1 full-stack engineer (extended timeline, 14-16 weeks)

---

## ARCHITECTURE HIGHLIGHTS

### System Design Principles
1. **Modular**: Each component has one responsibility
2. **Scalable**: Path from MVP (SQLite) → Production (PostgreSQL)
3. **Async**: Non-blocking pipeline for performance
4. **Observable**: Comprehensive logging and monitoring
5. **Maintainable**: Clear interfaces, minimal dependencies

### Core Workflow
```
DISCOVER → EXTRACT → NORMALIZE → DEDUPLICATE → CLASSIFY → RANK → ENRICH → REPORT → DELIVER
   ↓         ↓          ↓           ↓            ↓        ↓        ↓         ↓        ↓
Scrapy    LLM Call   Normalize   ChromaDB    LLM Call  Scoring  LLM Call  PDF Gen  Gmail
Playwright  Parsing    Dates      Hashing    Classify  Scoring  Summarize Templates SMTP
RSS         Validate   URLs       Semantic   Category   Users    Benefits  Jinja2   Retry
APIs        Fields     Fields     Search     Confidence Matching Extract   CSS      Track
```

### Technology Stack (MVP)
| Component | Technology | Rationale |
|-----------|-----------|-----------|
| Language | Python 3.12 | Mature, libraries, team expertise |
| Discovery | Scrapy + Playwright | Industry standard, handles JS |
| Extraction | Claude API + LangChain | Flexible extraction from unstructured data |
| Processing | LangGraph | Orchestration, state management |
| Database | SQLite | Zero-cost, file-based, suitable for MVP scale |
| Embeddings | SentenceTransformers + ChromaDB | Local, free, good quality |
| Ranking | Custom Python | Composable scoring algorithm |
| Reporting | Jinja2 + WeasyPrint | HTML templates, PDF rendering |
| Delivery | Gmail SMTP | Free, reliable |
| Orchestration | GitHub Actions | Free tier, scheduled jobs |
| Logging | Python logging | Built-in, structured logs |

### Key Architectural Decisions

**1. Dual Opportunity Tables**
- `raw_opportunities`: Volatile, 24-hour TTL
- `opportunities`: Canonical, deduped, normalized
- Benefit: Easier to debug, separate data concerns

**2. Deduplication Before Save**
- Canonical hash (MD5) for quick lookup
- ChromaDB for semantic similarity backup
- Benefit: No duplicates in DB, no cleanup needed

**3. User Matching Post-Pipeline**
- Scoring happens after deduplication
- Stored in `opportunity_user_matches` table
- Benefit: Separates opportunity processing from user personalization

**4. Async Enrichment**
- Summaries generated asynchronously
- Non-critical path (doesn't block delivery)
- Benefit: Faster pipeline, summaries eventually consistent

**5. Idempotent Operations**
- Every node is safe to rerun
- No side effects from retries
- Benefit: Reliable pipeline, easy debugging

---

## DATABASE SCHEMA (SUMMARY)

### 7 Core Tables

```sql
1. sources (15 fields)
   - Source registry with health tracking
   - Indexes: name, active, category, last_crawled

2. raw_opportunities (10 fields, volatile)
   - Raw scraped data (TTL: 24h)
   - Indexes: extracted_at, expires_at, source_id

3. opportunities (50 fields, canonical)
   - Deduplicated, normalized, enriched
   - Indexes: deadline, type, status, hash, quality

4. users (25 fields)
   - User profiles and preferences
   - Indexes: email, education_level, active

5. opportunity_user_matches (15 fields)
   - Scores and engagement tracking
   - Indexes: user_id, relevance_score, sent_at

6. delivery_logs (20 fields)
   - Email delivery tracking
   - Indexes: user_id, status, sent_at

7. system_logs (10 fields)
   - Audit trail and debugging
   - Indexes: level, component, created_at
```

**Total Schema**: ~160 fields across 7 tables
**MVP Data Volume**: ~60 MB (500 opps, 1000 users, 2 years delivery history)
**Scaling to PostgreSQL**: At 10K opportunities or 100K+ users

---

## SCORING & RANKING ALGORITHM

### Relevance Score Formula

```
RELEVANCE_SCORE (0-100) =
    25% × TypeMatch +           (Does user want this type?)
    20% × EligibilityMatch +    (Is user eligible?)
    20% × FieldMatch +          (Matches user's field?)
    10% × RecencyBoost +        (Fresh opportunities rated higher)
    10% × QualityScore +        (Data completeness matters)
    15% × SemanticSimilarity    (ChromaDB relevance)
```

### Matching Strategy

**TypeMatch**
- Exact match: 1.0
- Similar type: 0.7
- No match: 0.0

**EligibilityMatch**
- Education level mismatch: 0.0 (hard blocker)
- Field match: 0.0-1.0 (cosine similarity)
- Age check: 0.0-1.0 (range overlap)
- Average: (education + field + age) / 3

**FieldMatch**
- Exact field: 1.0
- Related field: 0.7
- No relation: 0.0

**RecencyBoost**
- Posted <7 days ago: 1.0
- Posted <30 days ago: 0.8
- Posted <90 days ago: 0.5
- Posted >90 days ago: 0.0

**SemanticSimilarity**
- Cosine similarity of embeddings (0-1)
- User interests vs opportunity description

---

## LANGGRAPH WORKFLOW (10 NODES)

### Node Definitions

```
NODE 1: fetch_opportunities
├─ Input: List of source IDs
├─ Process: Parallel scraper execution
└─ Output: raw_opportunities records

NODE 2: extract_fields
├─ Input: raw_opportunities
├─ Process: LLM extraction
└─ Output: Partially structured data

NODE 3: normalize_data
├─ Input: Extracted data
├─ Process: Date parsing, text cleaning
└─ Output: Normalized OpportunityRecord

NODE 4: generate_hash
├─ Input: Normalized opportunity
├─ Process: MD5(title + org + deadline)
└─ Output: canonical_hash

NODE 5: check_duplicates
├─ Input: canonical_hash
├─ Process: DB lookup, ChromaDB similarity
└─ Output: is_duplicate flag

NODE 6: classify_type
├─ Input: Title, description
├─ Process: LLM classification
└─ Output: opportunity_type + confidence

NODE 7: save_canonical
├─ Input: All normalized fields
├─ Process: DB upsert
└─ Output: opportunity.id

NODE 8: generate_embeddings
├─ Input: Title + description
├─ Process: SentenceTransformers encoding
└─ Output: ChromaDB indexed

NODE 9: enrich_data
├─ Input: Opportunity record
├─ Process: LLM summarization (async)
└─ Output: summary + benefits

NODE 10: match_users
├─ Input: opportunity.id, all users
├─ Process: Scoring algorithm
└─ Output: opportunity_user_matches records
```

### State Flow

```
Initial State:
{
  raw_data: [...],
  source_id: "source_001",
  errors: []
}
        ↓
After Node 2:
{
  extracted_opportunities: [...],
  errors: []
}
        ↓
After Node 7:
{
  opportunity_id: 123,
  is_duplicate: false,
  errors: []
}
        ↓
After Node 10:
{
  user_matches: [...],
  final_status: "complete",
  errors: []
}
```

---

## FOLDER STRUCTURE

### 20-Folder Project Layout

```
eduora_ai/
├── README.md
├── ARCHITECTURE.md              ← Main design doc
├── DATABASE_SCHEMA.md
├── IMPLEMENTATION_ROADMAP.md
├── LICENSE
│
├── .github/workflows/           (4 workflows)
├── .env.example
├── pyproject.toml
├── requirements.txt
│
├── src/eduora/
│   ├── core/                    (3 modules)
│   ├── discovery/               (5 modules)
│   ├── extraction/              (3 modules)
│   ├── processing/              (5 modules)
│   ├── ranking/                 (4 modules)
│   ├── intelligence/            (4 modules)
│   ├── persistence/             (5 modules)
│   ├── reporting/               (3 modules)
│   ├── delivery/                (3 modules)
│   ├── scheduler/               (3 modules)
│   └── utils/                   (4 modules)
│
├── tests/
│   ├── unit/                    (8 test files)
│   ├── integration/             (3 test files)
│   └── fixtures/
│
├── data/
│   ├── sources/
│   ├── templates/
│   └── migrations/
│
├── docs/
│   ├── API.md
│   ├── DEPLOYMENT.md
│   └── TROUBLESHOOTING.md
│
└── logs/ (empty, created at runtime)

Total: ~15-20 Python modules, 100-150 files
```

---

## DEVELOPMENT PHASES (12 WEEKS)

### Phase 1: Foundation (Weeks 1-4)
- Week 1: Setup (CI/CD, logging)
- Week 2: Database (schema, migrations)
- Week 3: Discovery (scrapers, 10 sources)
- Week 4: Extraction (LLM extraction)

**Deliverable**: Fetch & extract 100+ opportunities

### Phase 2: Intelligence (Weeks 5-8)
- Week 5: LangGraph pipeline
- Week 6: Ranking & matching
- Week 7: Enrichment (summaries, benefits)
- Week 8: Integration testing

**Deliverable**: Score & rank opportunities for users

### Phase 3: Delivery (Weeks 9-12)
- Week 9: Reporting (PDF generation)
- Week 10: Email delivery (Gmail)
- Week 11: Scheduling (GitHub Actions)
- Week 12: Testing & beta launch

**Deliverable**: Send weekly digests to beta users

---

## RISKS & MITIGATION

### High-Risk Areas

| Risk | Probability | Impact | Mitigation |
|------|------------|--------|-----------|
| Source websites change structure | High | Medium | LLM fallback, version control selectors |
| LLM API costs exceed budget | Medium | High | Caching, monitoring, fallback models |
| Email deliverability issues | Medium | High | SPF/DKIM, warmup, bounce handling |
| Deduplication false positives | Medium | High | Manual review, confidence thresholds |
| Database corruption | Low | Critical | Backups, transaction logging, replicas |
| Data privacy breach | Low | Critical | Encryption, audit logs, GDPR compliance |

### Contingency Plans

**If LLM costs high**: Switch to GPT-4 or Ollama (local)
**If sources unreliable**: Implement fallback sources + manual additions
**If dedup fails**: Temporary manual review queue
**If pipeline crashes**: Auto-recovery with exponential backoff
**If DB issue**: Restore from daily backups (S3)

---

## MVP SCOPE vs FUTURE

### MVP Includes ✅
- Email digests (weekly)
- 10-15 sources
- Basic ranking
- SQLite storage
- GitHub Actions scheduling
- Basic logging
- User registration (email)

### MVP Excludes ❌
- Mobile app
- Real-time notifications
- Slack integration
- Admin dashboard
- Advanced ML ranking
- Analytics dashboard
- API for integrations
- Multi-language support

### Future Roadmap (Months 4-12)
**Month 4**: PostgreSQL, AWS Lambda, 100 sources, monitoring
**Month 6**: Web dashboard, API, Slack integration
**Month 9**: Mobile app, advanced ML, analytics
**Month 12**: Enterprise features, multi-region, partners

---

## SUCCESS METRICS

### Technical Targets
- ✅ 500+ opportunities discovered weekly
- ✅ <3% data quality score (avg)
- ✅ 98% email delivery rate
- ✅ <60 minute pipeline execution
- ✅ 70%+ test coverage

### User Targets
- ✅ 100% of beta users receive digests
- ✅ >50% email open rate
- ✅ >30% click-through rate
- ✅ >20% user application rate

### Operational Targets
- ✅ 95% system uptime
- ✅ Zero data loss incidents
- ✅ <$50/month operational cost
- ✅ Complete documentation
- ✅ <2 hour incident response

---

## CRITICAL SUCCESS FACTORS

### 1. Data Quality
**Challenge**: Extracted data is incomplete/incorrect
**Solution**: 
- LLM extraction with fallback to rules
- Validation at every pipeline stage
- Quality scoring (0-1)
- Manual audit of 10% samples

### 2. Source Reliability
**Challenge**: Sources change structure or go offline
**Solution**:
- Version control HTML selectors
- Health checks on every crawl
- Fallback sources
- Alert on failure

### 3. Deduplication
**Challenge**: Same opportunity from multiple sources
**Solution**:
- Canonical hash (MD5)
- ChromaDB semantic similarity
- Confidence thresholds
- Manual review queue

### 4. Email Deliverability
**Challenge**: Emails end up in spam or bounce
**Solution**:
- Proper DNS records (SPF/DKIM/DMARC)
- IP reputation warmup
- Bounce handling
- Switch to Mailgun if needed

### 5. Cost Control
**Challenge**: LLM API costs spiral
**Solution**:
- Daily cost monitoring
- Prompt caching
- Batch processing
- Cost alerts with auto-scaling

---

## RECOMMENDATIONS

### Do's ✅
- ✅ Start with MVP scope (no scope creep)
- ✅ Build modular, testable code
- ✅ Version control everything (schema, selectors, etc.)
- ✅ Monitor costs and performance from day 1
- ✅ Implement observability early (logging, metrics)
- ✅ Plan for PostgreSQL migration (week 1)
- ✅ Test with real data early
- ✅ Get user feedback at end of week 4

### Don'ts ❌
- ❌ Don't build a web dashboard for MVP
- ❌ Don't use complex ORM (stick to SQLAlchemy or raw SQL)
- ❌ Don't optimize prematurely (premature optimization)
- ❌ Don't store credentials in code
- ❌ Don't skip error handling
- ❌ Don't ignore data quality
- ❌ Don't build features not in MVP scope

### Architecture Best Practices
1. **Separation of Concerns**: Each module does ONE thing
2. **Async I/O**: Use asyncio for network calls
3. **Idempotency**: Safe to rerun any operation
4. **Caching**: Cache LLM responses and embeddings
5. **Error Handling**: Graceful degradation, not crashes
6. **Observability**: Structured logs, metrics, traces
7. **Testing**: Unit > Integration > E2E
8. **Documentation**: README, API docs, architecture decisions

---

## QUICK REFERENCE CHECKLIST

### Before Implementation Starts
- [ ] Team aligned on architecture
- [ ] Technology stack approved
- [ ] Budget approved ($10-20/month for MVP)
- [ ] 12-week timeline agreed
- [ ] Roles/responsibilities assigned
- [ ] Project management tool set up (GitHub Projects)

### Weekly Checkpoints
- [ ] Week 1: Dev environment working
- [ ] Week 2: Database migrates cleanly
- [ ] Week 3: 10 sources fetching data
- [ ] Week 4: Extraction 80%+ accurate
- [ ] Week 5: LangGraph pipeline runs
- [ ] Week 6: Scores calculated
- [ ] Week 7: Summaries generated
- [ ] Week 8: Integration tests pass
- [ ] Week 9: Reports generate PDFs
- [ ] Week 10: Emails send successfully
- [ ] Week 11: GitHub Actions working
- [ ] Week 12: Beta users ready

### Pre-Launch Checklist
- [ ] 70%+ unit test coverage
- [ ] All critical paths tested
- [ ] Documentation complete
- [ ] Security review done
- [ ] 10 beta users onboarded
- [ ] No critical bugs
- [ ] Cost monitoring active
- [ ] Disaster recovery plan ready

---

## CONCLUSION

**Eduora AI** is a well-architected, achievable project that solves a real problem for South African opportunities seekers. The design balances:

- **Simplicity**: MVP starts with SQLite, single machine
- **Scalability**: Clear path to PostgreSQL, distributed processing
- **Cost**: Zero operational cost (MVP), <$50/month (production)
- **Quality**: Comprehensive data pipeline, deduplication, quality scoring
- **Reliability**: Error handling, monitoring, backup strategy

With a team of 3-4 engineers and 12 weeks of focused development, launch to beta is realistic and achievable.

**Estimated Success Probability**: 85% (technical), 70% (business adoption)

---

## DOCUMENT INDEX

This architecture design consists of 4 documents:

1. **ARCHITECTURE.md** (Main)
   - Sections 1-16
   - 60+ pages
   - Complete system design

2. **DATABASE_SCHEMA.md**
   - Detailed SQL schemas
   - ER diagrams
   - Migration strategy

3. **IMPLEMENTATION_ROADMAP.md**
   - Week-by-week breakdown
   - Deliverables per week
   - Key milestones & gates

4. **DESIGN_SUMMARY.md** (This document)
   - Quick reference
   - Executive summary
   - Checklists & recommendations

---

**Architecture Review Status**: ✅ Ready for Implementation
**Prepared by**: Senior Software Architect  
**Date**: June 13, 2026  
**Next Step**: Technical Team Review & Kickoff

