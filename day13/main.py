from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello World! Welcome to FastAPI"}

@app.get("/items/{item_id}")
def get_item(item_id: int):
    return {"item_id": item_id}

from typing import Optional

@app.get("/items")
def list_items(skip: int = 0, limit: int = 10, q: Optional[str] = None):
    return {
        "skip": skip,
        "limit": limit,
        "q": q
    }

from fastapi import HTTPException

books = [
    {"id": 1, "title": "Python Basics", "author": "John"},
    {"id": 2, "title": "Learning FastAPI", "author": "David"},
    {"id": 3, "title": "Clean Code", "author": "Robert"},
    {"id": 4, "title": "Deep Learning", "author": "Ian"},
    {"id": 5, "title": "AI Fundamentals", "author": "Sarah"},
    {"id": 6, "title": "Java Programming", "author": "James"},
    {"id": 7, "title": "Data Science", "author": "Emily"},
    {"id": 8, "title": "Web Development", "author": "Michael"},
    {"id": 9, "title": "Machine Learning", "author": "Andrew"},
    {"id": 10, "title": "Database Systems", "author": "Thomas"}
]

@app.get("/books")
def get_books():
    return books


@app.get("/books/{book_id}")
def get_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book

    raise HTTPException(status_code=404, detail="Book not found")