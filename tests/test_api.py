import pytest
from fastapi.testclient import TestClient
from observabilityai.api import app
from observabilityai.store import store

client = TestClient(app)

@pytest.fixture(autouse=True)
def clear_store():
    store.clear()
    yield
    store.clear()

def test_ingest_and_query():
    r = client.post('/ingest', json={'series': 'cpu', 'timestamp': 1, 'value': 0.3})
    assert r.status_code == 200
    r2 = client.get('/series/cpu')
    assert r2.status_code == 200
    body = r2.json()
    assert body['series'] == 'cpu'
    assert len(body['points']) == 1

def test_anomalies_empty():
    r = client.get('/anomalies/notfound')
    assert r.status_code == 404
