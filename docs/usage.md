# Usage

Start server:

uvicorn observabilityai.api:app --reload

Ingest sample data using curl:

curl -X POST http://127.0.0.1:8000/ingest -H 'Content-Type: application/json' -d '{"series":"cpu","timestamp":1,"value":0.1}'

Query series:

curl http://127.0.0.1:8000/series/cpu

Check anomalies:

curl http://127.0.0.1:8000/anomalies/cpu
