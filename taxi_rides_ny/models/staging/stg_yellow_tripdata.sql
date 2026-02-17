with source as (
  select *
  from {{ source('taxi_data', 'yellow_tripdata_external') }}
),

renamed as (
  select
    safe_cast(VendorID as int64) as vendor_id,
    safe_cast(tpep_pickup_datetime as timestamp) as pickup_datetime,
    safe_cast(tpep_dropoff_datetime as timestamp) as dropoff_datetime,
    safe_cast(passenger_count as int64) as passenger_count,
    safe_cast(trip_distance as float64) as trip_distance,
    safe_cast(PULocationID as int64) as pu_location_id,
    safe_cast(DOLocationID as int64) as do_location_id,
    safe_cast(fare_amount as numeric) as fare_amount,
    safe_cast(extra as numeric) as extra,
    safe_cast(mta_tax as numeric) as mta_tax,
    safe_cast(tip_amount as numeric) as tip_amount,
    safe_cast(tolls_amount as numeric) as tolls_amount,
    safe_cast(improvement_surcharge as numeric) as improvement_surcharge,
    safe_cast(total_amount as numeric) as total_amount,
    safe_cast(payment_type as int64) as payment_type,
    'yellow' as service_type
  from source
)

select * from renamed
