# Acceptance matrix — 2026-12-08

States: **verified** (evidence with command and exit code), **pending** (work possible, not done), **blocked** (needs an owner decision, authorization, device or budget), **out of scope** (owner decision recorded). Paths are relative to the lab root; `pNN:` means `projects/pNN/`.

## Public demo journey P07 → P06 → P05

| Criterion | State | Evidence | Next verifiable step | Dependency |
|---|---|---|---|---|
| Pages entry shows stack state and starts it behind Turnstile | verified (logic, unit); owner-performed once in production | `p07:functions/functions.test.ts` (SEC-001 "starts nothing when the challenge fails"); `artifacts/evidence/supportops-demo-20261129/journey.txt` 16:06 asleep → 17:55 awake after owner's "pronto" | Save the browser network record of `POST /api/demo/start` (expect 202) on the next owner wake | human solves Turnstile |
| Console reachable, API health and readiness | verified 2026-11-29 | `journey.txt` 18:31: console 200, `/healthz` 200, `/readyz` 200 (IdP 503 while cold, login passed later) | — | — |
| Manual refund: login, synthetic ticket, request, second-account approval, simulated record | verified 2026-11-29 (one run, Fly) | `journey.txt` 18:43: Playwright `console.spec.ts:74`, exit 0, `1 passed (1.1m)`; `.last-run.json` absent before, `passed` after; `SUMMARY.md` | — | — |
| AI triage on the live stack | verified once 2026-11-02 (execution, not quality) | `p06:artifacts/evidence/status-reconcile/e2e-fly-head.txt` (3 passed incl. "Analisar ticket" and tenant isolation) | `playwright test e2e/console.spec.ts --grep 'agent and approver complete a refund'` against Fly | owner authorization: production wake + live provider calls |
| Run visualization (`/api/runs/latest`) | verified once (P07 `PASS_LIVE_RUN_LOG_ONE_RUN`) | `p07:artifacts/evidence/portfolio-w7b/demo-live.png` | GET `/api/runs/latest` after the triage run above | same authorization |

## Per project

