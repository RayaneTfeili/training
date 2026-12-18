-- Database: bookshop
SELECT product_name, price, category_id
FROM products
WHERE price >= 10
  AND (category_id = 1 OR category_id = 2);

SELECT product_name
FROM products
WHERE category_id IS NULL;

SELECT name, city, signup_date
FROM customers
WHERE city <> 'Paris'
  AND signup_date >= '2024-03-01';

SELECT p.product_name, p.category_id
FROM products AS p
LEFT JOIN categories AS c
    ON p.category_id = c.category_id
WHERE p.category_id IS NULL
   OR c.category_id IS NULL;
