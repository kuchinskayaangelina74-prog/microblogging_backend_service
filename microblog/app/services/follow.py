from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.follow import Follow
from app.models.user import User


def follow_user(
    *,
    db: Session,
    user: User,
    target_user_id: int,
) -> None:
    if user.id == target_user_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "result": False,
                "error_type": "ValidationError",
                "error_message": "You cannot follow yourself",
            },
        )

    target = db.query(User).filter(User.id == target_user_id).first()
    if not target:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "result": False,
                "error_type": "NotFound",
                "error_message": "User not found",
            },
        )

    exists = (
        db.query(Follow)
        .filter(
            Follow.follower_id == user.id,
            Follow.following_id == target_user_id,
        )
        .first()
    )

    if exists:
        return  

    follow = Follow(
        follower_id=user.id,
        following_id=target_user_id,
    )

    db.add(follow)
    db.commit()


def unfollow_user(
    *,
    db: Session,
    user: User,
    target_user_id: int,
) -> None:
    follow = (
        db.query(Follow)
        .filter(
            Follow.follower_id == user.id,
            Follow.following_id == target_user_id,
        )
        .first()
    )

    if not follow:
        return  

    db.delete(follow)
    db.commit()
