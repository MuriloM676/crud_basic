from __future__ import annotations

from app.core.exceptions import NotFoundError, UnauthorizedError
from app.domain.models.item import Item
from app.repositories.item_repository import ItemRepository


class ItemService:
    def __init__(self, item_repo: ItemRepository):
        self.item_repo = item_repo

    def create_item(self, owner_id: int, name: str, description: str | None = None) -> Item:
        item = Item(owner_id=owner_id, name=name, description=description)
        return self.item_repo.add(item)

    def list_items(self, owner_id: int) -> list[Item]:
        return list(self.item_repo.list_by_owner(owner_id))

    def delete_item(self, item_id: int) -> None:
        item = self.item_repo.get_by_id(item_id)
        if not item:
            raise NotFoundError("Item not found")
        self.item_repo.delete(item)

    def update_item(self, owner_id: int, item_id: int, name: str | None, description: str | None) -> Item:
        item = self.item_repo.get_by_id(item_id)
        if not item:
            raise NotFoundError("Item not found")
        if item.owner_id != owner_id:
            raise UnauthorizedError("Not allowed")
        if name is not None:
            item.name = name
        if description is not None:
            item.description = description
        return self.item_repo.update(item)
