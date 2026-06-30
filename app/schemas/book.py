from pydantic import BaseModel


class BookCreate(BaseModel):
    title: str
    author: str
    category: str
    isbn: str
    total_copies: int
    available_copies: int


class BookUpdate(BaseModel):
    title: str
    author: str
    category: str
    isbn: str
    total_copies: int
    available_copies: int


class BookResponse(BaseModel):
    id: int
    title: str
    author: str
    category: str
    isbn: str
    total_copies: int
    available_copies: int

    class Config:
        from_attributes = True