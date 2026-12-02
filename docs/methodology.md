# Methodology

The working source is [`implementation-plan.md`](implementation-plan.md), §30–67. This file records the methods **as implemented**, including where they depart from the plan.

## Indices

| Index | Status | Implementation |
|---|---|---|
| Healthcare Need | planned | `scoring.composite.weighted_index` over oriented, normalized indicators |
| Capacity + Access | v1 | E2SFCA, Gaussian decay, great-circle distance (`features.accessibility`) |
| Supply Adequacy | planned | |
| Mismatch | planned | Report a two-dimensional need × supply class alongside any single score |
| Resilience | v1 | `resilience.disruption` |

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
