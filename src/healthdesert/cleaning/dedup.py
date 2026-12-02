"""Facility deduplication (plan §44 step 6).

Two passes:
1. exact duplicate ``facility_id`` rows: keep the most complete row;
2. probable duplicates under different IDs: same normalized name, same type,
   within ``radius_m`` of each other. These are *flagged*, not dropped, because
   two co-located facilities (e.g. an RHU and a birthing home) can be legitimate.
"""

from __future__ import annotations

import re

import numpy as np
import pandas as pd

from healthdesert.features.accessibility import haversine_km

_STOPWORDS = r"\b(the|of|and|inc|corp|corporation)\b"


def normalize_name(name: object) -> str:
    if name is None or pd.isna(name):
        return ""
    s = re.sub(r"[^a-z0-9 ]", " ", str(name).lower())
    s = re.sub(_STOPWORDS, " ", s)
    return re.sub(r"\s+", " ", s).strip()


def drop_exact_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """Keep, per facility_id, the row with the fewest missing values."""
    completeness = df.notna().sum(axis=1)
    order = completeness.sort_values(ascending=False, kind="stable").index
    return df.loc[order].drop_duplicates("facility_id", keep="first").sort_index()


def flag_probable_duplicates(df: pd.DataFrame, radius_m: float = 100.0) -> pd.Series:
    """Return, per row, the facility_id of an earlier probable duplicate (else NA)."""
    result = pd.Series(pd.NA, index=df.index, dtype="string")
    key = df["facility_name"].map(normalize_name) + "|" + df["facility_type"].astype(str)
    has_xy = df["latitude"].notna() & df["longitude"].notna()
    for _, group in df[has_xy].groupby(key[has_xy]):
        if len(group) < 2:
            continue
        d = haversine_km(group["latitude"], group["longitude"], group["latitude"], group["longitude"])
        close = (d * 1000 <= radius_m) & ~np.eye(len(group), dtype=bool)
        ids = group["facility_id"].to_numpy()
        for i in range(1, len(group)):
            earlier = np.flatnonzero(close[i, :i])
            if earlier.size:
                result.loc[group.index[i]] = ids[earlier[0]]
    return result
