from pydantic import BaseModel
from datetime import datetime


class IssueCreate(BaseModel):
    member_id: int
    book_id: int


class IssueResponse(BaseModel):
    id: int
    member_id: int
    book_id: int
    issue_date: datetime
    return_date: datetime | None = None
    status: str

    class Config:
        from_attributes = True