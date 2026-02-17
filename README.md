# dezoomcamp-hw4

Homework 4 project for Data Engineering Zoomcamp.

This repo uses **dbt + BigQuery** to build a small analytics layer over NYC Taxi data stored as **external tables** in BigQuery.

## Project layout

- `scripts/`
  - `create_bq_external_tables.py`: creates the BigQuery dataset and 3 external tables (green/yellow/fhv)
- `taxi_rides_ny/`: dbt project
  - `models/staging/`: staging views over the external tables
  - `models/intermediate/`: unioned trips view
  - `models/marts/`: marts tables (including `fct_monthly_zone_revenue`)

## Prerequisites

- Python (a virtualenv is included in `env/` in this workspace)
- A GCP project with BigQuery enabled
- A service account JSON key with permissions to:
  - create datasets/tables in your project
  - run queries in BigQuery
- Data files already available in GCS (this repo expects):
  - `gs://dezoomcamp-hw4/green/*.csv.gz`
  - `gs://dezoomcamp-hw4/yellow/*.csv.gz`
  - `gs://dezoomcamp-hw4/fhv/*.csv.gz`

## Credentials (important)

This repo contains a `service-account.json` in the workspace for local execution.

- Do **not** commit service account keys to GitHub.
- Ensure `service-account.json` is gitignored before pushing.

Suggested `.gitignore` entries:

```
service-account.json
env/
__pycache__/
*.pyc
taxi_rides_ny/logs/
taxi_rides_ny/target/
```

## BigQuery setup

The dbt profile is in `taxi_rides_ny/profiles.yml` and targets:

- project: `indra-gcp-lab`
- dataset: `zoomcamphw4`
- location: `US`

Create (or recreate) the external tables:

```powershell
C:/Users/indra/OneDrive/Desktop/python/data-engineering-zoomcamp/dezoomcamp-hw4/env/Scripts/python.exe scripts/create_bq_external_tables.py
```

## Run dbt

From the `taxi_rides_ny` directory:

```powershell
../env/Scripts/dbt.exe run
```

To build only the monthly revenue fact (and its parents):

```powershell
../env/Scripts/dbt.exe run --select +fct_monthly_zone_revenue
```

## Outputs

After a successful `dbt run`, tables/views are created in BigQuery dataset `indra-gcp-lab.zoomcamphw4`, including:

- `stg_green_tripdata` (view)
- `stg_yellow_tripdata` (view)
- `stg_fhv_tripdata` (view)
- `int_trips_unioned` (view)
- `dim_zones` (table)
- `fct_monthly_zone_revenue` (table)

## Notes

- The fact model aggregates trips by month + pickup zone.
- This repo is intended for homework/learning purposes.
