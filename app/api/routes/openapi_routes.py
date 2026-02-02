from __future__ import annotations

from flask import Blueprint, jsonify


bp = Blueprint("openapi", __name__, url_prefix="")


@bp.get("/api/v1/openapi.json")
def openapi():
    spec = {
        "openapi": "3.0.0",
        "info": {"title": "Internal Management API", "version": "1.0.0"},
        "paths": {
            "/api/v1/auth/login": {"post": {"summary": "Login"}},
            "/api/v1/auth/refresh": {"post": {"summary": "Refresh token"}},
            "/api/v1/auth/logout": {"post": {"summary": "Logout"}},
            "/api/v1/users": {"post": {"summary": "Create user"}},
            "/api/v1/users/me": {"get": {"summary": "Get my profile"}},
            "/api/v1/users/me/change-password": {"post": {"summary": "Change my password"}},
            "/api/v1/items": {"get": {"summary": "List items"}},
            "/api/v1/items/{id}": {"patch": {"summary": "Update item"}},
        },
    }
    return jsonify(spec)
