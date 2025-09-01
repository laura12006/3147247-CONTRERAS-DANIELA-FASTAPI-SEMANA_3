from fastapi import APIRouter, HTTPException, status, Query
from typing import List, Optional
from models.book import Book
from services.book_service import (
    add_book, borrow_book, return_book, search_books,
    get_books, get_stats
)
from exceptions import (
    BookNotFoundError,
    BookNotAvailableError,
    DuplicateISBNError,
    InvalidBookDataError,
    LibraryFullError,
)
from utils.responses import success_response, error_response

# Router para CRUD básico y operaciones de préstamo/devolución
router = APIRouter(
    prefix="/books",
    tags=["books"]
)

@router.post("/", response_model=Book, status_code=status.HTTP_201_CREATED)
def create_book(book: Book):
    try:
        add_book(book)
        return book
    except DuplicateISBNError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

@router.post("/{isbn}/borrow", status_code=status.HTTP_200_OK)
def borrow_book_endpoint(isbn: str):
    try:
        borrow_book(isbn)
        return {"message": f"El libro con ISBN {isbn} ha sido prestado con éxito."}
    except BookNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except BookNotAvailableError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except LibraryFullError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.post("/{isbn}/return", status_code=status.HTTP_200_OK)
def return_book_endpoint(isbn: str):
    try:
        return_book(isbn)
        return {"message": f"El libro con ISBN {isbn} ha sido devuelto con éxito."}
    except BookNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except InvalidBookDataError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.get("/search")
def search_books_endpoint(query: str):
    try:
        books = search_books(query)
        return books
    except InvalidBookDataError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


# Router separado para endpoints avanzados con paginación, filtros y stats
api_v1_router = APIRouter(prefix="/api/v1/books", tags=["books_advanced"])

@api_v1_router.get("/search", response_model=List[Book])
def search_books(
    title: Optional[str] = Query(None),
    author: Optional[str] = Query(None),
    genre: Optional[str] = Query(None),
    year_from: Optional[int] = Query(None),
    year_to: Optional[int] = Query(None),
    available_only: Optional[bool] = Query(False),
    page: int = 1,
    page_size: int = 10,
    sort_by: Optional[str] = Query("title")
):
    try:
        books = get_books(
            title=title,
            author=author,
            genre=genre,
            year_from=year_from,
            year_to=year_to,
            available_only=available_only,
            page=page,
            page_size=page_size,
            sort_by=sort_by
        )
        return success_response(books)
    except Exception as e:
        return error_response("SEARCH_ERROR", str(e))

@api_v1_router.get("/stats")
def books_stats():
    try:
        stats = get_stats()
        return success_response(stats)
    except Exception as e:
        return error_response("STATS_ERROR", str(e))

