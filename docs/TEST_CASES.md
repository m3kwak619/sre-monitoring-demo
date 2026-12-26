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

## 3. Logging Tests

| Test ID | Test Scenario | Expected Result | Status |
|---|---|---|---|
| LOG-001 | Send a successful request | Request method, endpoint, status, and duration are logged | PASS |
| LOG-002 | Trigger an unexpected exception | Exception message and traceback are logged | PASS |

## 4. Regression Tests

| Test ID | Test Scenario | Expected Result | Status |
|---|---|---|---|
| REG-001 | Verify home endpoint after logging changes | HTTP 200 and expected JSON response | PASS |
| REG-002 | Verify `/error` endpoint | HTTP 500 and expected response body | PASS |
| REG-003 | Verify `/exception` endpoint | HTTP 500 and exception is logged | PASS |
| REG-004 | Verify request counter behavior | Counter increases by exactly 1 | PASS |

## 5. Docker Integration Tests

| Test ID | Test Scenario | Expected Result | Status |
|---|---|---|---|
| INT-001 | Build application Docker image | Image builds successfully | PASS |
| INT-002 | Start Docker Compose services | FastAPI, Prometheus, and Grafana containers run | PASS |
| INT-003 | Send HTTP request to containerized API | HTTP 200 and expected JSON response | PASS |
| INT-004 | Check Prometheus scrape target | FastAPI target reports UP | PASS |
| INT-005 | Open Grafana dashboard | Dashboard loads and displays monitoring data | PASS |

## 6. Test Execution

- **Framework:** pytest
- **API Testing:** FastAPI TestClient
- **Metrics Validation:** Prometheus client parser
- **Logging Validation:** pytest caplog
- **Regression Testing:** pytest
- **Integration Testing:** Docker Compose, curl, Prometheus, and Grafana
- **Automated Test Cases:** 13
- **Automated Tests Passed:** 13
- **Automated Tests Failed:** 0
- **Docker Integration Checks Passed:** 5

## 7. Notes

The `/slow` endpoint simulates delayed request processing, while `/error` simulates an HTTP 500 response.

The `/exception` endpoint intentionally triggers a ZeroDivisionError to validate exception logging and error-handling tests. It is retained as a test endpoint and is not an independently discovered production defect.

Docker integration checks were performed against running containers. The FastAPI endpoint returned HTTP 200, Prometheus successfully scraped the application metrics, and Grafana displayed the monitoring dashboard and data.
