# Verification

Status: COMPLETE for worker error span privacy on Fly (2026-12-18). One defect found and left open (below).

| Check | Result | Evidence |
|---|---|---|
| Deploy P04 with `OTEL_EXPORTER_OTLP_TRACES_ENDPOINT` | exit 0 | `artifacts/evidence/p04-worker-failure-20261218/deploy.txt` |
| Token-authenticated `fail_step=triage` task | 202, then `failed` | `probe-3.txt` (10:28:02Z; earlier runs `probe.txt`, `probe-2.txt` ran before traces were wired) |
| P04 spans reach Jaeger | 2 services, 19 traces, 33 spans, incl. `supportops.worker.process` | `jaeger-scan.json` |
| Error spans carry no content | 2 error spans; 0 `exception.message` values; 0 needle hits in tags and log fields; tag keys are names, codes, route and `supportops.error.category` only | `jaeger-scan.json`, `jaeger-scan-exit-code.txt` (exit 0) |
| Secrets absent from evidence | token scan 0 hits | this session |

Runs before 10:27Z exported nothing: P04 on Fly had no OTLP endpoint, so the earlier "Fly API spans PASS" in the 2026-12-08 matrix cannot refer to P04.

## Open defect (P04 code, separate phase)

The API process logs `telemetry setup incomplete: provider identity mismatch` and its spans arrive as `unknown_service:python` instead of `supportops-async-api`; one worker trace is also labeled with API operation names. Likely a global tracer provider set before `configure_telemetry` (FastAPI auto-instrumentation via `PYTHONPATH=/app/logcfg`). Privacy holds; service attribution does not.
