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
