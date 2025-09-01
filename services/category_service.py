from typing import List
from models.book import Book

books_db: List[Book] = []  # Debe compartirse o importarse

def get_categories() -> List[str]:
    genres = set(b.genre for b in books_db)
    return list(genres)

def get_books_by_genre(genre: str) -> List[Book]:
    return [b for b in books_db if b.genre.lower() == genre.lower()]
