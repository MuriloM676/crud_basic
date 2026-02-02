from __future__ import annotations

from pydantic import BaseModel, EmailStr, Field


class UserStatusSchema(BaseModel):
    is_active: bool


class ResetPasswordSchema(BaseModel):
    password: str = Field(min_length=8)


class CreateUserSchema(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)
    role: str = "user"
