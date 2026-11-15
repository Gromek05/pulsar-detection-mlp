"""Architektura wydzielona bez zmian z komórki 23 notebooka (numeracja od zera)."""
from torch import nn

class PulsarMLP(nn.Module):
    """Osiem cech wejściowych i jeden nieznormalizowany logit klasyfikacji binarnej."""
    def __init__(self):
        super().__init__()
        self.network = nn.Sequential(
            nn.Linear(8, 32), nn.BatchNorm1d(32), nn.ReLU(), nn.Dropout(0.25),
            nn.Linear(32, 16), nn.ReLU(), nn.Dropout(0.15), nn.Linear(16, 1),
        )

    def forward(self, x):
        return self.network(x)
