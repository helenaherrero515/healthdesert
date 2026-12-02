import numpy as np
import pandas as pd
import pytest

from healthdesert.features.population import population_features


def test_population_features():
    pop = pd.DataFrame(
        {
            "population_total": [1000, 0, None],
            "age_0_4": [100, 0, None],
            "age_5_14": [200, 0, None],
            "age_15_64": [600, 0, None],
            "age_65_plus": [100, 0, None],
        },
        index=["A", "B", "C"],
    )
    out = population_features(pop, land_area_km2=pd.Series({"A": 10.0, "B": 5.0}))
    assert out.loc["A", "child_ratio"] == pytest.approx(0.3)
    assert out.loc["A", "elderly_ratio"] == pytest.approx(0.1)
    assert out.loc["A", "dependency_ratio"] == pytest.approx(400 / 600)
    assert out.loc["A", "population_density"] == 100
    # Zero or missing denominators give unknown, not 0.
    assert np.isnan(out.loc["B", "elderly_ratio"])
    assert np.isnan(out.loc["C", "population_density"])
