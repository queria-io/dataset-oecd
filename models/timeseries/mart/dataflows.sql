select d.*, s.series_count
from {{ ref('stg_dataflows') }} as d
join (select dataflow, count(*) as series_count from {{ ref('stg_series') }} group by all) as s using (dataflow)
order by dataflow
