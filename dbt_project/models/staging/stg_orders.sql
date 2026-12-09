SELECT
    CAST(order_id AS INT64) AS order_id,
    CAST(customer_id AS INT64) AS customer_id,
    CAST(order_date AS TIMESTAMP) AS order_date,
    LOWER(TRIM(status)) AS status
FROM {{ source('raw', 'orders') }}