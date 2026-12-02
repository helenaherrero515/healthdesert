"""Need x supply mismatch (plan §36-37).

A single ``need - supply`` score hides very different situations (need 90 /
supply 80 equals need 20 / supply 10). We therefore publish a bivariate class
as the primary result and keep the continuous score for ranking only.

Classes use tertiles of each axis: they are relative project classifications,
not health standards (plan §37).
"""

from __future__ import annotations

import pandas as pd

TERTILE_LABELS = ("low", "medium", "high")

# (need tertile, supply tertile) -> public label
CLASS_LABELS = {
    ("high", "low"): "Critical mismatch",
    ("high", "medium"): "High need, limited supply",
    ("medium", "low"): "Moderate need, low supply",
    ("low", "low"): "Low need, low supply",
    ("high", "high"): "High need, strong supply",
}


def tertile(x: pd.Series) -> pd.Series:
    return pd.qcut(x.rank(method="first"), 3, labels=TERTILE_LABELS).astype("string")


def mismatch_score(need: pd.Series, supply: pd.Series) -> pd.Series:
    """Continuous 0-100 score: (need - supply) mapped linearly from [-100, 100]."""
    return (need - supply + 100) / 2


def bivariate_class(need: pd.Series, supply: pd.Series) -> pd.DataFrame:
    ok = need.notna() & supply.notna()
    out = pd.DataFrame(index=need.index)
    out["need_tertile"] = pd.Series(pd.NA, index=need.index, dtype="string")
    out["supply_tertile"] = pd.Series(pd.NA, index=need.index, dtype="string")
    out.loc[ok, "need_tertile"] = tertile(need[ok])
    out.loc[ok, "supply_tertile"] = tertile(supply[ok])
    out["mismatch_class"] = [
        CLASS_LABELS.get((n, s), "No marked mismatch") if pd.notna(n) else pd.NA
        for n, s in zip(out["need_tertile"], out["supply_tertile"], strict=True)
    ]
    out["mismatch_score"] = mismatch_score(need, supply)
    return out
