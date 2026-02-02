from __future__ import annotations

from app.repositories.user_repository import UserRepository
from app.services.user_service import UserService


def test_create_user(app):
    service = UserService(UserRepository())
    user = service.create_user(email="user@example.com", password="strongpass", role="user")
    assert user.id is not None
    assert user.email == "user@example.com"
