from __future__ import annotations

import os

import pytest

from app.extensions import db
from app.main import create_app


@pytest.fixture(scope="session")
def app():
    os.environ["FLASK_ENV"] = "testing"
    os.environ["TEST_DATABASE_URL"] = "sqlite+pysqlite:///:memory:"
    app = create_app()
    with app.app_context():
        db.create_all()
        yield app
        db.drop_all()


@pytest.fixture()
def client(app):
    return app.test_client()
