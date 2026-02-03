from fastapi import APIRouter, Depends, UploadFile, File
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.schemas.media import MediaUploadResponse
from app.services.media import save_media


router = APIRouter(prefix="/media", tags=["media"])


@router.post("", response_model=MediaUploadResponse)
def upload_media(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    media = save_media(db=db, file=file)
    return {
        "result": True,
        "media_id": media.id,
    }