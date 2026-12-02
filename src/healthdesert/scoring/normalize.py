"""Normalization methods (plan §39-40). Missing values stay missing (plan §43)."""

from __future__ import annotations

import pandas as pd


def zscore(x: pd.Series) -> pd.Series:
    return (x - x.mean()) / x.std(ddof=0)


def robust_scale(x: pd.Series) -> pd.Series:
    iqr = x.quantile(0.75) - x.quantile(0.25)
    return (x - x.median()) / iqr


def minmax(x: pd.Series) -> pd.Series:
    lo, hi = x.min(), x.max()
    return (x - lo) / (hi - lo)


def percentile_rank(x: pd.Series) -> pd.Series:
    """0-1 percentile rank; NaN stays NaN."""
    return x.rank(pct=True)


def winsorize(x: pd.Series, lower: float = 0.01, upper: float = 0.99) -> pd.Series:
    return x.clip(x.quantile(lower), x.quantile(upper))


def orient(x: pd.Series, higher_is_worse: bool) -> pd.Series:
    """Flip a 0-1 indicator so that higher always means more need / less supply."""
    return x if higher_is_worse else 1 - x