| Project | Criterion | State | Evidence | Next step | Dependency |
|---|---|---|---|---|---|
| P00 | Contracts, dataset, ledger, final-split quality, services | verified | `p00:docs/harness/feature_list.json` (final split 54/60, services with moto) | none | — |
| P01 | Core and adapters (fake) | verified | P01 feature records `PASS_LOCAL_FAKE`; phase 029 | — | — |
| P01 | Framework quality | blocked | smokes v2/v3: 20 calls `ok` (execution only) | campaign on 42 unopened holdout cases | owner: thresholds, scope (Core or all runners), authorization |
| P02 | Guards, limits, schema, fake evals | verified | P02 feature records | — | — |
| P02 | Model quality, external RAG/refusal | blocked | v3 17/24 dev (Wilson 0.508–0.851); v4 3/4 and v5 1/1 on chosen cases; 77 development calls used | campaign on 56 unopened holdout cases | owner: thresholds, rubric sign-off, authorization |
| P03 | Span privacy (local) | verified | `p03:artifacts/evidence/span-status-privacy-017/` | — | — |
| P03 | Service integration (local) | verified 2026-12-08 | `p03:artifacts/evidence/service-integration-027/` (locked fake full gate with services exit 0; 3 synthetic traces, dashboard, 4 firing alerts; Docker inventory preserved) | — | — |
| P03 | Production exporter reliability, production metrics | blocked | one Fly trace read (`fly-trace-content-free`) | repeated Fly runs with exporter counters | owner: production wake |
| P04 | Worker error span privacy, production | blocked | local OTLP wire PASS; Fly API spans PASS; worker failure never provoked on Fly | POST to P04 `/tasks` with `{"payload":{"fail_step":"triage"},"steps":["triage"]}`, then scan Jaeger with `artifacts/evidence/fly-prod-privacy-20261120/scan_jaeger.py` | owner: production wake and write |
| P04 | Model metrics | out of scope | "No live model run is authorized or required" | — | — |
| P05 | Durable duplicate delivery | verified 2026-12-08 (local services) | `p05:artifacts/evidence/duplicate-delivery-038/` (3 deliveries, 1 effect) | — | Fly queues not exercised |
| P05 | Crash recovery after effect commit | verified 2026-12-08 (local services) | same run, `kill_after_effect_recovery` PASS | — | — |
| P05 | Failure visibility and log/trace privacy (local services) | verified 2026-12-08 | same run, `failure-privacy-service: PASS ... sentinel_absent=true` | — | — |
| P05 | Model quality | blocked | holdout v1 INCOMPLETE 20/35 of 39; consumed | fresh 32-case confirmation split | owner: approve split, thresholds, authorization |
| P05 | Third-party IdP | out of scope | P05 `decisions.md` | — | — |
| P06 | Console auth, tickets, approvals, design system | verified (local + Fly) | P06 feature records; 2026-11-29 run | — | — |
| P07 | Deployed build matches its commit | verified 2026-12-08 | `p07:artifacts/evidence/deploy-provenance-019/` (clean build = uploaded dist = production, 122/122) | none; no republication needed for provenance | — |
| P07 | Catalog matches sibling records | verified locally; production shows the older catalog | `p07:src/data/catalog.generated.json` regenerated (P07 commit `db60a3f`); `catalog:check` PASS | Pages publish of the regenerated build | owner: Pages publish authorization |
| P07 | Accessibility, PT/EN routes, bundle budget | verified 2026-12-08 (automated) | `p07:artifacts/evidence/acceptance-recheck-020/`: full gate PASS (64 browser tests, axe on every route at 360/1000 px, EN↔PT links and `lang`); budget worst route 69.5/100 KB gzip; AI reader 28 routes, 0 violations | — | — |
| P07 | Human screen reader; device FPS | blocked | AI reader is automated only; `DEVICE_FPS_NOT_MEASURED` | NVDA/VoiceOver pass on EN and PT home + one case page; FPS trace on a mid-range phone | person with a screen reader; physical device |
| P08 | Components, tokens, flow diagram, package | verified (local) | P08 feature records | — | — |
| P08 | Screen reader | blocked | `SCREEN_READER_PENDING` | same human pass as P07 | person with a screen reader |
| P08 | 3D level | out of scope | `OUT_OF_SCOPE_P08` (P07 owns the scene) | — | — |

## Divergences resolved this session

- P06 `test-results/.last-run.json` had no spec, target or log; bound to the 2026-11-29 run through the Codex session log (lab-stack phase 010).
- P07 phase 018 "dirty tree": the 18 modified files are evidence screenshots not shipped in `dist`; clean rebuild is byte-identical (P07 phase 019).
- P05 `duplicate_delivery NOT_EVALUATED` conflated the model-graded eval family with queue behavior; queue behavior is now verified separately (P05 phase 038).
- P03 `SERVICE_INTEGRATION_INCOMPLETE` predates the passing local service gates of phases 021/023 (P03 phase 027).

## Actions waiting for owner authorization (prepared, not run)

1. **P07 Pages publish** of the regenerated catalog: `cd projects/p07; npm run build; npx wrangler pages deploy dist --project-name diego-portfolio-ai --branch main`; then GET `/`, `/pt/`, `/projects/supportops/`, `/pt/projects/supportops/` and `python scripts/compare-deployed.py dist https://diego-portfolio-ai.pages.dev`.
2. **Push** of the local commits listed in the session report (lab and P03/P05/P07 repositories).
3. **Production wake + P04 worker failure** (one fake-mode task, no provider calls) and Jaeger scan.
4. **Production wake + AI triage E2E** (one live triage, provider calls under the demo ceiling).
5. **Quality campaigns** per `quality-acceptance-proposal-20261208.md`.

## Commits this session (local, not pushed)

- Lab: `1c3a466`, `bb59b93` (lab-stack 010 demo journey), this matrix commit.
- P03: `6f1d7fc`, `d01154b`, `8750891` (phase 027).
- P05: `10d4312` (phase 038), `a45a6f3` + revert `f761481` (line-ending mistake, net zero).
- P07: `3ef98c4` (phase 019 provenance), `db60a3f` (phase 020 catalog + gates).
