"""Composite index construction (plan §30-38, §103-104).

Weights are an explicit input so equal / expert / PCA / sensitivity variants
all run through the same code path.
"""

from __future__ import annotations

from collections.abc import Mapping

import pandas as pd


def weighted_index(
    df: pd.DataFrame,
    weights: Mapping[str, float],
    min_coverage: float = 0.5,
) -> pd.Series:
    """Weighted mean of normalized, oriented 0-1 indicators, scaled to 0-100.

    Missing indicators are dropped and the remaining weights re-normalized per row.
    Rows whose available weight share is below ``min_coverage`` return NaN rather
    than a score built from too little data.
    """
    cols = list(weights)
    w = pd.Series(weights, dtype=float)
    values = df[cols]
    weight_present = values.notna().mul(w, axis=1).sum(axis=1)
    total = values.fillna(0).mul(w, axis=1).sum(axis=1)
    score = 100 * total / weight_present
    return score.where(weight_present / w.sum() >= min_coverage)


def contributions(df: pd.DataFrame, weights: Mapping[str, float]) -> pd.DataFrame:
    """Exact per-indicator contribution to ``weighted_index`` (explainability UI, plan §92).

    The index is a deterministic formula, so its contributors are exact; SHAP is
    reserved for the separate outcome model (plan §57).
    """
    cols = list(weights)
    w = pd.Series(weights, dtype=float)
    weight_present = df[cols].notna().mul(w, axis=1).sum(axis=1)
    return 100 * df[cols].mul(w, axis=1).div(weight_present, axis=0)


def rank_stability(scores: pd.DataFrame) -> pd.DataFrame:
    """Rank mean/std/min/max per area across model variants (one column per variant)."""
    ranks = scores.rank(ascending=False, axis=0)
    return pd.DataFrame(
        {
            "rank_mean": ranks.mean(axis=1),
            "rank_std": ranks.std(axis=1),
            "rank_min": ranks.min(axis=1),
            "rank_max": ranks.max(axis=1),
        }
    )
