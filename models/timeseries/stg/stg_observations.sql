select
    dataflow,
    series_key,
    time_period as period,
    try_cast(left(time_period, 4) as integer) as year,
    value,
    attributes['OBS_STATUS'] as status
from {{ ref('raw_observations') }}
