-- Database: bookshop
SELECT p.product_name, c.category_name
FROM products AS p
RIGHT JOIN categories AS c
    ON p.category_id = c.category_id
ORDER BY c.category_id, p.product_id;

SELECT c.category_name, p.product_name
FROM categories AS c
FULL OUTER JOIN products AS p
    ON c.category_id = p.category_id
ORDER BY c.category_id, p.product_id;

-- Reversing the table order and using LEFT JOIN preserves all categories,
-- just as the RIGHT JOIN above does.
