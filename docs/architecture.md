# Architecture

This prototype consists of:
- FastAPI HTTP layer (observabilityai.api) for ingestion and queries.
- InMemoryStore (observabilityai.store) as a simple TS store replacement for prototypes.
- Lightweight autoencoder (observabilityai.models) and AnomalyDetector (observabilityai.anomaly) using PyTorch.

Data flow
1. Clients POST metrics to /ingest.
2. Metrics are stored in InMemoryStore.
3. /anomalies runs a sliding-window detector over the series and returns windows with high reconstruction error.

Extending for production
- Replace InMemoryStore with a time-series DB (Prometheus, ClickHouse, InfluxDB).
- Train and persist PyTorch models; add online/updatable models.
- Add authentication, RBAC, rate limiting, batching, backpressure.
