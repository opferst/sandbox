from dataclasses import dataclass


@dataclass
class ObjectiveParams:
    lam: float = 0.5
    mu: float = 0.2
    nu: float = 2.0


def objective(sharpe: float, max_dd: float, turnover: float, risk_violations: int, params: ObjectiveParams = ObjectiveParams()) -> float:
    return sharpe - params.lam * abs(max_dd) - params.mu * turnover - params.nu * risk_violations
