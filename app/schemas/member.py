from pydantic import BaseModel, EmailStr, Field


class MemberCreate(BaseModel):
    name: str
    email: EmailStr
    phone: str = Field(pattern=r"^[6-9]\d{9}$")


class MemberResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    phone: str
    is_active: bool

    class Config:
        from_attributes = True