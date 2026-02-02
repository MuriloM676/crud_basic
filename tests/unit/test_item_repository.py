from __future__ import annotations

from app.domain.models.item import Item
from app.domain.models.user import User
from app.extensions import db
from app.repositories.item_repository import ItemRepository


def test_item_repository_crud(app):
    user = User(email="owner@example.com", password_hash="hash", role="user")
    db.session.add(user)
    db.session.commit()

    repo = ItemRepository()
    item = repo.add(Item(owner_id=user.id, name="Item", description=None))

    loaded = repo.get_by_id(item.id)
    assert loaded is not None
    assert loaded.name == "Item"
