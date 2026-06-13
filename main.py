from fastapi import FastAPI
from .routers import books, authors
from .models import Book, Author

app=FastAPI()

book_list = []

app.include_router(books.router)