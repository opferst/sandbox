import pandas as pd
from core.strategy.portfolio_construction import construct_rank_bucket
from core.strategy.risk import validate_portfolio


def test_neutral_rank_portfolio_and_risk():
    df = pd.DataFrame({"symbol": ["A", "B", "C", "D"], "score": [2, 1, -1, -2], "sector": ["x", "x", "y", "y"]})
    out = construct_rank_bucket(df, q_long=0.5, q_short=0.5, gross=1.0)
    assert abs(out["weight"].sum()) < 1e-9
    v = validate_portfolio(out, {"gross_cap": 1.0, "net_cap": 0.02, "single_name_cap": 0.5, "sector_cap": 1.0})
    assert v == []
