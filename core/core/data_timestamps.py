import pandas as pd


def enforce_point_in_time(df: pd.DataFrame, asof_col: str, cutoff_col: str) -> pd.DataFrame:
    return df[df[asof_col] <= df[cutoff_col]].copy()
