from fastapi import APIRouter, Path, HTTPException, Query, Depends
from ..models import Book, Author
from typing import Annotated

router = APIRouter(
    prefix="/books",
    tags=["Books"]
)

book_list = []

@router.get("/")
async def list_books():
    if book_list == []:
        raise HTTPException(
            status_code=404, 
            detail="Your book_list is empty")
    return book_list

@router.get("/search")
async def advanced_search(author: Annotated[str, Query()]):
    results = []

    for book in book_list:
        if book.author == author:
            results.append(book)
    if results is None:
        raise HTTPException(
            status_code=404,
            detail="Invalid author name"
        )
    return results

@router.get("/{id}")
async def list_one_book(id: Annotated[int, Path(description="ID should be greater than 0")]):
    index = id - 1
    if id < 1:
        raise HTTPException(status_code=404, detail="id > 0")
    try:
        return book_list[index]
    except:
        raise HTTPException(status_code=404, detail="Invalid ID")
    
@router.post("/")
async def add_book(book: Book):
    book_list.append(book)
    return "A new book added"

@router.put("/{id}")
async def change_book(id: Annotated[int, Path()], updated_book: Book):
    index = id - 1
    if index >= len(book_list):
        raise HTTPException(
            status_code=404,
            detail="Invalid ID"
        )
    book_list[index] = updated_book
    return "Book successfully changed."

@router.delete("/{id}")
async def delete_book(id: Annotated[int, Path()]):
    index = id - 1
    try:
        book_list.pop(index)
    except IndexError:
        raise HTTPException(
            status_code=404,
            detail="Invalid ID"
        )
    return ("Book is successfully deleted")