from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user, admin_required
from app.schemas.book import BookCreate, BookUpdate
from app.services.book_service import BookService

router = APIRouter(
    prefix="/books",
    tags=["Books"]
)


@router.post("/")
def create_book(
    book: BookCreate,
    db: Session = Depends(get_db),
    user=Depends(admin_required)
):
    return BookService.create_book(db, book)


@router.get("/")
def get_books(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return BookService.get_books(db)


@router.get("/{book_id}")
def get_book(
    book_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return BookService.get_book(db, book_id)


@router.put("/{book_id}")
def update_book(
    book_id: int,
    book: BookUpdate,
    db: Session = Depends(get_db),
    user=Depends(admin_required)
):
    return BookService.update_book(db, book_id, book)


@router.delete("/{book_id}")
def delete_book(
    book_id: int,
    db: Session = Depends(get_db),
    user=Depends(admin_required)
):
    return BookService.delete_book(db, book_id)