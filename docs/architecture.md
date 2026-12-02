# Architecture

See plan §68–70 and §133–134.

## Layers

1. **Analytical layer:** Python (pandas, GeoPandas, scikit-learn) writing versioned Parquet to `data/processed/`. Scoring, spatial statistics, ML and sensitivity analysis all run here, offline.
2. **Application layer:** PostgreSQL + PostGIS (`sql/schema/`). It holds geography, facilities and **precomputed** score runs. Every score row links to a `score_runs` record with `model_version`, `feature_version`, `data_version` and `git_commit` (plan §137–138).
3. **API:** FastAPI (`api/app/`). It is read-mostly. Only `/simulate/*` computes on request, using `healthdesert.optimization` and `healthdesert.resilience`.
4. **Web:** Next.js + MapLibre (`web/nextjs/`).

## Pipeline

```text
download → raw → schema validation → cleaning → PSGC matching → spatial validation
        → feature engineering → quality control → feature store → scoring
        → statistics / ML → load to PostGIS → API → web
```

## Design decisions

- **PSGC is the only join key.** Names are for display only.
- **Survey indicators keep their native geography.** `socioeconomic_indicators` stores a `geographic_level`, so province or HUC estimates from FIES and FLEMMS are not presented as municipal values (plan §20, §24).
- **Accessibility uses E2SFCA** (`features/accessibility.py`). Each facility's capacity is shared among the population that can reach it. This counts cross-border patients, and capacity is not counted twice in Supply Adequacy.
- **Index contributions are computed exactly** from the formula (`scoring/composite.py::contributions`). SHAP is used only for the separate outcome model.
- **Resilience is reported only where baseline access exists.** Areas with no baseline access are flagged separately so they cannot look "resilient" (`resilience/disruption.py`).
