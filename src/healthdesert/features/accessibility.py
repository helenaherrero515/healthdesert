"""Spatial accessibility (plan §33-35).

Enhanced Two-Step Floating Catchment Area (E2SFCA) with Gaussian distance decay.
Unlike the single-step gravity form in plan §33, E2SFCA divides each facility's
capacity by the population competing for it, so capacity is not counted twice
when access feeds Supply Adequacy, and cross-boundary use is captured.

Version 1 uses great-circle distance. Swap ``cost`` for a road/ferry travel-time
matrix for Version 2 (plan §34). Straight lines cross water, so v1 results for
island municipalities need caution.
"""

from __future__ import annotations

import numpy as np


def haversine_km(lat1, lon1, lat2, lon2) -> np.ndarray:
    """Pairwise great-circle distances (len(lat1) x len(lat2)) in km."""
    lat1, lon1, lat2, lon2 = (np.radians(np.asarray(a, float)) for a in (lat1, lon1, lat2, lon2))
    dlat = lat2[None, :] - lat1[:, None]
    dlon = lon2[None, :] - lon1[:, None]
    a = (
        np.sin(dlat / 2) ** 2
        + np.cos(lat1[:, None]) * np.cos(lat2[None, :]) * np.sin(dlon / 2) ** 2
    )
    return 6371.0 * 2 * np.arcsin(np.sqrt(a))


def gaussian_decay(cost: np.ndarray, catchment: float) -> np.ndarray:
    """Gaussian weight: 1 at cost 0, falling to 0 at the catchment edge, 0 beyond."""
    g = (np.exp(-0.5 * (cost / catchment) ** 2) - np.exp(-0.5)) / (1 - np.exp(-0.5))
    return np.where(cost <= catchment, g, 0.0)


def e2sfca(
    population: np.ndarray,
    capacity: np.ndarray,
    cost: np.ndarray,
    catchment: float,
) -> np.ndarray:
    """Accessible capacity per person at each demand point.

    population: (n_demand,) people per demand point. Use population-weighted points
        or a population grid, not polygon centroids.
    capacity: (n_supply,) e.g. beds or health workers per facility.
    cost: (n_demand, n_supply) distance or travel time.
    """
    w = gaussian_decay(cost, catchment)
    demand = population @ w  # step 1: weighted population reaching each facility
    ratio = np.divide(
        capacity, demand, out=np.zeros(len(capacity), dtype=float), where=demand > 0
    )
    return w @ ratio  # step 2: sum of reachable supply-to-demand ratios
