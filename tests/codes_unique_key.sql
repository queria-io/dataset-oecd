-- 1 行が 1 つの組み合わせ
select dataflow, dimension, code, count(*) as n
from {{ ref('codes') }}
group by all
having count(*) > 1
