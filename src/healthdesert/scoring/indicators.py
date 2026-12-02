"""Declarative indicator specs for building an index (plan §31-32, §38-40).

Each indicator declares its direction and transform, so every index is built
the same way and the methodology page can be generated from the spec.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Literal

import numpy as np
import pandas as pd

from healthdesert.scoring import normalize
from healthdesert.scoring.composite import contributions, weighted_index

Transform = Literal["percentile", "minmax", "log_minmax", "winsor_minmax"]


@dataclass(frozen=True)
class Indicator:
    column: str
    higher_is_worse: bool
    weight: float = 1.0
    transform: Transform = "percentile"
    label: str = ""


def _transform(x: pd.Series, how: Transform) -> pd.Series:
    x = pd.to_numeric(x, errors="coerce").astype(float)
    if how == "percentile":
        return normalize.percentile_rank(x)
    if how == "minmax":
        return normalize.minmax(x)
    if how == "log_minmax":
        return normalize.minmax(np.log1p(x.clip(lower=0)))
    if how == "winsor_minmax":
        return normalize.minmax(normalize.winsorize(x))
    raise ValueError(how)


def prepare(df: pd.DataFrame, spec: Sequence[Indicator]) -> pd.DataFrame:
    """Normalize and orient each indicator to 0-1 where 1 = worse."""
    return pd.DataFrame(
        {
            i.column: normalize.orient(_transform(df[i.column], i.transform), i.higher_is_worse)
            for i in spec
        },
        index=df.index,
    )


def build_index(
    df: pd.DataFrame, spec: Sequence[Indicator], min_coverage: float = 0.5
) -> tuple[pd.Series, pd.DataFrame]:
    """Return (0-100 index, per-indicator contributions)."""
    prepared = prepare(df, spec)
    weights = {i.column: i.weight for i in spec}
    return (
        weighted_index(prepared, weights, min_coverage),
        contributions(prepared, weights),
    )


# Baseline need spec (Model A, equal weights). Health outcomes are deliberately
# excluded: they are the validation target (plan §26). Density is excluded per
# plan §18.
NEED_V1 = (
    Indicator("elderly_ratio", True, label="Share aged 65+"),
    Indicator("under5_ratio", True, label="Share aged under 5"),
    Indicator("poverty_incidence", True, label="Poverty incidence"),
    Indicator("no_insurance_rate", True, label="Without health insurance"),
    Indicator("no_safe_water_rate", True, label="Without safe water"),
)
