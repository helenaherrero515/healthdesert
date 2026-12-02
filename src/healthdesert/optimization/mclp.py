"""Greedy Maximal Covering Location Problem (plan §61-62).

Greedy selection has a (1 - 1/e) approximation guarantee for MCLP and is fast
enough for the interactive simulator; an exact PuLP model can replace it.
"""

from __future__ import annotations

import numpy as np


def greedy_mclp(
    weighted_population: np.ndarray,
    candidate_cost: np.ndarray,
    threshold: float,
    k: int,
    already_covered: np.ndarray | None = None,
) -> tuple[list[int], float]:
    """Pick up to k candidate sites maximizing newly covered weighted population.

    weighted_population: (n_demand,) population x vulnerability weight.
    candidate_cost: (n_demand, n_candidates) travel cost to each candidate site.
    already_covered: (n_demand,) bool, demand already within threshold of existing care.
    Returns (chosen candidate indices, weighted population newly covered).
    """
    covers = candidate_cost <= threshold
    covered = (
        np.zeros(len(weighted_population), dtype=bool)
        if already_covered is None
        else np.asarray(already_covered, dtype=bool).copy()
    )
    chosen: list[int] = []
    gained = 0.0
    for _ in range(k):
        gain = (covers & ~covered[:, None]).T.astype(float) @ weighted_population
        gain[chosen] = -1.0
        best = int(np.argmax(gain))
        if gain[best] <= 0:
            break
        chosen.append(best)
        gained += float(gain[best])
        covered |= covers[:, best]
    return chosen, gained
