from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_home_returns_success():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "SRE Monitoring Demo is running!"
    }


def test_slow_endpoint_returns_success():
    response = client.get("/slow")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Slow request completed"
    }


def test_error_endpoint_returns_500():
    response = client.get("/error")

    assert response.status_code == 500
    assert response.text == "Simulated server error"


def test_metrics_endpoint_returns_metrics():
    response = client.get("/metrics")

    assert response.status_code == 200
    assert "app_requests_total" in response.text
    assert "app_request_latency_seconds" in response.text


def test_unknown_endpoint_returns_404():
    response = client.get("/does-not-exist")

    assert response.status_code == 404
