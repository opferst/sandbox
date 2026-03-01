from collections.abc import Mapping
import pandas as pd
from core.features.normalization import winsorize_series, robust_zscore


def compute_composite_score(df: pd.DataFrame, weights: Mapping[str, float], p_low: float = 0.01, p_high: float = 0.99) -> pd.DataFrame:
    out = df.copy()
    score = pd.Series(0.0, index=out.index)
    for feature, w in weights.items():
        if feature not in out.columns:
            out[feature] = 0.0
        z = robust_zscore(winsorize_series(out[feature].astype(float), p_low, p_high))
        out[f"z_{feature}"] = z
        score = score + w * z
    out["score"] = score
    return out
