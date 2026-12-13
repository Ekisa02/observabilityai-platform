import torch
import torch.nn as nn

# Small autoencoder for univariate time-series windows
class AE(nn.Module):
    def __init__(self, window_size: int = 16, latent: int = 4):
        super().__init__()
        self.enc = nn.Sequential(
            nn.Linear(window_size, max(latent, 8)),
            nn.ReLU(),
            nn.Linear(max(latent, 8), latent),
            nn.ReLU(),
        )
        self.dec = nn.Sequential(
            nn.Linear(latent, max(latent, 8)),
            nn.ReLU(),
            nn.Linear(max(latent, 8), window_size),
        )

    def forward(self, x):
        z = self.enc(x)
        return self.dec(z)
