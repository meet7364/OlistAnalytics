-- ═══════════════════════════════════════════════════════════════
-- Query 3: Average Delivery Delay by State
-- ═══════════════════════════════════════════════════════════════
-- Positive avg_delay_days = delivered LATE on average
-- Negative avg_delay_days = delivered EARLY on average
-- Only states with 50+ delivered orders are included.
-- ═══════════════════════════════════════════════════════════════

SELECT
    c.customer_state                                       AS state,
    COUNT(o.order_id)                                      AS total_orders,
    ROUND(
        AVG(
            EXTRACT(EPOCH FROM
                (o.order_delivered_customer_date::TIMESTAMP
                 - o.order_estimated_delivery_date::TIMESTAMP)
            ) / 86400
        )::NUMERIC,
        2
    )                                                      AS avg_delay_days
FROM orders AS o
JOIN customers AS c
    ON o.customer_id = c.customer_id
WHERE o.order_status = 'delivered'
  AND o.order_delivered_customer_date IS NOT NULL
  AND o.order_estimated_delivery_date IS NOT NULL
GROUP BY c.customer_state
HAVING COUNT(o.order_id) >= 50
ORDER BY avg_delay_days DESC;
