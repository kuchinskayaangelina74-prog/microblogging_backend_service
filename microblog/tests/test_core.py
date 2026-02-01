from fastapi import HTTPException
from fastapi.testclient import TestClient

from app.main import app
from app.core.exceptions import http_exception_handler

client = TestClient(app)


def test_http_exception_handler_dict_detail():
    exc = HTTPException(
        status_code=404,
        detail={
            "result": False,
            "error_type": "NotFound",
            "error_message": "Not found",
        },
    )
    response = http_exception_handler(None, exc)
    assert response.status_code == 404
    content = response.body.decode()
    assert "NotFound" in content
    assert "Not found" in content


def test_unauthorized_returns_dict_format():
    response = client.get("/api/users/me", headers={"api-key": "invalid"})
    assert response.status_code == 401
    data = response.json()
    assert data["result"] is False
    assert "error_type" in data
    assert "error_message" in data
