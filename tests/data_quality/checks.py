"""Reusable data-quality checks (plan §140-141), run against processed tables.

Usage from a pipeline step or test:
    errors = check_facilities(df, master_psgc)
    assert not errors, errors
"""

from __future__ import annotations

import pandas as pd


def check_facilities(df: pd.DataFrame, master_psgc: set[str]) -> list[str]:
    errors: list[str] = []
    if df["facility_id"].duplicated().any():
        errors.append("duplicate facility_id")
    if (df["bed_capacity"].dropna() < 0).any():
        errors.append("negative bed_capacity")
    lat, lon = df["latitude"].dropna(), df["longitude"].dropna()
    if not lat.between(-90, 90).all() or not lon.between(-180, 180).all():
        errors.append("coordinates out of range")
    unknown = set(df["psgc_code"].dropna()) - master_psgc
    if unknown:
        errors.append(f"{len(unknown)} PSGC codes not in master geography")
    return errors


def check_population(df: pd.DataFrame, master_psgc: set[str]) -> list[str]:
    errors: list[str] = []
    if (df["population_total"].dropna() < 0).any():
        errors.append("negative population")
    if df.duplicated(["psgc_code", "reference_year"]).any():
        errors.append("duplicate (psgc_code, reference_year)")
    unknown = set(df["psgc_code"]) - master_psgc
    if unknown:
        errors.append(f"{len(unknown)} PSGC codes not in master geography")
    return errors
