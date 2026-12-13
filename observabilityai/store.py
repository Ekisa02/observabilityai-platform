from typing import Dict, List
from collections import defaultdict

# Simple in-memory time-series store
class InMemoryStore:
    def __init__(self):
        # series_name -> list of (timestamp: int, value: float)
        self._data: Dict[str, List[tuple]] = defaultdict(list)

    def add_point(self, series: str, timestamp: int, value: float):
        self._data[series].append((timestamp, float(value)))
        # keep small sorted window for demo
        self._data[series].sort()
        if len(self._data[series]) > 1000:
            self._data[series] = self._data[series][-1000:]

    def get_series(self, series: str, limit: int = 200):
        return self._data.get(series, [])[-limit:]

    def clear(self):
        self._data.clear()

store = InMemoryStore()
