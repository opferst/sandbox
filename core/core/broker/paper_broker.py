from core.broker.slippage import compute_slippage_bps
from core.broker.costs import commission_bps


def simulate_fill(price: float, qty: float, side: str, adv_usd: float) -> dict:
    notional = abs(price * qty)
    slip = compute_slippage_bps(notional, adv_usd)
    fill_price = price * (1 + slip / 10_000 if side == "BUY" else 1 - slip / 10_000)
    return {
        "price": fill_price,
        "qty": qty,
        "side": side,
        "slippage_bps": slip,
        "commission": commission_bps(notional),
    }
