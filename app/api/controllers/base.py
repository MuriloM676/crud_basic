from __future__ import annotations

from flask import jsonify


def success_response(data: dict | list | None = None, message: str = "ok", status: int = 200):
    payload = {"status": "success", "message": message, "data": data}
    return jsonify(payload), status


def error_response(message: str, status: int, details: dict | None = None):
    payload = {"status": "error", "message": message, "details": details or {}}
    return jsonify(payload), status
