from __future__ import annotations

from flask import Blueprint
from flask_jwt_extended import jwt_required

from app.api.controllers.item_controller import create_item, delete_item, list_items, update_item
from app.core.security import require_permissions


bp = Blueprint("items", __name__, url_prefix="/items")


@bp.post("")
@jwt_required()
@require_permissions(["items:write"])
def create_item_route():
    return create_item()


@bp.get("")
@jwt_required()
@require_permissions(["items:read"])
def list_items_route():
    return list_items()


@bp.delete("/<int:item_id>")
@jwt_required()
@require_permissions(["items:write"])
def delete_item_route(item_id: int):
    return delete_item(item_id)


@bp.patch("/<int:item_id>")
@jwt_required()
@require_permissions(["items:write"])
def update_item_route(item_id: int):
    return update_item(item_id)
