from __future__ import annotations

from app.core.exceptions import UnauthorizedError
from app.core.security import get_permissions_for_roles, verify_password
from app.infra.auth import generate_tokens
from app.repositories.user_repository import UserRepository


class AuthService:
    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo

    def authenticate(self, email: str, password: str) -> dict:
        user = self.user_repo.get_by_email(email)
        if not user or not user.is_active:
            raise UnauthorizedError("Invalid credentials")
        if not verify_password(password, user.password_hash):
            raise UnauthorizedError("Invalid credentials")
        permissions = get_permissions_for_roles([user.role])
        return generate_tokens(identity=str(user.id), roles=[user.role], permissions=permissions)
