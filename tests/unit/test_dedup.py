import pandas as pd

from healthdesert.cleaning.dedup import (
    drop_exact_duplicates,
    flag_probable_duplicates,
    normalize_name,
)


def test_normalize_name():
    assert normalize_name("St. Luke's Medical Center, Inc.") == "st luke s medical center"
    assert normalize_name(None) == ""


def test_drop_exact_duplicates_keeps_most_complete():
    df = pd.DataFrame(
        {"facility_id": ["A", "A", "B"], "bed_capacity": [None, 25, 10], "latitude": [14.0, 14.0, 15.0]}
    )
    out = drop_exact_duplicates(df)
    assert list(out["facility_id"]) == ["A", "B"]
    assert out.loc[out["facility_id"] == "A", "bed_capacity"].item() == 25


def test_flag_probable_duplicates():
    df = pd.DataFrame(
        {
            "facility_id": ["A", "B", "C", "D"],
            "facility_name": ["Adams RHU", "ADAMS  R.H.U.", "Adams RHU", "Adams RHU"],
            "facility_type": ["RHU", "RHU", "RHU", "BHS"],
            # B is ~40 m from A; C is ~11 km away; D is co-located but a different type.
            "latitude": [18.4500, 18.4503, 18.5500, 18.4500],
            "longitude": [120.9000, 120.9003, 120.9000, 120.9000],
        }
    )
    df.loc[1, "facility_name"] = "Adams RHU"  # same normalized name, different ID
    flags = flag_probable_duplicates(df, radius_m=100)
    assert flags[1] == "A"
    assert pd.isna(flags[0]) and pd.isna(flags[2]) and pd.isna(flags[3])
