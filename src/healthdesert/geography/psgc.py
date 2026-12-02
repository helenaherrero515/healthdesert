"""PSGC helpers. PSGC is the canonical join key (plan §11); never join on names."""

from __future__ import annotations

import re

# PSA moved to a 10-digit PSGC in 2021. Pin the PSGC release you use in data/metadata.
_PSGC_RE = re.compile(r"^\d{10}$")


def normalize_psgc(code: str | int) -> str:
    """Return a 10-digit zero-padded PSGC string, or raise ValueError."""
    s = str(code).strip()
    if s.isdigit() and len(s) < 10:
        s = s.zfill(10)
    if not _PSGC_RE.match(s):
        raise ValueError(f"invalid PSGC code: {code!r}")
    return s


def is_valid_psgc(code: str | int) -> bool:
    try:
        normalize_psgc(code)
    except ValueError:
        return False
    return True


def region_code(psgc: str | int) -> str:
    """Region prefix (first 2 digits) of a 10-digit PSGC."""
    return normalize_psgc(psgc)[:2]


# 10-digit PSGC layout: RR PPP MM BBB (region, province, city/municipality, barangay).
# Levels are taken from PSA's "Geographic Level" column, not inferred from trailing
# zeros: NCR districts and Manila's sub-municipalities break the zero pattern.
LEVELS = ("Reg", "Prov", "Dist", "City", "Mun", "SubMun", "SGU", "Bgy")
LGU_LEVELS = ("City", "Mun", "SGU")  # the primary analytical unit (plan §9)


def candidate_parents(psgc: str | int) -> list[str]:
    """Possible parent codes, nearest first (sub-municipality, city/mun, province, region)."""
    c = normalize_psgc(psgc)
    candidates = [c[:7] + "000", c[:5] + "00000", c[:2] + "00000000"]
    return [p for p in dict.fromkeys(candidates) if p != c]


def assign_parents(codes: list[str]) -> dict[str, str | None]:
    """Map every code to its nearest existing ancestor among ``codes`` (None for regions)."""
    known = set(codes)
    return {
        c: next((p for p in candidate_parents(c) if p in known), None) for c in codes
    }
