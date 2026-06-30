from sqlalchemy import Column, Integer, String, Boolean
from app.database import Base


class Member(Base):
    __tablename__ = "members"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100), nullable=False)

    email = Column(String(100), unique=True, nullable=False)

    phone = Column(String(10), nullable=False)

    is_active = Column(Boolean, default=True)