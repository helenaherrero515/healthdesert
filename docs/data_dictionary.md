# Data dictionary

Authoritative column definitions live in `sql/schema/001_init.sql`. Add each feature here when it is first created in `src/healthdesert/features/`.

| Variable | Table | Unit | Definition | Source | Geographic level | Missing handling |
|---|---|---|---|---|---|---|
| `psgc_code` | all | — | 10-digit Philippine Standard Geographic Code | PSA PSGC | all | required |
| `bed_capacity` | `health_facilities` | beds | Authorized bed capacity, which may differ from operational beds | DOH NHFR | facility | `NULL` = unknown |
| `coordinate_status` | `health_facilities` | enum | VALID / SUSPECT / INVALID / MISSING (plan §44) | derived | facility | — |

## Missing-value codes (plan §43)

- `0`: a true zero
- `NULL`: unknown
- `NOT_APPLICABLE`: the concept does not apply
- `NOT_REPORTED`: the source did not report the value

## Derived features (v1)

| Variable | Module | Definition | Missing handling |
|---|---|---|---|
| `child_ratio`, `under5_ratio`, `elderly_ratio` | `features.population` | Age-group share of `population_total` | NaN if total is 0 or missing |
| `dependency_ratio` | `features.population` | (0–14 + 65+) / 15–64 | NaN if 15–64 is 0 or missing |
| `population_density` | `features.population` | `population_total / land_area_km2` (context only, not need) | NaN if area missing |
| `facility_count`, `hospital_count`, `rhu_count`, `bhs_count` | `features.capacity` | Registry facilities by canonical type within the municipality | 0 if none listed |
| `bed_capacity`, `beds_per_10k` | `features.capacity` | Sum of hospital authorized beds | NaN if any hospital's beds are unknown |
| `location_match` | `validation.spatial_match` | MATCH / NEAR_BOUNDARY / MISMATCH / UNCHECKED against the declared municipality | UNCHECKED without a valid point |
| `mismatch_class` | `scoring.mismatch` | Need tertile × supply tertile label | NA if need or supply is missing |
| `confidence_score` | `scoring.quality` | Data quality × rank stability, 0–100 | — |
