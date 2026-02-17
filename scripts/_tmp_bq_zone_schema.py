from __future__ import annotations

from pathlib import Path

from google.cloud import bigquery
from google.oauth2 import service_account


def main() -> None:
    keyfile = Path(__file__).resolve().parents[1] / 'service-account.json'
    creds = service_account.Credentials.from_service_account_file(str(keyfile))
    client = bigquery.Client(credentials=creds, project='indra-gcp-lab')

    table_id = 'bigquery-public-data.new_york_taxi_trips.taxi_zone_geom'
    table = client.get_table(table_id)
    print('table:', table_id)
    print('fields:', [f.name for f in table.schema])


if __name__ == '__main__':
    main()
