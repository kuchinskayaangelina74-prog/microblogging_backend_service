from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.tweet import Tweet
from app.models.media import Media
from app.models.user import User


def create_tweet(
    *,
    db: Session,
    author: User,
    content: str,
    media_ids: list[int] | None = None,
) -> Tweet:
    tweet = Tweet(
        content=content,
        author_id=author.id,
    )

    db.add(tweet)
    db.flush()  

    if media_ids:
        media_files = (
            db.query(Media)
            .filter(Media.id.in_(media_ids))
            .all()
        )

        for media in media_files:
            media.tweet_id = tweet.id

    db.commit()
    db.refresh(tweet)

    return tweet


def delete_tweet(
    *,
    db: Session,
    tweet_id: int,
    user: User,
) -> None:
    tweet = db.query(Tweet).filter(Tweet.id == tweet_id).first()

    if not tweet:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "result": False,
                "error_type": "NotFound",
                "error_message": "Tweet not found",
            },
        )

    if tweet.author_id != user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail={
                "result": False,
                "error_type": "Forbidden",
                "error_message": "You can delete only your own tweets",
            },
        )

    db.delete(tweet)
    db.commit()

