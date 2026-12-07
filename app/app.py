"""Sample service for the observability-stack demo.

Endpoints:
  /        -> 200, records a request with simulated latency
  /error   -> 500, so the HighErrorRate alert and error panels have something real to show
  /health  -> 200, used by the Docker healthcheck
  /metrics -> Prometheus metrics (http_requests_total, http_request_duration_seconds)
"""
import random
import time

from flask import Flask, Response
from prometheus_client import CONTENT_TYPE_LATEST, Counter, Histogram, generate_latest

app = Flask(__name__)

REQUESTS = Counter(
    "http_requests_total", "Total HTTP requests", ["method", "endpoint", "status"]
)
LATENCY = Histogram(
    "http_request_duration_seconds",
    "HTTP request latency",
    ["method", "endpoint"],
    buckets=[0.05, 0.1, 0.25, 0.5, 1.0, 2.5],
)


# Pre-create the series the SLO dashboard queries. Without this, the
# error counter does not exist until the first 5xx happens, and the
# availability / error-rate panels show "No data" instead of 0% errors.
REQUESTS.labels(method="GET", endpoint="/", status="200").inc(0)
REQUESTS.labels(method="GET", endpoint="/error", status="500").inc(0)


def record(endpoint, status, started):
    REQUESTS.labels(method="GET", endpoint=endpoint, status=str(status)).inc()
    LATENCY.labels(method="GET", endpoint=endpoint).observe(time.time() - started)


@app.get("/")
def index():
    started = time.time()
    time.sleep(random.uniform(0.02, 0.3))
    record("/", 200, started)
    return {"service": "sample-app", "status": "ok"}


@app.get("/error")
def error():
    started = time.time()
    record("/error", 500, started)
    return {"error": "simulated failure for alert drills"}, 500


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/metrics")
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
