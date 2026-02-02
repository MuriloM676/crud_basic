from __future__ import annotations

from flask import Blueprint
from flask_jwt_extended import jwt_required

from flask_jwt_extended import get_jwt_identity

from app.api.controllers.user_controller import (
    change_my_password,
    create_user,
    get_me,
    list_users,
    reset_user_password,
    update_user_status,
)
from app.core.security import require_permissions, require_roles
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


@bp.get("/me")
@jwt_required()
def me_route():
    user_id = int(get_jwt_identity())
    return get_me(user_id)


@bp.post("/me/change-password")
@jwt_required()
def change_password_route():
    user_id = int(get_jwt_identity())
    return change_my_password(user_id)


@bp.patch("/<int:user_id>/status")
@jwt_required()
@require_permissions(["users:write"])
def update_user_status_route(user_id: int):
    return update_user_status(user_id)


@bp.post("/<int:user_id>/reset-password")
@jwt_required()
@require_permissions(["users:write"])
def reset_user_password_route(user_id: int):
    return reset_user_password(user_id)
