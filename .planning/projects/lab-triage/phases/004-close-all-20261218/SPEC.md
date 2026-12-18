# Specification

Close every open item of the 2026-12-08 acceptance matrix (`docs/harness/portfolio/acceptance-matrix-20261208.md`) that can be closed, and record each item that cannot be closed with the specific dependency that blocks it. Owner request, 2026-12-18: "cria uma spec para fechar tudo e ... coloca na spec o 3d no mobile que ta bem fraco no mobile".

"100%" means: every matrix row is **verified** (command, exit code, saved output) or **out of scope** (owner decision recorded in a `decisions.md`). A row left **blocked** names the person, device, budget or authorization it waits for. No number is claimed without a recorded run.

## Workstreams

| ID | Scope | Owning phase | Authorization state |
|---|---|---|---|
| A | P04 API token on Fly: deploy `supportops-lab-p04` with `P04_REQUIRE_API_TOKEN=1`; `POST /tasks` without token 401, with token 202; `/openapi.json` 200; commit `fly/p04/fly.toml` + `ops/fly/prepare-secrets.ps1`; push P04 `5c131ae` | lab-stack 011 (exists) | given 2026-12-08 ("pode fazer tudo isso"); stalled only on the expired Fly session, now logged in |
| B | P04 worker failure on Fly: one fake-mode task `{"payload":{"fail_step":"triage"},"steps":["triage"]}`, then `scan_jaeger.py`; zero sentinel hits | lab-stack 012 (new) | given 2026-12-08; needs the stack awake |
| C | Demo journey on Fly: owner solves Turnstile while the Pages Functions tail records `POST /api/demo/start` (expect 202) server-side; then AI triage E2E (`console.spec.ts --grep 'agent and approver complete a refund'` plus the "Analisar ticket" case) and `GET /api/runs/latest` | lab-stack 013 (new) | given 2026-12-08; human Turnstile step; live provider calls under the demo ceiling |
| D | P07: mobile 3D (see P07 phase 021) and Pages publish of the regenerated catalog + 021 build; `scripts/compare-deployed.py dist https://diego-portfolio-ai.pages.dev` | P07 021 | publish authorization: owner confirms before `wrangler pages deploy` |
| E | Quality campaigns P02, then P05, then P01, per `docs/harness/portfolio/quality-acceptance-proposal-20261208.md` | one root phase per campaign | decisions given 2026-12-18 (see below); live dispatch still needs each campaign's `AUTHORIZATION.json` |
| F | P03 production exporter reliability: repeated Fly runs with exporter counters (sent, dropped, failed) | P03 phase (new) | rides on the wakes of B/C; no extra authorization |
| G | Human screen reader (NVDA or VoiceOver) on EN/PT home + one case page, P07 and P08 | P07/P08 | needs a person; on hold per owner 2026-11-09 |
| H | Housekeeping: decide per path whether the untracked/modified evidence in the root and P00/P01/P03/P04/P07/P08 is committed, ignored or left as is | none (decision list only) | owner decision; nothing deleted or staged without it |

## Owner decisions for E (2026-12-18)

Literal reply: "1 ok 2 revisado ok, 3 so core, 4 ok". Recorded in `projects/p01|p02|p05/docs/harness/decisions.md`.

1. Thresholds accepted: Wilson 95% lower bound >= 0.60 (P01, P02) / >= 0.55 (P05); zero critical failures; expected refusals >= 0.70; false refusals <= 0.15; >= 95% trials complete, no replay.
2. Rubric signed off as owner review. The fake-mode oracle (must pass 100%) and null-model (must fail the rate gate) reports are still produced before each run as grader checks; a grader defect they reveal stops the campaign for a fix, it does not reopen the sign-off.
3. P01: Core only, 42 holdout cases, 168 calls.
4. P05: author a 32-case confirmation split (8 per model-generated family), freeze before the candidate sees it; `json_validate_failed` is a case failure.

Run order and budget: P02 (56 calls), P05 (128 calls), P01 Core (168 calls); free Groq keys only, paid spend USD 0.00, total-loss cap USD 5.00.

## Acceptance

- New matrix `docs/harness/portfolio/acceptance-matrix-<date>.md` where every row is verified, out of scope, or blocked with a named dependency.
- Each workstream has its own phase with SPEC, PLAN, VERIFY, `allowed_write_paths`, evidence under `artifacts/` and an atomic local commit.
- Counters, consumed holdouts and historical results unchanged unless a campaign phase in E is authorized.
- P07 catalog regenerated after the last sibling change and published only after D's confirmation.

## Out of scope (already recorded)

P05 third-party IdP; P04 model metrics; P08 3D level.
