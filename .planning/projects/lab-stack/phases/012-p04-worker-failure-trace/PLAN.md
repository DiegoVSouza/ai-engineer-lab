# Plan

1. Add `OTEL_EXPORTER_OTLP_TRACES_ENDPOINT = "http://supportops-lab-jaeger.internal:4318/v1/traces"` to `fly/p04/fly.toml` (service names keep the code defaults for API and worker).
2. Jaeger started with `ops/fly/power.ps1 -Action Start -Only supportops-lab-jaeger` (done 10:24Z; in-memory store).
3. Deploy P04 only; run the probe; open `fly proxy 16686` to Jaeger; run `scan_jaeger_p04.py`.
4. VERIFY; commit.

allowed_write_paths: `.planning/projects/lab-stack/phases/012-p04-worker-failure-trace/**`, `fly/p04/fly.toml`, `artifacts/evidence/p04-worker-failure-20261218/**`.

forbidden_changes: other apps' config or secrets; printing secret or span values.
