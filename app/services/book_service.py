from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.book import Book
from app.schemas.book import BookCreate, BookUpdate


class BookService:

    @staticmethod
    def create_book(db: Session, book: BookCreate):

        existing = db.query(Book).filter(
            Book.isbn == book.isbn
        ).first()

        if existing:
            raise HTTPException(
                status_code=400,
                detail="ISBN already exists"
            )

        new_book = Book(**book.model_dump())

        db.add(new_book)
        db.commit()
        db.refresh(new_book)

        return new_book

    @staticmethod
    def get_books(db: Session):

        return db.query(Book).filter(
            Book.is_deleted == False
        ).all()

    @staticmethod
    def get_book(db: Session, book_id: int):

        book = db.query(Book).filter(
            Book.id == book_id,
            Book.is_deleted == False
        ).first()

        if not book:
            raise HTTPException(
                status_code=404,
                detail="Book not found"
            )

        return book

    @staticmethod
    def update_book(db: Session, book_id: int, data: BookUpdate):

        book = BookService.get_book(db, book_id)

        for key, value in data.model_dump().items():
            setattr(book, key, value)

        db.commit()
        db.refresh(book)

        return book

    @staticmethod
    def delete_book(db: Session, book_id: int):

        book = BookService.get_book(db, book_id)

        book.is_deleted = True

        db.commit()

        return {"message": "Book deleted successfully"}