from pydantic import BaseModel

class Category(BaseModel):
    genre: str
