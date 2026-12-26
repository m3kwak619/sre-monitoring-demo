import logging

from fastapi.testclient import TestClient

from main import app


def test_successful_request_is_logged(caplog):
    client = TestClient(app)

    with caplog.at_level(logging.INFO, logger="sre-monitoring"):
        response = client.get("/")

    assert response.status_code == 200
    assert "GET / | status=200" in caplog.text


def test_exception_is_logged(caplog):
    client = TestClient(app, raise_server_exceptions=False)

    with caplog.at_level(logging.ERROR, logger="sre-monitoring"):
        response = client.get("/exception")

    assert response.status_code == 500
    assert "Unhandled exception during GET /exception" in caplog.text
    assert "ZeroDivisionError: division by zero" in caplog.text
    assert "Traceback (most recent call last)" in caplog.text