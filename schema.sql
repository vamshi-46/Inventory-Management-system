-- ===========================================
-- Inventory Management System Database Schema
-- ===========================================

DROP TABLE IF EXISTS products;

CREATE TABLE products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_name TEXT NOT NULL,
    category TEXT NOT NULL,
    price REAL NOT NULL CHECK(price >= 0),
    quantity INTEGER NOT NULL DEFAULT 0 CHECK(quantity >= 0),
    supplier TEXT NOT NULL
);

-- ===========================================
-- Sample Data (Optional)
-- ===========================================

INSERT INTO products
(product_name, category, price, quantity, supplier)
VALUES
('Laptop', 'Electronics', 55000, 10, 'Dell India'),
('Mouse', 'Electronics', 500, 25, 'Logitech'),
('Keyboard', 'Electronics', 1200, 18, 'HP'),
('Notebook', 'Stationery', 80, 50, 'Classmate'),
('Pen', 'Stationery', 20, 100, 'Reynolds');