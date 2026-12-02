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
