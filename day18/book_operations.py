import psycopg
from dotenv import load_dotenv
import os

load_dotenv()

def get_connection():
    return psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )


# Add a new book
def add_book(title, author_id, year, price):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO books (title, author_id, year, price) VALUES (%s, %s, %s, %s)",
                (title, author_id, year, price)
            )
    print("Book added successfully!")


# Find a book by ID
def find_book(book_id):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT * FROM books WHERE id = %s",
                (book_id,)
            )
            return cur.fetchone()


# Update a book's price
def update_book(book_id, new_price):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "UPDATE books SET price = %s WHERE id = %s",
                (new_price, book_id)
            )
    print("Book updated successfully!")


# Delete a book
def delete_book(book_id):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "DELETE FROM books WHERE id = %s",
                (book_id,)
            )
    print("Book deleted successfully!")


# SQL injection happens when malicious SQL is inserted
# through user input. Parameterised queries help prevent it.