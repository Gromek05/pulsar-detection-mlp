import numpy as np
import pytest
from pulsar_detection.evaluation import evaluate_predictions

def test_known_metrics_and_threshold():
    result = evaluate_predictions([0, 0, 1, 1], [0.1, 0.5, 0.4, 0.9])
    for name in ["accuracy", "precision", "recall", "f1"]: assert result[name] == 0.5
    assert result["roc_auc"] == 0.75
    np.testing.assert_array_equal(result["confusion_matrix"], [[1, 1], [1, 1]])

@pytest.mark.parametrize("y,p", [([], []), ([0, 1], [0.1]), ([0, 2], [0.1, 0.9]),
    ([0, 0], [0.1, 0.2]), ([0, 1], [float("nan"), 0.5]), ([0, 1], [-1, 2]),
    ([[0], [1]], [[0.1], [0.9]])])
def test_invalid_predictions(y, p):
    with pytest.raises(ValueError): evaluate_predictions(y, p)

def test_invalid_threshold():
    with pytest.raises(ValueError): evaluate_predictions([0, 1], [0.2, 0.8], threshold=2)
