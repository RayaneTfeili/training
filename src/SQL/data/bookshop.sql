CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    city TEXT NOT NULL,
    signup_date TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    order_date TEXT NOT NULL,
    status TEXT NOT NULL,
    total REAL NOT NULL
);

CREATE TABLE IF NOT EXISTS categories (
    category_id INTEGER PRIMARY KEY,
    category_name TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT NOT NULL,
    category_id INTEGER,
    price REAL NOT NULL
);

CREATE TABLE IF NOT EXISTS order_items (
    order_item_id INTEGER PRIMARY KEY,
    order_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL
);

INSERT OR IGNORE INTO customers (customer_id, name, city, signup_date) VALUES
    (1, 'Alice Martin', 'Paris', '2024-01-10'),
    (2, 'Ben Carter', 'London', '2024-02-15'),
    (3, 'Chloe Bernard', 'Paris', '2024-03-20'),
    (4, 'David Wilson', 'Berlin', '2024-04-02'),
    (5, 'Emma Watson', 'Rome', '2024-05-12');

INSERT OR IGNORE INTO orders (order_id, customer_id, order_date, status, total) VALUES
    (1001, 1, '2024-05-01', 'delivered', 42.50),
    (1002, 2, '2024-05-03', 'pending', 18.00),
    (1003, 1, '2024-05-10', 'shipped', 67.25),
    (1004, 4, '2024-05-12', 'delivered', 25.00);

INSERT OR IGNORE INTO categories (category_id, category_name) VALUES
    (1, 'Fiction'),
    (2, 'Non-fiction'),
    (3, 'Children'),
    (4, 'Poetry');

INSERT OR IGNORE INTO products (product_id, product_name, category_id, price) VALUES
    (201, 'SQL Basics', 2, 24.50),
    (202, 'The Blue Door', 1, 15.00),
    (203, 'Space for Kids', 3, 12.75),
    (204, 'Pocket Notebook', NULL, 4.00),
    (205, 'Old Map Collection', 99, 32.00);

INSERT OR IGNORE INTO order_items (order_item_id, order_id, product_id, quantity) VALUES
    (5001, 1001, 201, 1),
    (5002, 1001, 204, 2),
    (5003, 1002, 202, 1),
    (5004, 1003, 203, 1),
    (5005, 1003, 201, 1),
    (5006, 1004, 205, 1);
