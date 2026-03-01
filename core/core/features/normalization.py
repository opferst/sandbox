import numpy as np
import pandas as pd


def winsorize_series(s: pd.Series, p_low: float = 0.01, p_high: float = 0.99) -> pd.Series:
    low, high = s.quantile([p_low, p_high])
    return s.clip(lower=low, upper=high)


def robust_zscore(s: pd.Series, eps: float = 1e-9) -> pd.Series:
    med = s.median()
    mad = (s - med).abs().median()
    denom = 1.4826 * mad + eps
    z = (s - med) / denom
    return z.replace([np.inf, -np.inf], 0.0).fillna(0.0)
