from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import admin_required
from app.schemas.member import MemberCreate
from app.services.member_service import MemberService

router = APIRouter(
    prefix="/members",
    tags=["Members"]
)


@router.post("/")
def create_member(
    member: MemberCreate,
    db: Session = Depends(get_db),
    user=Depends(admin_required)
):
    return MemberService.create_member(db, member)


@router.get("/")
def get_members(
    db: Session = Depends(get_db),
    user=Depends(admin_required)
):
    return MemberService.get_members(db)


@router.get("/{member_id}")
def get_member(
    member_id: int,
    db: Session = Depends(get_db),
    user=Depends(admin_required)
):
    return MemberService.get_member(db, member_id)