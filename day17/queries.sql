INSERT INTO authors (name) VALUES
('Robert Martin'),
('J.K. Rowling'),
('George Orwell'),
('Paulo Coelho'),
('Dan Brown');

INSERT INTO books (title, author_id, year, price) VALUES
('Clean Code', 1, 2008, 650),
('Clean Architecture', 1, 2017, 750),
('The Clean Coder', 1, 2011, 550),

('Harry Potter and the Sorcerers Stone', 2, 1997, 500),
('Harry Potter and the Chamber of Secrets', 2, 1998, 550),
('Harry Potter and the Prisoner of Azkaban', 2, 1999, 600),

('1984', 3, 1949, 450),
('Animal Farm', 3, 1945, 350),
('Homage to Catalonia', 3, 1938, 400),

('The Alchemist', 4, 1988, 300),
('Brida', 4, 1990, 400),
('The Pilgrimage', 4, 1987, 350),

('The Da Vinci Code', 5, 2003, 700),
('Angels and Demons', 5, 2000, 650),
('Inferno', 5, 2013, 800);

UPDATE books
SET price = 900
WHERE title = 'Clean Code';

DELETE FROM books
WHERE title = 'Brida';

SELECT * FROM authors;
SELECT * FROM books;

SELECT * FROM books
WHERE year > 2015;

SELECT * FROM books
ORDER BY price DESC
LIMIT 3;

SELECT a.name, COUNT(b.id) AS total_books
FROM authors a
JOIN books b ON a.id = b.author_id
GROUP BY a.name;

SELECT a.name, ROUND(AVG(b.price), 2) AS average_price
FROM authors a
JOIN books b ON a.id = b.author_id
GROUP BY a.name;

SELECT b.title, a.name AS author_name, b.year, b.price
FROM books b
JOIN authors a ON b.author_id = a.id;