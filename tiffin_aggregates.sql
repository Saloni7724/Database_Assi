

-- ============================================
-- TASK 3: UPDATE LATE ORDERS
-- ============================================


SELECT order_id, customer_name, delivery_minutes, rating
FROM tiffin_orders
WHERE delivery_minutes > 60;



UPDATE tiffin_orders
SET rating = NULL
WHERE delivery_minutes > 60;



SELECT
    COUNT(*) AS total_orders,
    COUNT(rating) AS rated_orders
FROM tiffin_orders;

-- Save actual results as comments:
-- total_orders = 300
-- rated_orders = 251


-- ============================================
-- TASK 1: NULL HANDLING QUERY
-- ============================================


SELECT
    ROUND(AVG(rating), 2) AS avg_rating,
    ROUND(AVG(COALESCE(rating, 0)), 2) AS avg_rating_null_as_zero,
    SUM(rating IS NULL) AS unrated_orders
FROM tiffin_orders;


-- avg_rating = 3.10
-- avg_rating_null_as_zero = 2.60
-- unrated_orders = 49

-- ============================================
-- TASK 4: BUSINESS KPI QUERY
-- ============================================
SELECT
    SUM(quantity * price_inr) AS revenue_inr,
    ROUND(AVG(price_inr), 2) AS avg_price_inr,
    MIN(delivery_minutes) AS fastest_min,
    MAX(delivery_minutes) AS slowest_min
FROM tiffin_orders;

-- revenue_inr = 143338.00
-- avg_price_inr = 160.55
-- fastest_min = 15
-- slowest_min = 70

-- ============================================
-- TASK 2: JAIN MEALS BUSINESS REPORT
-- FEBRUARY 2026
-- ============================================


SELECT
    COUNT(*) AS total_orders,
    SUM(quantity * price_inr) AS revenue_inr,
    ROUND(AVG(rating), 2) AS average_rating,
    MAX(delivery_minutes) AS slowest_delivery_minutes
FROM tiffin_orders
WHERE meal_type = 'Jain'
AND order_date BETWEEN '2026-02-01' AND '2026-02-28';

