"""Population-derived indicators (plan §17-18).

Ratios are NaN (unknown) when the denominator is missing or zero; they are never
filled with 0. Density is descriptive context, not a need variable (plan §18).
"""

from __future__ import annotations

import numpy as np
import pandas as pd


def _ratio(num: pd.Series, den: pd.Series) -> pd.Series:
    num = pd.to_numeric(num, errors="coerce").astype(float)
    den = pd.to_numeric(den, errors="coerce").astype(float)
    return num / den.where(den > 0)


def population_features(pop: pd.DataFrame, land_area_km2: pd.Series | None = None) -> pd.DataFrame:
    """Derive ratios from a ``population_indicators``-shaped frame indexed by psgc_code.

    Expected columns: population_total, age_0_4, age_5_14, age_15_64, age_65_plus,
    and optionally female_15_49.
    """
    total = pop["population_total"]
    children = pop["age_0_4"] + pop["age_5_14"]
    out = pd.DataFrame(index=pop.index)
    out["population_total"] = total
    out["under5_ratio"] = _ratio(pop["age_0_4"], total)
    out["child_ratio"] = _ratio(children, total)
    out["elderly_ratio"] = _ratio(pop["age_65_plus"], total)
    out["dependency_ratio"] = _ratio(children + pop["age_65_plus"], pop["age_15_64"])
    if "female_15_49" in pop:
        out["female_reproductive_age_ratio"] = _ratio(pop["female_15_49"], total)
    if land_area_km2 is not None:
        out["population_density"] = _ratio(total, land_area_km2.reindex(pop.index))
        out["log_population_density"] = np.log1p(out["population_density"])
    return out
