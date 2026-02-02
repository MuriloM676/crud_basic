from __future__ import annotations

from functools import wraps
from typing import Iterable

from flask import jsonify
from flask_jwt_extended import get_jwt
from passlib.context import CryptContext


pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")

ROLE_PERMISSIONS: dict[str, set[str]] = {
    "admin": {"users:read", "users:write", "items:read", "items:write"},
    "user": {"items:read", "items:write"},
}


def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(password: str, password_hash: str) -> bool:
    return pwd_context.verify(password, password_hash)


def get_permissions_for_roles(roles: Iterable[str]) -> list[str]:
    permissions: set[str] = set()
    for role in roles:
        permissions.update(ROLE_PERMISSIONS.get(role, set()))
    return sorted(permissions)


def require_roles(roles: Iterable[str]):
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            claims = get_jwt()
            user_roles = set(claims.get("roles", []))
            if not user_roles.intersection(set(roles)):
                return jsonify({"error": "forbidden", "message": "Insufficient role"}), 403
            return fn(*args, **kwargs)

        return wrapper

    return decorator


def require_permissions(permissions: Iterable[str]):
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            claims = get_jwt()
            user_permissions = set(claims.get("permissions", []))
            if not user_permissions.issuperset(set(permissions)):
                return jsonify({"error": "forbidden", "message": "Insufficient permission"}), 403
            return fn(*args, **kwargs)

        return wrapper

    return decorator
