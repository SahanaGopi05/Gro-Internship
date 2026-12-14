CREATE TABLE authors (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL
);


CREATE TABLE books (
    id SERIAL PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    author_id INT NOT NULL,
    year INT NOT NULL,
    price NUMERIC(10, 2) NOT NULL,

    CONSTRAINT fk_author
        FOREIGN KEY (author_id)
        REFERENCES authors(id)
);
