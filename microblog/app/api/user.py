from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import secrets

from app.db.session import get_db
from app.models.user import User

router = APIRouter(prefix="/users", tags=["users"])


@router.post("")
def create_user(name: str, db: Session = Depends(get_db)):
    api_key = secrets.token_hex(16)

    user = User(
        name=name,
        api_key=api_key,
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return {
        "id": user.id,
        "name": user.name,
        "api_key": user.api_key,
    }
