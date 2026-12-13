# Churn Data Drift Report (v1 vs v2 & Shifted Requests)

- Reference (`v1`): `data/churn_v1.csv` (1200 rows)
- Current (`v2`): `data/churn_v2.csv` (1500 rows)
- Schema note: `monthly_charges` in `v1` appears as `monthly_fee` in `v2`.

## Numerical Features (v1 vs v2)
| Feature (v1 -> v2) | v1 N | v2 N | PSI | Status | v1 Mean (SD) | v2 Mean (SD) |
|---|---:|---:|---:|---|---|---|
| `tenure_months` | 1200 | 1500 | 0.0192 | NO_DRIFT | 36.18 (21.25) | 36.38 (21.37) |
| `monthly_charges -> monthly_fee` | 1200 | 1500 | 0.0070 | NO_DRIFT | 66.27 (28.21) | 66.46 (28.54) |
| `support_calls` | 1200 | 1500 | 0.0159 | NO_DRIFT | 1.41 (1.17) | 1.47 (1.21) |

## Categorical Features (v1 vs v2)
| Feature | PSI | Status |
|---|---:|---|
| `contract` | 0.0127 | NO_DRIFT |
| `internet_service` | 0.0034 | NO_DRIFT |
