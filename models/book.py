from pydantic import BaseModel, Field
from typing import Optional

class Book(BaseModel):
    id: int
    title: str
    author: str
    genre: str
    year: int
    rating: Optional[float] = None
    is_available: bool = True
    
