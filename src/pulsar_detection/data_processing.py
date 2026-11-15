"""Walidacja CSV i przetwarzanie dopasowywane wyłącznie do części treningowej."""
import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

FEATURES = (
    "Mean of the integrated profile", "Standard deviation of the integrated profile",
    "Excess kurtosis of the integrated profile", "Skewness of the integrated profile",
    "Mean of the DM-SNR curve", "Standard deviation of the DM-SNR curve",
    "Excess kurtosis of the DM-SNR curve", "Skewness of the DM-SNR curve",
)

def load_data(path, *, labeled=True):
    """Wczytaj dane rozdzielane przecinkami; zachowaj braki do imputacji na części treningowej."""
    frame = pd.read_csv(path)
    frame.columns = frame.columns.str.strip()
    expected = list(FEATURES) + (["target_class"] if "target_class" in frame else [])
    if list(frame.columns) != expected or (labeled and "target_class" not in frame):
        raise ValueError("Expected the eight ordered feature columns and optional target_class")
    if frame.empty:
        raise ValueError("Dataset must not be empty")
    frame = frame.apply(pd.to_numeric, errors="raise")
    if np.isinf(frame.to_numpy()).any():
        raise ValueError("Infinite values are not supported")
    X = frame.loc[:, list(FEATURES)].copy()
    if X.isna().all().any():
        raise ValueError("A feature column is entirely missing")
    if not labeled:
        return X, None
    y = frame["target_class"]
    if y.isna().any() or not y.isin([0, 1]).all():
        raise ValueError("Labels must be nonmissing binary values")
    return X, y.astype(int)

def make_preprocessor():
    """Dopasuj potok po podziale danych, wyłącznie do cech części treningowej."""
    return Pipeline([("imputer", SimpleImputer(strategy="mean")),
                     ("scaler", StandardScaler())])
