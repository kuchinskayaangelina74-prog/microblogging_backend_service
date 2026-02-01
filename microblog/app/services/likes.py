from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.like import Like
from app.models.tweet import Tweet
from app.models.user import User


def add_like(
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

    exists = (
        db.query(Like)
        .filter(
            Like.tweet_id == tweet_id,
            Like.user_id == user.id,
        )
        .first()
    )

    if exists:
        return  

    like = Like(
        tweet_id=tweet_id,
        user_id=user.id,
    )

    db.add(like)
    db.commit()


def remove_like(
    *,
    db: Session,
    tweet_id: int,
    user: User,
) -> None:
    like = (
        db.query(Like)
        .filter(
            Like.tweet_id == tweet_id,
            Like.user_id == user.id,
        )
        .first()
    )

    if not like:
        return  

    db.delete(like)
    db.commit()
