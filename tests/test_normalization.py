import pandas as pd
from core.features.normalization import winsorize_series, robust_zscore


def test_winsorize_and_robust_zscore():
    s = pd.Series([1, 2, 3, 4, 100])
    w = winsorize_series(s, 0.0, 0.8)
    assert w.max() <= 4
    z = robust_zscore(pd.Series([1, 2, 3]))
    assert round(float(z.iloc[1]), 6) == 0.0
