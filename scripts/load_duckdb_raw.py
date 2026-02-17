import argparse
from pathlib import Path

import duckdb


def _require_glob(glob_path: Path) -> str:
    matches = list(glob_path.parent.glob(glob_path.name))
    if not matches:
        raise SystemExit(f"No files matched: {glob_path}")
    return str(glob_path).replace("\\", "/")


def main() -> None:
    parser = argparse.ArgumentParser(description="Load NYC taxi CSV.gz files into DuckDB raw tables for dbt.")
    parser.add_argument(
        "--db",
        default=str(Path(__file__).resolve().parents[1] / "taxi_rides_ny.duckdb"),
        help="Path to DuckDB database file.",
    )
    parser.add_argument(
        "--data-root",
        default=str(Path(__file__).resolve().parents[1] / "data"),
        help="Path to local data folder containing green/, yellow/, fhv_tripdata/.",
    )
    args = parser.parse_args()

    db_path = Path(args.db)
    data_root = Path(args.data_root)

    green_glob = _require_glob(data_root / "green" / "green_tripdata_*.csv.gz")
    yellow_glob = _require_glob(data_root / "yellow" / "yellow_tripdata_*.csv.gz")
    fhv_glob = _require_glob(data_root / "fhv_tripdata" / "fhv_tripdata_2019-*.csv.gz")

    db_path.parent.mkdir(parents=True, exist_ok=True)

    con = duckdb.connect(str(db_path))
    try:
        con.execute("create schema if not exists prod")

        # Load as all VARCHAR to avoid type drift between months;
        # staging models will cast to correct types.
        read_opts = "union_by_name=true, all_varchar=true, header=true"

        con.execute(
            f"create or replace table prod.green_tripdata as "
            f"select * from read_csv_auto('{green_glob}', {read_opts})"
        )
        con.execute(
            f"create or replace table prod.yellow_tripdata as "
            f"select * from read_csv_auto('{yellow_glob}', {read_opts})"
        )
        con.execute(
            f"create or replace table prod.fhv_tripdata as "
            f"select * from read_csv_auto('{fhv_glob}', {read_opts})"
        )

        green_count = con.execute("select count(*) from prod.green_tripdata").fetchone()[0]
        yellow_count = con.execute("select count(*) from prod.yellow_tripdata").fetchone()[0]
        fhv_count = con.execute("select count(*) from prod.fhv_tripdata").fetchone()[0]

        print(f"Loaded DuckDB: {db_path}")
        print(f"prod.green_tripdata rows:  {green_count:,}")
        print(f"prod.yellow_tripdata rows: {yellow_count:,}")
        print(f"prod.fhv_tripdata rows:    {fhv_count:,}")
    finally:
        con.close()


if __name__ == "__main__":
    main()
