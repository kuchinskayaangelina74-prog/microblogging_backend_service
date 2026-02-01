from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_user
from app.models.user import User
from app.schemas.common import SuccessResponse
from app.services.follow import follow_user, unfollow_user

router = APIRouter(prefix="/users", tags=["users"])


@router.post(
    "/{user_id}/follow",
    response_model=SuccessResponse,
)
def follow(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    follow_user(
        db=db,
        user=current_user,
        target_user_id=user_id,
    )
    return {"result": True}


@router.delete(
    "/{user_id}/follow",
    response_model=SuccessResponse,
)
def unfollow(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    unfollow_user(
        db=db,
        user=current_user,
        target_user_id=user_id,
    )
    return {"result": True}