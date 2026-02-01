from typing import List, Optional
from pydantic import BaseModel, Field


class TweetCreate(BaseModel):
    tweet_data: str = Field(..., max_length=280)
    tweet_media_ids: Optional[List[int]] = None


class TweetAuthor(BaseModel):
    id: int
    name: str


class TweetLikeUser(BaseModel):
    user_id: int
    name: str


class TweetOut(BaseModel):
    id: int
    content: str
    attachments: List[str]
    author: TweetAuthor
    likes: List[TweetLikeUser]


class TweetFeedResponse(BaseModel):
    result: bool = True
    tweets: List[TweetOut]


class TweetCreateResponse(BaseModel):
    result: bool = True
    tweet_id: int
