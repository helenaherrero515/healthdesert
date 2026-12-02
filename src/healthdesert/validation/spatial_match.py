"""Check that facility points fall inside their declared municipality (plan §44 steps 3-4).

Requires shapely (``pip install -e ".[geo]"``). Boundaries come from the
``municipalities`` geometry keyed by PSGC.
"""

from __future__ import annotations

from collections.abc import Mapping

import pandas as pd
from shapely import STRtree, points
from shapely.geometry.base import BaseGeometry

# Tolerance for points just outside a boundary (coastal facilities, simplified polygons).
DEFAULT_BUFFER_DEG = 0.005  # ~500 m


def locate_points(
    lat: pd.Series, lon: pd.Series, boundaries: Mapping[str, BaseGeometry]
) -> pd.Series:
    """PSGC of the boundary containing each point (NA if none)."""
    codes = list(boundaries)
    tree = STRtree([boundaries[c] for c in codes])
    pts = points(lon.to_numpy(), lat.to_numpy())
    pt_idx, geom_idx = tree.query(pts, predicate="within")
    out = pd.Series(pd.NA, index=lat.index, dtype="string")
    for p, g in zip(pt_idx, geom_idx, strict=True):
        out.iloc[p] = codes[g]
    return out


def check_declared_municipality(
    facilities: pd.DataFrame,
    boundaries: Mapping[str, BaseGeometry],
    buffer_deg: float = DEFAULT_BUFFER_DEG,
) -> pd.DataFrame:
    """Add ``located_psgc`` and ``location_match`` (MATCH / NEAR_BOUNDARY / MISMATCH / UNCHECKED)."""
    df = facilities.copy()
    df["located_psgc"] = pd.Series(pd.NA, index=df.index, dtype="string")
    df["location_match"] = "UNCHECKED"
    ok = df["coordinate_status"].eq("VALID") & df["psgc_code"].notna()
    if not ok.any():
        return df

    df.loc[ok, "located_psgc"] = locate_points(
        df.loc[ok, "latitude"], df.loc[ok, "longitude"], boundaries
    )
    for i in df.index[ok]:
        declared, located = df.at[i, "psgc_code"], df.at[i, "located_psgc"]
        if located == declared:
            df.at[i, "location_match"] = "MATCH"
            continue
        geom = boundaries.get(declared)
        pt = points(df.at[i, "longitude"], df.at[i, "latitude"])
        near = geom is not None and geom.buffer(buffer_deg).contains(pt)
        df.at[i, "location_match"] = "NEAR_BOUNDARY" if near else "MISMATCH"
    return df
