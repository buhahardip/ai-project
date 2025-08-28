# Architecture & Design

## Goals
- Sub-minute price updates, scalable to 10M+ products
- Modular microservices with hot-swappable models/backends
- Strong data governance: validation, lineage, auditability

## Trade-offs
- Prototype uses TF-IDF instead of deep embeddings for simplicity.
- Forecasting via EWMA instead of LSTM for portability/offline demo.
- Crawling is stubbed to avoid TOS conflicts in a public demo; real impl should use Playwright clusters, proxy rotation, and robots.txt compliance.

## Scaling Sketch
- Stream ingestion with Kafka/Redpanda.
- State in Postgres (products), Elasticsearch (search), and S3/Parquet (history).
- Batch jobs via Airflow; real-time via Faust/Flink or Kafka Streams.
