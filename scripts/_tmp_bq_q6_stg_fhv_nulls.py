from __future__ import annotations

from pathlib import Path

from google.cloud import bigquery
from google.oauth2 import service_account


def main() -> None:
    keyfile = Path(__file__).resolve().parents[1] / 'service-account.json'
    creds = service_account.Credentials.from_service_account_file(str(keyfile))
    client = bigquery.Client(credentials=creds, project='indra-gcp-lab')

    table = 'indra-gcp-lab.zoomcamphw4.stg_fhv_tripdata'

    sql = f"""
    SELECT
      COUNT(*) AS total,
      COUNTIF(dispatching_base_num IS NULL) AS is_null,
      COUNTIF(dispatching_base_num = '') AS is_empty,
      COUNTIF(dispatching_base_num IS NULL OR dispatching_base_num = '') AS null_or_empty
    FROM `{table}`
    """

    row = next(iter(client.query(sql).result()))
    print('total', int(row.total))
    print('is_null', int(row.is_null))
    print('is_empty', int(row.is_empty))
    print('null_or_empty', int(row.null_or_empty))


if __name__ == '__main__':
    main()
