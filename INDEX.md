# Eduora AI - Architecture Design Index

**Project**: Opportunity Intelligence Agent for South Africa  
**Design Status**: ✅ COMPLETE (Ready for Implementation)  
**Date**: June 13, 2026  
**Prepared by**: Senior Software Architect

---

## OVERVIEW

This folder contains the **complete architectural design** for Eduora AI, an automated opportunity discovery and delivery system. The design has been developed following enterprise architecture best practices and is ready for implementation.

### Key Facts at a Glance

| Item | Details |
|------|---------|
| **Project Duration** | 12 weeks to MVP |
| **Team Size** | 3-4 engineers |
| **MVP Cost** | ~$50K development + $15/month infrastructure |
| **Technology** | Python 3.12, LangGraph, SQLite, Claude API, Gmail |
| **Target Users** | South African students, graduates, entrepreneurs |
| **Go-to-Market** | Beta launch Month 4, 1K users target |

---

## DOCUMENT ROADMAP

### 📋 START HERE: EXECUTIVE BRIEFING
**File**: [EXECUTIVE_BRIEFING.md](EXECUTIVE_BRIEFING.md)  
**Audience**: Stakeholders, investors, non-technical decision makers  
**Length**: 5 pages  
**Contains**: 
- Business problem & solution
- Go-to-market strategy
- Financial projections
- Risk summary
- Implementation timeline

**Read this if**: You have 15 minutes and want the business context

---

### 🏗️ MAIN DOCUMENT: COMPREHENSIVE ARCHITECTURE
**File**: [ARCHITECTURE.md](ARCHITECTURE.md)  
**Audience**: Technical team, architects, senior engineers  
**Length**: 60+ pages  
**Contains**: 
- Complete system design (16 sections)
- High-level architecture diagrams
- Data flow specifications
- Folder structure (20 folders)
- Database schema overview
- LangGraph workflow design (10 nodes)
- Scoring algorithm details
- Reporting & delivery pipeline
- Risk register & mitigation
- Scalability roadmap

**Read this if**: You're leading implementation or need architectural detail

---

### 🗄️ DATABASE DESIGN: SCHEMA & ER DIAGRAM
**File**: [DATABASE_SCHEMA.md](DATABASE_SCHEMA.md)  
**Audience**: Backend engineers, DBA, database architects  
**Length**: 20 pages  
**Contains**:
- Entity Relationship (ER) Diagram
- Complete SQL schema for all 7 tables
- 160+ fields across tables
- Indexes and performance optimization
- Migration strategy
- Data backup & archival
- Data quality metrics
- Security & compliance

**Read this if**: You're implementing the database layer

---

### 📅 IMPLEMENTATION PLAN: WEEK-BY-WEEK ROADMAP
**File**: [IMPLEMENTATION_ROADMAP.md](IMPLEMENTATION_ROADMAP.md)  
**Audience**: Project managers, engineers, tech leads  
**Length**: 25 pages  
**Contains**:
- 12-week implementation breakdown
- Phase 1, 2, 3 (4 weeks each)
- Week-by-week deliverables
- Go/no-go decision gates
- Resource allocation
- Risk mitigation during development
- Post-launch roadmap
- Success metrics

**Read this if**: You're managing the project timeline

---

### 🔧 TECHNICAL SPECIFICATIONS: INTERFACES & CONTRACTS
**File**: [TECHNICAL_SPECIFICATIONS.md](TECHNICAL_SPECIFICATIONS.md)  
**Audience**: Backend engineers, ML engineers, DevOps  
**Length**: 30 pages  
**Contains**:
- Pydantic data models (TypedDicts)
- LangGraph workflow specifications (all 10 nodes)
- Service interfaces (discovery, extraction, ranking, email)
- Configuration management & environment variables
- Error handling & custom exceptions
- Testing specifications & templates
- Performance targets per node
- Deployment specifications

**Read this if**: You're implementing specific modules

---

### 📊 DESIGN SUMMARY: QUICK REFERENCE
**File**: [DESIGN_SUMMARY.md](DESIGN_SUMMARY.md)  
**Audience**: All team members  
**Length**: 15 pages  
**Contains**:
- Executive summary (1-page)
- Architecture highlights
- Database schema summary
- Opportunity data model overview
- Scoring algorithm (simplified)
- LangGraph workflow (quick view)
- Folder structure overview
- MVP vs Future features
- Do's & Don'ts checklist
- Recommendations

**Read this if**: You need a quick reference or overview

---

## READING PATHS BY ROLE

### I'm a Product Manager
1. Start: **EXECUTIVE_BRIEFING.md** (15 min)
2. Read: **DESIGN_SUMMARY.md** sections "MVP Scope" & "Success Metrics" (10 min)
3. Reference: **IMPLEMENTATION_ROADMAP.md** "Weekly Checkpoints" (5 min)

### I'm a Lead Backend Engineer
1. Start: **ARCHITECTURE.md** Sections 1-8 (Overview & Folder Structure) (20 min)
2. Read: **DATABASE_SCHEMA.md** (Complete schemas) (30 min)
3. Deep dive: **TECHNICAL_SPECIFICATIONS.md** (Services & interfaces) (20 min)
4. Reference: **IMPLEMENTATION_ROADMAP.md** (Phase 1 & 2) (15 min)

