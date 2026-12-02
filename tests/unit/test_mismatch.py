import numpy as np
import pandas as pd

from healthdesert.scoring.mismatch import bivariate_class, mismatch_score


def test_mismatch_score_range():
    s = mismatch_score(pd.Series([100.0, 0.0, 50.0]), pd.Series([0.0, 100.0, 50.0]))
    assert list(s) == [100, 0, 50]


def test_bivariate_class():
    need = pd.Series([90, 80, 70, 50, 40, 30, 20, 10, 5, np.nan], dtype=float)
    supply = pd.Series([5, 50, 90, 10, 50, 90, 10, 50, 90, 10], dtype=float)
    out = bivariate_class(need, supply)
    assert out.loc[0, "mismatch_class"] == "Critical mismatch"
    assert out.loc[2, "mismatch_class"] == "High need, strong supply"
    assert out.loc[4, "mismatch_class"] == "No marked mismatch"
    assert pd.isna(out.loc[9, "mismatch_class"])
    # Equal differences, different situations: the class tells them apart.
    assert out.loc[0, "need_tertile"] != out.loc[6, "need_tertile"]
