import uuid

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.models.user import User
from app.models.tweet import Tweet
from app.models.follow import Follow
from app.services.tweets import create_tweet, delete_tweet

client = TestClient(app)


@pytest.fixture
def test_db_session():
    from app.db.session import SessionLocal
    db = SessionLocal()
    try:
        yield db
    finally:
        db.rollback()
        db.close()


def test_create_tweet(test_db_session):
    s = uuid.uuid4().hex[:8]
    user = User(name=f"user_{s}", api_key=f"user-{s}")
    test_db_session.add(user)
    test_db_session.commit()
    test_db_session.refresh(user)

    tweet = create_tweet(author=user, content="Hello World", db=test_db_session)

    assert tweet.content == "Hello World"
    assert tweet.author_id == user.id


def test_post_tweet_api(test_db_session):
    s = uuid.uuid4().hex[:8]
    user = User(name=f"tweet_author_{s}", api_key=f"tweet-author-{s}")
    test_db_session.add(user)
    test_db_session.commit()
    test_db_session.refresh(user)

    response = client.post(
        "/api/tweets",
        json={"tweet_data": "My first tweet"},
        headers={"api-key": user.api_key},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["result"] is True
    assert "tweet_id" in data


def test_delete_tweet_api(test_db_session):
    s = uuid.uuid4().hex[:8]
    user = User(name=f"delete_author_{s}", api_key=f"delete-author-{s}")
    test_db_session.add(user)
    test_db_session.commit()
    test_db_session.refresh(user)
    tweet = create_tweet(author=user, content="To delete", db=test_db_session)

    response = client.delete(
        f"/api/tweets/{tweet.id}",
        headers={"api-key": user.api_key},
    )
    assert response.status_code == 200
    assert response.json()["result"] is True


def test_delete_tweet_forbidden(test_db_session):
    s = uuid.uuid4().hex[:8]
    owner = User(name=f"owner_{s}", api_key=f"owner-{s}")
    other = User(name=f"other_{s}", api_key=f"other-{s}")
    test_db_session.add_all([owner, other])
    test_db_session.commit()
    test_db_session.refresh(owner)
    test_db_session.refresh(other)
    tweet = create_tweet(author=owner, content="Owner tweet", db=test_db_session)

    response = client.delete(
        f"/api/tweets/{tweet.id}",
        headers={"api-key": other.api_key},
    )
    assert response.status_code == 403


def test_get_feed_api(test_db_session):
    s = uuid.uuid4().hex[:8]
    user = User(name=f"feed_user_{s}", api_key=f"feed-user-{s}")
    author = User(name=f"feed_author_{s}", api_key=f"feed-author-{s}")
    test_db_session.add_all([user, author])
    test_db_session.commit()
    test_db_session.refresh(user)
    test_db_session.refresh(author)

    follow = Follow(follower_id=user.id, following_id=author.id)
    test_db_session.add(follow)
    tweet = create_tweet(author=author, content="Feed tweet", db=test_db_session)
    test_db_session.commit()

    response = client.get("/api/tweets", headers={"api-key": user.api_key})
    assert response.status_code == 200
    data = response.json()
    assert "tweets" in data
