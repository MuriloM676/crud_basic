from __future__ import annotations

from pydantic import BaseModel, EmailStr, Field


class UserCreateSchema(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)
    role: str = "user"


class UserResponseSchema(BaseModel):
    id: int
    email: EmailStr
    role: str
    is_active: bool


class LoginSchema(BaseModel):
    email: EmailStr
    password: str


class ChangePasswordSchema(BaseModel):
    current_password: str
    new_password: str = Field(min_length=8)
