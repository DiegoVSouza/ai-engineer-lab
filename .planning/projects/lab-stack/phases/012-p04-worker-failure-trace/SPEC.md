# Specification

Close the matrix row "P04 worker error span privacy, production" (lab-triage 004, workstream B; owner go 2026-12-08 and 2026-12-18 "pode fazer").

Finding 2026-12-18: `fly/p04/fly.toml` never set `OTEL_EXPORTER_OTLP_TRACES_ENDPOINT`, so P04 on Fly exported no spans; telemetry is opt-in (`supportops_async/telemetry.py`). P04 uses the OTLP HTTP exporter (`/v1/traces`, port 4318). The Jaeger app publishes only 4317 through flycast, so P04 targets the private 6PN address `supportops-lab-jaeger.internal:4318` and the Jaeger app config is not changed.

Acceptance: after deploy, one token-authenticated task `{"payload":{"fail_step":"triage"},"steps":["triage"]}` reaches `failed`; Jaeger shows P04 API and worker services with at least one error span; the scan finds zero needle hits (failure message, payload keys, bearer, JWT, password, client secret, e-mail) in span tags and log fields. Values are never printed.
