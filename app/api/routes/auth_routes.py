from __future__ import annotations

from flask import Blueprint
from flask_jwt_extended import jwt_required

from app.api.controllers.auth_controller import login
from app.core.security import get_permissions_for_roles
from app.extensions import limiter


bp = Blueprint("auth", __name__, url_prefix="/auth")


@bp.post("/login")
@limiter.limit("20/minute")
def login_route():
    return login()


@bp.post("/refresh")
@jwt_required(refresh=True)
def refresh_route():
    from flask_jwt_extended import get_jwt_identity

    from app.api.controllers.base import success_response
    from app.infra.auth import generate_tokens, revoke_current_token
    from app.repositories.user_repository import UserRepository

    identity = get_jwt_identity()
    user = UserRepository().get_by_id(int(identity))
    roles = [user.role] if user else []
    permissions = get_permissions_for_roles(roles)
    revoke_current_token()
    tokens = generate_tokens(identity=identity, roles=roles, permissions=permissions)
    return success_response(data=tokens)


@bp.post("/logout")
@jwt_required()
def logout_route():
    from app.api.controllers.base import success_response
    from app.infra.auth import revoke_current_token

    revoke_current_token()
    return success_response(message="logged out")
