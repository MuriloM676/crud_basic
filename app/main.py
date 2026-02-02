from __future__ import annotations

from flask import Flask, jsonify

from app.api.routes import auth_routes, health_routes, item_routes, openapi_routes, user_routes
from app.core.config import get_settings
from app.core.exceptions import AppError
from app.core.logging import configure_logging
from app.extensions import init_extensions
from app.infra.cache import cache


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

    configure_logging(settings.LOG_LEVEL)
    init_extensions(app)
    cache.init_app(app)

    app.register_blueprint(health_routes.bp)
    app.register_blueprint(openapi_routes.bp)

    api_v1 = "/api/v1"
    app.register_blueprint(auth_routes.bp, url_prefix=api_v1 + auth_routes.bp.url_prefix)
    app.register_blueprint(user_routes.bp, url_prefix=api_v1 + user_routes.bp.url_prefix)
    app.register_blueprint(item_routes.bp, url_prefix=api_v1 + item_routes.bp.url_prefix)

    @app.errorhandler(AppError)
    def handle_app_error(error: AppError):
        return jsonify({"status": "error", "message": str(error), "details": error.details}), error.status_code

    @app.errorhandler(404)
    def handle_404(_):
        return jsonify({"status": "error", "message": "not found"}), 404

    return app


app = create_app()
