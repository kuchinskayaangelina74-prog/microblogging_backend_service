import uuid

import pytest
from fastapi import HTTPException

from app.models.user import User
from app.models.follow import Follow
from app.services.users import get_user_profile, create_user
from app.services.follow import follow_user, unfollow_user
from app.services.tweets import create_tweet, delete_tweet
from app.services.likes import add_like, remove_like
from app.services.feed import get_feed


@pytest.fixture
def test_db_session():
    from app.db.session import SessionLocal
    db = SessionLocal()
    try:
        yield db
    finally:
        db.rollback()
        db.close()


def test_get_user_profile_not_found(test_db_session):
    with pytest.raises(HTTPException) as exc_info:
        get_user_profile(test_db_session, 99999)
    assert exc_info.value.status_code == 404


def test_create_user_duplicate(test_db_session):
    s = uuid.uuid4().hex[:8]
    user = User(name=f"DuplicateUser_{s}", api_key=f"dup-{s}")
    test_db_session.add(user)
    test_db_session.commit()

    with pytest.raises(HTTPException) as exc_info:
        create_user(test_db_session, user.name)
    assert exc_info.value.status_code == 400


def test_follow_self_raises(test_db_session):
    s = uuid.uuid4().hex[:8]
    user = User(name=f"SelfFollow_{s}", api_key=f"self-follow-{s}")
    test_db_session.add(user)
    test_db_session.commit()
    test_db_session.refresh(user)

    with pytest.raises(HTTPException) as exc_info:
        follow_user(db=test_db_session, user=user, target_user_id=user.id)
    assert exc_info.value.status_code == 400


def test_follow_nonexistent_user(test_db_session):
    s = uuid.uuid4().hex[:8]
    user = User(name=f"Follower_{s}", api_key=f"follower-{s}")
    test_db_session.add(user)
    test_db_session.commit()
    test_db_session.refresh(user)

    with pytest.raises(HTTPException) as exc_info:
        follow_user(db=test_db_session, user=user, target_user_id=99999)
    assert exc_info.value.status_code == 404


def test_delete_tweet_not_found(test_db_session):
    s = uuid.uuid4().hex[:8]
    user = User(name=f"Deleter_{s}", api_key=f"deleter-{s}")
    test_db_session.add(user)
    test_db_session.commit()
    test_db_session.refresh(user)

    with pytest.raises(HTTPException) as exc_info:
        delete_tweet(db=test_db_session, tweet_id=99999, user=user)
    assert exc_info.value.status_code == 404


def test_delete_tweet_forbidden(test_db_session):
    s = uuid.uuid4().hex[:8]
    owner = User(name=f"Owner_{s}", api_key=f"owner-{s}")
    other = User(name=f"Other_{s}", api_key=f"other-{s}")
    test_db_session.add_all([owner, other])
    test_db_session.commit()
    test_db_session.refresh(owner)
    test_db_session.refresh(other)
    tweet = create_tweet(author=owner, content="Content", db=test_db_session)

    with pytest.raises(HTTPException) as exc_info:
        delete_tweet(db=test_db_session, tweet_id=tweet.id, user=other)
    assert exc_info.value.status_code == 403


def test_add_like_tweet_not_found(test_db_session):
    s = uuid.uuid4().hex[:8]
    user = User(name=f"Liker_{s}", api_key=f"liker-{s}")
    test_db_session.add(user)
    test_db_session.commit()
    test_db_session.refresh(user)

    with pytest.raises(HTTPException) as exc_info:
        add_like(db=test_db_session, tweet_id=99999, user=user)
    assert exc_info.value.status_code == 404


def test_get_feed_returns_following_tweets(test_db_session):
    s = uuid.uuid4().hex[:8]
    user = User(name=f"FeedUser_{s}", api_key=f"feed-user-{s}")
    author = User(name=f"FeedAuthor_{s}", api_key=f"feed-author-{s}")
    test_db_session.add_all([user, author])
    test_db_session.commit()
    test_db_session.refresh(user)
    test_db_session.refresh(author)

    follow = Follow(follower_id=user.id, following_id=author.id)
    test_db_session.add(follow)
    tweet = create_tweet(author=author, content="Feed content", db=test_db_session)
    test_db_session.commit()

    tweets = get_feed(db=test_db_session, user=user)
    assert len(tweets) == 1
    assert tweets[0].content == "Feed content"
