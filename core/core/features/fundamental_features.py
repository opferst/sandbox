import pandas as pd


def compute_fundamental_features(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["fcf_yield"] = out["fcf"] / (out["market_cap"] + 1e-9)
    out["ev_ebitda"] = out["ev"] / (out["ebitda"] + 1e-9)
    return out
