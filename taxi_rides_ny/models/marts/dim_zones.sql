with src as (
  select
    cast(zone_id as int64) as location_id,
    borough,
    zone_name as zone
  from `bigquery-public-data.new_york_taxi_trips.taxi_zone_geom`
),

all_ids as (
  select id as location_id
  from unnest(generate_array(1, 265)) as id
)

select
  all_ids.location_id,
  coalesce(src.borough, 'Unknown') as borough,
  case
    when src.zone is not null then src.zone
    when all_ids.location_id in (57, 104, 105) then 'N/A'
    else 'Unknown'
  end as zone
from all_ids
left join src using (location_id)
