import numpy as np
import pandas as pd
import pytest

from healthdesert.scoring.indicators import Indicator, build_index, prepare


def test_prepare_orients_so_higher_is_worse():
    df = pd.DataFrame({"poverty": [0.1, 0.5, 0.9], "beds": [10.0, 5.0, 1.0]})
    p = prepare(
        df,
        [Indicator("poverty", True, transform="minmax"), Indicator("beds", False, transform="minmax")],
    )
    assert list(p["poverty"]) == [0.0, 0.5, 1.0]
    assert p["beds"].iloc[2] == pytest.approx(1.0)  # fewest beds = worst


def test_build_index_and_contributions():
    df = pd.DataFrame({"a": [1.0, 2.0, 3.0], "b": [3.0, 2.0, np.nan]})
    spec = [Indicator("a", True, transform="minmax"), Indicator("b", True, transform="minmax")]
    score, contrib = build_index(df, spec)
    assert score.iloc[0] == pytest.approx(50)
    assert score.iloc[2] == pytest.approx(100)  # b missing: scored from a alone
    np.testing.assert_allclose(contrib.sum(axis=1), score)
