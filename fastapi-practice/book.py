from fastapi import FastAPI,Query
from pydantic import BaseModel, Field
from typing import Annotated
app = FastAPI()

class BookCreate(BaseModel):
    title: str = Field(min_length=1)
    author: str = Field(min_length=1)
    year: int = Field(ge=1000, le=2026)

class Book(BookCreate):
    book_id: int


@app.post("/books", response_model=Book, status_code=201)
def create_book(book_created: BookCreate):
    global next_id
    book = Book(book_id=next_id, **book_created.model_dump())
    books[next_id] = book
    next_id += 1
    return book

books: dict[int, Book] = {}
next_id = 1

@app.get("/books", response_model=list[Book])
def list_books(skip: Annotated[int, Query(ge=0)] = 0,limit: Annotated[int, Query(ge=1, le=100)] = 10,author: str | None = None,):
    result = list(books.values())
    if author is not None:
        result = [b for b in result if b.author.lower() == author.lower()]
    return result[skip : skip + limit]
