
def compute_slippage_bps(trade_notional: float, adv_usd: float, spread_bps: float = 5.0, k: float = 15.0, p: float = 0.5) -> float:
    impact = k * ((trade_notional / max(adv_usd, 1.0)) ** p)
    return spread_bps / 2 + impact
