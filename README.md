# Async Backend – Hybrid Version + Domain Architecture

This repository demonstrates a **production-style async backend architecture**
used in large-scale SaaS systems.

## Key Characteristics
- FastAPI (async-only)
- MySQL (Async SQLAlchemy 2.x)
- Redis (async cache)
- Kafka (event-driven)
- API versioning (v1)
- Domain isolation + composite read domain (reports)

## Architecture Highlights
- Core domains own data & business rules
- Reports domain performs cross-domain aggregation
- Infrastructure is centralized & injected per version
- Async IO everywhere (DB, cache, messaging)

This structure mirrors real-world backend systems used in ERP, FinTech, and SaaS products.