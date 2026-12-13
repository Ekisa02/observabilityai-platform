from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from .store import store
from .anomaly import AnomalyDetector

app = FastAPI(title='ObservabilityAI')

detector = AnomalyDetector(window=16, threshold=0.05)

class Point(BaseModel):
    series: str
    timestamp: int
    value: float

class QueryResult(BaseModel):
    series: str
    points: List[List[float]]

@app.post('/ingest')
def ingest(point: Point):
    store.add_point(point.series, point.timestamp, point.value)
    return {'status': 'ok'}

@app.get('/series/{series_name}')
def get_series(series_name: str, limit: int = 200):
    data = store.get_series(series_name, limit)
    return {'series': series_name, 'points': data}

@app.get('/anomalies/{series_name}')
def get_anomalies(series_name: str):
    data = store.get_series(series_name, 1000)
    if not data:
        raise HTTPException(status_code=404, detail='series not found')
    # build sliding windows
    values = [v for _, v in data]
    windows = []
    anomalies = []
    w = detector.window
    for i in range(max(0, len(values) - w + 1)):
        window = values[i:i+w]
        is_anom, score = detector.is_anomaly(window)
        if is_anom:
            anomalies.append({'start_index': i, 'score': score, 'window': window})
    return {'series': series_name, 'anomalies': anomalies}
