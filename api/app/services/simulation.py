"""Facility-placement simulation over the current run's demand points (plan §60-63)."""

from __future__ import annotations

import numpy as np
import pandas as pd

from healthdesert.features.accessibility import haversine_km
from healthdesert.optimization.mclp import greedy_mclp

# v1 travel-time proxy until a road/ferry network is available (plan §34).
AVG_SPEED_KMH = 30.0
DETOUR_FACTOR = 1.3

ASSUMPTIONS_V1 = [
    f"Travel time approximated as straight-line distance x {DETOUR_FACTOR} at {AVG_SPEED_KMH:g} km/h.",
    "Demand and candidate sites are municipality points, not a population grid.",
    "Existing facilities are not yet counted as providing coverage.",
    "Results show simulated potential improvement, not guaranteed outcomes.",
]


def travel_minutes(a: pd.DataFrame, b: pd.DataFrame) -> np.ndarray:
    km = haversine_km(a["latitude"], a["longitude"], b["latitude"], b["longitude"])
    return km * DETOUR_FACTOR / AVG_SPEED_KMH * 60


def place_facilities(
    municipalities: pd.DataFrame,
    count: int,
    threshold_minutes: float,
    vulnerability_weighted: bool,
    region_psgc: str | None = None,
) -> dict:
    df = municipalities
    if region_psgc:
        df = df[df["psgc_code"].str[:2] == region_psgc[:2]]
    df = df.dropna(subset=["latitude", "longitude", "population"]).reset_index(drop=True)
    if df.empty:
        return {"recommended_psgc": [], "population_newly_covered": 0,
                "vulnerable_population_newly_covered": 0, "assumptions": ASSUMPTIONS_V1}

    pop = df["population"].to_numpy(float)
    weighted = pop * df["vulnerability_weight"].fillna(1.0).to_numpy(float)
    cost = travel_minutes(df, df)
    chosen, _ = greedy_mclp(weighted if vulnerability_weighted else pop, cost, threshold_minutes, count)
    covered = (cost[:, chosen] <= threshold_minutes).any(axis=1) if chosen else np.zeros(len(df), bool)
    return {
        "recommended_psgc": df.loc[chosen, "psgc_code"].tolist(),
        "population_newly_covered": int(pop[covered].sum()),
        "vulnerable_population_newly_covered": round(weighted[covered].sum()),
        "assumptions": ASSUMPTIONS_V1,
    }
