from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Integer, ForeignKey, Table, Column
from app.db.base import Base
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.tweet import Tweet

tweet_media = Table(
    "tweet_media",
    Base.metadata,
    Column("tweet_id", Integer, ForeignKey("tweets.id", ondelete="CASCADE")),
    Column("media_id", Integer, ForeignKey("media.id", ondelete="CASCADE")),
)


class Media(Base):
    __tablename__ = "media"

    id: Mapped[int] = mapped_column(primary_key=True)
    file_path: Mapped[str] = mapped_column("filename", String, nullable=False)

    tweets: Mapped[list["Tweet"]] = relationship(
        secondary=tweet_media,
        back_populates="media",
    )

    @property
    def file_url(self) -> str:
        return f"/{self.file_path}" if not self.file_path.startswith("/") else self.file_path

    @property
    def url(self) -> str:
        return self.file_url
