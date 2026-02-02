from __future__ import annotations

from flask_jwt_extended import create_access_token, create_refresh_token, get_jwt

from app.repositories.token_repository import TokenRepository


def generate_tokens(identity: str, roles: list[str], permissions: list[str]) -> dict:
    access_token = create_access_token(
        identity=identity, additional_claims={"roles": roles, "permissions": permissions}
    )
    refresh_token = create_refresh_token(identity=identity)
    return {"access_token": access_token, "refresh_token": refresh_token}


def revoke_current_token() -> None:
    jwt_payload = get_jwt()
    TokenRepository().add(jwt_payload["jti"], jwt_payload["type"])
