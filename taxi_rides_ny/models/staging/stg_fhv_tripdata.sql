with source as (
  select *
  from {{ source('taxi_data', 'fhv_tripdata_external') }}
),

renamed as (
  select
    dispatching_base_num,
    affiliated_base_number,
    safe_cast(SR_Flag as int64) as sr_flag,
    cast(null as int64) as vendor_id,
    safe_cast(pickup_datetime as timestamp) as pickup_datetime,
    safe_cast(dropOff_datetime as timestamp) as dropoff_datetime,
    cast(null as int64) as passenger_count,
    cast(null as float64) as trip_distance,
    safe_cast(PUlocationID as int64) as pu_location_id,
    safe_cast(DOlocationID as int64) as do_location_id,
    cast(null as numeric) as fare_amount,
    cast(null as numeric) as extra,
    cast(null as numeric) as mta_tax,
    cast(null as numeric) as tip_amount,
    cast(null as numeric) as tolls_amount,
    cast(null as numeric) as improvement_surcharge,
    cast(null as numeric) as total_amount,
    cast(null as int64) as payment_type,
    'fhv' as service_type
  from source
)

select * from renamed
