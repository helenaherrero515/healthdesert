import numpy as np
import pandas as pd
import pytest

from healthdesert.features.accessibility import e2sfca, gaussian_decay, haversine_km
from healthdesert.geography.psgc import assign_parents, is_valid_psgc, normalize_psgc
from healthdesert.optimization.mclp import greedy_mclp
from healthdesert.resilience.disruption import access_after_removal, relative_loss
from healthdesert.scoring.composite import contributions, rank_stability, weighted_index
from healthdesert.validation.coordinates import CoordinateStatus, classify_coordinate


def test_psgc_normalization():
    assert normalize_psgc(137404000) == "0137404000"
    assert is_valid_psgc("1381300000")
    assert not is_valid_psgc("QC")
    with pytest.raises(ValueError):
        normalize_psgc("12345678901")


def test_assign_parents_handles_missing_province_level():
    codes = [
        "0100000000",  # region
        "0102800000",  # province
        "0102801000",  # municipality
        "0102801001",  # barangay
        "1300000000",  # NCR: city directly under region (no province row)
        "1380600000",  # city
        "1380601000",  # sub-municipality
        "1380601001",  # barangay in sub-municipality
    ]
    parents = assign_parents(codes)
    assert parents["0100000000"] is None
    assert parents["0102801001"] == "0102801000"
    assert parents["0102801000"] == "0102800000"
    assert parents["1380600000"] == "1300000000"
    assert parents["1380601001"] == "1380601000"


@pytest.mark.parametrize(
    ("lat", "lon", "status"),
    [
        (14.65, 121.05, CoordinateStatus.VALID),
        (121.05, 14.65, CoordinateStatus.SUSPECT),
        (0.0, 0.0, CoordinateStatus.INVALID),
        (35.0, 139.0, CoordinateStatus.INVALID),
        (None, 121.0, CoordinateStatus.MISSING),
        (float("nan"), 121.0, CoordinateStatus.MISSING),
    ],
)
def test_classify_coordinate(lat, lon, status):
    assert classify_coordinate(lat, lon) is status


def test_weighted_index_keeps_missing_as_missing():
    df = pd.DataFrame({"a": [1.0, 0.0, np.nan], "b": [1.0, np.nan, np.nan]})
    s = weighted_index(df, {"a": 1, "b": 1})
    assert s[0] == 100
    assert s[1] == 0  # half the weight present: still scored
    assert np.isnan(s[2])  # nothing present: not scored as 0


def test_contributions_sum_to_index():
    df = pd.DataFrame({"a": [0.2, 0.9], "b": [0.6, np.nan]})
    w = {"a": 2, "b": 1}
    np.testing.assert_allclose(contributions(df, w).sum(axis=1), weighted_index(df, w))


def test_rank_stability():
    scores = pd.DataFrame({"m1": [90, 10, 50], "m2": [80, 20, 60]})
    r = rank_stability(scores)
    assert list(r["rank_mean"]) == [1, 3, 2]
    assert (r["rank_std"] == 0).all()


def test_haversine_manila_cebu():
    d = haversine_km([14.5995], [120.9842], [10.3157], [123.8854])
    assert 560 < d[0, 0] < 580


def test_gaussian_decay_bounds():
    w = gaussian_decay(np.array([0.0, 15.0, 30.0, 31.0]), 30.0)
    assert w[0] == pytest.approx(1.0)
    assert w[2] == pytest.approx(0.0)
    assert w[3] == 0.0
    assert 0 < w[1] < 1


def test_e2sfca_accounts_for_competition():
    # Two equal facilities; demand point 0 shares its facility with a large population.
    cost = np.array([[0.0, 99.0], [0.0, 99.0], [99.0, 0.0]])
    pop = np.array([100.0, 900.0, 100.0])
    acc = e2sfca(pop, np.array([10.0, 10.0]), cost, catchment=30)
    assert acc[0] == pytest.approx(10 / 1000)
    assert acc[2] == pytest.approx(10 / 100)
    # Total supply is conserved: sum(pop * access) == total capacity.
    assert pop @ acc == pytest.approx(20.0)


def test_disruption_and_zero_baseline():
    cost = np.array([[0.0, 10.0], [99.0, 99.0]])
    base, post = access_after_removal(
        np.array([100.0, 50.0]), np.array([5.0, 5.0]), cost, 30, np.array([0])
    )
    assert post[0] < base[0]
    loss = relative_loss(base, post, floor=1e-6)
    assert 0 < loss[0] < 1
    assert np.isnan(loss[1])  # no baseline access: not reported as "resilient"


def test_greedy_mclp():
    pop = np.array([100.0, 50.0, 10.0])
    cost = np.array([[5, 50], [5, 50], [50, 5]], dtype=float)
    chosen, gained = greedy_mclp(pop, cost, threshold=30, k=2)
    assert chosen == [0, 1]
    assert gained == 160
    chosen, _ = greedy_mclp(pop, cost, 30, 2, already_covered=np.array([True, True, False]))
    assert chosen == [1]
