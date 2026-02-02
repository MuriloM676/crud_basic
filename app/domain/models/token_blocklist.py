from __future__ import annotations

from app.extensions import db
from app.infra.database import TimestampMixin


class TokenBlocklist(db.Model, TimestampMixin):
    __tablename__ = "token_blocklist"

    id = db.Column(db.Integer, primary_key=True)
    jti = db.Column(db.String(64), unique=True, nullable=False, index=True)
    token_type = db.Column(db.String(20), nullable=False)
