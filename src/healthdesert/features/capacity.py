"""Within-municipality capacity descriptors (plan §32, §96-98).

These are descriptive. The supply side of the mismatch uses E2SFCA accessibility
(features/accessibility.py), which accounts for cross-boundary use; per-capita
counts inside a boundary should not be used as the final supply measure.

Zero vs unknown: a municipality with no listed facilities gets count 0 (the
registry is the authority on existence), but beds_per_10k is NaN when any
hospital in it has unknown bed capacity.
"""

from __future__ import annotations

import pandas as pd

PER = 10_000


def capacity_features(facilities: pd.DataFrame, population: pd.Series) -> pd.DataFrame:
    """Aggregate cleaned facilities to municipalities.

    facilities: cleaned NHFR rows with psgc_code, facility_type, bed_capacity.
    population: population_total indexed by psgc_code (defines the output rows).
    """
    f = facilities[facilities["psgc_code"].notna()]
    counts = pd.crosstab(f["psgc_code"], f["facility_type"]).reindex(population.index, fill_value=0)
    out = pd.DataFrame(index=population.index)
    out["facility_count"] = counts.sum(axis=1)
    for t, col in [("Hospital", "hospital_count"), ("RHU", "rhu_count"), ("BHS", "bhs_count")]:
        out[col] = counts.get(t, 0)
    out["primary_care_count"] = out["rhu_count"] + out["bhs_count"]

    hospitals = f[f["facility_type"] == "Hospital"]
    beds = hospitals.groupby("psgc_code")["bed_capacity"].agg(
        bed_capacity="sum", beds_unknown=lambda s: s.isna().sum()
    )
    beds = beds.reindex(population.index)
    beds["bed_capacity"] = beds["bed_capacity"].fillna(0)  # no hospitals -> 0 beds
    beds["beds_unknown"] = beds["beds_unknown"].fillna(0)
    out["bed_capacity"] = beds["bed_capacity"].astype(float).where(beds["beds_unknown"] == 0)

    pop = population.where(population > 0)
    out["facilities_per_10k"] = out["facility_count"] / pop * PER
    out["beds_per_10k"] = out["bed_capacity"] / pop * PER
    return out


def concentration_ratio(capacity: pd.Series, population: pd.Series) -> pd.Series:
    """Capacity share / population share (plan §96). <1 means under-supplied relative to people."""
    return (capacity / capacity.sum()) / (population / population.sum())
