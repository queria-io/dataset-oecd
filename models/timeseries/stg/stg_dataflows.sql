{# 説明は HTML で届くので、タグを外す。URL は Data Explorer の統計のページ #}
select
    dataflow,
    split_part(dataflow, ':', 1) as agency,
    version,
    name,
    nullif(trim(regexp_replace(regexp_replace(description, '<[^>]+>', ' ', 'g'), '\s+', ' ', 'g')), '') as description,
    'https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]='
        || replace(split_part(dataflow, ':', 2), '@', '%40')
        || '&df[ag]=' || split_part(dataflow, ':', 1) as source_url
from {{ ref('raw_dataflows') }}
