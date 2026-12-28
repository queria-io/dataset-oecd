-- 国の集まりのコードが iso3_code に入っていない。OECD が新しい集まりを足したら、名前で気づけるようにする
select distinct s.iso3_code, c.name
from {{ ref('series') }} s
join {{ ref('codes') }} c
    on c.dataflow = s.dataflow and c.dimension = 'REF_AREA' and c.code = s.iso3_code
where regexp_matches(lower(c.name), 'econom|countries|world|area|union|total|region')
