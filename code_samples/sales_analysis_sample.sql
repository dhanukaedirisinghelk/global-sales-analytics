-- SQLite excerpt. Table: orders(order_year, sub_category, sales, profit, discount)
-- Year-over-year sales growth
WITH y AS (SELECT order_year, SUM(sales) AS sales FROM orders GROUP BY order_year)
SELECT order_year, sales,
       ROUND(100.0 * (sales / LAG(sales) OVER (ORDER BY order_year) - 1), 1) AS yoy_pct
FROM y;

-- Discount vs margin
SELECT sub_category,
       ROUND(100 * AVG(discount), 1) AS avg_discount_pct,
       ROUND(100 * SUM(profit) / NULLIF(SUM(sales), 0), 1) AS margin_pct
FROM orders
GROUP BY sub_category
ORDER BY margin_pct;
