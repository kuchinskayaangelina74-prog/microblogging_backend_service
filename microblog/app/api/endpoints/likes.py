from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_user
from app.models.tweet import Tweet
from app.models.user import User
from app.schemas.common import OkResponse

router = APIRouter(prefix="/tweets", tags=["Likes"])


@router.post(
    "/{tweet_id}/likes",
    response_model=OkResponse,
    status_code=status.HTTP_200_OK,
)
def like_tweet(
    tweet_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    tweet = db.get(Tweet, tweet_id)
    if not tweet:
        raise HTTPException(
            status_code=404,
            detail={
                "result": False,
                "error_type": "NotFound",
                "error_message": "Tweet not found",
            },
        )

    if user not in tweet.likes:
        tweet.likes.append(user)
        db.commit()

    return {"result": True}


@router.delete(
    "/{tweet_id}/likes",
    response_model=OkResponse,
    status_code=status.HTTP_200_OK,
)
def unlike_tweet(
    tweet_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    tweet = db.get(Tweet, tweet_id)
    if not tweet:
        raise HTTPException(
            status_code=404,
            detail={
                "result": False,
                "error_type": "NotFound",
                "error_message": "Tweet not found",
            },
        )

    if user in tweet.likes:
        tweet.likes.remove(user)
        db.commit()

    return {"result": True}
