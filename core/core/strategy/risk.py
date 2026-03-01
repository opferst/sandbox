import pandas as pd


def validate_portfolio(weights: pd.DataFrame, constraints: dict) -> list[str]:
    violations: list[str] = []
    w = weights["weight"]
    if w.abs().sum() > constraints.get("gross_cap", 1.0):
        violations.append("gross_exposure_cap")
    if abs(w.sum()) > constraints.get("net_cap", 0.02):
        violations.append("net_exposure_cap")
    if (w.abs() > constraints.get("single_name_cap", 0.02)).any():
        violations.append("single_name_cap")
    if "sector" in weights.columns:
        sec = weights.groupby("sector")["weight"].sum().abs()
        if (sec > constraints.get("sector_cap", 0.05)).any():
            violations.append("sector_cap")
    return violations
