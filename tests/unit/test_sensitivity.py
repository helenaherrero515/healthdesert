import numpy as np
import pandas as pd
import pytest

from healthdesert.scoring.indicators import Indicator
from healthdesert.scoring.sensitivity import (
    drop_indicator_variants,
    sensitivity_report,
    spearman_matrix,
)


def test_spearman_matrix_is_rank_based():
    s = pd.DataFrame({"a": [1, 2, 3, 4], "b": [1, 4, 9, 100]})
    assert spearman_matrix(s).loc["a", "b"] == pytest.approx(1.0)


def test_sensitivity_report():
    rng = np.random.default_rng(0)
    df = pd.DataFrame(rng.random((50, 3)), columns=["x", "y", "z"])
    base = [Indicator(c, True, transform="minmax") for c in df.columns]
    variants = drop_indicator_variants(base)
    assert set(variants) == {"base", "without_x", "without_y", "without_z"}
    corr, stability = sensitivity_report(df, variants)
    assert corr.shape == (4, 4)
    assert np.allclose(np.diag(corr), 1)
    assert (stability["rank_min"] <= stability["rank_max"]).all()
    assert len(stability) == 50
