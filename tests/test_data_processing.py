from pathlib import Path
import numpy as np
import pandas as pd
import pytest
from pulsar_detection.data_processing import load_data, make_preprocessor, FEATURES
ROOT = Path(__file__).resolve().parents[1]

def test_supplied_data():
    X, y = load_data(ROOT / "data/pulsar_data_train.csv")
    assert X.shape == (12528, 8)
    assert y.value_counts().to_dict() == {0: 11375, 1: 1153}
    assert X.isna().sum().tolist() == [0, 0, 1735, 0, 0, 1178, 0, 625]
    X_test, y_test = load_data(ROOT / "data/pulsar_data_test.csv", labeled=False)
    assert X_test.shape == (5370, 8) and y_test is None
    with pytest.raises(ValueError):
        load_data(ROOT / "data/pulsar_data_test.csv")

@pytest.mark.parametrize("kind", ["schema", "label", "infinity", "empty_column", "text", "empty"])
def test_invalid_data(tmp_path, kind):
    df = pd.DataFrame([[1.] * 8, [2.] * 8], columns=FEATURES)
    df["target_class"] = [0, 1]
    if kind == "schema": df = df.rename(columns={FEATURES[0]: "bad"})
    elif kind == "label": df.loc[0, "target_class"] = 2
    elif kind == "infinity": df.loc[0, FEATURES[0]] = np.inf
    elif kind == "empty_column": df[FEATURES[0]] = np.nan
    elif kind == "text": df[FEATURES[0]] = "invalid"
    elif kind == "empty": df = df.iloc[:0]
    path = tmp_path / "bad.csv"
    df.to_csv(path, index=False)
    with pytest.raises((ValueError, TypeError)): load_data(path)

def test_train_only_preprocessing():
    train = np.array([[1., 2.], [3., np.nan], [5., 6.]])
    pipeline = make_preprocessor()
    transformed = pipeline.fit_transform(train)
    np.testing.assert_allclose(transformed.mean(axis=0), 0, atol=1e-12)
    before = pipeline.named_steps["scaler"].mean_.copy()
    held_out = pipeline.transform([[1000., np.nan]])
    assert np.isfinite(held_out).all()
    np.testing.assert_array_equal(pipeline.named_steps["scaler"].mean_, before)
    np.testing.assert_allclose(pipeline.named_steps["imputer"].statistics_, [3., 4.])
