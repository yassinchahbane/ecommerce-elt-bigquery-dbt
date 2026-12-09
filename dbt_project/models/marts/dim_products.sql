WITH product_sales AS (
    SELECT
        product_id,
        SUM(quantity) AS total_units_sold,
        SUM(line_total) AS total_revenue
    FROM {{ ref('stg_order_items') }}
    GROUP BY product_id
)

SELECT
    p.product_id,
    p.product_name,
    p.category,
    p.price,
    COALESCE(ps.total_units_sold, 0) AS total_units_sold,
    COALESCE(ps.total_revenue, 0) AS total_revenue
FROM {{ ref('stg_products') }} p
LEFT JOIN product_sales ps ON p.product_id = ps.product_id