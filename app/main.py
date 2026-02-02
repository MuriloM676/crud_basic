from __future__ import annotations

from datetime import timedelta
from uuid import uuid4

from flask import Flask, jsonify, g, request
from flask_cors import CORS

from app.api.routes import auth_routes, health_routes, item_routes, openapi_routes, user_routes
from app.core.config import get_settings
from app.core.exceptions import AppError
from app.core.logging import configure_logging
from app.extensions import db, init_extensions, jwt
from app.infra.cache import cache
from app.repositories.token_repository import TokenRepository


def create_app() -> Flask:
    settings = get_settings()

    app = Flask(__name__)
    app.config["SECRET_KEY"] = settings.SECRET_KEY
    app.config["JWT_SECRET_KEY"] = settings.JWT_SECRET_KEY
    app.config["SQLALCHEMY_DATABASE_URI"] = (
        settings.TEST_DATABASE_URL if settings.FLASK_ENV == "testing" else settings.DATABASE_URL
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["RATELIMIT_DEFAULT"] = settings.RATE_LIMIT
    app.config["RATELIMIT_STORAGE_URI"] = "memory://"
    app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(minutes=settings.JWT_ACCESS_TOKEN_EXPIRES_MINUTES)
    app.config["JWT_REFRESH_TOKEN_EXPIRES"] = timedelta(days=settings.JWT_REFRESH_TOKEN_EXPIRES_DAYS)

    CORS(app, origins=[origin.strip() for origin in settings.CORS_ORIGINS.split(",")])

    configure_logging(settings.LOG_LEVEL)
    init_extensions(app)
    cache.init_app(app)

    if settings.FLASK_ENV == "development":
        with app.app_context():
            db.create_all()

    app.register_blueprint(health_routes.bp)
    app.register_blueprint(openapi_routes.bp)

    api_v1 = "/api/v1"
    app.register_blueprint(auth_routes.bp, url_prefix=api_v1 + auth_routes.bp.url_prefix)
    app.register_blueprint(user_routes.bp, url_prefix=api_v1 + user_routes.bp.url_prefix)
    app.register_blueprint(item_routes.bp, url_prefix=api_v1 + item_routes.bp.url_prefix)

    @app.before_request
    def set_request_id():
        g.request_id = request.headers.get("X-Request-Id", str(uuid4()))

    @app.after_request
    def add_request_id(response):
        response.headers["X-Request-Id"] = g.get("request_id", "")
        return response

    @app.before_request
    def attach_request_id_to_logger():
        request.environ["request_id"] = g.get("request_id")

    @jwt.token_in_blocklist_loader
    def check_if_token_revoked(_jwt_header, jwt_payload):
        return TokenRepository().is_blocklisted(jwt_payload["jti"])

    @app.errorhandler(AppError)
    def handle_app_error(error: AppError):
        return jsonify({"status": "error", "message": str(error), "details": error.details}), error.status_code

    @app.errorhandler(404)
    def handle_404(_):
        return jsonify({"status": "error", "message": "not found"}), 404

    return app


app = create_app()
