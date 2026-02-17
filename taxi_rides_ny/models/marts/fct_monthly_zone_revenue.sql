with trips as (
  select *
  from {{ ref('int_trips_unioned') }}
  where service_type in ('green', 'yellow')
    and pickup_datetime >= timestamp('2019-01-01')
    and pickup_datetime < timestamp('2021-01-01')
),

zones as (
  select *
  from {{ ref('dim_zones') }}
),

joined as (
  select
    date_trunc(date(pickup_datetime), month) as revenue_month,
    service_type,
    pu_location_id,
    pu.borough as pickup_borough,
    pu.zone as pickup_zone,

    fare_amount,
    extra,
    mta_tax,
    tip_amount,
    tolls_amount,
    improvement_surcharge,
    total_amount
  from trips
  join zones as pu on trips.pu_location_id = pu.location_id
  where pu.zone != 'Unknown'
)

select
  revenue_month,
  service_type,
  pu_location_id,
  pickup_borough,
  pickup_zone,

  count(*) as trip_count,
  sum(fare_amount) as revenue_fare_amount,
  sum(extra) as revenue_extra,
  sum(mta_tax) as revenue_mta_tax,
  sum(tip_amount) as revenue_tip_amount,
  sum(tolls_amount) as revenue_tolls_amount,
  sum(improvement_surcharge) as revenue_improvement_surcharge,
  sum(total_amount) as revenue_total_amount
from joined
group by 1, 2, 3, 4, 5
