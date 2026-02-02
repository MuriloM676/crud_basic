from __future__ import annotations

from app.repositories.user_repository import UserRepository
from app.services.user_service import UserService


def test_login_and_create_item(client, app):
    service = UserService(UserRepository())
    service.create_user(email="admin@example.com", password="strongpass", role="admin")

    resp = client.post("/api/v1/auth/login", json={"email": "admin@example.com", "password": "strongpass"})
    assert resp.status_code == 200
    access_token = resp.get_json()["data"]["access_token"]

    item_resp = client.post(
        "/api/v1/items",
        json={"name": "Item 1", "description": "Desc"},
        headers={"Authorization": f"Bearer {access_token}"},
    )
    assert item_resp.status_code == 201
