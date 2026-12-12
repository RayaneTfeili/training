CREATE TABLE IF NOT EXISTS adopters (
    adopter_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    city TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS pets (
    pet_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    species TEXT NOT NULL,
    age INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS adoptions (
    adoption_id INTEGER PRIMARY KEY,
    pet_id INTEGER NOT NULL,
    adopter_id INTEGER NOT NULL,
    adoption_date TEXT NOT NULL,
    adoption_fee REAL NOT NULL
);

INSERT OR IGNORE INTO adopters (adopter_id, name, city) VALUES
    (1, 'Maya Ortiz', 'Paris'),
    (2, 'Noah Smith', 'London'),
    (3, 'Lina Chen', 'Berlin'),
    (4, 'Omar Haddad', 'Rome');

INSERT OR IGNORE INTO pets (pet_id, name, species, age) VALUES
    (1, 'Milo', 'cat', 2),
    (2, 'Luna', 'dog', 4),
    (3, 'Pepper', 'cat', 1),
    (4, 'Rio', 'dog', 3),
    (5, 'Bean', 'rabbit', 1);

INSERT OR IGNORE INTO adoptions (adoption_id, pet_id, adopter_id, adoption_date, adoption_fee) VALUES
    (1, 1, 1, '2024-06-01', 75.00),
    (2, 2, 2, '2024-06-08', 120.00),
    (3, 3, 1, '2024-06-15', 60.00);
