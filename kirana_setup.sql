
-- ============================================================
-- kirana_setup.sql
-- Store Name: Bright Future Kirana Store
-- Database: MySQL / MariaDB
-- ============================================================


-- TASK 1: Rebuild database from scratch

DROP DATABASE IF EXISTS kirana_db;

CREATE DATABASE kirana_db;

SHOW DATABASES;

USE kirana_db;


-- TASK 2: Create products table

CREATE TABLE products (
    product_id INT AUTO_INCREMENT PRIMARY KEY,
    product_name VARCHAR(60) NOT NULL,
    category VARCHAR(30),
    unit_price DECIMAL(8,2),
    stock_qty INT,
    expiry_date DATE,
    supplier_id INT
);


-- TASK 3: Failed attempt 1 - Missing comma

-- Original incorrect query:
-- CREATE TABLE suppliers_test (
--     supplier_id INT PRIMARY KEY,
--     supplier_name VARCHAR(60) NOT NULL
--     city VARCHAR(40),
--     credit_days INT,
--     last_delivery_date DATE
-- );

-- EXACT ERROR MESSAGE FROM YOUR PHPMYADMIN:

-- Static analysis:
-- 4 errors were found during analysis.
-- A comma or a closing bracket was expected. (near "city" at position 109)
-- Unexpected beginning of statement. (near "40" at position 122)
-- Unexpected beginning of statement. (near "credit_days" at position 132)
-- Unrecognized statement type. (near "INT" at position 144)

-- SQL query:
-- CREATE TABLE suppliers_test ( supplier_id INT PRIMARY KEY,
-- supplier_name VARCHAR(60) NOT NULL city VARCHAR(40),
-- credit_days INT, last_delivery_date DATE );

-- MySQL said: Documentation
-- #1064 - You have an error in your SQL syntax; check the manual
-- that corresponds to your MariaDB server version for the right syntax
-- to use near 'VARCHAR(40),
-- credit_days INT,
-- last_delivery_date DATE )' at line 4.


-- TASK 3: Failed attempt 2 - Misspelt data type

-- Original incorrect query:
-- CREATE TABLE suppliers_test (
--     supplier_id INT PRIMARY KEY,
--     supplier_name VARCHR(60) NOT NULL,
--     city VARCHAR(40),
--     credit_days INT,
--     last_delivery_date DATE
-- );

-- EXACT ERROR MESSAGE FROM YOUR PHPMYADMIN:

-- Error Static analysis:
-- 1 errors were found during analysis.
-- Unrecognized data type. (near "VARCHR" at position 83)

-- SQL query:
-- CREATE TABLE suppliers_test ( supplier_id INT PRIMARY KEY,
-- supplier_name VARCHR(60) NOT NULL, city VARCHAR(40),
-- credit_days INT, last_delivery_date DATE );

-- MySQL said: Documentation
-- 4161 - Unknown data type: 'VARCHR'.


-- TASK 3: Correct suppliers table

CREATE TABLE suppliers (
    supplier_id INT AUTO_INCREMENT PRIMARY KEY,
    supplier_name VARCHAR(60) NOT NULL,
    city VARCHAR(40),
    credit_days INT,
    last_delivery_date DATE
);


-- TASK 4: Verify tables and structures

SHOW TABLES;

DESCRIBE products;

DESCRIBE suppliers;
