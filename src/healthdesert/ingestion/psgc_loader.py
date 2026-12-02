"""Load the PSA PSGC publication into a tidy geography table (plan §13.1).

PSA publishes PSGC as an Excel workbook. Column headers vary slightly between
releases, so they are mapped through ``COLUMN_ALIASES``; confirm against the
release you download and record it in data/metadata/data_sources.csv.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from healthdesert.geography.psgc import LEVELS, assign_parents, normalize_psgc

COLUMN_ALIASES = {
    "psgc_code": ["10-digit PSGC", "PSGC", "psgc_code", "Code"],
    "name": ["Name", "name"],
    "level": ["Geographic Level", "Level", "level"],
    "city_class": ["City Class", "city_class"],
    "population": ["2024 Population", "2020 Population", "Population"],
}

OUTPUT_COLUMNS = ["psgc_code", "name", "level", "parent_psgc_code", "city_class", "population"]


def _pick(df: pd.DataFrame, field: str) -> str | None:
    lookup = {c.strip().lower(): c for c in df.columns}
    for alias in COLUMN_ALIASES[field]:
        if alias.lower() in lookup:
            return lookup[alias.lower()]
    return None


def tidy_psgc(raw: pd.DataFrame) -> pd.DataFrame:
    """Normalize a raw PSGC sheet. Raises ValueError on missing required columns."""
    cols = {f: _pick(raw, f) for f in COLUMN_ALIASES}
    for required in ("psgc_code", "name", "level"):
        if cols[required] is None:
            raise ValueError(f"PSGC sheet has no column for {required!r}")

    df = pd.DataFrame(
        {
            "psgc_code": raw[cols["psgc_code"]].map(normalize_psgc),
            "name": raw[cols["name"]].astype(str).str.strip(),
            "level": raw[cols["level"]].astype("string").str.strip(),
            "city_class": raw[cols["city_class"]] if cols["city_class"] else pd.NA,
            "population": (
                pd.to_numeric(raw[cols["population"]], errors="coerce").astype("Int64")
                if cols["population"]
                else pd.NA
            ),
        }
    )
    # Rows without a level are footnotes/blank rows in the PSA workbook.
    df = df[df["level"].notna() & (df["level"] != "")]
    unknown = set(df["level"]) - set(LEVELS)
    if unknown:
        raise ValueError(f"unknown geographic levels: {sorted(unknown)}")
    if df["psgc_code"].duplicated().any():
        raise ValueError("duplicate PSGC codes in sheet")

    df["parent_psgc_code"] = df["psgc_code"].map(assign_parents(df["psgc_code"].tolist()))
    return df[OUTPUT_COLUMNS].reset_index(drop=True)


def load_psgc(path: str | Path, sheet: str | int = "PSGC") -> pd.DataFrame:
    path = Path(path)
    if path.suffix.lower() in {".xlsx", ".xls"}:
        raw = pd.read_excel(path, sheet_name=sheet, dtype=str)
    else:
        raw = pd.read_csv(path, dtype=str)
    return tidy_psgc(raw)
