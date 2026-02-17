from __future__ import annotations

from pathlib import Path

from google.cloud import bigquery
from google.oauth2 import service_account


def main() -> None:
    keyfile = Path(__file__).resolve().parents[1] / 'service-account.json'
    creds = service_account.Credentials.from_service_account_file(str(keyfile))
    client = bigquery.Client(credentials=creds, project='indra-gcp-lab')

    table = 'indra-gcp-lab.zoomcamphw4.fct_monthly_zone_revenue'
    ids = [57, 104, 105, 264, 265]
    ids_sql = ','.join(str(i) for i in ids)

    sql = f"""
    SELECT pu_location_id, COUNT(*) AS cnt
    FROM `{table}`
    GROUP BY pu_location_id
    HAVING pu_location_id IN ({ids_sql})
    ORDER BY pu_location_id
    """

    rows = list(client.query(sql).result())
    print('rows:', [(r.pu_location_id, r.cnt) for r in rows])


if __name__ == '__main__':
    main()
