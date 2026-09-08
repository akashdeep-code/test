{{
  config({    
    "materialized": "ephemeral",
    "database": "akash_demos",
    "schema": "demos"
  })
}}

WITH single_value_query AS (

  {#Returns a constant value, often used for testing or as a placeholder in reports.#}
  SELECT 1 AS a

)

SELECT *

FROM single_value_query
