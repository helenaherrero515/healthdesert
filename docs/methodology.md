# Methodology

The working source is [`implementation-plan.md`](implementation-plan.md), §30–67. This file records the methods **as implemented**, including where they depart from the plan.

## Indices

| Index | Status | Implementation |
|---|---|---|
| Healthcare Need | v1 spec | `scoring.indicators.NEED_V1`: equal weights, percentile-normalized; excludes health outcomes (§26) and density (§18) |
| Capacity + Access | v1 | E2SFCA, Gaussian decay, great-circle distance (`features.accessibility`) |
| Capacity descriptors | v1 | Counts, beds per 10k and concentration ratio (`features.capacity`), descriptive only |
| Supply Adequacy | planned | |
| Mismatch | v1 | Bivariate need × supply tertile class as the primary output; continuous `(need − supply + 100)/2` for ranking (`scoring.mismatch`) |
| Data quality / confidence | v1 | Completeness weighted by geographic resolution, scaled by rank stability across variants (`scoring.quality`) |
| Sensitivity | v1 | Leave-one-indicator-out variants and Spearman rank matrix (`scoring.sensitivity`) |
| Resilience | v1 | `resilience.disruption`; no score where baseline access is near zero |

## Simulator assumptions (v1)

The facility-placement simulator (`api/app/services/simulation.py`) estimates travel time as straight-line distance × 1.3 at 30 km/h, between municipality points. It does not yet count existing facilities as providing coverage. Its outputs are simulated potential improvements, not recommendations.

## Open methodological issues

These are found in the plan review and must be resolved before results are reported:

1. **Results that are true by construction.** Poverty is part of Need, so correlating mismatch with poverty (RQ6, §49) proves nothing. Analyse outcomes against the separate Need and Supply components instead.
2. **The ML target must be independent** of every index input (§54). A "service deficit" target built from supply features is circular.
3. **Spatial weights.** Use k-nearest-neighbour or distance-band weights for an archipelago. Apply FDR correction to LISA results.
4. **Small numbers.** Smooth municipal mortality and maternal rates with empirical Bayes or BYM.
5. **Registration bias.** Under-registration of deaths in poorly served areas biases outcome-based validation toward the null.
6. **Need variables.** Population density appears in §31 but §18 says it is not a need variable. Decide which applies.
7. **Travel cost.** Great-circle v1 crosses water. Treat island results with caution until road and ferry travel times exist.
8. **Origin points.** Use population-weighted points or a population grid as demand origins, not polygon centroids.
