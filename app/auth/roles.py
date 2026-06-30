from fastapi import Depends, HTTPException

from app.dependencies import get_current_user


def admin_required(current_user=Depends(get_current_user)):

    if current_user.role.lower() != "admin":
        raise HTTPException(
            status_code=403,
            detail="Only Admin can access this API"
        )

    return current_user


def member_required(current_user=Depends(get_current_user)):

    if current_user.role.lower() != "member":
        raise HTTPException(
            status_code=403,
            detail="Only Member can access this API"
        )

    return current_user