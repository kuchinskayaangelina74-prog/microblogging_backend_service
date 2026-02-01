from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_db
from app.models.user import User
from app.schemas.tweet import TweetOut
from app.services.feed import get_feed

router = APIRouter(prefix="/api/tweets", tags=["feed"])


@router.get(
    "",
    response_model=dict,
)
def get_feed_endpoint(
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    tweets = get_feed(db=db, user=user)

    result = []
    for tweet in tweets:
        result.append(
            {
                "id": tweet.id,
                "content": tweet.content,
                "attachments": [m.url for m in tweet.media],
                "author": {
                    "id": tweet.author.id,
                    "name": tweet.author.name,
                },
                "likes": [
                    {"user_id": u.id, "name": u.name}
                    for u in tweet.likes
                ],
            }
        )

    return {
        "result": True,
        "tweets": result,
    }
