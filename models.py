from pydantic import BaseModel

class Book(BaseModel):
    title: str
    author: str
    year: int
    genre: str
    available: bool

class Author(BaseModel):
    name: str
    nationality: str = "unknown"