from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_user
from app.models.tweet import Tweet
from app.models.media import Media
from app.models.user import User
from app.schemas.tweet import TweetCreate, TweetCreateResponse

router = APIRouter(prefix="/tweets", tags=["Tweets"])


@router.post(
    "",
    response_model=TweetCreateResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_tweet(
    payload: TweetCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    tweet = Tweet(
        content=payload.tweet_data,
        author=current_user,
    )

    if payload.tweet_media_ids:
        media = (
            db.query(Media)
            .filter(Media.id.in_(payload.tweet_media_ids))
            .all()
        )
        tweet.media.extend(media)

    db.add(tweet)
    db.commit()
    db.refresh(tweet)

    return {
        "result": True,
        "tweet_id": tweet.id,
    }
