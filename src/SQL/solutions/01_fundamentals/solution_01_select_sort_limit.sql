-- Database: bookshop
SELECT name, city, signup_date
FROM customers;

SELECT *
FROM orders
ORDER BY order_date DESC;

SELECT product_name, price
FROM products
ORDER BY price DESC
LIMIT 3;
