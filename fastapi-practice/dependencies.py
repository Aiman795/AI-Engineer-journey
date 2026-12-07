from typing import Annotated

from fastapi import Depends, Query

from schemas import Book
from error import BookNotFoundError
from storage import books


def get_books():
    return books


def get_existing_book(
    book_id: int,
    store: Annotated[dict[int, Book], Depends(get_books)]):
    if book_id not in store:
        raise BookNotFoundError(book_id=book_id)
    return store[book_id]


def pagination(
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 10):
    return {"skip": skip, "limit": limit}