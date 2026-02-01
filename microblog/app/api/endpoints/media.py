from fastapi import APIRouter, Depends, UploadFile, File, status
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_user
from app.models.user import User
from app.schemas.media import MediaUploadResponse
from app.services.media import save_media

router = APIRouter(prefix="/medias", tags=["media"])


@router.post(
    "",
    response_model=MediaUploadResponse,
    status_code=status.HTTP_201_CREATED,
)
def upload_media(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
):
    media = save_media(db=db, file=file)

    return {
        "result": True,
        "media_id": media.id,
    }
