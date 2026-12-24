-- どの系列にも国・地域がある。期種は、FREQ の次元がある統計なら必ずある（平均賃金には次元そのものがない）
select s.dataflow, s.series_key
from {{ ref('series') }} s
left join {{ ref('dimensions') }} d on d.dataflow = s.dataflow and d.dimension = 'FREQ'
where s.ref_area is null or (d.dimension is not null and s.frequency is null)
