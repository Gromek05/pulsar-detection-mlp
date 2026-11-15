import pytest
import torch
from pulsar_detection.model import PulsarMLP

def test_model_dimensions_and_architecture():
    model = PulsarMLP().eval()
    assert model(torch.zeros(3, 8)).shape == (3, 1)
    assert sum(p.numel() for p in model.parameters()) == 897
    assert [m.p for m in model.modules() if isinstance(m, torch.nn.Dropout)] == [0.25, 0.15]
    with pytest.raises(RuntimeError): model(torch.zeros(3, 7))
