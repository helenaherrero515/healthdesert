import pandas as pd

from tests.data_quality.checks import check_facilities


def test_check_facilities_flags_problems():
    df = pd.DataFrame(
        {
            "facility_id": ["a", "a"],
            "bed_capacity": [-1, None],
            "latitude": [14.6, 95.0],
            "longitude": [121.0, 121.0],
            "psgc_code": ["1381300000", "9999999999"],
        }
    )
    errors = check_facilities(df, {"1381300000"})
    assert len(errors) == 4


def test_check_facilities_clean():
    df = pd.DataFrame(
        {
            "facility_id": ["a"],
            "bed_capacity": [None],
            "latitude": [14.6],
            "longitude": [121.0],
            "psgc_code": ["1381300000"],
        }
    )
    assert check_facilities(df, {"1381300000"}) == []
