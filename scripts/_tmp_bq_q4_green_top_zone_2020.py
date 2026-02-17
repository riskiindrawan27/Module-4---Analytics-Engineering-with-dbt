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
    SELECT
      pickup_zone,
      SUM(revenue_total_amount) AS total_revenue
    FROM `{table}`
    WHERE service_type = 'green'
      AND revenue_month >= DATE '2020-01-01'
      AND revenue_month < DATE '2021-01-01'
    GROUP BY pickup_zone
    ORDER BY total_revenue DESC
    LIMIT 10
    """

    rows = list(client.query(sql).result())
    for r in rows:
        print(r.pickup_zone, float(r.total_revenue) if r.total_revenue is not None else None)


if __name__ == '__main__':
    main()
