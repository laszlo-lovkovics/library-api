from fastapi import APIRouter
from ..models import Author
from .books import book_list

author_list = []
author_set = set()

router = APIRouter(
    prefix="/authors",
    tags=["authors"]
)

@router.get("/", response_model=list[Author])
async def all_authors():
    for book in book_list:
        if book.author not in author_set:
            author_set.add(book.author)
            author_list.append(Author(name=book.author))
    return author_list
    
@router.post("/")
async def add_author(new_author: Author):
    for author in author_set:
        if author == new_author.name:
            return "Author already exist."
    author_set.add(new_author.name)
    author_list.append(new_author)
    return new_author

    
