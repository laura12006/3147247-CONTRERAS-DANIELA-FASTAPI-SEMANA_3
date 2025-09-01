from datetime import datetime
from typing import List
from models.borrowing import BorrowingRecord
from models.book import Book
from exceptions import BookNotFoundError, BookNotAvailableError, InvalidBookDataError

borrowings_db: List[BorrowingRecord] = []
books_db = []  # Aquí se debería importar o conectar con libros (para ejemplo mantenemos separado)

def borrow_book(book_id: int):
    book = next((b for b in books_db if b.id == book_id), None)
    if not book:
        raise BookNotFoundError(f"ID {book_id}")
    if not book.is_available:
        raise BookNotAvailableError(f"ID {book_id}")

    book.is_available = False
    borrowings_db.append(BorrowingRecord(id=len(borrowings_db)+1, book_id=book_id, borrowed_at=datetime.utcnow()))

def return_book(book_id: int):
    book = next((b for b in books_db if b.id == book_id), None)
    if not book:
        raise BookNotFoundError(f"ID {book_id}")
    if book.is_available:
        raise InvalidBookDataError("El libro no está prestado.")

    book.is_available = True
    borrowing = next((br for br in borrowings_db if br.book_id == book_id and br.returned_at is None), None)
    if borrowing:
        borrowing.returned_at = datetime.utcnow()

def get_active_borrowings() -> List[BorrowingRecord]:
    return [b for b in borrowings_db if b.returned_at is None]
