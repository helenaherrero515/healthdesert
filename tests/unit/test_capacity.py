import numpy as np
import pandas as pd
import pytest

from healthdesert.features.capacity import capacity_features, concentration_ratio


def test_capacity_features():
    facilities = pd.DataFrame(
        {
            "psgc_code": ["A", "A", "A", "B", "B", None],
            "facility_type": ["Hospital", "RHU", "BHS", "Hospital", "Hospital", "Hospital"],
            "bed_capacity": pd.array([50, None, None, 10, None, 99], dtype="Int64"),
        }
    )
    pop = pd.Series({"A": 20_000, "B": 10_000, "C": 5_000})
    out = capacity_features(facilities, pop)
    assert out.loc["A", "facility_count"] == 3
    assert out.loc["A", "primary_care_count"] == 2
    assert out.loc["A", "beds_per_10k"] == pytest.approx(25)
    assert np.isnan(out.loc["B", "beds_per_10k"])  # one hospital with unknown beds
    assert out.loc["C", "facility_count"] == 0
    assert out.loc["C", "beds_per_10k"] == 0  # no hospitals is a true zero


def test_concentration_ratio():
    r = concentration_ratio(pd.Series([5.0, 95.0]), pd.Series([10.0, 90.0]))
    assert r.iloc[0] == pytest.approx(0.5)
