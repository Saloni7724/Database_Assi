
-- ============================================
-- BRIGHT FUTURE KIRANA STORE
-- File: kirana_data.sql
-- ============================================

USE kirana_db;


-- ============================================
-- TASK 1: INSERT FIRST PRODUCT
-- ============================================

INSERT INTO products
(product_name, category, unit_price, stock_qty, expiry_date, supplier_id)
VALUES
('Toor Dal', 'Pulses', 120.00, 80, '2025-12-15', 1);


-- ============================================
-- TASK 1: INSERT REMAINING 24 PRODUCTS
-- Single multi-row INSERT
-- ============================================

INSERT INTO products
(product_name, category, unit_price, stock_qty, expiry_date, supplier_id)
VALUES
('Sunflower Oil', 'Oils', 160.00, 0, '2025-12-20', 2),
('Mustard Oil', 'Oils', 180.00, 45, '2025-11-30', 3),
('Rice', 'Rice', 75.00, 120, '2025-10-01', 4),
('Wheat Flour', 'Grains', 45.00, 0, '2026-08-15', 5),
('Sugar', 'Grocery', 48.00, 90, '2026-09-20', 6),
('Salt', 'Grocery', 20.00, 200, '2027-01-10', 1),
('Tea Powder', 'Beverages', 210.00, 65, '2026-12-15', 2),
('Coffee', 'Beverages', 350.00, 40, '2027-02-10', 3),
('Biscuits', 'Snacks', 30.00, 150, '2026-07-20', 4),
('Potato Chips', 'Snacks', 25.00, 100, '2026-06-15', 5),
('Milk Powder', 'Dairy', 280.00, 35, '2027-03-10', 6),
('Ghee', 'Dairy', 390.00, 25, '2027-04-20', 1),
('Chilli Powder', 'Spices', 85.00, 75, '2026-11-10', 2),
('Turmeric Powder', 'Spices', 65.00, 80, '2026-10-05', 3),
('Cumin Seeds', 'Spices', 95.00, 55, '2027-01-15', 4),
('Groundnut Oil', 'Oils', 190.00, 60, '2027-05-20', 5),
('Coconut Oil', 'Oils', 220.00, 30, '2027-06-15', 6),
('Toothpaste', 'Personal Care', 55.00, 110, '2027-07-10', 1),
('Bath Soap', 'Personal Care', 40.00, 140, '2027-08-15', 2),
('Detergent Powder', 'Cleaning', 150.00, 70, '2027-09-20', 3),
('Dishwash Bar', 'Cleaning', 35.00, 95, '2027-10-10', 4),
('Peanuts', 'Snacks', 90.00, 50, '2026-12-20', 5),
('Moong Dal', 'Pulses', 110.00, 85, '2027-01-25', 6),
('Poha', 'Grains', 60.00, 65, '2027-02-15', 1);


-- Confirm product count should be 25
SELECT COUNT(*) FROM products;


-- ============================================
-- TASK 2: INSERT 6 SUPPLIERS
-- Single multi-row INSERT with column names
-- ============================================

INSERT INTO suppliers
(supplier_id, supplier_name, city, credit_days, last_delivery_date)
VALUES
(1, 'Shree Traders', 'Ahmedabad', 15, '2026-01-10'),
(2, 'Patel Distributors', 'Surat', 30, '2026-02-15'),
(3, 'Gujarat Suppliers', 'Vadodara', 20, '2026-03-12'),
(4, 'Rajkot Wholesale', 'Rajkot', 10, '2026-04-18'),
(5, 'Mumbai Kirana Supply', 'Mumbai', 45, '2026-05-20'),
(6, 'Pune Grocery Traders', 'Pune', 0, '2026-06-25');


-- Confirm supplier count should be 6
SELECT COUNT(*) FROM suppliers;


-- ============================================
-- TASK 3: UPDATE PRODUCT PRICES FOR DIWALI
-- First SELECT, then UPDATE
-- ============================================

-- Preview Oils products
SELECT * FROM products
WHERE category = 'Oils';

-- Increase Oils prices by 8%
UPDATE products
SET unit_price = unit_price * 1.08
WHERE category = 'Oils';


-- ============================================
-- TASK 3: UPDATE OUT-OF-STOCK PRODUCTS
-- First SELECT, then UPDATE
-- ============================================

-- Preview products with zero stock
SELECT * FROM products
WHERE stock_qty = 0;

-- Set their stock quantity to 100
UPDATE products
SET stock_qty = 100
WHERE stock_qty = 0;


-- ============================================
-- TASK 3: UPDATE ONE SUPPLIER CITY
-- First SELECT, then UPDATE
-- ============================================

-- Preview supplier number 6
SELECT * FROM suppliers
WHERE supplier_id = 6;

-- Change supplier city to Ahmedabad
UPDATE suppliers
SET city = 'Ahmedabad'
WHERE supplier_id = 6;


-- ============================================
-- TASK 4: DELETE 4 EXPIRED PRODUCTS
-- First SELECT, then DELETE
-- ============================================

-- Preview expired products
-- This SELECT should return exactly 4 rows
SELECT * FROM products
WHERE product_id > 0
AND expiry_date < '2026-01-01';

-- Delete the 4 expired products
DELETE FROM products
WHERE product_id > 0
AND expiry_date < '2026-01-01';


-- Confirm remaining product count should be 21
SELECT COUNT(*) FROM products;

-- Final table verification
SELECT * FROM products;
SELECT * FROM suppliers;
