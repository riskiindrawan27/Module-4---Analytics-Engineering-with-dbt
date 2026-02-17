from __future__ import annotations

from pathlib import Path

from google.cloud import bigquery
from google.oauth2 import service_account


def main() -> None:
    keyfile = Path(__file__).resolve().parents[1] / 'service-account.json'
    creds = service_account.Credentials.from_service_account_file(str(keyfile))
    client = bigquery.Client(credentials=creds, project='indra-gcp-lab')

    table = 'indra-gcp-lab.zoomcamphw4.fct_monthly_zone_revenue'

    sql = f"""
    SELECT COUNT(*) AS cnt
    FROM (
      SELECT DISTINCT
        revenue_month,
        service_type,
        pickup_borough,
        pickup_zone
      FROM `{table}`
    )
    """

    row = next(iter(client.query(sql).result()))
    print('distinct_month_service_zone_count', row.cnt)


if __name__ == '__main__':
    main()
