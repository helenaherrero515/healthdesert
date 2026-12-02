import pandas as pd
import pytest

shapely = pytest.importorskip("shapely")
from shapely.geometry import box

from healthdesert.validation.spatial_match import check_declared_municipality

BOUNDARIES = {"0000000100": box(120.0, 14.0, 121.0, 15.0), "0000000200": box(121.0, 14.0, 122.0, 15.0)}


def test_check_declared_municipality():
    df = pd.DataFrame(
        {
            "psgc_code": ["0000000100", "0000000100", "0000000100", "0000000100"],
            "latitude": [14.5, 14.5, 14.5, None],
            "longitude": [120.5, 121.002, 121.5, None],
            "coordinate_status": ["VALID", "VALID", "VALID", "MISSING"],
        }
    )
    out = check_declared_municipality(df, BOUNDARIES)
    assert list(out["location_match"]) == ["MATCH", "NEAR_BOUNDARY", "MISMATCH", "UNCHECKED"]
    assert out.loc[2, "located_psgc"] == "0000000200"
