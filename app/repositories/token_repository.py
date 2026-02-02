from __future__ import annotations

from app.domain.models.token_blocklist import TokenBlocklist
from app.extensions import db


class TokenRepository:
    def is_blocklisted(self, jti: str) -> bool:
        return TokenBlocklist.query.filter_by(jti=jti).first() is not None

    def add(self, jti: str, token_type: str) -> None:
        db.session.add(TokenBlocklist(jti=jti, token_type=token_type))
        db.session.commit()
