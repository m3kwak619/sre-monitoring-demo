# Runbook: HTTP 500 Errors

## Purpose

This runbook describes how to investigate simulated HTTP 500 errors in the SRE Monitoring Demo.

## Alert Details

- **Alert name:** High HTTP 500 Errors
- **Condition:** `sum(increase(app_requests_total{status="500"}[5m])) > 0`
- **Evaluation interval:** 1 minute
- **Pending period:** 1 minute
- **Provisioning:** Automatically loaded from `provisioning/alerting/alert-rules.yml`
- **Contact point:** `empty` (No external notification recipient is configured.)

## 1. Check the Alert

1. Open Grafana at [http://localhost:3000](http://localhost:3000).
2. Navigate to **Alerting > Alert rules**.
3. Find **High HTTP 500 Errors**.
4. Check whether the alert state is Normal, Pending, or Firing.
5. Verify that the rule is marked as **Provisioned**.

## 2. Check the Dashboard

Open the automatically provisioned SRE Monitoring Dashboard and inspect these panels:

- HTTP Requests per Second
- Average Response Time
- HTTP 500 Errors (Last 5 Minutes)

Look for unusual increases in response time or HTTP 500 errors.

## 3. Check Application Metrics

Open Prometheus at [http://localhost:9090/graph](http://localhost:9090/graph).

Run this query to check the total number of HTTP 500 errors in the last five minutes:

```promql
sum(increase(app_requests_total{status="500"}[5m]))
```

To inspect errors by endpoint:

```promql
sum by (endpoint) (increase(app_requests_total{status="500"}[5m]))
```

## 4. Inspect Application Logs

From the project directory, run:

```bash
docker compose logs --tail=100 app
```

To follow logs in real time:

```bash
docker compose logs -f app
```

Press `Ctrl+C` to stop following the logs.

## 5. Reproduce a Simulated Error

Run the following command:

```bash
curl -i http://localhost:8000/error
```

This endpoint intentionally returns an HTTP 500 response for testing the monitoring and alerting setup. It does not represent an actual production failure.

## 6. Verify Recovery

1. Stop sending requests to the `/error` endpoint.
2. Wait approximately 6–7 minutes for previous errors to leave the five-minute query window and for the next alert evaluation.
3. Refresh the Grafana alert page.
4. Verify that the alert state returns to **Normal**.
5. Confirm that the HTTP 500 Errors panel returns to zero.

## Troubleshooting

| Problem | Suggested Check |
|---|---|
| Prometheus has no metrics | Check `docker compose ps` and application logs. |
| Grafana dashboard has no data | Verify that the Prometheus data source is provisioned and its URL is `http://prometheus:9090`. Generate test traffic if necessary. |
| Alert rule is missing | Check `provisioning/alerting/alert-rules.yml`, the Docker Compose volume mapping, and Grafana logs. |
| Alert does not fire | Check the alert query, threshold, and whether `/error` was visited. Allow time for scraping and evaluation. |
| Alert remains firing | Stop generating errors, wait until they leave the five-minute query window, and allow another evaluation. |

## Limitations

- The application uses simulated endpoints for monitoring tests.
- The alert state is evaluated within Grafana.
- No external email, Slack, or other notification recipient is configured.
- This project is a local monitoring demonstration, not a production deployment.
- Grafana dashboards, data sources, and alert rules are provisioned from configuration files. Persistent Grafana storage is not configured.