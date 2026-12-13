from observabilityai.anomaly import AnomalyDetector

def test_detector_window_score():
    det = AnomalyDetector(window=4, threshold=0.01)
    # normal sequence
    vals = [0.1, 0.11, 0.09, 0.1]
    is_anom, score = det.is_anomaly(vals)
    assert isinstance(score, float)
    assert is_anom in (True, False)
