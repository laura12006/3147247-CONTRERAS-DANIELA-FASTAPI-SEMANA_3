from fastapi import APIRouter, HTTPException
from typing import List
from datetime import datetime
from models.borrowing import BorrowingRecord
from services.borrowing_service import borrow_book, return_book, get_active_borrowings
from utils.responses import success_response, error_response

router = APIRouter(prefix="/api/v1/borrowing", tags=["borrowing"])

@router.post("/borrow/{book_id}")
def borrow(book_id: int):
    try:
        borrow_book(book_id)
        return success_response({"book_id": book_id}, f"Libro {book_id} prestado con éxito.")
    except Exception as e:
        return error_response("BORROW_ERROR", str(e))

@router.post("/return/{book_id}")
def return_book_endpoint(book_id: int):
    try:
        return_book(book_id)
        return success_response({"book_id": book_id}, f"Libro {book_id} devuelto con éxito.")
    except Exception as e:
        return error_response("RETURN_ERROR", str(e))

@router.get("/active", response_model=List[BorrowingRecord])
def active_borrowings():
    active = get_active_borrowings()
    return success_response(active)
