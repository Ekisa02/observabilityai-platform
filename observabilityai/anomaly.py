from typing import List, Tuple
import torch
import torch.nn.functional as F
from .models import AE

class AnomalyDetector:
    def __init__(self, window: int = 16, threshold: float = 0.1):
        self.window = window
        self.threshold = threshold
        self.model = AE(window_size=window)
        # keep untrained model for demo; in real use, persist trained weights

    def score_window(self, values: List[float]) -> float:
        if len(values) != self.window:
            raise ValueError('window length mismatch')
        x = torch.tensor(values, dtype=torch.float32).unsqueeze(0)
        recon = self.model(x)
        loss = F.mse_loss(recon, x, reduction='mean').item()
        return loss

    def is_anomaly(self, values: List[float]) -> Tuple[bool, float]:
        score = self.score_window(values)
        return (score > self.threshold, score)
