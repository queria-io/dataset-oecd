{# URL は Data Explorer の統計のページ #}
select
    dataflow,
    split_part(dataflow, ':', 1) as agency,
    version,
    name,
    nullif(description, '') as description,
    'https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]='
        || replace(split_part(dataflow, ':', 2), '@', '%40')
        || '&df[ag]=' || split_part(dataflow, ':', 1) as source_url
from {{ ref('raw_dataflows') }}
