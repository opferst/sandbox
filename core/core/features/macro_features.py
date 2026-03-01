import pandas as pd


def compute_macro_flags(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["vix_high_flag"] = (out.get("vix", 15) > 25).astype(int)
    out["rates_shock_flag"] = out.get("rates_chg", 0).abs().gt(0.5).astype(int)
    out["credit_widening_flag"] = out.get("credit_spread_chg", 0).gt(0.5).astype(int)
    return out
