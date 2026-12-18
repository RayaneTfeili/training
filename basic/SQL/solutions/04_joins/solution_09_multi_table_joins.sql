-- Database: pet_shelter
SELECT p.name AS pet_name,
       p.species,
       a.name AS adopter_name,
       ad.adoption_date
FROM adoptions AS ad
INNER JOIN pets AS p
    ON ad.pet_id = p.pet_id
INNER JOIN adopters AS a
    ON ad.adopter_id = a.adopter_id
ORDER BY ad.adoption_id;

SELECT a.name AS adopter_name, p.name AS pet_name
FROM adoptions AS ad
INNER JOIN adopters AS a
    ON ad.adopter_id = a.adopter_id
INNER JOIN pets AS p
    ON ad.pet_id = p.pet_id
ORDER BY a.adopter_id, p.pet_id;

SELECT a.name AS adopter_name, p.name AS pet_name
FROM adopters AS a
LEFT JOIN adoptions AS ad
    ON a.adopter_id = ad.adopter_id
LEFT JOIN pets AS p
    ON ad.pet_id = p.pet_id
ORDER BY a.adopter_id, p.pet_id;
