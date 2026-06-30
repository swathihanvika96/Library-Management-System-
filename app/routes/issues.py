from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import member_required
from app.schemas.issue import IssueCreate
from app.services.issue_service import IssueService

router = APIRouter(
    prefix="",
    tags=["Book Issue & Return"]
)


@router.post("/issues")
def issue_book(
    issue: IssueCreate,
    db: Session = Depends(get_db),
    user=Depends(member_required)
):
    return IssueService.issue_book(db, issue)


@router.put("/returns/{issue_id}")
def return_book(
    issue_id: int,
    db: Session = Depends(get_db),
    user=Depends(member_required)
):
    return IssueService.return_book(db, issue_id)


@router.get("/members/{member_id}/books")
def member_books(
    member_id: int,
    db: Session = Depends(get_db),
    user=Depends(member_required)
):
    return IssueService.member_books(db, member_id)