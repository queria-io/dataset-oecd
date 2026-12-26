{#
  国・地域と期種は次元の名前がどの統計でも同じなので、絞り込みに使えるように列にも出す。
  iso3_code は国の行だけに入れる。国の中の地域は TERRITORIAL_LEVEL が CTRY 以外で、
  国の集まりのコードは 3 文字の英字ではない（EA20・G20 など）。3 文字の英字の集まりは
  DAE（Dynamic Asian economies）と WXD（Rest of the world）だけなので、名指しで除く
#}
select
    dataflow,
    series_key,
    dimensions['REF_AREA'] as ref_area,
    case
        when coalesce(dimensions['TERRITORIAL_LEVEL'], 'CTRY') = 'CTRY'
            and regexp_full_match(dimensions['REF_AREA'], '[A-Z]{3}')
            and dimensions['REF_AREA'] not in ('DAE', 'WXD')
            then dimensions['REF_AREA']
    end as iso3_code,
    iso3_code as country_code,
    dimensions['FREQ'] as frequency,
    dimensions,
    attributes
from {{ ref('raw_series') }}
