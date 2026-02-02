from __future__ import annotations

from app.repositories.user_repository import UserRepository
from app.services.user_service import UserService


def test_refresh_and_logout(client):
    service = UserService(UserRepository())
    service.create_user(email="admin2@example.com", password="strongpass", role="admin")

    login_resp = client.post(
        "/api/v1/auth/login",
        json={"email": "admin2@example.com", "password": "strongpass"},
    )
    assert login_resp.status_code == 200
    refresh_token = login_resp.get_json()["data"]["refresh_token"]

    refresh_resp = client.post(
        "/api/v1/auth/refresh",
        headers={"Authorization": f"Bearer {refresh_token}"},
    )
    assert refresh_resp.status_code == 200

    access_token = refresh_resp.get_json()["data"]["access_token"]
    logout_resp = client.post(
        "/api/v1/auth/logout",
        headers={"Authorization": f"Bearer {access_token}"},
    )
    assert logout_resp.status_code == 200
