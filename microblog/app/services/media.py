import os
import uuid
from fastapi import UploadFile, HTTPException, status
from sqlalchemy.orm import Session
from pathlib import Path

from app.models.media import Media

MEDIA_DIR = Path("media")
MEDIA_DIR.mkdir(exist_ok=True)

ALLOWED_CONTENT_TYPES = {
    "image/jpeg",
    "image/png",
}

def save_media(
    *,
    db: Session,
    file: UploadFile,
) -> Media:

    if file.content_type not in ALLOWED_CONTENT_TYPES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "result": False,
                "error_type": "ValidationError",
                "error_message": "Only JPEG and PNG images are allowed",
            },
        )

    extension = Path(file.filename).suffix
    filename = f"{uuid.uuid4()}{extension}"
    file_path = MEDIA_DIR / filename

    try:
        with file_path.open("wb") as buffer:
            buffer.write(file.file.read())
    finally:
        file.file.close()

    media = Media(file_path=str(file_path))

    db.add(media)
    db.commit()
    db.refresh(media)

    return media
