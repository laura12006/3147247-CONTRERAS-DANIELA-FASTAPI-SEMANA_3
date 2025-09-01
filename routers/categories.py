from fastapi import APIRouter
from services.category_service import get_categories, get_books_by_genre
from utils.responses import success_response, error_response

router = APIRouter(prefix="/api/v1/categories", tags=["categories"])

@router.get("/")
def list_categories():
    try:
        categories = get_categories()
        return success_response(categories)
    except Exception as e:
        return error_response("CATEGORY_LIST_ERROR", str(e))

@router.get("/{genre}/books")
def books_by_genre(genre: str):
    try:
        books = get_books_by_genre(genre)
        return success_response(books)
    except Exception as e:
        return error_response("CATEGORY_BOOKS_ERROR", str(e))
