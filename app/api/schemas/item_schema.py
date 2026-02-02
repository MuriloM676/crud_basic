from __future__ import annotations

from pydantic import BaseModel, Field, model_validator


class ItemCreateSchema(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    description: str | None = Field(default=None, max_length=500)


class ItemResponseSchema(BaseModel):
    id: int
    name: str
    description: str | None
    owner_id: int


class ItemUpdateSchema(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=120)
    description: str | None = Field(default=None, max_length=500)

    @model_validator(mode="after")
    def validate_at_least_one_field(self):
        if self.name is None and self.description is None:
            raise ValueError("At least one field must be provided")
        return self
