from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_db
from app.models.user import User
from app.schemas.common import SuccessResponse
from app.schemas.tweet import(
    TweetCreate,
    TweetCreateResponse,
    TweetOut,
    TweetFeedResponse,
    TweetAuthor,
    TweetLikeUser,
)
from app.services.likes import add_like, remove_like
from app.services.tweets import create_tweet, delete_tweet
from app.services.feed import get_feed


router = APIRouter(prefix="/tweets", tags=["tweets"])


@router.post(
    "",
    response_model=TweetOut,
    status_code=status.HTTP_201_CREATED,
)
def post_tweet(
    tweet_in: TweetCreate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    tweet = create_tweet(
        db=db,
        author=user,
        content=tweet_in.tweet_data,
        media_ids=tweet_in.tweet_media_ids,
    )

    return TweetOut(
        id=tweet.id,
        content=tweet.content,
        attachments=[
            f"http://localhost:8000{m.file_url}"
            for m in tweet.media
        ],
        author=TweetAuthor(id=tweet.author.id, name=tweet.author.name),
        likes=[TweetLikeUser(user_id=u.id, name=u.name) for u in tweet.likes],
    )

@router.delete(
    "/{tweet_id}",
    response_model=SuccessResponse,
    status_code=status.HTTP_200_OK,
)
def delete_tweet_endpoint(
    tweet_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    delete_tweet(db=db, tweet_id=tweet_id, user=user)
    return {"result": True}


@router.post(
    "/{tweet_id}/likes",
    response_model=SuccessResponse,
)
def like_tweet(
    tweet_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    add_like(db=db, tweet_id=tweet_id, user=user)
    return {"result": True}


@router.delete(
    "/{tweet_id}/likes",
    response_model=SuccessResponse,
)
def unlike_tweet(
    tweet_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    remove_like(db=db, tweet_id=tweet_id, user=user)
    return {"result": True}


@router.get("", response_model=TweetFeedResponse)
def get_tweets(
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):
    tweets = get_feed(db=db, user=user)

    return TweetFeedResponse(
        tweets=[
            TweetOut(
                id=t.id,
                content=t.content,
                attachments=[
                    f"http://localhost:8000{m.file_url}"
                    for m in t.media
                ],
                author=TweetAuthor(id=t.author.id, name=t.author.name),
                likes=[TweetLikeUser(user_id=u.id, name=u.name) for u in t.likes],
                )
                for t in tweets
            ]
        )


@router.get(
    "/feed",
    response_model=TweetFeedResponse,
)
def feed(
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    tweets = get_feed(db, user)

    return TweetFeedResponse(
        tweets=[
            TweetOut(
                id=t.id,
                content=t.content,
                attachments=[
                    f"http://localhost:8000{m.file_url}"
                    for m in t.media
                ],  
                author=TweetAuthor(id=t.author.id, name=t.author.name),
                likes=[TweetLikeUser(user_id=u.id, name=u.name) for u in t.likes],
            )
            for t in tweets
        ]
    )

