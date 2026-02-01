from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List

from app.db.base import Base
from app.models.follow import Follow
from app.models.tweet import Tweet


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(nullable=False)
    api_key: Mapped[str] = mapped_column(unique=True, nullable=False)

    tweets: Mapped[List["Tweet"]] = relationship(
        "Tweet", back_populates="author", cascade="all, delete-orphan"
    )

    liked_tweets: Mapped[List["Tweet"]] = relationship(
        secondary="tweet_likes",
        back_populates="likes"
    )

    following: Mapped[List["User"]] = relationship(
            "User",
        secondary="followers",
        primaryjoin=id == Follow.follower_id,
        secondaryjoin=id == Follow.following_id,
        viewonly=True,
    )

    followers: Mapped[List["User"]] = relationship(
        "User",
        secondary="followers",
        primaryjoin=id == Follow.following_id,
        secondaryjoin=id == Follow.follower_id,
        viewonly=True,
    )