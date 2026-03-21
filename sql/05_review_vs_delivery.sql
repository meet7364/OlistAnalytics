-- ═══════════════════════════════════════════════════════════════
-- Query 5: Review Score vs Average Delivery Time
-- ═══════════════════════════════════════════════════════════════
-- Shows how average delivery time (in days) correlates with
-- the review score (1–5).  Typically: lower scores ↔ slower delivery.
-- ═══════════════════════════════════════════════════════════════

SELECT
    r.review_score,
    COUNT(o.order_id)                                      AS order_count,
    ROUND(
        AVG(
            EXTRACT(EPOCH FROM
                (o.order_delivered_customer_date::TIMESTAMP
                 - o.order_purchase_timestamp::TIMESTAMP)
            ) / 86400
        )::NUMERIC,
        2
    )                                                      AS avg_delivery_days
FROM orders AS o
JOIN order_reviews AS r
    ON o.order_id = r.order_id
WHERE o.order_status = 'delivered'
  AND o.order_delivered_customer_date IS NOT NULL
GROUP BY r.review_score
ORDER BY r.review_score;
