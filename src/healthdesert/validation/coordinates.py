"""Facility coordinate validation (plan §44)."""

from __future__ import annotations

import math
from enum import Enum

# Rough Philippine bounding box. A box check only flags gross errors; the
# point-in-province / point-in-municipality checks need boundary geometry.
PH_LAT = (4.2, 21.3)
PH_LON = (116.0, 127.0)


class CoordinateStatus(str, Enum):
    VALID = "VALID"
    SUSPECT = "SUSPECT"
    INVALID = "INVALID"
    MISSING = "MISSING"


def _missing(v: object) -> bool:
    return v is None or (isinstance(v, float) and math.isnan(v))


def _in_ph(lat: float, lon: float) -> bool:
    return PH_LAT[0] <= lat <= PH_LAT[1] and PH_LON[0] <= lon <= PH_LON[1]


def classify_coordinate(lat: float | None, lon: float | None) -> CoordinateStatus:
    if _missing(lat) or _missing(lon):
        return CoordinateStatus.MISSING
    if _in_ph(lat, lon):
        return CoordinateStatus.VALID
    # Swapped lat/lon is a common data-entry error: flag rather than discard.
    # (Checked before the range test, since a swapped PH latitude is > 90.)
    if _in_ph(lon, lat):
        return CoordinateStatus.SUSPECT
    return CoordinateStatus.INVALID
