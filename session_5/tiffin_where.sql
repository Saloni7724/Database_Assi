USE tiffin_db;

-- ==========================================
-- TASK 1: LIKE OPERATOR
-- ==========================================

-- 1. Customer names starting with M
-- Rows returned: 41
SELECT *
FROM tiffin_orders
WHERE customer_name LIKE 'M%';


-- 2. Customer names ending with Shah
-- Rows returned: 48
SELECT *
FROM tiffin_orders
WHERE customer_name LIKE '%Shah';


-- 3. Customer names starting with M and ending with Shah
-- Rows returned: 8
SELECT *
FROM tiffin_orders
WHERE customer_name LIKE 'M%Shah';


-- ==========================================
-- TASK 3: COMPARISON AND LOGICAL OPERATORS
-- ==========================================

-- 1. Delivery time above 45 minutes
-- Rows returned: 129
SELECT *
FROM tiffin_orders
WHERE delivery_minutes > 45;


-- 2. Jain meals priced at 100 or less
-- Rows returned: 14
SELECT *
FROM tiffin_orders
WHERE meal_type = 'Jain'
AND price_inr <= 100;


-- 3. Orders from Bopal or Satellite, but not Veg
-- Rows returned: 59
SELECT *
FROM tiffin_orders
WHERE (area = 'Bopal' OR area = 'Satellite')
AND meal_type <> 'Veg';


-- ==========================================
-- TASK 4: BETWEEN AND IN OPERATORS
-- ==========================================

-- 1. Orders between 1 February and 14 February 2026
--    with prices between 100 and 180
-- Rows returned: 23
SELECT *
FROM tiffin_orders
WHERE order_date BETWEEN '2026-02-01' AND '2026-02-14'
AND price_inr BETWEEN 100 AND 180;


-- 2. Orders from Bopal, Gota, or Naroda
--    with Jain or Diet meal types
-- Rows returned: 62
SELECT *
FROM tiffin_orders
WHERE area IN ('Bopal', 'Gota', 'Naroda')
AND meal_type IN ('Jain', 'Diet'); 
USE tiffin_db;

-- TASK 3: DELIVERY ABOVE 45 MINUTES
-- Rows returned: 129
SELECT *
FROM tiffin_orders
WHERE delivery_minutes > 45;


-- TASK 3: JAIN MEALS PRICED AT 100 OR LESS
-- Rows returned: 14
SELECT *
FROM tiffin_orders
WHERE meal_type = 'Jain'
AND price_inr <= 100;


-- TASK 3: BOPAL OR SATELLITE, NOT VEG
-- Rows returned: 59
SELECT *
FROM tiffin_orders
WHERE (area = 'Bopal' OR area = 'Satellite')
AND meal_type <> 'Veg';