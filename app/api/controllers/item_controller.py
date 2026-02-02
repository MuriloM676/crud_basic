from __future__ import annotations

from flask import request
from flask_jwt_extended import get_jwt_identity
from pydantic import ValidationError

from app.api.controllers.base import success_response
from app.api.schemas.item_schema import ItemCreateSchema, ItemResponseSchema, ItemUpdateSchema
from app.core.exceptions import ValidationError as AppValidationError
from app.repositories.item_repository import ItemRepository
from app.services.item_service import ItemService


item_service = ItemService(ItemRepository())


def create_item():
    try:
        payload = ItemCreateSchema(**request.get_json())
    except ValidationError as exc:
        raise AppValidationError(details=exc.errors())

    owner_id = int(get_jwt_identity())
    item = item_service.create_item(owner_id=owner_id, name=payload.name, description=payload.description)
    data = ItemResponseSchema(
        id=item.id, name=item.name, description=item.description, owner_id=item.owner_id
    ).model_dump()
    return success_response(data=data, status=201)


def list_items():
    owner_id = int(get_jwt_identity())
    items = item_service.list_items(owner_id=owner_id)
    data = [
        ItemResponseSchema(
            id=item.id, name=item.name, description=item.description, owner_id=item.owner_id
        ).model_dump()
        for item in items
    ]
    return success_response(data=data)


def delete_item(item_id: int):
    item_service.delete_item(item_id)
    return success_response(message="deleted")


def update_item(item_id: int):
    try:
        payload = ItemUpdateSchema(**request.get_json())
    except ValidationError as exc:
        raise AppValidationError(details=exc.errors())

    owner_id = int(get_jwt_identity())
    item = item_service.update_item(
        owner_id=owner_id, item_id=item_id, name=payload.name, description=payload.description
    )
    data = ItemResponseSchema(
        id=item.id, name=item.name, description=item.description, owner_id=item.owner_id
    ).model_dump()
    return success_response(data=data)
