from fastapi.testclient import TestClient
from prometheus_client.parser import text_string_to_metric_families

from main import app

client = TestClient(app)


def get_request_count(endpoint, status):
    metrics = client.get("/metrics").text

    for family in text_string_to_metric_families(metrics):
        for sample in family.samples:
            if sample.name == "app_requests_total":
                if (
                    sample.labels.get("endpoint") == endpoint
                    and sample.labels.get("status") == str(status)
                    and sample.labels.get("method") == "GET"
                ):
                    return sample.value

    return 0


def test_request_counter_increments():
    before = get_request_count("/", 200)

    response = client.get("/")

    after = get_request_count("/", 200)

    assert response.status_code == 200
    assert after == before + 1


def test_error_request_is_recorded():
    before = get_request_count("/error", 500)

    response = client.get("/error")

    after = get_request_count("/error", 500)

    assert response.status_code == 500
    assert after == before + 1