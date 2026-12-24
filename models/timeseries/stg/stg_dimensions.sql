select dataflow, position, dimension, nullif(name, '') as name from {{ ref('raw_dimensions') }}
