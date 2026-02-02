from __future__ import annotations

from pydantic import BaseModel, Field


class ItemCreateSchema(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    description: str | None = Field(default=None, max_length=500)


class ItemResponseSchema(BaseModel):
    id: int
    name: str
    description: str | None
    owner_id: int
