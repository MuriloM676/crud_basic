from __future__ import annotations

from flask import Blueprint
from flask_jwt_extended import jwt_required

from app.api.controllers.user_controller import create_user, list_users
from app.core.security import require_roles
from app.extensions import limiter


bp = Blueprint("users", __name__, url_prefix="/users")


@bp.post("")
@limiter.limit("10/minute")
def create_user_route():
    return create_user()


@bp.get("")
@jwt_required()
@require_roles(["admin"])
def list_users_route():
    return list_users()
