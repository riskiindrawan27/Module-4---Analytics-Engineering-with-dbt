from __future__ import annotations

from pathlib import Path

from google.cloud import bigquery
from google.oauth2 import service_account


PROJECT_ID = "indra-gcp-lab"
DATASET_ID = "zoomcamphw4"
LOCATION = "US"
KEYFILE = Path(__file__).resolve().parents[1] / "service-account.json"


def main() -> None:
    creds = service_account.Credentials.from_service_account_file(str(KEYFILE))
    client = bigquery.Client(project=PROJECT_ID, credentials=creds, location=LOCATION)

    dataset = bigquery.Dataset(f"{PROJECT_ID}.{DATASET_ID}")
    dataset.location = LOCATION
    client.create_dataset(dataset, exists_ok=True)

    def create_external(table_id: str, uri: str) -> None:
        table = bigquery.Table(f"{PROJECT_ID}.{DATASET_ID}.{table_id}")

        external_config = bigquery.ExternalConfig("CSV")
        external_config.source_uris = [uri]
        external_config.options.skip_leading_rows = 1
        external_config.options.compression = "GZIP"
        external_config.autodetect = True

        table.external_data_configuration = external_config

        client.delete_table(table, not_found_ok=True)
        client.create_table(table)
        print(f"Created external table: {PROJECT_ID}.{DATASET_ID}.{table_id} -> {uri}")

    create_external("green_tripdata_external", "gs://dezoomcamp-hw4/green/*.csv.gz")
    create_external("yellow_tripdata_external", "gs://dezoomcamp-hw4/yellow/*.csv.gz")
    create_external("fhv_tripdata_external", "gs://dezoomcamp-hw4/fhv/*.csv.gz")


if __name__ == "__main__":
    main()
