"""Sensitivity analysis across index variants (plan §38, §103-104).

Run the same data through several specs (equal weights, alternative weights,
dropped dimensions) and compare rankings with Spearman correlation.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence

import pandas as pd

from healthdesert.scoring.composite import rank_stability
from healthdesert.scoring.indicators import Indicator, build_index


def run_variants(
    df: pd.DataFrame, variants: Mapping[str, Sequence[Indicator]]
) -> pd.DataFrame:
    """One column of 0-100 scores per named variant."""
    return pd.DataFrame({name: build_index(df, spec)[0] for name, spec in variants.items()})


def spearman_matrix(scores: pd.DataFrame) -> pd.DataFrame:
    """Pairwise Spearman rank correlation between variants (no SciPy needed)."""
    return scores.rank().corr(method="pearson")


def drop_indicator_variants(
    base: Sequence[Indicator], name: str = "base"
) -> dict[str, list[Indicator]]:
    """Base spec plus one leave-one-out variant per indicator."""
    variants = {name: list(base)}
    for ind in base:
        variants[f"without_{ind.column}"] = [i for i in base if i is not ind]
    return variants


def sensitivity_report(
    df: pd.DataFrame, variants: Mapping[str, Sequence[Indicator]]
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Return (Spearman matrix, per-area rank stability)."""
    scores = run_variants(df, variants)
    return spearman_matrix(scores), rank_stability(scores)
