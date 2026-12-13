# ObservabilityAI Platform

A minimal DevOps Observability Platform prototype.

Features
- FastAPI-based HTTP API for ingesting time-series metrics and querying results.
- Lightweight PyTorch anomaly detection model (autoencoder) to flag metric anomalies.
- Simple in-memory store for demo purposes.
- Tests using pytest.

Getting started

1. Create a virtualenv and install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Run the app:

```bash
uvicorn observabilityai.api:app --reload
```

3. Ingest metrics:

POST /ingest
{
  "series": "cpu",
  "timestamp": 1690000000,
  "value": 0.64
}

4. Query latest metrics and anomalies:

GET /series/cpu
GET /anomalies/cpu

Project structure
- observabilityai/   # source
- tests/             # unit tests
- docs/              # documentation and architecture notes

Notes
- This project uses an in-memory store for brevity; replace with a persistent TSDB for production.
- The PyTorch model is intentionally small and trains quickly on small batches for demoing anomaly detection.
