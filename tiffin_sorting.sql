-- ============================================
-- TIFFIN SORTING ASSIGNMENT
-- Database: tiffin_db
-- Table: tiffin_orders
-- ============================================

USE tiffin_db;


-- ============================================
-- TASK 1: BASIC SORTING QUERIES
-- ============================================

-- 1A. Sort orders by price (lowest to highest)
SELECT order_id, customer_name, price_inr
FROM tiffin_orders
ORDER BY price_inr ASC;


-- 1B. Sort orders by price (highest to lowest)
SELECT order_id, customer_name, price_inr
FROM tiffin_orders
ORDER BY price_inr DESC;


-- 1C. Sort orders by order date (newest to oldest)
SELECT order_id, customer_name, price_inr
FROM tiffin_orders
ORDER BY order_date DESC;


-- ============================================
-- TASK 2: DISPATCH LIST
-- ============================================


SELECT area, meal_type, delivery_minutes, order_id
FROM tiffin_orders
ORDER BY area ASC, meal_type ASC, delivery_minutes DESC;


-- ============================================
-- TASK 3: TOP RECORD QUERIES USING LIMIT
-- ============================================

-- 3A. 10 most expensive orders

SELECT order_id, customer_name, price_inr
FROM tiffin_orders
ORDER BY price_inr DESC
LIMIT 10;

-- Result comment (fill after running):
-- Lowest price shown: 241
-- Highest price shown: 246


-- 3B. 5 fastest deliveries among orders rated 5

SELECT order_id, customer_name, delivery_minutes, rating
FROM tiffin_orders
WHERE rating = 5
ORDER BY delivery_minutes ASC
LIMIT 5;

-- Result comment (fill after running):
-- Lowest delivery time shown: 15
-- Highest delivery time shown: 18


-- 3C. 5 most recent orders

SELECT order_id, customer_name, order_date, price_inr
FROM tiffin_orders
ORDER BY order_date DESC
LIMIT 5;

-- Result comment (fill after running):
-- Earliest date shown: 2026-03-26
-- Latest date shown: 2026-03-28


-- ============================================
-- TASK 4: TOP 10 PRICE LEADERBOARD
-- ============================================

SELECT
    order_id,
    customer_name,
    area,
    meal_type,
    price_inr AS top_price_inr,
    order_date,
    delivery_minutes,
    rating
FROM tiffin_orders
ORDER BY price_inr DESC, order_id ASC
LIMIT 10;



-- Run 1 order_id values:
order_id Descending 2   customer_name   area       meal_type  top_price_inr   order_date  delivery_minutes rating
  9                     Mihir Joshi    Satellite   Jain         246.00        2026-01-06      44            4
144                     Reyansh Desai Chandkheda  Regular      246.00        2026-01-11      42            3
173                     Sai Patel      Vastrapur   Diet         245.00        2026-03-20      70            2 
260                     Reyansh Mehta   Bopal       Regular      245.00        2026-01-13      31            1
282                     Vihaan Mehta   Thaltej     Diet         245.00        2026-03-24      46            4
143                     Ishaan Mehta   Satellite   Veg          244.00        2026-01-14      43            2
147                     Manav Patel    Vastrapur   Diet         244.00        2026-01-10      53            3
279                     Arjun Desai    Chandkheda  Regular      244.00        2026-02-25      68            3
283                     Aditya Joshi   Thaltej     Jain         244.00      2026-03-16      26            5             
214                     Aditya Desai   Gota        Jain         241.00        2026-01-12      48            3



-- Run 2 order_id values:

order_id Descending 2   customer_name   area       meal_type  top_price_inr   order_date  delivery_minutes rating
  9                     Mihir Joshi    Satellite   Jain         246.00        2026-01-06      44            4
144                     Reyansh Desai  Chandkheda  Regular      246.00        2026-01-11      42            3
173                     Sai Patel      Vastrapur   Diet         245.00        2026-03-20      70            2 
260                     Reyansh Mehta  Bopal       Regular      245.00        2026-01-13      31            1
282                     Vihaan Mehta   Thaltej     Diet         245.00        2026-03-24      46            4
143                     Ishaan Mehta   Satellite   Veg          244.00        2026-01-14      43            2
147                     Manav Patel    Vastrapur   Diet         244.00        2026-01-10      53            3
279                     Arjun Desai    Chandkheda  Regular      244.00        2026-02-25      68            3
283                     Aditya Joshi    Thaltej    Jain         244.00        2026-03-16      26            5             
214                     Aditya Desai   Gota        Jain         241.00        2026-01-12      48            3

-- Both runs should return the same 10 order_id values
-- in the same order.