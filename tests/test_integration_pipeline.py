import pandas as pd
from core.strategy.composite_score import compute_composite_score
from core.strategy.portfolio_construction import construct_rank_bucket
from core.strategy.evaluation import compute_metrics


def test_e2e_pipeline_smoke():
    df = pd.DataFrame({"symbol": ["A", "B", "C", "D"], "mom_6": [0.2, 0.1, -0.1, -0.2], "fcf_yield": [0.1, 0.05, 0.03, 0.02]})
    s = compute_composite_score(df, {"mom_6": 0.6, "fcf_yield": 0.5})
    p = construct_rank_bucket(s[["symbol", "score"]], 0.5, 0.5)
    assert "weight" in p.columns
    m = compute_metrics(pd.Series([0.01, -0.005, 0.004]))
    assert "sharpe" in m
