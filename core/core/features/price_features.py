import numpy as np
import pandas as pd


def compute_price_features(df: pd.DataFrame) -> pd.DataFrame:
    out = df.sort_values(["symbol", "date"]).copy()
    g = out.groupby("symbol", group_keys=False)
    out["ret1"] = g["close"].pct_change()
    out["mom_12_1"] = np.log(g["close"].shift(21) / g["close"].shift(252))
    out["mom_6"] = np.log(g["close"] / g["close"].shift(126))
    out["rev_5"] = -np.log(g["close"] / g["close"].shift(5))
    ma200 = g["close"].transform(lambda s: s.rolling(200).mean())
    out["trend"] = (out["close"] - ma200) / (ma200 + 1e-9)
    out["vol_20"] = g["ret1"].transform(lambda s: s.rolling(20).std())
    out["ra_mom"] = out["mom_6"] / (out["vol_20"] + 1e-9)

    def mdd63(s: pd.Series) -> pd.Series:
        roll_max = s.rolling(63).max()
        dd = s / (roll_max + 1e-9) - 1.0
        return dd.rolling(63).min()

    out["mdd_63"] = g["close"].transform(mdd63)
    return out
