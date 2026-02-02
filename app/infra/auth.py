from __future__ import annotations

from flask_jwt_extended import create_access_token, create_refresh_token


def generate_tokens(identity: str, roles: list[str]) -> dict:
    access_token = create_access_token(identity=identity, additional_claims={"roles": roles})
    refresh_token = create_refresh_token(identity=identity)
    return {"access_token": access_token, "refresh_token": refresh_token}
