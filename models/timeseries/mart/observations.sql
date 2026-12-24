select * from {{ ref('stg_observations') }} order by dataflow, series_key, period
