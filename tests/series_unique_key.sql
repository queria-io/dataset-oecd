-- 1 行が 1 つの組み合わせ
select dataflow, series_key, count(*) as n
from {{ ref('series') }}
group by all
having count(*) > 1
