
from fastapi import APIRouter, HTTPException, status, Depends
from psycopg.rows import dict_row

from database import get_connection
from models import BookIn, BookOut
from auth import verify_api_key

router = APIRouter()


# Find an author by name or create the author if not found
def get_author_id(cur, author_name):
    cur.execute(
        "SELECT id FROM authors WHERE name = %s",
        (author_name,)
    )
    author = cur.fetchone()

    if author:
        return author["id"]

    cur.execute(
        "INSERT INTO authors (name) VALUES (%s) RETURNING id",
        (author_name,)
    )
    return cur.fetchone()["id"]


# Return a book along with its author's name
def get_book_by_id(cur, book_id):
    cur.execute("""
        SELECT b.id, b.title, a.name AS author, b.year, b.price
        FROM books b
        JOIN authors a ON b.author_id = a.id
        WHERE b.id = %s
    """, (book_id,))

    return cur.fetchone()


# POST - Create a new book
@router.post(
    "/books",
    status_code=status.HTTP_201_CREATED,
    response_model=BookOut,
    dependencies=[Depends(verify_api_key)]
)
def create_book(book: BookIn):
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            author_id = get_author_id(cur, book.author)

            cur.execute("""
                INSERT INTO books (title, author_id, year, price)
                VALUES (%s, %s, %s, %s)
                RETURNING id
            """, (book.title, author_id, book.year, book.price))

            book_id = cur.fetchone()["id"]
            return get_book_by_id(cur, book_id)


# GET - Retrieve all books
@router.get("/books", response_model=list[BookOut])
def get_books():
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            cur.execute("""
                SELECT b.id, b.title, a.name AS author, b.year, b.price
                FROM books b
                JOIN authors a ON b.author_id = a.id
                ORDER BY b.id
            """)
            return cur.fetchall()


# GET - Retrieve a book by ID
@router.get("/books/{book_id}", response_model=BookOut)
def get_book(book_id: int):
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            book = get_book_by_id(cur, book_id)

            if not book:
                raise HTTPException(
                    status_code=404,
                    detail="Book not found"
                )

            return book


# PUT - Replace all book details
@router.put(
    "/books/{book_id}",
    response_model=BookOut,
    dependencies=[Depends(verify_api_key)]
)
def update_book(book_id: int, book: BookIn):
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            if not get_book_by_id(cur, book_id):
                raise HTTPException(404, "Book not found")

            author_id = get_author_id(cur, book.author)

            cur.execute("""
                UPDATE books
                SET title = %s, author_id = %s, year = %s, price = %s
                WHERE id = %s
            """, (book.title, author_id, book.year, book.price, book_id))

            return get_book_by_id(cur, book_id)


# PATCH - Update selected book details
@router.patch(
    "/books/{book_id}",
    response_model=BookOut,
    dependencies=[Depends(verify_api_key)]
)
def partial_update_book(book_id: int, updates: dict):
    allowed_fields = {"title", "author", "year", "price"}

    if not updates or not set(updates).issubset(allowed_fields):
        raise HTTPException(400, "Invalid or empty update fields")

    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            if not get_book_by_id(cur, book_id):
                raise HTTPException(404, "Book not found")

            for field, value in updates.items():
                if field == "author":
                    author_id = get_author_id(cur, value)
                    cur.execute(
                        "UPDATE books SET author_id = %s WHERE id = %s",
                        (author_id, book_id)
                    )
                else:
                    if field in {"title"} and (
                        not isinstance(value, str) or not value.strip()
                    ):
                        raise HTTPException(422, "Title cannot be empty")

                    if field == "year" and (
                        not isinstance(value, int) or not 1450 <= value <= 2026
                    ):
                        raise HTTPException(422, "Invalid publication year")

                    if field == "price" and (
                        not isinstance(value, (int, float)) or value <= 0
                    ):
                        raise HTTPException(422, "Price must be positive")

                    cur.execute(
                        f"UPDATE books SET {field} = %s WHERE id = %s",
                        (value.strip() if field == "title" else value, book_id)
                    )

            return get_book_by_id(cur, book_id)


# DELETE - Remove a book
@router.delete(
    "/books/{book_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[Depends(verify_api_key)]
)
def delete_book(book_id: int):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "DELETE FROM books WHERE id = %s RETURNING id",
                (book_id,)
            )

            if not cur.fetchone():
                raise HTTPException(404, "Book not found")

    return None

# GET - Number of books per author
@router.get("/stats")
def get_book_stats():
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            cur.execute("""
                SELECT a.name AS author,
                       COUNT(b.id) AS total_books
                FROM authors a
                LEFT JOIN books b ON a.id = b.author_id
                GROUP BY a.id, a.name
                ORDER BY a.name
            """)

            return cur.fetchall()