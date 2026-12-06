
-- ============================================
-- TASK 1: AREA-WISE ORDER SUMMARY
-- ============================================

SELECT
    area,
    COUNT(*) AS orders,
    SUM(quantity * price_inr) AS revenue_inr,
    ROUND(AVG(rating), 2) AS avg_rating
FROM tiffin_orders
GROUP BY area
ORDER BY revenue_inr DESC;

-- Expected number of rows: 8
-- Actual number of rows: 8

-- ============================================
-- TASK 2: AREA AND MEAL TYPE SUMMARY
-- ============================================

SELECT
    area,
    meal_type,
    COUNT(*) AS orders,
    SUM(quantity) AS total_quantity,
    ROUND(AVG(delivery_minutes), 1) AS avg_delivery_minutes
FROM tiffin_orders
GROUP BY area, meal_type
ORDER BY area ASC, meal_type ASC;

-- Expected number of rows: At most 32
-- Actual number of rows: 32

-- ============================================
-- TASK 3: HAVING QUERY
-- ============================================

SELECT
    area,
    COUNT(*) AS total_orders,
    ROUND(AVG(delivery_minutes), 1) AS avg_delivery_minutes
FROM tiffin_orders
GROUP BY area
HAVING COUNT(*) >= 35
AND AVG(delivery_minutes) > 42
ORDER BY avg_delivery_minutes DESC;

-- Final thresholds used:
-- Minimum orders: 36
-- Minimum average delivery time: 42.1 minutes

-- Matching area names:
-- 1. Bopal
-- 2. Vastrapur

-- ============================================
-- TASK 4: FEBRUARY AREA REPORT
-- Report name: february_area_report
-- ============================================

SELECT
    area,
    COUNT(*) AS orders,
    SUM(quantity * price_inr) AS revenue_inr
FROM tiffin_orders
WHERE order_date >= '2026-02-01'
AND order_date < '2026-03-01'
GROUP BY area
HAVING SUM(quantity * price_inr) > 5000
ORDER BY revenue_inr DESC;

-- Final revenue threshold used: 5000
-- Actual number of rows: 6

-- Matching area names:
-- 1.Vastrapur
-- 2.Gota
-- 3.Thaltej
-- 4.Naroda
-- 5.Chandkheda
-- 6.Bopal
