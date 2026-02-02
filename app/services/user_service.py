from __future__ import annotations

from app.core.exceptions import ConflictError, NotFoundError
from app.core.security import hash_password
from app.domain.models.user import User
from app.repositories.user_repository import UserRepository


class UserService:
    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo

    def create_user(self, email: str, password: str, role: str = "user") -> User:
        if self.user_repo.get_by_email(email):
            raise ConflictError("Email already registered")
        user = User(email=email, password_hash=hash_password(password), role=role)
        return self.user_repo.add(user)

    def get_user(self, user_id: int) -> User:
        user = self.user_repo.get_by_id(user_id)
        if not user:
            raise NotFoundError("User not found")
        return user

    def list_users(self) -> list[User]:
        return list(self.user_repo.list())

    def update_status(self, user_id: int, is_active: bool) -> User:
        user = self.get_user(user_id)
        user.is_active = is_active
        return self.user_repo.update(user)

    def reset_password(self, user_id: int, new_password: str) -> None:
        user = self.get_user(user_id)
        user.password_hash = hash_password(new_password)
        self.user_repo.update(user)
