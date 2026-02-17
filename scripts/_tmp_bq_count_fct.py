from __future__ import annotations

from pathlib import Path

from google.cloud import bigquery
from google.oauth2 import service_account


def main() -> None:
    keyfile = Path(__file__).resolve().parents[1] / 'service-account.json'
    creds = service_account.Credentials.from_service_account_file(str(keyfile))

    project = 'indra-gcp-lab'
    dataset = 'zoomcamphw4'

    client = bigquery.Client(credentials=creds, project=project)

    ds_ref = bigquery.DatasetReference(project, dataset)
    tables = list(client.list_tables(ds_ref))
    print('tables', len(tables))
    print('table_ids', [t.table_id for t in tables])

    wanted = 'fct_monthly_zone_revenue'
    if any(t.table_id == wanted for t in tables):
        sqlz = f'SELECT COUNT(*) AS cnt FROM `{project}.{dataset}.dim_zones`'
        try:
            zcnt = next(iter(client.query(sqlz).result())).cnt
            print('dim_zones_count', zcnt)
        except Exception as e:  # noqa: BLE001
            print('dim_zones_count_error', type(e).__name__, str(e)[:200])

        sql = f'SELECT COUNT(*) AS cnt FROM `{project}.{dataset}.{wanted}`'
        cnt = next(iter(client.query(sql).result())).cnt
        print('count', cnt)

        sqlm = f'SELECT COUNT(DISTINCT revenue_month) AS cnt FROM `{project}.{dataset}.{wanted}`'
        mcnt = next(iter(client.query(sqlm).result())).cnt
        print('distinct_months', mcnt)

        sql_1920 = f"""
        SELECT COUNT(*) AS cnt
        FROM `{project}.{dataset}.{wanted}`
        WHERE revenue_month >= DATE '2019-01-01'
            AND revenue_month < DATE '2021-01-01'
        """
        cnt_1920 = next(iter(client.query(sql_1920).result())).cnt
        print('count_2019_2020', cnt_1920)

        sql_1920_nn = f"""
        SELECT COUNT(*) AS cnt
        FROM `{project}.{dataset}.{wanted}`
        WHERE revenue_month >= DATE '2019-01-01'
            AND revenue_month < DATE '2021-01-01'
            AND pickup_zone IS NOT NULL
        """
        cnt_1920_nn = next(iter(client.query(sql_1920_nn).result())).cnt
        print('count_2019_2020_pickup_zone_not_null', cnt_1920_nn)

        sql2 = f"""
        SELECT COUNT(*) AS cnt
        FROM `{project}.{dataset}.{wanted}`
        WHERE pickup_zone IS NOT NULL
        """
        try:
            cnt2 = next(iter(client.query(sql2).result())).cnt
            print('count_pickup_zone_not_null', cnt2)
        except Exception as e:  # noqa: BLE001
            print('count_pickup_zone_not_null_error', type(e).__name__, str(e)[:200])
        return

    candidates = [
        t.table_id
        for t in tables
        if 'monthly' in t.table_id.lower() and 'revenue' in t.table_id.lower()
    ]
    print('not found', wanted)
    print('candidates', candidates)


if __name__ == '__main__':
    main()