### I'm an ML/Data Engineer
1. Start: **ARCHITECTURE.md** Section 7 (LangGraph Workflow) (15 min)
2. Read: **TECHNICAL_SPECIFICATIONS.md** Section 2 (Workflow & nodes) (30 min)
3. Reference: **ARCHITECTURE.md** Section 9 (Scoring & ranking) (20 min)

### I'm a DevOps/Infrastructure Engineer
1. Start: **ARCHITECTURE.md** Sections 11-12 (Monitoring & Scalability) (15 min)
2. Read: **TECHNICAL_SPECIFICATIONS.md** Section 8 (Deployment) (10 min)
3. Reference: **IMPLEMENTATION_ROADMAP.md** Phase 3, Week 11 (GitHub Actions) (10 min)

### I'm a QA/Test Engineer
1. Start: **TECHNICAL_SPECIFICATIONS.md** Section 6 (Testing) (20 min)
2. Read: **IMPLEMENTATION_ROADMAP.md** Week 12 (Testing & launch) (15 min)
3. Reference: **DATABASE_SCHEMA.md** (Test data setup) (10 min)

### I'm a Project Manager
1. Start: **EXECUTIVE_BRIEFING.md** (20 min)
2. Read: **IMPLEMENTATION_ROADMAP.md** (Complete) (30 min)
3. Reference: **DESIGN_SUMMARY.md** "Checklists" (15 min)

---

## KEY SECTIONS BY TOPIC

### Architecture & Design
- **ARCHITECTURE.md**: Sections 2-3 (System Architecture, Folder Structure)
- **DESIGN_SUMMARY.md**: Architecture Highlights & Folder Structure
- **TECHNICAL_SPECIFICATIONS.md**: Full specifications

### Database
- **DATABASE_SCHEMA.md**: Complete guide (all sections)
- **ARCHITECTURE.md**: Section 4 (Schema overview)

### LangGraph Workflow
- **ARCHITECTURE.md**: Section 7 (Workflow Design)
- **TECHNICAL_SPECIFICATIONS.md**: Section 2 (Detailed specs, 10 nodes)
- **DESIGN_SUMMARY.md**: LangGraph Workflow summary

### Ranking & Scoring
- **ARCHITECTURE.md**: Section 9 (Scoring algorithm)
- **DESIGN_SUMMARY.md**: Scoring Algorithm section
- **TECHNICAL_SPECIFICATIONS.md**: Ranker service interface

### Risk & Mitigation
- **ARCHITECTURE.md**: Section 13 (Risks & mitigation)
- **EXECUTIVE_BRIEFING.md**: Risks & Mitigation section
- **IMPLEMENTATION_ROADMAP.md**: Week 12 Risk mitigation

### Implementation Plan
- **IMPLEMENTATION_ROADMAP.md**: Complete timeline
- **EXECUTIVE_BRIEFING.md**: Next Steps section

### Scalability & Future
- **ARCHITECTURE.md**: Section 12 (Production scalability paths)
- **EXECUTIVE_BRIEFING.md**: Financial projections
- **DESIGN_SUMMARY.md**: MVP vs Future features

---

## ARCHITECTURE DECISION RECORDS (ADRs)

Key architectural decisions made:

### ADR-001: Dual Opportunity Tables
**Decision**: Separate `raw_opportunities` (volatile, 24h TTL) from `opportunities` (canonical, persistent)  
**Rationale**: Easier debugging, clean separation of raw vs processed data  
**Location**: ARCHITECTURE.md Section 4.1, DATABASE_SCHEMA.md Section 1

### ADR-002: Deduplication Before Save
**Decision**: Check for duplicates before inserting into canonical table  
**Rationale**: Avoids duplicate data in DB, simpler cleanup logic  
**Location**: ARCHITECTURE.md Section 5, TECHNICAL_SPECIFICATIONS.md Node 5

### ADR-003: User Matching Post-Pipeline
**Decision**: Score users after deduplication (not during extraction)  
**Rationale**: Separates opportunity processing from user personalization  
**Location**: ARCHITECTURE.md Section 8.2, TECHNICAL_SPECIFICATIONS.md Node 10

### ADR-004: SQLite for MVP
**Decision**: Start with SQLite, migrate to PostgreSQL at 10K records  
**Rationale**: Zero cost, simple deployment, proven at MVP scale  
**Location**: ARCHITECTURE.md Section 12.1, EXECUTIVE_BRIEFING.md

### ADR-005: GitHub Actions Scheduling
**Decision**: Use GitHub Actions for orchestration (not Celery/APScheduler)  
**Rationale**: Free tier sufficient, no infrastructure to manage  
**Location**: IMPLEMENTATION_ROADMAP.md Week 11

### ADR-006: Claude API for Extraction
**Decision**: Use Claude (Anthropic) for flexible field extraction  
**Rationale**: Better at unstructured data than GPT-4, reasonable cost  
**Location**: ARCHITECTURE.md Section 2.3, EXECUTIVE_BRIEFING.md

