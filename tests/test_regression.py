import logging

from fastapi.testclient import TestClient
from prometheus_client.parser import text_string_to_metric_families

from main import app


client = TestClient(app, raise_server_exceptions=False)


def get_request_count(endpoint, status):
    metrics = client.get("/metrics").text

    for family in text_string_to_metric_families(metrics):
        for sample in family.samples:
            if (
                sample.name == "app_requests_total"
                and sample.labels.get("endpoint") == endpoint
                and sample.labels.get("status") == str(status)
                and sample.labels.get("method") == "GET"
            ):
                return sample.value

    return 0


def test_home_endpoint_regression():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "SRE Monitoring Demo is running!"
    }


def test_error_endpoint_regression():
    response = client.get("/error")

    assert response.status_code == 500
    assert response.text == "Simulated server error"


def test_exception_endpoint_regression(caplog):
    with caplog.at_level(logging.ERROR, logger="sre-monitoring"):
        response = client.get("/exception")

    assert response.status_code == 500
    assert "ZeroDivisionError: division by zero" in caplog.text


def test_request_counter_regression():
    before = get_request_count("/", 200)

    response = client.get("/")

    after = get_request_count("/", 200)

    assert response.status_code == 200
    assert after == before + 1