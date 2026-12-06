from schemas import Book, BookCreate

books: dict[int, Book] = {}
_next_id = 1


def add_book(data: BookCreate) -> Book:
    global _next_id
    book = Book(book_id=_next_id, **data.model_dump())
    books[_next_id] = book
    _next_id += 1
    return book