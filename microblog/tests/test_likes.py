import uuid

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.models.like import Like
from app.models.user import User
from app.services.tweets import create_tweet
from app.services.likes import add_like, remove_like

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


def test_add_like(test_db_session):
    s = uuid.uuid4().hex[:8]
    user = User(name=f"liker_{s}", api_key=f"liker-{s}")
    author = User(name=f"author_{s}", api_key=f"author-{s}")
    test_db_session.add_all([user, author])
    test_db_session.commit()
    test_db_session.refresh(user)
    test_db_session.refresh(author)
    tweet = create_tweet(author=author, content="Liked tweet", db=test_db_session)

    add_like(db=test_db_session, tweet_id=tweet.id, user=user)
    like = (
        test_db_session.query(Like)
        .filter(Like.tweet_id == tweet.id, Like.user_id == user.id)
        .first()
    )
    assert like is not None


def test_remove_like(test_db_session):
    s = uuid.uuid4().hex[:8]
    user = User(name=f"unliker_{s}", api_key=f"unliker-{s}")
    author = User(name=f"author2_{s}", api_key=f"author2-{s}")
    test_db_session.add_all([user, author])
    test_db_session.commit()
    test_db_session.refresh(user)
    test_db_session.refresh(author)
    tweet = create_tweet(author=author, content="Tweet to unlike", db=test_db_session)
    add_like(db=test_db_session, tweet_id=tweet.id, user=user)

    remove_like(db=test_db_session, tweet_id=tweet.id, user=user)
    like = (
        test_db_session.query(Like)
        .filter(Like.tweet_id == tweet.id, Like.user_id == user.id)
        .first()
    )
    assert like is None


def test_like_tweet_api(test_db_session):
    s = uuid.uuid4().hex[:8]
    user = User(name=f"api_liker_{s}", api_key=f"api-liker-{s}")
    author = User(name=f"api_author_{s}", api_key=f"api-author-{s}")
    test_db_session.add_all([user, author])
    test_db_session.commit()
    test_db_session.refresh(user)
    test_db_session.refresh(author)
    tweet = create_tweet(author=author, content="Tweet for like", db=test_db_session)

    response = client.post(
        f"/api/tweets/{tweet.id}/likes",
        headers={"api-key": user.api_key},
    )
    assert response.status_code == 200
    assert response.json()["result"] is True


def test_unlike_tweet_api(test_db_session):
    s = uuid.uuid4().hex[:8]
    user = User(name=f"api_unliker_{s}", api_key=f"api-unliker-{s}")
    author = User(name=f"api_author2_{s}", api_key=f"api-author2-{s}")
    test_db_session.add_all([user, author])
    test_db_session.commit()
    test_db_session.refresh(user)
    test_db_session.refresh(author)
    tweet = create_tweet(author=author, content="Tweet for unlike", db=test_db_session)
    add_like(db=test_db_session, tweet_id=tweet.id, user=user)
    test_db_session.commit()

    response = client.delete(
        f"/api/tweets/{tweet.id}/likes",
        headers={"api-key": user.api_key},
    )
    assert response.status_code == 200
    assert response.json()["result"] is True


def test_like_nonexistent_tweet(test_db_session):
    s = uuid.uuid4().hex[:8]
    user = User(name=f"nonexistent_liker_{s}", api_key=f"nonexistent-liker-{s}")
    test_db_session.add(user)
    test_db_session.commit()
    test_db_session.refresh(user)

    response = client.post(
        "/api/tweets/99999/likes",
        headers={"api-key": user.api_key},
    )
    assert response.status_code == 404
