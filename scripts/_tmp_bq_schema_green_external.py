from __future__ import annotations

from pathlib import Path

from google.cloud import bigquery
from google.oauth2 import service_account


def main() -> None:
    keyfile = Path(__file__).resolve().parents[1] / 'service-account.json'
    creds = service_account.Credentials.from_service_account_file(str(keyfile))
    client = bigquery.Client(credentials=creds, project='indra-gcp-lab')

    table_id = 'indra-gcp-lab.zoomcamphw4.green_tripdata_external'
    table = client.get_table(table_id)
    print('table:', table_id)
    for f in table.schema:
        print(f.name, f.field_type)


if __name__ == '__main__':
    main()
