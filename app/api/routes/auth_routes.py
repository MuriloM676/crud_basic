from __future__ import annotations

from flask import Blueprint
from flask_jwt_extended import jwt_required

from app.api.controllers.auth_controller import login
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
    from app.infra.auth import generate_tokens
    from app.repositories.user_repository import UserRepository

    identity = get_jwt_identity()
    user = UserRepository().get_by_id(int(identity))
    roles = [user.role] if user else []
    tokens = generate_tokens(identity=identity, roles=roles)
    return success_response(data=tokens)
