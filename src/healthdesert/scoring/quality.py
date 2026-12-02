"""Data quality and confidence scores (plan §41-42, §104).

Data quality describes the inputs; confidence describes how much to trust the
resulting score. Confidence combines input quality with rank stability across
methodological variants, so an area that jumps from #10 to #700 depending on
assumptions is shown as low confidence even if its inputs are complete.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence

import pandas as pd

# Relative reliability of a value by the geographic level it was estimated at.
LEVEL_RELIABILITY = {"municipality": 1.0, "huc": 1.0, "province": 0.6, "region": 0.3}


def completeness(df: pd.DataFrame, columns: Sequence[str]) -> pd.Series:
    return df[list(columns)].notna().mean(axis=1)


def data_quality_score(
    df: pd.DataFrame,
    columns: Sequence[str],
    column_level: Mapping[str, str] | None = None,
    facility_valid_share: pd.Series | None = None,
) -> pd.Series:
    """0-100 score: completeness x geographic resolution x facility coordinate validity."""
    present = df[list(columns)].notna()
    if column_level:
        w = pd.Series({c: LEVEL_RELIABILITY[column_level.get(c, "municipality")] for c in columns})
        resolution = present.mul(w, axis=1).sum(axis=1) / len(columns)
    else:
        resolution = present.mean(axis=1)
    score = resolution
    if facility_valid_share is not None:
        score = score * facility_valid_share.reindex(df.index).fillna(0)
    return (100 * score).round(1)


def confidence_score(
    quality: pd.Series, rank_std: pd.Series, n_areas: int, max_std_share: float = 0.25
) -> pd.Series:
    """0-100 confidence: quality scaled down by rank instability.

    Instability is rank_std as a share of the number of areas; a std of
    ``max_std_share * n_areas`` or more gives zero stability.
    """
    stability = (1 - rank_std / (max_std_share * n_areas)).clip(0, 1)
    return (quality * stability).round(1)


def confidence_label(score: pd.Series) -> pd.Series:
    return pd.cut(score, [-0.1, 40, 70, 100], labels=["low", "moderate", "high"]).astype("string")
