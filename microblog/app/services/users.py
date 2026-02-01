import secrets

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.user import User


def get_user_profile(db: Session, user_id: int) -> User:
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "result": False,
                "error_type": "NotFound",
                "error_message": "User not found",
            },
        )
    return user


def create_user(db: Session, name: str) -> User:
    if db.query(User).filter(User.name == name).first():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "result": False,
                "error_type": "BadRequest",
                "error_message": "User already exists",
            },
        )

    user = User(
        name=name,
        api_key=secrets.token_hex(16),
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user