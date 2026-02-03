from __future__ import annotations
from datetime import datetime, timezone
from typing import TYPE_CHECKING
from sqlalchemy import ForeignKey, String, DateTime, Table, Column, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.media import tweet_media

from app.db.base import Base


tweet_likes = Table(
    "tweet_likes",
    Base.metadata,
    Column("user_id", Integer, ForeignKey("users.id", ondelete="CASCADE"), primary_key=True),
    Column("tweet_id", Integer, ForeignKey("tweets.id", ondelete="CASCADE"), primary_key=True),
)

if TYPE_CHECKING:
    from app.models.user import User
    from app.models.media import Media

class Tweet(Base):
    __tablename__ = "tweets"

    id: Mapped[int] = mapped_column(primary_key=True)
    content: Mapped[str] = mapped_column(String(280), nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=lambda: datetime.now(timezone.utc)
    )

    author_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
    )

    author: Mapped["User"] = relationship(back_populates="tweets")

    media: Mapped[list["Media"]] = relationship(
        secondary=tweet_media,
        back_populates="tweets",
    )

    likes: Mapped[list["User"]] = relationship(
        secondary=tweet_likes,
        back_populates="liked_tweets"
    )
