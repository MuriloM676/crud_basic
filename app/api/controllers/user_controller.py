from __future__ import annotations

from flask import request
from pydantic import ValidationError

from app.api.controllers.base import error_response, success_response
from app.api.schemas.admin_schema import ResetPasswordSchema, UserStatusSchema
from app.api.schemas.user_schema import ChangePasswordSchema, UserCreateSchema, UserResponseSchema
from app.core.exceptions import ValidationError as AppValidationError
from app.core.security import verify_password
from app.repositories.user_repository import UserRepository
from app.services.user_service import UserService


user_service = UserService(UserRepository())


def create_user():
    try:
        payload = UserCreateSchema(**request.get_json())
    except ValidationError as exc:
        raise AppValidationError(details=exc.errors())

    user = user_service.create_user(email=payload.email, password=payload.password, role=payload.role)
    data = UserResponseSchema(
        id=user.id, email=user.email, role=user.role, is_active=user.is_active
    ).model_dump()
    return success_response(data=data, status=201)


def list_users():
    users = user_service.list_users()
    data = [
        UserResponseSchema(
            id=user.id, email=user.email, role=user.role, is_active=user.is_active
        ).model_dump()
        for user in users
    ]
    return success_response(data=data)


def update_user_status(user_id: int):
    try:
        payload = UserStatusSchema(**request.get_json())
    except ValidationError as exc:
        raise AppValidationError(details=exc.errors())

    user = user_service.update_status(user_id=user_id, is_active=payload.is_active)
    data = UserResponseSchema(
        id=user.id, email=user.email, role=user.role, is_active=user.is_active
    ).model_dump()
    return success_response(data=data)


def reset_user_password(user_id: int):
    try:
        payload = ResetPasswordSchema(**request.get_json())
    except ValidationError as exc:
        raise AppValidationError(details=exc.errors())

    user_service.reset_password(user_id=user_id, new_password=payload.password)
    return success_response(message="password updated")


def get_me(user_id: int):
    user = user_service.get_user(user_id)
    data = UserResponseSchema(
        id=user.id, email=user.email, role=user.role, is_active=user.is_active
    ).model_dump()
    return success_response(data=data)


def change_my_password(user_id: int):
    try:
        payload = ChangePasswordSchema(**request.get_json())
    except ValidationError as exc:
        raise AppValidationError(details=exc.errors())

    user = user_service.get_user(user_id)
    if not verify_password(payload.current_password, user.password_hash):
        raise AppValidationError(message="Invalid current password")
    user_service.reset_password(user_id=user_id, new_password=payload.new_password)
    return success_response(message="password updated")
