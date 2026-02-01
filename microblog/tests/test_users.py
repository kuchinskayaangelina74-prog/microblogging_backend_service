import uuid

import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.models.user import User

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


def test_create_user_in_db(test_db_session):
    suffix = uuid.uuid4().hex[:8]
    user = User(name=f"Alice_{suffix}", api_key=f"alice-{suffix}")
    test_db_session.add(user)
    test_db_session.commit()
    test_db_session.refresh(user)

    assert user.id is not None
    assert user.name.startswith("Alice_")


def test_get_own_profile(test_db_session):
    suffix = uuid.uuid4().hex[:8]
    user = User(name=f"Bob_{suffix}", api_key=f"bob-{suffix}")
    test_db_session.add(user)
    test_db_session.commit()
    test_db_session.refresh(user)

    response = client.get("/api/users/me", headers={"api-key": user.api_key})
    assert response.status_code == 200
    data = response.json()
    assert data["result"] is True
    assert data["user"]["name"].startswith("Bob_")


def test_follow_user(test_db_session):
    suffix = uuid.uuid4().hex[:8]
    user1 = User(name=f"Charlie_{suffix}", api_key=f"charlie-{suffix}")
    user2 = User(name=f"Dana_{suffix}", api_key=f"dana-{suffix}")
    test_db_session.add_all([user1, user2])
    test_db_session.commit()
    test_db_session.refresh(user1)
    test_db_session.refresh(user2)

    response = client.post(f"/api/users/{user2.id}/follow", headers={"api-key": user1.api_key})
    assert response.status_code == 200
    assert response.json()["result"] is True

    response = client.delete(f"/api/users/{user2.id}/follow", headers={"api-key": user1.api_key})
    assert response.status_code == 200
    assert response.json()["result"] is True


def test_follow_and_unfollow_user(test_db_session):
    suffix = uuid.uuid4().hex[:8]
    user1 = User(name=f"Charlie_{suffix}", api_key=f"charlie-{suffix}")
    user2 = User(name=f"Dana_{suffix}", api_key=f"dana-{suffix}")
    test_db_session.add_all([user1, user2])
    test_db_session.commit()
    test_db_session.refresh(user1)
    test_db_session.refresh(user2)

    response = client.post(f"/api/users/{user2.id}/follow", headers={"api-key": user1.api_key})
    assert response.status_code == 200
    assert response.json()["result"] is True

    response = client.get(f"/api/users/{user1.id}", headers={"api-key": user1.api_key})
    data = response.json()
    following_ids = [u["id"] for u in data["user"]["following"]]
    assert user2.id in following_ids

    response = client.delete(f"/api/users/{user2.id}/follow", headers={"api-key": user1.api_key})
    assert response.status_code == 200
    assert response.json()["result"] is True

    response = client.get(f"/api/users/{user1.id}", headers={"api-key": user1.api_key})
    data = response.json()
    following_ids = [u["id"] for u in data["user"]["following"]]
    assert user2.id not in following_ids


def test_create_user_endpoint():
    name = f"NewUser_{uuid.uuid4().hex[:8]}"
    response = client.post(
        "/api/users",
        json={"name": name},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["result"] is True
    assert data["user"]["name"] == name
    assert "api_key" in data["user"]


def test_get_user_by_id(test_db_session):
    suffix = uuid.uuid4().hex[:8]
    user = User(name=f"ProfileUser_{suffix}", api_key=f"profile-{suffix}")
    test_db_session.add(user)
    test_db_session.commit()
    test_db_session.refresh(user)

    response = client.get(f"/api/users/{user.id}", headers={"api-key": user.api_key})
    assert response.status_code == 200
    assert response.json()["user"]["name"].startswith("ProfileUser_")


def test_unauthorized_no_api_key():
    response = client.get("/api/users/me")
    assert response.status_code == 422  


def test_unauthorized_invalid_api_key():
    response = client.get("/api/users/me", headers={"api-key": "invalid-key"})
    assert response.status_code == 401


def test_follow_self(test_db_session):
    suffix = uuid.uuid4().hex[:8]
    user = User(name=f"SelfUser_{suffix}", api_key=f"self-{suffix}")
    test_db_session.add(user)
    test_db_session.commit()
    test_db_session.refresh(user)

    response = client.post(
        f"/api/users/{user.id}/follow",
        headers={"api-key": user.api_key},
    )
    assert response.status_code == 400


def test_get_user_not_found(test_db_session):
    suffix = uuid.uuid4().hex[:8]
    user = User(name=f"AuthUser_{suffix}", api_key=f"auth-{suffix}")
    test_db_session.add(user)
    test_db_session.commit()
    test_db_session.refresh(user)

    response = client.get(
        "/api/users/99999",
        headers={"api-key": user.api_key},
    )
    assert response.status_code == 404