---

## CRITICAL PATH TO LAUNCH

### Must-Have for MVP (Non-Negotiable)
1. ✅ Database schema (ARCHITECTURE.md Section 4)
2. ✅ Discovery module (10+ sources)
3. ✅ Extraction pipeline
4. ✅ Deduplication logic
5. ✅ Ranking algorithm
6. ✅ Email delivery
7. ✅ GitHub Actions scheduling
8. ✅ Logging & monitoring

### Can Defer Post-MVP
- ❌ Web dashboard
- ❌ Mobile app
- ❌ Slack integration
- ❌ Advanced ML ranking
- ❌ Admin panel

**See**: DESIGN_SUMMARY.md "MVP Scope vs Future State"

---

## TECHNICAL DEBT & KNOWN LIMITATIONS

### MVP Limitations
- SQLite (single-machine only)
- No API layer (internal use only)
- Basic deduplication (hash + optional semantic)
- No user authentication (email whitelist)
- Manual opportunity submissions (not supported)

### Planned for Production
- PostgreSQL with replication
- REST/GraphQL API
- Advanced ML deduplication
- OAuth/SSO authentication
- CMS for manual opportunities

**See**: ARCHITECTURE.md Section 12 (Production scalability)

---

## HOW TO USE THIS DESIGN

### For Implementation
1. **Week 1**: Read ARCHITECTURE.md + TECHNICAL_SPECIFICATIONS.md
2. **Week 2+**: Reference specific sections per module
3. **Throughout**: Use DATABASE_SCHEMA.md as implementation guide
4. **Weekly**: Check IMPLEMENTATION_ROADMAP.md for targets

### For Changes/Extensions
1. **Document the decision** (update ADR section)
2. **Update relevant sections** in ARCHITECTURE.md
3. **Update DATABASE_SCHEMA.md** if schema changes
4. **Update IMPLEMENTATION_ROADMAP.md** if timeline affected
5. **Get review** from technical lead

### For New Team Members
1. Read EXECUTIVE_BRIEFING.md (15 min)
2. Read DESIGN_SUMMARY.md (15 min)
3. Read ARCHITECTURE.md (60 min)
4. Ask questions, get mentored

---

## SUCCESS CRITERIA FOR ARCHITECTURE

✅ **Completeness**: All 12 design requirements covered
✅ **Clarity**: Every component has clear responsibility
✅ **Feasibility**: 12-week timeline is realistic with 3-4 engineers
✅ **Scalability**: Path from MVP (SQLite) to production (PostgreSQL)
✅ **Cost**: MVP is <$100/month operational cost
✅ **Testability**: All components independently testable
✅ **Maintainability**: Clear interfaces, minimal coupling

---

## REVIEW & SIGN-OFF

**Architecture Review Status**: ✅ APPROVED FOR IMPLEMENTATION

**Reviewed By**: Senior Software Architect  
**Date**: June 13, 2026  
**Version**: 1.0 (Final)  
**Changes from Draft**: None (first version)

### Approvals Needed
- [ ] Technical Lead Sign-off
- [ ] Product Manager Sign-off
- [ ] CTO/Engineering Lead Sign-off
- [ ] Budget Approval

---

## DOCUMENT MAINTENANCE

### Updates & Revisions

**Version History**:
- V1.0 (June 13, 2026): Initial architecture design

**How to Update**:
1. Make changes in appropriate document
2. Update version number
3. Document change in this index
4. Notify technical team
5. Archive previous version

---

## QUICK LINKS

| Section | File | Section |
|---------|------|---------|
| Business Context | EXECUTIVE_BRIEFING.md | All |
| System Design | ARCHITECTURE.md | 1-3 |
| Database | DATABASE_SCHEMA.md | All |
| Workflow | TECHNICAL_SPECIFICATIONS.md | 2 |
| Implementation | IMPLEMENTATION_ROADMAP.md | All |
| Quick Reference | DESIGN_SUMMARY.md | All |

---

## NEXT STEPS

### Immediate Actions
1. [ ] Stakeholder sign-off on architecture
2. [ ] Budget approval ($50K development)
3. [ ] Team allocation (3-4 engineers)
4. [ ] GitHub repository setup
5. [ ] Week 1 kickoff meeting

### First Week
1. [ ] Dev environment setup
2. [ ] Database implementation
3. [ ] Logging infrastructure
4. [ ] GitHub Actions CI/CD
5. [ ] Initial source scrapers

**Timeline to Beta**: 12 weeks (end of Week 12)

---

## CONTACT & QUESTIONS

For questions about this architecture:
- **Architecture**: Review ARCHITECTURE.md
- **Database**: Review DATABASE_SCHEMA.md
- **Implementation**: Review IMPLEMENTATION_ROADMAP.md
- **Technical Details**: Review TECHNICAL_SPECIFICATIONS.md
- **Quick Reference**: Review DESIGN_SUMMARY.md

---

**END OF INDEX**

All documents are ready for team review and implementation.  
Proceed to Week 1 kickoff when sign-offs complete.

