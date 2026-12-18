# Verification

Status: PENDING. Spec written 2026-12-18; no workstream run yet.

| Workstream | Gate | Result | Evidence |
|---|---|---|---|
| A | 401 without token, 202 with token, `/openapi.json` 200 | PENDING | `artifacts/evidence/p04-api-token-20261208/` |
| B | Worker failure span on Fly with zero sentinel hits in Jaeger | PENDING | — |
| C | Server-side `POST /api/demo/start` 202; triage E2E exit 0; `/api/runs/latest` 200 | PENDING | — |
| D | P07 021 VERIFY complete; published dist equals local dist | PENDING | `projects/p07/.planning/phases/021-mobile-3d/VERIFY.md` |
| E | Per-campaign gates from the quality proposal | PENDING: decisions given 2026-12-18; run go per campaign | P01/P02/P05 `decisions.md` |
| F | Exporter counters over at least 3 Fly runs, drops reported as measured | PENDING | — |
| G | Human screen-reader notes, EN/PT | BLOCKED: person | — |
| H | Decision list per path | PENDING | — |
