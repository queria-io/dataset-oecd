select * from {{ ref('stg_series') }} order by dataflow, series_key
