from typing import Annotated
from fastapi import APIRouter,Depends,BackgroundTasks
from schemas import Book, BookCreate
from storage import add_book, books
from dependencies import get_existing_book,get_books,pagination
from task import write_notification
router = APIRouter(prefix="/books", tags=["books"])

@router.post("", response_model=Book, status_code=201)
def create_book(book_created: BookCreate, background_tasks: BackgroundTasks):
    book = add_book(book_created)
    background_tasks.add_task(write_notification, book.title)
    return book


@router.get("/{book_id}", response_model=Book)
def get_book(book: Annotated[Book, Depends(get_existing_book)]):
    return book


@router.put("/{book_id}", response_model=Book)
def replace_book(
    book: Annotated[Book, Depends(get_existing_book)],
    book_updated: BookCreate,
):
    new_book = Book(book_id=book.book_id, **book_updated.model_dump())
    books[new_book.book_id] = new_book
    return new_book


@router.delete("/{book_id}", status_code=204)
def delete_book(book: Annotated[Book, Depends(get_existing_book)]):
    del books[book.book_id]



@router.get("", response_model=list[Book])
def list_books(
    page: Annotated[dict[str, int], Depends(pagination)],
    store: Annotated[dict[int, Book], Depends(get_books)],
    author: str | None = None,
):
    result = list(store.values())
    if author is not None:
        result = [b for b in result if b.author.lower() == author.lower()]
    return result[page["skip"] : page["skip"] + page["limit"]]

