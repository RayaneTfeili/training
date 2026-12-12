-- Database: pet_shelter
SELECT UPPER(name) AS adopter_name_uppercase
FROM adopters;

SELECT LOWER(name) AS pet_name_lowercase, LENGTH(name) AS name_length
FROM pets;

SELECT name || ' - ' || city AS adopter_and_city
FROM adopters;
