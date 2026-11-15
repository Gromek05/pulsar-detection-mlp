"""Metryki binarne z klasą pozytywną i konwencją progu zgodnymi z notebookiem."""
import numpy as np
from sklearn.metrics import (accuracy_score, precision_score, recall_score,
                             f1_score, roc_auc_score, confusion_matrix)

def evaluate_predictions(y_true, probabilities, *, threshold=0.5):
    """Oceń prawdopodobieństwa; odrzuć logity i nieokreślone AUC dla jednej klasy."""
    y = np.asarray(y_true)
    p = np.asarray(probabilities, dtype=float)
    if y.ndim != 1 or p.ndim != 1 or y.shape != p.shape or not y.size:
        raise ValueError("Labels and probabilities must be nonempty matching vectors")
    if not np.isin(y, [0, 1]).all() or np.unique(y).size != 2:
        raise ValueError("Both binary classes are required for ROC-AUC")
    if not np.isfinite(p).all() or ((p < 0) | (p > 1)).any():
        raise ValueError("Probabilities must be finite and within [0, 1]")
    if not np.isfinite(threshold) or not 0 <= threshold <= 1:
        raise ValueError("Threshold must be within [0, 1]")
    predicted = (p >= threshold).astype(int)
    return {"accuracy": accuracy_score(y, predicted),
            "precision": precision_score(y, predicted, zero_division=0),
            "recall": recall_score(y, predicted, zero_division=0),
            "f1": f1_score(y, predicted, zero_division=0),
            "roc_auc": roc_auc_score(y, p),
            "confusion_matrix": confusion_matrix(y, predicted, labels=[0, 1])}
