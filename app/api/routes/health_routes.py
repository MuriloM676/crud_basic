from __future__ import annotations

from flask import Blueprint

from app.api.controllers.base import success_response


bp = Blueprint("health", __name__, url_prefix="")


@bp.get("/health")
def health_check():
    return success_response(data={"status": "ok"})
