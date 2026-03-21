-- ═══════════════════════════════════════════════════════════════
-- Query 1: Monthly Revenue Trend
-- ═══════════════════════════════════════════════════════════════
-- Aggregates total revenue (price + freight) and order count
-- per calendar month for delivered orders only.
-- ═══════════════════════════════════════════════════════════════

SELECT
    DATE_TRUNC('month', o.order_purchase_timestamp::TIMESTAMP)  AS month,
    ROUND(SUM(oi.price + oi.freight_value)::NUMERIC, 2) AS total_revenue,
    COUNT(DISTINCT o.order_id)                       AS total_orders
FROM orders AS o
JOIN order_items AS oi
    ON o.order_id = oi.order_id
WHERE o.order_status = 'delivered'
GROUP BY DATE_TRUNC('month', o.order_purchase_timestamp::TIMESTAMP)
ORDER BY month;
