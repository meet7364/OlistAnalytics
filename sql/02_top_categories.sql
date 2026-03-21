-- ═══════════════════════════════════════════════════════════════
-- Query 2: Top 10 Product Categories by Revenue
-- ═══════════════════════════════════════════════════════════════
-- Joins order_items → products → category_translation to get
-- English category names.  Uses COALESCE for missing translations.
-- ═══════════════════════════════════════════════════════════════

SELECT
    COALESCE(ct.product_category_name_english,
             p.product_category_name,
             'unknown')                                    AS category,
    ROUND(SUM(oi.price + oi.freight_value)::NUMERIC, 2)    AS revenue,
    COUNT(oi.order_item_id)                                AS units_sold
FROM order_items AS oi
JOIN products AS p
    ON oi.product_id = p.product_id
LEFT JOIN category_translation AS ct
    ON p.product_category_name = ct.product_category_name
GROUP BY category
ORDER BY revenue DESC
LIMIT 10;
