-- どの系列にも国・地域と期種がある
select dataflow, series_key
from {{ ref('series') }}
where ref_area is null or frequency is null
