import pandas as pd


def compute_insider_features(ins: pd.DataFrame, px: pd.DataFrame, cluster_window: int = 14, exec_window: int = 30) -> pd.DataFrame:
    merged = ins.merge(px[["symbol", "date", "market_cap"]], on="symbol", how="left")
    merged = merged[merged["filing_date"] <= merged["date"]]
    merged["signed_value"] = merged["value_usd"].where(merged["side"] == "BUY", -merged["value_usd"])
    agg = merged.groupby(["symbol", "date"], as_index=False)["signed_value"].sum()
    agg["ins_net_90"] = agg["signed_value"] / (merged["market_cap"].fillna(1.0))
    agg["cluster_buy_flag"] = 0
    agg["exec_buy_flag"] = 0
    return agg[["symbol", "date", "ins_net_90", "cluster_buy_flag", "exec_buy_flag"]]
