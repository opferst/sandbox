import pandas as pd
from core.strategy.composite_score import compute_composite_score


def test_composite_score_exists():
    df = pd.DataFrame({"a": [1.0, 2.0], "b": [2.0, 1.0]})
    out = compute_composite_score(df, {"a": 1.0, "b": -1.0})
    assert "score" in out.columns
