WITH order_totals AS (
    SELECT
        order_id,
        SUM(quantity) AS total_items,
        SUM(line_total) AS total_amount
    FROM {{ ref('stg_order_items') }}
    GROUP BY order_id
)

SELECT
    o.order_id,
    o.customer_id,
    o.order_date,
    o.status,
    COALESCE(ot.total_items, 0) AS total_items,
    COALESCE(ot.total_amount, 0) AS total_amount
FROM {{ ref('stg_orders') }} o
LEFT JOIN order_totals ot ON o.order_id = ot.order_id