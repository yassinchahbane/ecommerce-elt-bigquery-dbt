WITH customer_orders AS (
    SELECT
        customer_id,
        COUNT(order_id) AS total_orders,
        SUM(CASE WHEN status = 'completed' THEN total_amount ELSE 0 END) AS lifetime_spend
    FROM {{ ref('fct_orders') }}
    GROUP BY customer_id
)

SELECT
    c.customer_id,
    c.first_name,
    c.last_name,
    c.email,
    c.country,
    c.created_at,
    COALESCE(co.total_orders, 0) AS total_orders,
    COALESCE(co.lifetime_spend, 0) AS lifetime_spend
FROM {{ ref('stg_customers') }} c
LEFT JOIN customer_orders co ON c.customer_id = co.customer_id