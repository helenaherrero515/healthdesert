"""Data-source registry (plan §45-46).

``data/metadata/data_sources.csv`` is the committed record of every dataset the
pipeline uses. Ingestion refuses files that are not registered there.
"""

from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass
from pathlib import Path

import pandas as pd

REGISTRY_COLUMNS = [
    "source_id",
    "agency",
    "dataset_name",
    "dataset_version",
    "release_date",
    "download_date",
    "reference_period",
    "url",
    "geographic_level",
    "variables_used",
    "processing_notes",
    "license",
]
REQUIRED = ["source_id", "agency", "dataset_name", "dataset_version", "download_date"]

# Versioned file names: <dataset>_<version>.<ext>, e.g. nhfr_2026_11.csv (plan §46).
_VERSIONED_NAME = re.compile(r"^[a-z0-9]+(?:_[a-z0-9]+)*_(?:\d{4}|v\d+)[a-z0-9_]*\.[a-z0-9]+$")
_FORBIDDEN_STEMS = {"latest", "final", "new", "current", "data"}


class RegistryError(ValueError):
    pass


@dataclass(frozen=True)
class Source:
    source_id: str
    agency: str
    dataset_name: str
    dataset_version: str
    download_date: str


def load_registry(path: str | Path) -> pd.DataFrame:
    df = pd.read_csv(path, dtype=str)
    missing_cols = set(REGISTRY_COLUMNS) - set(df.columns)
    if missing_cols:
        raise RegistryError(f"registry missing columns: {sorted(missing_cols)}")
    problems = validate_registry(df)
    if problems:
        raise RegistryError("; ".join(problems))
    return df


def validate_registry(df: pd.DataFrame) -> list[str]:
    problems: list[str] = []
    if df["source_id"].duplicated().any():
        problems.append("duplicate source_id")
    for col in REQUIRED:
        if df[col].isna().any() or (df[col].str.strip() == "").any():
            problems.append(f"empty {col}")
    for col in ("release_date", "download_date"):
        parsed = pd.to_datetime(df[col], format="%Y-%m-%d", errors="coerce")
        if (parsed.isna() & df[col].notna()).any():
            problems.append(f"{col} must be YYYY-MM-DD")
    return problems


def get_source(registry: pd.DataFrame, source_id: str) -> Source:
    row = registry.loc[registry["source_id"] == source_id]
    if row.empty:
        raise RegistryError(f"unregistered source: {source_id}")
    r = row.iloc[0]
    return Source(r.source_id, r.agency, r.dataset_name, r.dataset_version, r.download_date)


def check_versioned_filename(path: str | Path) -> None:
    """Raise if a raw file name is unversioned (e.g. ``latest.csv``)."""
    name = Path(path).name.lower()
    if Path(name).stem in _FORBIDDEN_STEMS or not _VERSIONED_NAME.match(name):
        raise RegistryError(
            f"{name!r} is not a versioned file name; use e.g. nhfr_2026_11.csv"
        )


def sha256(path: str | Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()
