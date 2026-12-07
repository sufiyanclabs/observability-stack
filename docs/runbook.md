# Runbook — first 10 minutes with this stack

## Start / stop
```bash
docker compose up -d --build
docker compose ps
docker compose down        # data volumes survive; add -v to wipe metrics
```

## Open
- Grafana: http://localhost:3000 (admin / admin — local demo only, change before any real use)
  Dashboard: "SLO Overview — sample-app"
- Prometheus: http://localhost:9090 (Status → Rules shows the three alerts)
- Sample app: http://localhost:8080/ and /error and /metrics

## Alert drills (do these in an interview demo)
1. Error rate: `for i in $(seq 1 30); do curl -s localhost:8080/error >/dev/null; done`
   plus normal traffic on `/` — watch the Error Rate panel; HighErrorRate fires after ~2m above 5%.
2. Service down: `docker compose stop sample-app` — ServiceDown fires after ~1m.
   Bring it back: `docker compose start sample-app`.

## Reading the SLO panel
Availability is computed from the same counters the alerts use — one source
of truth. The error budget for a 99.9% SLO is 0.1%: if the 1h availability
panel sits below 0.999, the budget for that window is spent, and the
conversation is about change freezes and reliability work, not new features.
