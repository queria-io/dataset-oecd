-- 1 行が 1 つの組み合わせ
select dataflow, series_key, period, count(*) as n
from {{ ref('observations') }}
group by all
having count(*) > 1
