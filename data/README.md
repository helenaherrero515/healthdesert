# data

| Folder | Contents | Committed? |
|---|---|---|
| `raw/{psa,doh,dpwh,geographic}` | Files exactly as downloaded | No |
| `staging/` | Schema-checked, type-converted copies | No |
| `processed/` | Cleaned, PSGC-matched Parquet feature tables | No |
| `metadata/` | `data_sources.csv` provenance registry | **Yes** |

Rules (plan §43–47):

- Never name a file `latest.csv`. Use versioned names such as `nhfr_2026_11.csv` or `psgc_2026_q3.csv`.
- Register every downloaded file in `metadata/data_sources.csv` before using it.
- Raw files are not committed because of licensing and size. Each source row records how to download it again.
- Missing values stay missing. Do not turn `NULL` into `0`.
