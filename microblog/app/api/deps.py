from fastapi import Depends, Header, HTTPException, status
from sqlalchemy.orm import Session
from typing import Generator
from sqlalchemy.orm import Session

from app.db.session import SessionLocal
from app.models.user import User
from app.schemas.common import ErrorResponse


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_current_user(
    api_key: str = Header(..., alias="api-key"),
    db: Session = Depends(get_db),
) -> User:
    user = db.query(User).filter(User.api_key == api_key).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={
                "result": False,
                "error_type": "Unauthorized",
                "error_message": "Invalid api-key",
            },
        )

    return user
