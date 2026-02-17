from __future__ import annotations

from pathlib import Path

from google.cloud import bigquery
from google.oauth2 import service_account


def main() -> None:
    keyfile = Path(__file__).resolve().parents[1] / 'service-account.json'
    creds = service_account.Credentials.from_service_account_file(str(keyfile))
    client = bigquery.Client(credentials=creds, project='indra-gcp-lab')

    table = 'indra-gcp-lab.zoomcamphw4.green_tripdata_external'

    sql = f"""
    WITH base AS (
      SELECT *
      FROM `{table}`
      WHERE lpep_pickup_datetime >= TIMESTAMP('2019-10-01')
        AND lpep_pickup_datetime < TIMESTAMP('2019-11-01')
    )
    SELECT
      COUNT(*) AS all_trips,
      COUNTIF(VendorID IS NOT NULL) AS vendor_not_null,
      COUNTIF(payment_type IS NOT NULL) AS payment_not_null,
      COUNTIF(payment_type IN (1,2)) AS pay12,
      COUNTIF(passenger_count IS NOT NULL) AS passenger_not_null,
      COUNTIF(passenger_count > 0) AS passenger_gt_0,
      COUNTIF(trip_distance IS NOT NULL) AS dist_not_null,
      COUNTIF(trip_distance > 0) AS dist_gt_0,
      COUNTIF(fare_amount IS NOT NULL) AS fare_not_null,
      COUNTIF(fare_amount > 0) AS fare_gt_0,
      COUNTIF(total_amount IS NOT NULL) AS total_not_null,
      COUNTIF(total_amount > 0) AS total_gt_0,
      COUNTIF(RatecodeID IS NOT NULL) AS ratecode_not_null,
      COUNTIF(trip_type IS NOT NULL) AS trip_type_not_null,
      COUNTIF(congestion_surcharge IS NOT NULL) AS congestion_not_null,
      COUNTIF(store_and_fwd_flag IS NOT NULL) AS store_fwd_not_null,

      COUNTIF(payment_type IN (1,2) AND passenger_count > 0) AS pay12_pass,
      COUNTIF(payment_type IN (1,2) AND passenger_count > 0 AND trip_distance > 0) AS pay12_pass_dist,
      COUNTIF(payment_type IN (1,2) AND passenger_count > 0 AND trip_distance > 0 AND fare_amount > 0 AND total_amount > 0) AS pay12_pass_valid,

      COUNTIF(passenger_count > 0 AND trip_distance > 0 AND fare_amount > 0 AND total_amount > 0) AS pass_valid
    FROM base
    """

    row = next(iter(client.query(sql).result()))
    for k, v in row.items():
        print(f"{k}: {int(v)}")


if __name__ == '__main__':
    main()
