select dataflow, dimension, code, nullif(name, '') as name from {{ ref('raw_codes') }}
