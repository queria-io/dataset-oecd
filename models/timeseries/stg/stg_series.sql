{# 国・地域と期種は次元の名前がどの統計でも同じなので、絞り込みに使えるように列にも出す #}
select
    dataflow,
    series_key,
    dimensions['REF_AREA'] as ref_area,
    dimensions['FREQ'] as frequency,
    dimensions,
    attributes
from {{ ref('raw_series') }}
