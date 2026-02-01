from sqlalchemy import func, desc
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
    like_count = func.count(Like.id)

    tweets = (
        db.query(Tweet)
        .join(
            Follow,
            Follow.following_id == Tweet.author_id,
        )
        .outerjoin(Like, Like.tweet_id == Tweet.id)
        .filter(Follow.follower_id == user.id)
        .group_by(Tweet.id)
        .order_by(desc(like_count))
        .all()
    )

    return tweets
