-- Database: bookshop
SELECT product_name, price
FROM products
WHERE price > 20;

SELECT order_id, customer_id, status
FROM orders
WHERE status = 'delivered';

SELECT name, city
FROM customers
WHERE city IN ('Paris', 'Berlin');

SELECT product_name, price
FROM products
WHERE price BETWEEN 10 AND 25;

SELECT order_id, status
FROM orders
WHERE status IN ('pending', 'shipped');
