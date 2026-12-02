"""Clean DOH NHFR facility extracts into the ``health_facilities`` schema (plan §14-15, §73).

NHFR export headers differ between releases; confirm them against the file you
download and extend ``COLUMN_ALIASES`` rather than renaming columns by hand.
"""

from __future__ import annotations

import re

import pandas as pd

from healthdesert.geography.psgc import is_valid_psgc, normalize_psgc
from healthdesert.validation.coordinates import classify_coordinate

COLUMN_ALIASES = {
    "facility_id": ["Health Facility Code", "Facility Code", "facility_id", "HFHUDCODE"],
    "facility_name": ["Facility Name", "Health Facility Name", "facility_name"],
    "facility_type": ["Health Facility Type", "Facility Type", "facility_type"],
    "ownership": ["Ownership Major Classification", "Ownership", "ownership"],
    "hospital_level": ["Service Capability", "Hospital Level", "hospital_level"],
    "psgc_code": ["City/Municipality PSGC", "PSGC", "psgc_code"],
    "latitude": ["Latitude", "latitude"],
    "longitude": ["Longitude", "longitude"],
    "bed_capacity": ["Bed Capacity", "Authorized Bed Capacity", "bed_capacity"],
    "operating_status": ["Service Status", "Status", "operating_status"],
}

# Canonical facility types used downstream (capacity features, simulator).
TYPE_PATTERNS = [
    ("Hospital", r"hospital|infirmary"),
    ("RHU", r"rural health unit|\brhu\b|health center|urban health"),
    ("BHS", r"barangay health station|\bbhs\b"),
    ("Birthing Home", r"birthing|lying-?in|maternity"),
    ("Other", r".*"),
]


def canonical_type(raw: object) -> str | None:
    if raw is None or pd.isna(raw):
        return None
    s = str(raw).strip().lower()
    return next(name for name, pat in TYPE_PATTERNS if re.search(pat, s))


def parse_beds(raw: object) -> int | None:
    """Bed counts: blank/unknown stays None (never 0); negatives are invalid -> None."""
    if raw is None or pd.isna(raw) or str(raw).strip() == "":
        return None
    try:
        n = int(float(str(raw).replace(",", "").strip()))
    except ValueError:
        return None
    return n if n >= 0 else None


def _psgc_or_none(raw: object) -> str | None:
    return normalize_psgc(raw) if raw is not None and not pd.isna(raw) and is_valid_psgc(raw) else None


def clean_facilities(raw: pd.DataFrame, source_id: str) -> pd.DataFrame:
    lookup = {c.strip().lower(): c for c in raw.columns}
    out = pd.DataFrame(index=raw.index)
    for field, aliases in COLUMN_ALIASES.items():
        col = next((lookup[a.lower()] for a in aliases if a.lower() in lookup), None)
        out[field] = raw[col] if col else pd.NA

    if out["facility_id"].isna().all():
        raise ValueError("no facility_id column found")

    out["facility_id"] = out["facility_id"].astype(str).str.strip()
    out["facility_name"] = out["facility_name"].astype("string").str.strip().str.replace(
        r"\s+", " ", regex=True
    )
    out["facility_type_raw"] = out["facility_type"]
    out["facility_type"] = out["facility_type"].map(canonical_type)
    out["bed_capacity"] = out["bed_capacity"].map(parse_beds).astype("Int64")
    out["psgc_code"] = out["psgc_code"].map(_psgc_or_none)
    out["latitude"] = pd.to_numeric(out["latitude"], errors="coerce")
    out["longitude"] = pd.to_numeric(out["longitude"], errors="coerce")
    out["coordinate_status"] = [
        classify_coordinate(la, lo).value
        for la, lo in zip(out["latitude"], out["longitude"], strict=True)
    ]
    out["source_id"] = source_id
    return out.reset_index(drop=True)
