
def commission_bps(notional: float, bps: float = 0.5) -> float:
    return notional * bps / 10_000
