# services/book_service.py
from typing import List, Optional
from models.book import Book
from exceptions import BookNotFoundError, BookNotAvailableError, DuplicateISBNError, LibraryFullError, InvalidBookDataError
from collections import defaultdict


# Base de datos simulada
books_db = []
max_books_allowed = 10

def get_all_books() -> List[Book]:
    return books_db

def get_book_by_isbn(isbn: str) -> Optional[Book]:
    for book in books_db:
        if book.isbn == isbn:
            return book
    return None

def add_book(book: Book):
    if get_book_by_isbn(book.isbn):
        raise DuplicateISBNError(book.isbn)
    books_db.append(book)

def borrow_book(isbn: str):
    book = get_book_by_isbn(isbn)
    if not book:
        raise BookNotFoundError(isbn)
    if not book.is_available:
        raise BookNotAvailableError(isbn)
    
    # Verificar si no se excede el límite de libros
    borrowed_books = [b for b in books_db if not b.is_available]
    if len(borrowed_books) >= max_books_allowed:
        raise LibraryFullError()

    book.is_available = False

def return_book(isbn: str):
    book = get_book_by_isbn(isbn)
    if not book:
        raise BookNotFoundError(isbn)
    if book.is_available:
        raise InvalidBookDataError("El libro no ha sido prestado, no se puede devolver.")
    
    book.is_available = True

def search_books(query: str) -> List[Book]:
    if len(query) < 3:
        raise InvalidBookDataError("La búsqueda debe tener al menos 3 caracteres.")
    return [book for book in books_db if query.lower() in book.title.lower()]

# Simulación de base de datos
books_db: List[Book] = [
    Book(id=1, title="Libro A", author="Autor X", genre="Ficción", year=2020, rating=4.5, is_available=True),
    Book(id=2, title="Libro B", author="Autor Y", genre="No Ficción", year=2018, rating=4.0, is_available=False),
    # ... más libros
]

def get_books(
    title: Optional[str] = None,
    author: Optional[str] = None,
    genre: Optional[str] = None,
    year_from: Optional[int] = None,
    year_to: Optional[int] = None,
    available_only: bool = False,
    page: int = 1,
    page_size: int = 10,
    sort_by: Optional[str] = "title"
) -> List[Book]:
    filtered = books_db

    if title:
        filtered = [b for b in filtered if title.lower() in b.title.lower()]
    if author:
        filtered = [b for b in filtered if author.lower() in b.author.lower()]
    if genre:
        filtered = [b for b in filtered if genre.lower() == b.genre.lower()]
    if year_from:
        filtered = [b for b in filtered if b.year >= year_from]
    if year_to:
        filtered = [b for b in filtered if b.year <= year_to]
    if available_only:
        filtered = [b for b in filtered if b.is_available]

    # Ordenamiento simple por atributo
    try:
        filtered.sort(key=lambda x: getattr(x, sort_by))
    except AttributeError:
        pass  # Ignorar si sort_by es inválido

    # Paginación
    start = (page - 1) * page_size
    end = start + page_size
    return filtered[start:end]

def get_stats():
    total_books = len(books_db)
    available_count = len([b for b in books_db if b.is_available])
    borrowed_count = total_books - available_count

    by_genre = defaultdict(int)
    total_rating = 0
    rating_count = 0

    for b in books_db:
        by_genre[b.genre] += 1
        if b.rating:
            total_rating += b.rating
            rating_count += 1

    avg_rating = total_rating / rating_count if rating_count > 0 else 0

    return {
        "total_books": total_books,
        "available_count": available_count,
        "borrowed_count": borrowed_count,
        "by_genre": dict(by_genre),
        "avg_rating": round(avg_rating, 2)
    }
