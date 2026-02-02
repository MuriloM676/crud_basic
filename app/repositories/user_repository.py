from __future__ import annotations

from typing import Iterable

from app.domain.models.user import User
from app.extensions import db


class UserRepository:
    def get_by_id(self, user_id: int) -> User | None:
        return db.session.get(User, user_id)

    def get_by_email(self, email: str) -> User | None:
        return User.query.filter_by(email=email).first()

    def list(self) -> Iterable[User]:
        return User.query.order_by(User.id.asc()).all()

    def add(self, user: User) -> User:
        db.session.add(user)
        db.session.commit()
        return user

    def update(self, user: User) -> User:
        db.session.add(user)
        db.session.commit()
        return user
