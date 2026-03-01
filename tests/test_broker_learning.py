from core.broker.slippage import compute_slippage_bps
from core.broker.costs import commission_bps
from core.strategy.learning import objective


def test_slippage_cost_objective():
    s = compute_slippage_bps(100000, 10000000)
    c = commission_bps(100000)
    o = objective(1.0, -0.1, 0.2, 0)
    assert s > 0 and c > 0 and o > 0
