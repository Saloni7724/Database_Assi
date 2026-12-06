


USE kirana_db;

-- ============================================
-- TASK 1: SELECT ALL COLUMNS
-- ============================================

SELECT * FROM products;

-- Expected rows: 21
--  Expected columns: 7
-- ============================================
-- TASK 2: SELECT SPECIFIC COLUMNS
-- ============================================

SELECT product_name, category, unit_price
FROM products;

-- Expected rows: 21
-- Expected columns: 3

-- ============================================
-- TASK 3: DISTINCT CATEGORIES
-- ============================================

SELECT DISTINCT category FROM products;

-- Expected rows: 09 

-- ============================================
-- TASK 3: DISTINCT CATEGORY AND SUPPLIER PAIRS
-- ============================================

SELECT DISTINCT category, supplier_id FROM products;

-- Expected rows: 20 

-- ============================================
-- TASK 4: STOCK VALUE OF FIRST 5 PRODUCTS
-- ============================================

SELECT
    product_name AS item,
    unit_price AS price_inr,
    unit_price * stock_qty AS stock_value_inr
FROM products
LIMIT 5;


item       price_inr    stock_value_inr

Wheat Flour  45.00       4500.00
Sugar        48.00       4320.00
Salt         20.00       4000.00 
Tea Powder   210.00      13650.00
Coffee       350.00      14000.00

-- ============================================
-- TASK 5: COMMON MISTAKES
-- ============================================


-- MISTAKE 1: MISSPELT COLUMN NAME

-- Broken query 
-- SELECT product_nam FROM products;

-- Exact error from MySQL:
-- #1054 - Unknown column 'product_nam' in 'SELECT'

-- Fixed working query:
SELECT product_name FROM products;


-- MISTAKE 2: MISSING COMMA BETWEEN COLUMNS

-- Broken query 
-- SELECT product_name category unit_price FROM products;

-- Exact error from your MySQL:
-- #1064 - You have an error in your SQL syntax; check the manual that corresponds to your MariaDB server version for the right syntax to use near 
-- 'unit_price FROM products' at line 1

-- Fixed working query:
SELECT product_name, category, unit_price FROM products;


-- MISTAKE 3: MISSING FROM

-- Broken query 
-- SELECT product_name, category, unit_price;

-- Exact error from your MySQL:
-- #1054 - Unknown column 'product_name' in 'SELECT'


-- Fixed working query:
SELECT product_name, category, unit_price FROM products;


