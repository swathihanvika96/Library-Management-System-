from datetime import datetime

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.issue import Issue
from app.models.book import Book
from app.models.member import Member
from app.schemas.issue import IssueCreate


class IssueService:

    @staticmethod
    def issue_book(db: Session, issue: IssueCreate):

        member = db.query(Member).filter(
            Member.id == issue.member_id
        ).first()

        if not member:
            raise HTTPException(
                status_code=404,
                detail="Member not found"
            )

        book = db.query(Book).filter(
            Book.id == issue.book_id,
            Book.is_deleted == False
        ).first()

        if not book:
            raise HTTPException(
                status_code=404,
                detail="Book not found"
            )

        if book.available_copies <= 0:
            raise HTTPException(
                status_code=400,
                detail="Book unavailable"
            )

        duplicate = db.query(Issue).filter(
            Issue.member_id == issue.member_id,
            Issue.book_id == issue.book_id,
            Issue.status == "Issued"
        ).first()

        if duplicate:
            raise HTTPException(
                status_code=400,
                detail="Book already issued to this member"
            )

        book.available_copies -= 1

        new_issue = Issue(
            member_id=issue.member_id,
            book_id=issue.book_id
        )

        db.add(new_issue)
        db.commit()
        db.refresh(new_issue)

        return new_issue

    @staticmethod
    def return_book(db: Session, issue_id: int):

        issue = db.query(Issue).filter(
            Issue.id == issue_id
        ).first()

        if not issue:
            raise HTTPException(
                status_code=404,
                detail="Issue record not found"
            )

        if issue.status == "Returned":
            raise HTTPException(
                status_code=400,
                detail="Book already returned"
            )

        book = db.query(Book).filter(
            Book.id == issue.book_id
        ).first()

        book.available_copies += 1

        issue.status = "Returned"
        issue.return_date = datetime.utcnow()

        db.commit()

        return {"message": "Book returned successfully"}

    @staticmethod
    def member_books(db: Session, member_id: int):

        return db.query(Issue).filter(
            Issue.member_id == member_id,
            Issue.status == "Issued"
        ).all()