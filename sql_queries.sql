-- 1. Total number of orders
SELECT COUNT(*) AS total_orders
FROM olist_orders_dataset;

-- 2. Orders by status
SELECT order_status, COUNT(*) AS order_count
FROM olist_orders_dataset
GROUP BY order_status
ORDER BY order_count DESC;

-- 3. Total product revenue
SELECT ROUND(SUM(price), 2) AS total_revenue
FROM olist_order_items_dataset;

-- 4. Monthly revenue
SELECT
    strftime('%Y-%m', o.order_purchase_timestamp) AS purchase_month,
    ROUND(SUM(i.price), 2) AS monthly_revenue
FROM olist_orders_dataset o
JOIN olist_order_items_dataset i
    ON o.order_id = i.order_id
GROUP BY purchase_month
ORDER BY purchase_month;

-- 5. Top 10 product categories
SELECT
    p.product_category_name,
    ROUND(SUM(i.price), 2) AS category_revenue
FROM olist_order_items_dataset i
JOIN olist_products_dataset p
    ON i.product_id = p.product_id
GROUP BY p.product_category_name
ORDER BY category_revenue DESC
LIMIT 10;

-- 6. Payment method analysis
SELECT
    payment_type,
    COUNT(*) AS payment_count,
    ROUND(SUM(payment_value), 2) AS total_payment
FROM olist_order_payments_dataset
GROUP BY payment_type
ORDER BY total_payment DESC;

-- 7. Repeat customer analysis
SELECT
    c.customer_unique_id,
    COUNT(DISTINCT o.order_id) AS total_orders
FROM olist_customers_dataset c
JOIN olist_orders_dataset o
    ON c.customer_id = o.customer_id
GROUP BY c.customer_unique_id
HAVING COUNT(DISTINCT o.order_id) > 1
ORDER BY total_orders DESC;
