from sqlalchemy import func, desc, or_
from sqlalchemy.orm import Session

from app.models.tweet import Tweet
from app.models.follow import Follow
from app.models.like import Like
from app.models.media import Media
from app.models.user import User


def get_feed(
    *,
    db: Session,
    user: User,
):
    following_ids = (
        db.query(Follow.following_id)
        .filter(Follow.follower_id == user.id)
        .subquery()
    )

    tweets = (
        db.query(Tweet)
        .filter(
            or_(
                Tweet.author_id == user.id,
                Tweet.author_id.in_(following_ids)
            )
        )
        .order_by(desc(Tweet.created_at))
        .all()
    )

    return tweets