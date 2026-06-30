from sqlalchemy import Column, Integer, DateTime, ForeignKey, String
from sqlalchemy.orm import relationship
from datetime import datetime

from app.database import Base


class Issue(Base):
    __tablename__ = "issues"

    id = Column(Integer, primary_key=True, index=True)

    member_id = Column(Integer, ForeignKey("members.id"))

    book_id = Column(Integer, ForeignKey("books.id"))

    issue_date = Column(DateTime, default=datetime.utcnow)

    return_date = Column(DateTime, nullable=True)

    status = Column(String(20), default="Issued")

    member = relationship("Member")

    book = relationship("Book")