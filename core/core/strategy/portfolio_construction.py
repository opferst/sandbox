import numpy as np
import pandas as pd


def construct_rank_bucket(scores: pd.DataFrame, q_long: float = 0.2, q_short: float = 0.2, gross: float = 1.0) -> pd.DataFrame:
    out = scores.copy()
    long_cut = out["score"].quantile(1 - q_long)
    short_cut = out["score"].quantile(q_short)
    out["weight"] = 0.0
    longs = out["score"] >= long_cut
    shorts = out["score"] <= short_cut
    if longs.any():
        out.loc[longs, "weight"] = (gross / 2) / longs.sum()
    if shorts.any():
        out.loc[shorts, "weight"] = -(gross / 2) / shorts.sum()
    return out


def construct_continuous(scores: pd.DataFrame, gamma: float = 1.0, gross: float = 1.0, w_max: float = 0.02) -> pd.DataFrame:
    out = scores.copy()
    raw = np.tanh(gamma * out["score"]) 
    raw = raw - raw.mean()
    scale = gross / (raw.abs().sum() + 1e-9)
    out["weight"] = (raw * scale).clip(-w_max, w_max)
    return out
