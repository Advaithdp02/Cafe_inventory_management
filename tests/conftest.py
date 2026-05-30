import os
import pytest

os.environ["DB_USER"] = "postgres"

from app import create_app


@pytest.fixture
def app():
    app = create_app()
    app.config["TESTING"] = True

    yield app


@pytest.fixture
def client(app):
    return app.test_client()