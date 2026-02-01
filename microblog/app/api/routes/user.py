from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_db
from app.models.user import User
from app.schemas.common import SuccessResponse
from app.schemas.user import UserCreate
from app.services.follow import follow_user, unfollow_user
from app.services.users import get_user_profile, create_user


router = APIRouter(prefix="/users", tags=["users"])

@router.get(
    "/me",
    response_model=dict,
)
def get_me(
    user: User = Depends(get_current_user),
):
    return {
        "result": True,
        "user": {
            "id": user.id,
            "name": user.name,
            "followers": [{"id": u.id, "name": u.name} for u in user.followers],
            "following": [{"id": u.id, "name": u.name} for u in user.following],
        },
    }


@router.get(
    "/{user_id}",
    response_model=dict,
)
def get_user(
    user_id: int,
    db: Session = Depends(get_db),
):
    user = get_user_profile(db, user_id)

    return {
        "result": True,
        "user": {
            "id": user.id,
            "name": user.name,
            "followers": [{"id": u.id, "name": u.name} for u in user.followers],
            "following": [{"id": u.id, "name": u.name} for u in user.following],
        },
    }


@router.post(
    "/{user_id}/follow",
    response_model=SuccessResponse,
    status_code=status.HTTP_200_OK,
)
def follow(
    user_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    follow_user(db=db, user=user, target_user_id=user_id)
    return {"result": True}


@router.delete(
    "/{user_id}/follow",
    response_model=SuccessResponse,
    status_code=status.HTTP_200_OK,
)
def unfollow(
    user_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    unfollow_user(db=db, user=user, target_user_id=user_id)
    return {"result": True}


@router.post(
    "",
    status_code=status.HTTP_201_CREATED,
)
def create_user_endpoint(
    data: UserCreate,
    db: Session = Depends(get_db),
):
    user = create_user(db=db, name=data.name)

    return {
        "result": True,
        "user": {
            "id": user.id,
            "name": user.name,
            "api_key": user.api_key,
        },
    }

