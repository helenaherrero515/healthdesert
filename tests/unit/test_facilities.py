import pandas as pd
import pytest

from healthdesert.cleaning.facilities import canonical_type, clean_facilities, parse_beds

RAW = pd.DataFrame(
    {
        "Health Facility Code": ["DOH000001", "DOH000002", "DOH000003"],
        "Facility Name": ["  Adams   District Hospital", "Adams RHU", "Brgy. 1 BHS"],
        "Health Facility Type": ["Hospital", "Rural Health Unit", "Barangay Health Station"],
        "City/Municipality PSGC": ["102801000", "0102801000", "bad"],
        "Latitude": ["18.45", "120.9", ""],
        "Longitude": ["120.9", "18.45", ""],
        "Bed Capacity": ["25", "", "0"],
    }
)


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("General Hospital", "Hospital"),
        ("Infirmary", "Hospital"),
        ("Rural Health Unit", "RHU"),
        ("City Health Center", "RHU"),
        ("Barangay Health Station", "BHS"),
        ("Lying-in Clinic", "Birthing Home"),
        ("Dental Clinic", "Other"),
        (None, None),
    ],
)
def test_canonical_type(raw, expected):
    assert canonical_type(raw) == expected


@pytest.mark.parametrize(
    ("raw", "expected"), [("25", 25), ("1,200", 1200), ("", None), (None, None), ("-3", None), ("0", 0)]
)
def test_parse_beds_keeps_unknown_distinct_from_zero(raw, expected):
    assert parse_beds(raw) == expected


def test_clean_facilities():
    df = clean_facilities(RAW, source_id="nhfr_2026_11")
    assert df.loc[0, "facility_name"] == "Adams District Hospital"
    assert df.loc[0, "psgc_code"] == "0102801000"
    assert pd.isna(df.loc[2, "psgc_code"])
    assert pd.isna(df.loc[1, "bed_capacity"])
    assert df.loc[2, "bed_capacity"] == 0
    assert list(df["coordinate_status"]) == ["VALID", "SUSPECT", "MISSING"]
    assert (df["source_id"] == "nhfr_2026_11").all()
