# Verification

Status: IN PROGRESS (2026-12-18). A, B and D done.

| Workstream | Gate | Result | Evidence |
|---|---|---|---|
| A | 401 without token, 202 with token, `/openapi.json` 200 | PASS (lab-stack 011, `baece7f`); P04 `5c131ae` push pending | `artifacts/evidence/p04-api-token-20261208/` |
| B | Worker failure span on Fly with zero sentinel hits in Jaeger | PASS (lab-stack 012, `df49cd3`): 2 error spans, 0 exception messages, 0 hits. P04 had no OTLP endpoint on Fly before this; API spans arrive as `unknown_service:python` (open P04 defect) | `artifacts/evidence/p04-worker-failure-20261218/` |
| C | Server-side `POST /api/demo/start` 202; triage E2E exit 0; `/api/runs/latest` 200 | PENDING | — |
| D | P07 021 VERIFY complete; published dist equals local dist | PASS: P07 `b4646c9` full gate exit 0; published 2026-12-18 on owner go, 122 matched, 0 differed (P07 `1a5fe2d`) | `projects/p07/.planning/phases/021-mobile-3d/VERIFY.md` |
| E | Per-campaign gates from the quality proposal | PENDING: decisions given 2026-12-18; run go per campaign | P01/P02/P05 `decisions.md` |
| F | Exporter counters over at least 3 Fly runs, drops reported as measured | PENDING | — |
| G | Human screen-reader notes, EN/PT | BLOCKED: person | — |
| H | Decision list per path | PENDING | — |
