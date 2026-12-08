# SupportOps public demo journey — 2026-11-29

Source: Codex session log `rollout-2026-11-23T18-03-45-01a20a38-cef3-7321-843d-69bfe35161cf.jsonl` (records dated 2026-11-29). Extracted with `extract.py` into `journey.txt` (exit 0); demo passwords redacted, checked by `scan.py` (3 distinct values in the source, 0 in the excerpt; exit 0).

| Step (UTC) | What happened | Evidence | State |
|---|---|---|---|
| 16:06 | P07 `/api/status` 200, stack `asleep`, six Fly apps `stopped`, `startAvailable: true` | `journey.txt` 16:06 command | verified |
| 17:48–17:54 | Assistant refused to bypass Turnstile; owner opened the P07 demo page, completed the challenge and started the stack ("pronto") | owner and assistant messages | owner-performed; no server log |
| 17:55 | `/api/status` 200, `awake`, all six apps `started` | `journey.txt` 17:55 command | verified |
| 18:31 | Console `/` 200 (title `SupportOps Console`); P05 `/healthz` 200; `/readyz` 200; IdP discovery 503 (still cold) | `journey.txt` 18:31 command | verified (IdP answered later: login passed at 18:42) |
| 18:42–18:43 | `npm exec -- playwright test e2e/console.spec.ts --grep 'a manual refund runs after approval, with the requested amount'` with `CONSOLE_URL=https://supportops-lab-web.fly.dev`; exit 0; `1 passed (1.1m)`; test 58.2 s | `journey.txt` 18:43:08 command | verified |
| 18:43 | `test-results/.last-run.json` absent at 18:43:01 (run in progress), `passed` at 18:43:34 | `journey.txt` 18:43:01 and 18:43:34 | binds the file to this run |

## What the Playwright test verified (spec `projects/p06/e2e/console.spec.ts:74`)

Against the Fly console, with the public demo accounts read from P07 `/api/status`: `agent-a` signs in through Keycloak; creates a ticket for `customer-a` with a unique synthetic subject; types an amount in cents (1000–4998) and requests approval; the ticket shows "aguarda aprovação". `approver-a` signs in, opens "Aprovações", approves and confirms that exact amount, and sees "Reembolso aprovado". The agent's ticket then shows "Reembolso simulado registrado" within 60 s. The refund is a simulated record; no payment provider is involved.

## Not verified by this run

- **AI triage.** The test never presses "Analisar ticket". P05 on Fly runs `LLM_MODE=live` (lab `fly/p05/fly.toml`, since lab commit `86121f1`), so the triage scenario spends provider calls; it needs its own authorization.
- **Tenant isolation and axe checks in production.** Covered by the other test in the same spec, not run on 2026-11-29.

Earlier production run: `projects/p06/artifacts/evidence/status-reconcile/e2e-fly-head.txt` (P06 commit `cffd51e`, 2026-11-02) records 3 passed against Fly, including "agent and approver complete a refund, and tenants stay apart" (35.5 s): sign-in, axe checks, "Analisar ticket" until "aguarda aprovação", approval of 25,00 by `approver-a`, "Reembolso simulado registrado", and `agent-b` denied the ticket. That proves the triage path completed once on the Fly stack that day; it is not a quality measurement and does not show whether the provider or a deterministic fallback produced the proposal.
- **Run visualization** (P07 `/api/runs/latest` view of the triage). Not exercised.
- **Turnstile server-side verification.** Only the owner's action and the asleep→awake transition are recorded. `functions/api/demo/start.ts` is the only Pages path that starts machines and refuses without a valid `siteverify` (unit test "starts nothing when the challenge fails (SEC-001)"), but the owner can also start machines with `ops/fly/power.ps1`, so the log does not exclude that path.

## Smallest tests that close the gaps

1. Turnstile: on the next owner-started wake, save the browser network record of `POST /api/demo/start` (expected `202` with `started` list). Requires a human to solve the challenge.
2. AI triage + isolation: `playwright test e2e/console.spec.ts --grep 'agent and approver complete a refund'` against Fly (one live triage, needs `E2E_AGENT_B_PASSWORD` too). Requires owner authorization for production wake and live provider calls.
3. Run visualization: after (2), GET P07 `/api/runs/latest` and save the content-free run log.
