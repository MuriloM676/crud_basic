from __future__ import annotations

from flask import request
from pydantic import ValidationError

from app.api.controllers.base import success_response
from app.api.schemas.user_schema import LoginSchema
from app.core.exceptions import ValidationError as AppValidationError
from app.repositories.user_repository import UserRepository
from app.services.auth_service import AuthService


auth_service = AuthService(UserRepository())


def login():
    try:
        payload = LoginSchema(**request.get_json())
    except ValidationError as exc:
        raise AppValidationError(details=exc.errors())

    tokens = auth_service.authenticate(email=payload.email, password=payload.password)
    return success_response(data=tokens)
