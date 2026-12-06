from typing import Annotated

from fastapi import Depends, HTTPException, Query

from schemas import Book
from storage import books


def get_books():
    return books


def get_existing_book(
    book_id: int,
    store: Annotated[dict[int, Book], Depends(get_books)],
):
    if book_id not in store:
        raise HTTPException(status_code=404, detail="Book not found")
    return store[book_id]


def pagination(
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
):
    return {"skip": skip, "limit": limit}