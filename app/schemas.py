from pydantic import BaseModel,Field
from typing import Optional

class BookCreate(BaseModel):
    title: str = Field(
        min_length=1,
        max_length=255, 
    )

    author: str = Field(
        min_length=1,
        max_length=255
    )

    pages: int = Field(
        gt=1
    )

class BookResponse(BaseModel):
    id: int
    title: str
    author: str
    pages: int

    class Config:
        from_attributes= True


class BookUpdate(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    pages: Optional[int] = None

