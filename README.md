# SRE Monitoring Demo

A containerized monitoring and alerting project built with **FastAPI, Prometheus, Grafana, and Docker Compose**.

This project demonstrates application observability through HTTP request metrics, request latency monitoring, application logging, automated testing, and Grafana alert provisioning.

## Architecture

```text
                 HTTP Requests
                       |
                       v
               +---------------+
               |   FastAPI     |
               |  Application  |
               +---------------+
                       |
                 /metrics endpoint
                       |
                       v
               +---------------+
               |  Prometheus   |
               | Metrics Scrape|
               +---------------+
                       |
                       v
               +---------------+
               |    Grafana    |
               | Dashboards &  |
               |    Alerts     |
               +---------------+
```

All services run locally using Docker Compose. Grafana dashboards, Prometheus data sources, and alert rules are automatically provisioned from configuration files.

## Technologies

- **Python / FastAPI** – Application and HTTP endpoints
- **Prometheus** – Metrics collection and querying
- **Grafana** – Monitoring dashboards and alerting
- **Docker / Docker Compose** – Containerization and service orchestration
- **PromQL** – Metrics queries and alert conditions
- **pytest** – Automated API, monitoring, logging, and regression tests

## Features

- HTTP request counting by method, endpoint, and status code
- HTTP request latency measurement
- Prometheus metrics endpoint
- Application logging with request details and execution duration
- Exception logging with traceback information
- Grafana dashboard with:
  - HTTP Requests per Second
  - Average Response Time
  - HTTP 500 Errors (Last 5 Minutes)
- Automatically provisioned Grafana Prometheus data source
- Automatically provisioned Grafana dashboard
- Automatically provisioned Grafana alert rule
- Simulated slow, HTTP error, and unexpected exception endpoints
- Automated API, metrics, logging, and regression tests
- Test cases and bug report documentation
- Runbook documenting alert investigation and troubleshooting procedures

## Prerequisites

Install the following before running the project:

- Docker Desktop
- Git

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/m3kwak619/sre-monitoring-demo.git
cd sre-monitoring-demo
```

### 2. Start the services

```bash
docker compose up --build -d
```

### 3. Check container status

```bash
docker compose ps
```

All three services should be running.

Grafana dashboards, data sources, and alert rules are automatically loaded through provisioning configurations.

**Grafana default login:**

- Username: `admin`
- Password: `admin`

Change the default password when prompted.

## Access the Services

| Service | Local URL |
|---|---|
| FastAPI Application | http://localhost:8000 |
| Prometheus | http://localhost:9090 |
| Grafana | http://localhost:3000 |
| Application Metrics | http://localhost:8000/metrics |

## Application Endpoints

| Endpoint | Description |
|---|---|
| `/` | Basic application health response |
| `/slow` | Simulates a slow request with a 2-second delay |
| `/error` | Returns a simulated HTTP 500 response |
| `/exception` | Intentionally triggers an unexpected exception for logging tests |
| `/metrics` | Exposes Prometheus metrics |

## Metrics

The application exposes the following custom Prometheus metrics:

- `app_requests_total` – Total HTTP requests, labeled by method, endpoint, and status code.
- `app_request_latency_seconds` – HTTP request processing time, measured using a histogram.

Prometheus scrapes the application metrics endpoint every 5 seconds.

## Logging

The application records request information, including:

- HTTP method
- Endpoint
- Response status code
- Request processing duration

Unexpected exceptions are recorded with diagnostic information and traceback details.

The `/exception` endpoint intentionally triggers a `ZeroDivisionError` to verify exception logging. It is a test endpoint, not an independently discovered production defect.

## Grafana Dashboard

The monitoring dashboard includes three panels:

1. **HTTP Requests per Second**

   ```promql
   sum(rate(app_requests_total[1m]))
   ```

2. **Average Response Time**

   ```promql
   sum(rate(app_request_latency_seconds_sum[1m]))
   /
   sum(rate(app_request_latency_seconds_count[1m]))
   ```

3. **HTTP 500 Errors (Last 5 Minutes)**

   ```promql
   sum(increase(app_requests_total{status="500"}[5m]))
   ```

The dashboard and Prometheus data source are automatically provisioned using configuration files under `provisioning/`.

No manual Grafana dashboard or data source setup is required.

## Alerting

A Grafana-managed alert rule named **High HTTP 500 Errors** monitors HTTP 500 responses over a five-minute window.

Alert query:

```promql
sum(increase(app_requests_total{status="500"}[5m]))
```

**Alert configuration:**

- Evaluation interval: 1 minute
- Pending period: 1 minute
- Trigger condition: Query result greater than zero
- No-data state: NoData
- Execution error state: Error

The alert rule is automatically provisioned from:

```text
provisioning/alerting/alert-rules.yml
```

The alert was tested by sending requests to the `/error` endpoint and verifying that its state changed from Normal to Firing and subsequently returned to Normal after the five-minute query window cleared.

**Notification limitation:** The alert rule evaluates and changes state in Grafana, but external email or messaging notifications are not configured.

## Testing

Automated tests are implemented using pytest and FastAPI's `TestClient`.

**Automated test coverage:**

- API functional testing for successful responses, simulated errors, and undefined routes
- Prometheus metrics endpoint validation
- Request counter increment verification
- HTTP 500 error metric recording
- Application request logging validation
- Unexpected exception and traceback logging validation
- Regression testing of existing endpoints and monitoring behavior

**Latest automated test results:**

- Total automated tests: 13
- Passed: 13
- Failed: 0

Run tests locally:

```bash
source .venv/bin/activate
python -m pytest -v
```

**Docker integration verification:**

The application was also manually verified using Docker Compose:

- Docker image built successfully
- FastAPI, Prometheus, and Grafana containers started successfully
- Containerized API returned HTTP 200
- Prometheus scrape target reported UP
- Grafana dashboard loaded and displayed monitoring data

These five integration checks were performed separately from the 13 automated pytest tests.

See [docs/TEST_CASES.md](docs/TEST_CASES.md) for detailed test scenarios and results.

See [docs/BUG_REPORTS.md](docs/BUG_REPORTS.md) for documented defect scenarios and evidence.

## Runbook

See [RUNBOOK.md](RUNBOOK.md) for instructions on:

- Checking alert states
- Investigating HTTP 500 errors
- Inspecting application logs
- Verifying recovery
- Troubleshooting the monitoring stack

## Stopping the Services

```bash
docker compose down
```

## Project Scope and Limitations

This is a local monitoring demonstration intended to explore basic observability and SRE concepts.

- No production deployment or cloud infrastructure is included.
- No external alert notifications are configured.
- Monitoring focuses on application metrics and application logs; centralized logging and distributed tracing are not implemented.
- The `/slow`, `/error`, and `/exception` endpoints are intended for testing.
- Grafana provisioning configurations are included, but persistent Grafana storage is not configured.

## Author

Independent SRE monitoring project demonstrating application instrumentation, metrics collection, dashboarding, automated testing, alert provisioning, and containerization.