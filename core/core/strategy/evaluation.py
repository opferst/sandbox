import numpy as np
import pandas as pd


def compute_metrics(pnl: pd.Series) -> dict[str, float]:
    r = pnl.fillna(0.0)
    ann_ret = r.mean() * 252
    ann_vol = r.std(ddof=0) * (252 ** 0.5)
    sharpe = ann_ret / (ann_vol + 1e-9)
    nav = (1 + r).cumprod()
    dd = nav / nav.cummax() - 1
    return {
        "ann_return": float(ann_ret),
        "ann_vol": float(ann_vol),
        "sharpe": float(sharpe),
        "max_drawdown": float(dd.min()) if not dd.empty else 0.0,
        "turnover": float(r.abs().mean()),
    }
