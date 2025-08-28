# AI Product Intelligence Platform

Production-grade, modular system for autonomous product research: crawling, matching, real-time price monitoring,
review sentiment, and recommendation—designed for horizontal scale and enterprise-grade governance.

> Generated at 2025-08-28T10:49:31.811205Z

## Quick Start (Local, Minimal Demo)
- Prereqs: Python 3.10+, `pip`, `make` (optional), Docker Desktop (optional for containers)
- Clone/unzip, then:
```bash
make setup        # creates venvs for services
make run-local    # runs gateway + mock workers locally
make test         # runs unit tests
```
Open http://localhost:8080/docs for interactive API.

> This repo ships with **mocked data & lightweight models** so you can run end-to-end offline.
> Swap in real crawlers, providers, and ML models by following the extension points in each service.

## Microservices
- **gateway/**: FastAPI API Gateway + auth, rate limit, and orchestration
- **crawler/**: Distributed crawler interface with anti-detection stubs and change detection
- **matcher/**: Entity resolution & product similarity (TF-IDF + cosine; pluggable embeddings)
- **sentiment/**: Review ETL + sentiment classifier (logreg baseline) + summarizer
- **pricing/**: Price stream ingest + anomaly detection + simple forecasting (EWMA + seasonal heuristics)
- **common/**: Schemas, validation, feature flags, tracing utils

Infra:
- `docker-compose.yml` for local dev
- `k8s/` manifests for production
- `airflow/` DAG stubs for scheduled jobs
- `observability/` for Grafana/Prometheus, OpenTelemetry config (stubs)

## Architecture (High-Level)
```mermaid
flowchart LR
  U[User/Client] -->|REST/GraphQL| G[API Gateway]
  subgraph Control Plane
    CFG[Config & Feature Flags]
    REG[Model Registry]
  end
  G --> Q[(Kafka/Redpanda)]
  G --> PRC[Pricing Service]
  G --> SNT[Sentiment Service]
  G --> MTCH[Matcher Service]
  G --> CRW[Crawler Service]
  CRW -->|Events| Q
  PRC -->|Price Signals| Q
  SNT -->|Summaries| Q
  MTCH -->|EntityGraph| DB[(Postgres + Elastic + S3)]
  Q --> DB
  G --> DB
```
See `docs/ARCHITECTURE.md` for detailed decisions and trade-offs.

## What’s Implemented (Prototype Scope)
- Crawling stubs with anti-detection strategies (rotating headers, backoff, robots-aware)
- Product matching baseline (TF-IDF + cosine; blocking keys; SKU/GTIN aware)
- Sentiment pipeline (lightweight model + summarization; multilingual via fastText-like tokenization)
- Price forecasting (EWMA + weekday seasonality; anomaly detection via IQR)
- Governance: Pydantic schema validations, audit logs, basic lineage tags

## Extend & Hot-Swap
All models/services registered via `common/registry.py`. Swap GPT/Claude/Llama clients, storage backends,
and queues by config without code changes.

## Security & Compliance
- Signed JWT auth (HS256 by default), per-route scopes
- Input validation with JSONSchema + Pydantic
- Redaction hooks for PII in logs
- Rate limiting and circuit breakers (stubs)

## License
MIT (for interview/demo purposes). Replace with your enterprise policy.
