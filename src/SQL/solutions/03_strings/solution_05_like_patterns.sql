-- Database: bookshop
SELECT name
FROM customers
WHERE name LIKE 'A%';

SELECT name
FROM customers
WHERE name LIKE '%son%';

SELECT product_name
FROM products
WHERE product_name LIKE '%SQL%';

SELECT product_name
FROM products
WHERE product_name LIKE '_ld%';
