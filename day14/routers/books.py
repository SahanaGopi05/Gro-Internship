
from fastapi import APIRouter, HTTPException, status
from models import BookIn, BookOut
from fastapi import Depends
from auth import verify_api_key

router = APIRouter()

books = []
book_id_counter = 1


# POST - Create a new book
@router.post(
    "/books",
    status_code=status.HTTP_201_CREATED,
    response_model=BookOut,
    dependencies=[Depends(verify_api_key)]
)
def create_book(book: BookIn):
    global book_id_counter

    new_book = {
        "id": book_id_counter,
        "title": book.title,
        "author": book.author,
        "year": book.year,
        "price": book.price
    }

    books.append(new_book)
    book_id_counter += 1

    return new_book


# GET - Retrieve all books
@router.get("/books")
def get_books():
    return books


# GET - Retrieve a book by ID
@router.get("/books/{book_id}")
def get_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book

    raise HTTPException(
        status_code=404,
        detail="Book not found"
    )


# PUT - Replace all book details
@router.put(
    "/books/{book_id}",
    dependencies=[Depends(verify_api_key)]
)
def update_book(book_id: int, book: BookIn):
    for existing_book in books:
        if existing_book["id"] == book_id:
            existing_book.update(book.model_dump())
            return existing_book

    raise HTTPException(
        status_code=404,
        detail="Book not found"
    )


# PATCH - Update selected book details
@router.patch(
    "/books/{book_id}",
    dependencies=[Depends(verify_api_key)]
)
def partial_update_book(book_id: int, book: dict):
    for existing_book in books:
        if existing_book["id"] == book_id:
            existing_book.update(book)
            return existing_book

    raise HTTPException(
        status_code=404,
        detail="Book not found"
    )


# DELETE - Remove a book
@router.delete(
    "/books/{book_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[Depends(verify_api_key)]
)
def delete_book(book_id: int):
    for existing_book in books:
        if existing_book["id"] == book_id:
            books.remove(existing_book)
            return

    raise HTTPException(
        status_code=404,
        detail="Book not found"
    )
