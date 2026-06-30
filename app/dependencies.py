from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.database import get_db
from app.auth.jwt import verify_token
from app.models.user import User

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):

    payload = verify_token(token)

    email = payload.get("sub")

    if email is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid Token"
        )

    user = db.query(User).filter(User.email == email).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return user


def admin_required(current_user: User = Depends(get_current_user)):

    if current_user.role.lower() != "admin":
        raise HTTPException(
            status_code=403,
            detail="Only Admin can access this API"
        )

    return current_user


def member_required(current_user: User = Depends(get_current_user)):

    if current_user.role.lower() != "member":
        raise HTTPException(
            status_code=403,
            detail="Only Members can access this API"
        )

    return current_user