from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class BorrowingRecord(BaseModel):
    id: int
    book_id: int
    borrowed_at: datetime
    returned_at: Optional[datetime] = None
