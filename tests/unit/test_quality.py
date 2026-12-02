import pandas as pd
import pytest

from healthdesert.scoring.quality import (
    confidence_label,
    confidence_score,
    data_quality_score,
)


def test_data_quality_score_penalizes_coarse_geography():
    df = pd.DataFrame({"a": [1.0, 1.0, None], "poverty": [1.0, 1.0, 1.0]})
    plain = data_quality_score(df, ["a", "poverty"])
    assert list(plain) == [100, 100, 50]
    coarse = data_quality_score(df, ["a", "poverty"], column_level={"poverty": "province"})
    assert coarse[0] == pytest.approx(80)


def test_data_quality_score_uses_facility_validity():
    df = pd.DataFrame({"a": [1.0, 1.0]}, index=["X", "Y"])
    s = data_quality_score(df, ["a"], facility_valid_share=pd.Series({"X": 0.5}))
    assert list(s) == [50, 0]


def test_confidence_drops_with_rank_instability():
    q = pd.Series([90.0, 90.0])
    c = confidence_score(q, rank_std=pd.Series([0.0, 300.0]), n_areas=1600)
    assert c[0] == 90
    assert c[1] < 30
    assert list(confidence_label(c)) == ["high", "low"]
