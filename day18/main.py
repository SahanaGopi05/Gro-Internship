from fastapi import FastAPI
from routers.books import router as books_router

app = FastAPI(
    title="Books API",
    description="Books API using FastAPI and PostgreSQL",
    version="1.0.0"
)

app.include_router(books_router, prefix="/api/v1")