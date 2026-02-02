from __future__ import annotations

from typing import Iterable

from app.domain.models.item import Item
from app.extensions import db


class ItemRepository:
    def get_by_id(self, item_id: int) -> Item | None:
        return db.session.get(Item, item_id)

    def list_by_owner(self, owner_id: int) -> Iterable[Item]:
        return Item.query.filter_by(owner_id=owner_id).order_by(Item.id.asc()).all()

    def add(self, item: Item) -> Item:
        db.session.add(item)
        db.session.commit()
        return item

    def delete(self, item: Item) -> None:
        db.session.delete(item)
        db.session.commit()

    def update(self, item: Item) -> Item:
        db.session.add(item)
        db.session.commit()
        return item
