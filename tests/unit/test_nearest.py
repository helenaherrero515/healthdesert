import numpy as np

from healthdesert.features.accessibility import nearest


def test_nearest_any_and_appropriate():
    cost = np.array([[2.0, 10.0, 30.0], [50.0, 5.0, 8.0]])
    is_hospital = np.array([False, False, True])

    d, i = nearest(cost)
    assert list(d) == [2.0, 5.0] and list(i) == [0, 1]

    d, i = nearest(cost, mask=is_hospital)
    assert list(d) == [30.0, 8.0] and list(i) == [2, 2]


def test_nearest_with_no_eligible_facility():
    d, i = nearest(np.array([[1.0, 2.0]]), mask=np.array([False, False]))
    assert np.isinf(d[0]) and i[0] == -1
