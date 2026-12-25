# Test Cases – SRE Monitoring Demo

## 1. API Functional Tests

| Test ID | Test Scenario | Expected Result | Status |
|---|---|---|---|
| API-001 | Send GET request to `/` | HTTP 200 and expected JSON response | PASS |
| API-002 | Send GET request to `/slow` | HTTP 200 after simulated delay | PASS |
| API-003 | Send GET request to `/error` | HTTP 500 response | PASS |
| API-004 | Send GET request to `/metrics` | HTTP 200 and Prometheus metrics are returned | PASS |
| API-005 | Send GET request to an undefined endpoint | HTTP 404 response | PASS |

## 2. Monitoring Tests

| Test ID | Test Scenario | Expected Result | Status |
|---|---|---|---|
| MON-001 | Send a successful request to `/` | Request counter increases by exactly 1 | PASS |
| MON-002 | Send a request to `/error` | HTTP 500 request counter increases by exactly 1 | PASS |

## 3. Test Execution

- **Framework:** pytest
- **API Testing:** FastAPI TestClient
- **Metrics Validation:** Prometheus client parser
- **Total Test Cases:** 7
- **Passed:** 7
- **Failed:** 0

## 4. Notes

Tests validate API responses, error handling, endpoint availability, and Prometheus request counter behavior.

The `/slow` endpoint is used to simulate delayed request processing, while `/error` simulates an HTTP 500 server error.