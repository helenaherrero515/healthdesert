"""Facility-disruption simulation (plan §64-67)."""

from __future__ import annotations

import numpy as np

from healthdesert.features.accessibility import e2sfca


def access_after_removal(
    population: np.ndarray,
    capacity: np.ndarray,
    cost: np.ndarray,
    catchment: float,
    removed: np.ndarray,
) -> tuple[np.ndarray, np.ndarray]:
    """Return (baseline_access, post_failure_access) with ``removed`` facilities at zero."""
    baseline = e2sfca(population, capacity, cost, catchment)
    cap = np.asarray(capacity, dtype=float).copy()
    cap[removed] = 0.0
    return baseline, e2sfca(population, cap, cost, catchment)


def relative_loss(baseline: np.ndarray, post: np.ndarray, floor: float) -> np.ndarray:
    """Relative access loss; NaN where baseline < ``floor``.

    Areas with near-zero baseline access have nothing to lose, so a plain
    loss/baseline ratio would wrongly rate them resilient. They are reported
    separately (as already lacking access) instead.
    """
    safe = np.where(baseline > 0, baseline, 1.0)
    return np.where(baseline >= floor, (baseline - post) / safe, np.nan)
