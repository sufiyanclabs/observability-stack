# observability-stack

A one-command Prometheus + Grafana stack with an instrumented sample
service, SLO-based alert rules, and a provisioned dashboard — the
observability basics, runnable on a laptop.

![ci](https://github.com/sufiyanclabs/observability-stack/actions/workflows/ci.yml/badge.svg)

## Run it
```bash
docker compose up -d --build
```
- Grafana: http://localhost:3000 (admin / admin, local demo only) → dashboard **SLO Overview — sample-app**
- Prometheus: http://localhost:9090
- Sample app: http://localhost:8080 (`/`, `/error`, `/health`, `/metrics`)

## What's inside
- **app/** — a small Flask service instrumented with `prometheus_client`:
  a request counter by status and a latency histogram, plus an `/error`
  endpoint that exists purely so alerts and error panels can be drilled
- **prometheus/** — scrape config plus three alert rules written the way
  SRE teams actually page: `ServiceDown`, `HighErrorRate` (SLO-based,
  >5% for 2m), `HighLatencyP95` (ticket, not page)
- **grafana/** — datasource and dashboard provisioned as code; no manual
  clicking to set the dashboard up
- **docs/runbook.md** — start/stop, the two alert drills, and how to read
  the error budget

## CI
Every push checks: compose file validity, Prometheus config and rules
with `promtool`, Python syntax, and a real Docker build of the sample app.

## Interview talking points
- Why the error-rate alert is a ratio over a window, not a raw count
- Why latency is a ticket-severity alert and downtime is a page
- Provisioning Grafana as code vs clicking in the UI — and why it matters
  the second time you have to rebuild the dashboard

## License
MIT — see [LICENSE](LICENSE).


## Dashboard

![SLO Overview dashboard](docs/dashboard.png)
