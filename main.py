import logging
import time

from fastapi import FastAPI, Request, Response
from prometheus_client import (
    Counter,
    Histogram,
    generate_latest,
    CONTENT_TYPE_LATEST,
)

# Configure application logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)

logger = logging.getLogger("sre-monitoring")

app = FastAPI(title="SRE Monitoring Demo")

logger.info("SRE Monitoring Demo application initialized")

# Count HTTP requests by method, endpoint, and status code
REQUEST_COUNT = Counter(
    "app_requests_total",
    "Total number of HTTP requests",
    ["method", "endpoint", "status"]
)

# Measure HTTP request processing time
REQUEST_LATENCY = Histogram(
    "app_request_latency_seconds",
    "HTTP request processing time",
    ["method", "endpoint"]
)


@app.middleware("http")
async def monitor_requests(request: Request, call_next):
    if request.url.path == "/metrics":
        return await call_next(request)

    start_time = time.perf_counter()
    status = 500

    try:
        response = await call_next(request)
        status = response.status_code
        return response

    except Exception:
        logger.exception(
            "Unhandled exception during %s %s",
            request.method,
            request.url.path,
        )
        raise

    finally:
        elapsed = time.perf_counter() - start_time

        route = request.scope.get("route")
        endpoint = route.path if route else "unmatched"

        REQUEST_COUNT.labels(
            method=request.method,
            endpoint=endpoint,
            status=str(status)
        ).inc()

        REQUEST_LATENCY.labels(
            method=request.method,
            endpoint=endpoint
        ).observe(elapsed)

        logger.info(
            "%s %s | status=%s | duration=%.4fs",
            request.method,
            endpoint,
            status,
            elapsed,
        )


@app.get("/")
def home():
    return {"message": "SRE Monitoring Demo is running!"}


@app.get("/slow")
def slow():
    time.sleep(2)
    return {"message": "Slow request completed"}


@app.get("/error")
def error():
    return Response(
        content="Simulated server error",
        status_code=500
    )

@app.get("/exception")
def exception():
    logger.info("Simulating an unexpected application exception")
    return 1 / 0


@app.get("/metrics")
def metrics():
    return Response(
        content=generate_latest(),
        media_type=CONTENT_TYPE_LATEST
    )