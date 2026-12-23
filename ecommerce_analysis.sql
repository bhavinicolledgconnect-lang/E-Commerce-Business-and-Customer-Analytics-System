-- ==========================================
-- E-COMMERCE BUSINESS ANALYSIS
-- ==========================================

-- 1. Check all database tables
SELECT name
FROM sqlite_master
WHERE type = 'table'
ORDER BY name;

-- 2. Total Orders
SELECT COUNT(DISTINCT order_id) AS total_orders
FROM orders;

-- 3. Total Customers
SELECT COUNT(DISTINCT customer_unique_id) AS total_customers
FROM customers;

-- 4. Total Revenue
SELECT ROUND(SUM(price), 2) AS total_revenue
FROM order_items;

-- 5. Average Order Value
SELECT ROUND(AVG(order_total), 2) AS average_order_value
FROM (
    SELECT order_id, SUM(price) AS order_total
    FROM order_items
    GROUP BY order_id
);

-- 6. Order Status Analysis
SELECT order_status, COUNT(*) AS total_orders
FROM orders
GROUP BY order_status
ORDER BY total_orders DESC;
-- 7. Monthly Revenue Analysis

SELECT
    strftime('%Y-%m', o.order_purchase_timestamp) AS month,
    ROUND(SUM(oi.price), 2) AS monthly_revenue
FROM orders o
JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY month
ORDER BY month;
-- 8. Top 10 Product Categories by Revenue

SELECT
    ct.product_category_name_english AS category,
    ROUND(SUM(oi.price), 2) AS total_revenue
FROM order_items oi
JOIN products p
    ON oi.product_id = p.product_id
LEFT JOIN category_translation ct
    ON p.product_category_name = ct.product_category_name
GROUP BY category
ORDER BY total_revenue DESC
LIMIT 10;
-- 9. Payment Method Analysis

SELECT
    payment_type,
    COUNT(*) AS total_transactions,
    ROUND(SUM(payment_value), 2) AS total_payment
FROM payments
GROUP BY payment_type
ORDER BY total_payment DESC;
-- 10. Customer State Analysis

SELECT
    customer_state,
    COUNT(DISTINCT customer_unique_id) AS total_customers
FROM customers
GROUP BY customer_state
ORDER BY total_customers DESC
LIMIT 10;
-- 11. Customer Review Score Analysis

SELECT
    review_score,
    COUNT(*) AS total_reviews,
    ROUND(
        COUNT(*) * 100.0 / (SELECT COUNT(*) FROM reviews),
        2
    ) AS review_percentage
FROM reviews
GROUP BY review_score
ORDER BY review_score DESC;


-- 12. Top 10 Best Selling Products Categories

SELECT
    COALESCE(ct.product_category_name_english,
             p.product_category_name) AS category,
    COUNT(oi.order_item_id) AS total_items_sold
FROM order_items oi
JOIN products p
    ON oi.product_id = p.product_id
LEFT JOIN category_translation ct
    ON p.product_category_name = ct.product_category_name
GROUP BY category
ORDER BY total_items_sold DESC
LIMIT 10;


-- 13. Seller Performance Analysis

SELECT
    oi.seller_id,
    COUNT(DISTINCT oi.order_id) AS total_orders,
    ROUND(SUM(oi.price), 2) AS total_revenue
FROM order_items oi
GROUP BY oi.seller_id
ORDER BY total_revenue DESC
LIMIT 10;


-- 14. Delivery Performance Analysis

SELECT
    order_status,
    COUNT(*) AS total_orders,
    ROUND(
        AVG(
            julianday(order_delivered_customer_date) -
            julianday(order_purchase_timestamp)
        ), 2
    ) AS average_delivery_days
FROM orders
WHERE order_delivered_customer_date IS NOT NULL
GROUP BY order_status
ORDER BY average_delivery_days;


-- 15. Monthly Order Trend Analysis

SELECT
    strftime('%Y-%m', order_purchase_timestamp) AS order_month,
    COUNT(*) AS total_orders,
    COUNT(DISTINCT customer_id) AS unique_customers
FROM orders
GROUP BY order_month
ORDER BY order_month;