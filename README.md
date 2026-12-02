# HealthDesert PH

A geospatial data-science platform that estimates **healthcare need–capacity mismatch** for Philippine cities and municipalities. It combines demographic, socioeconomic, healthcare-facility, workforce, health-outcome and geographic data.

> HealthDesert PH scores are analytical estimates for decision support. They are **not** an official DOH classification, do not establish causation, and do not tell you whether any individual can obtain care.

The full research and implementation plan is in [`docs/implementation-plan.md`](docs/implementation-plan.md).

## Architecture

```text
PSA / DOH / Geo data ──► ETL (src/healthdesert) ──► Parquet (analytical layer)
                                                     │  scoring, spatial stats, ML
                                                     ▼
                                      PostgreSQL + PostGIS (application layer)
                                                     │
                                                     ▼
                                     FastAPI (api/) ──► Next.js + MapLibre (web/)
```

The analytical pipeline precomputes all scores. The API serves stored results and only computes on request for the simulators.

## Repository layout

| Path | Purpose |
|---|---|
| `src/healthdesert/` | Pipeline package: `ingestion`, `validation`, `cleaning`, `geography`, `features`, `scoring`, `spatial`, `models`, `optimization`, `resilience` |
| `api/app/` | FastAPI service (`/api/v1/...`, plan §78) |
| `web/nextjs/` | Next.js + MapLibre frontend |
| `sql/schema/` | PostGIS schema, auto-applied by `docker compose` |
| `data/raw`, `staging`, `processed` | Local data, **git-ignored** (see `data/README.md`) |
| `data/metadata/` | Committed provenance registry (`data_sources.csv`) |
| `notebooks/` | Numbered analysis notebooks (see `notebooks/README.md`) |
| `tests/` | `unit/`, `integration/`, `data_quality/` |
| `docs/` | Methodology, data dictionary, architecture, limitations |

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
pip install -e ".[api,dev]"          # add ,geo,ml,opt as needed
pytest

cp .env.example .env                 # then set a real password
docker compose up -d db              # PostGIS with sql/schema applied
uvicorn api.app.main:app --reload    # http://localhost:8000/docs

cd web/nextjs && npm install && npm run dev   # http://localhost:3000
```

## Status

| Area | Implemented |
|---|---|
| Ingestion | Data-source registry, versioned file names, PSGC publication loader |
| Cleaning | NHFR facility normalization, exact and probable duplicate detection |
| Validation | Coordinate status, point-in-municipality check |
| Features | Population ratios, facility and bed capacity, nearest (appropriate) facility, E2SFCA |
| Scoring | Indicator specs, need index, bivariate mismatch class, data quality, confidence, sensitivity analysis |
| Pipeline | Immutable scoring runs with version manifest (`pipeline.export`) |
| API | Scores, map layers, compare, facility-placement simulator, all served from the current run |
| Web | National map with legend and confidence shading, municipality profile page |

Next: download and register real PSGC, NHFR and population data, then publish the first run (plan §121).

The API reads published runs from `RUNS_DIR` (default `data/processed/runs`). Until a run is published, score endpoints return `503`.

## License

No license has been chosen yet. Add a `LICENSE` file before publishing data or code for reuse.
