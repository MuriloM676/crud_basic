from __future__ import annotations


class AppError(Exception):
    status_code = 400
    message = "Bad request"

    def __init__(self, message: str | None = None, details: dict | None = None):
        super().__init__(message or self.message)
        self.details = details or {}


class NotFoundError(AppError):
    status_code = 404
    message = "Resource not found"


class UnauthorizedError(AppError):
    status_code = 401
    message = "Unauthorized"


class ConflictError(AppError):
    status_code = 409
    message = "Conflict"


class ValidationError(AppError):
    status_code = 422
    message = "Validation error"
