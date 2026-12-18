-- Database: bookshop
SELECT o.order_id, c.name AS customer_name, o.order_date
FROM orders AS o
INNER JOIN customers AS c
    ON o.customer_id = c.customer_id;

SELECT c.name AS customer_name, o.order_id, o.status
FROM customers AS c
LEFT JOIN orders AS o
    ON c.customer_id = o.customer_id
ORDER BY c.customer_id, o.order_id;

-- Database: pet_shelter
SELECT p.name AS pet_name, a.adoption_date
FROM pets AS p
LEFT JOIN adoptions AS a
    ON p.pet_id = a.pet_id
ORDER BY p.pet_id;
