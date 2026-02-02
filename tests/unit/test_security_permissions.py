from __future__ import annotations

from app.core.security import get_permissions_for_roles


def test_permissions_for_roles():
    perms = get_permissions_for_roles(["admin", "user"])
    assert "users:read" in perms
    assert "items:write" in perms
