# Plan

Order puts authorized, cheap and independent work first; each step stops at its own gate.

1. **A** (no wake needed): `prepare-secrets.ps1 -Action Prepare`, `fly secrets set --stage` for P04 only, `ops/fly/deploy.ps1 -Action Deploy -Only supportops-lab-p04`; probe 401/202/200 (status codes only); commit; push P04.
2. **D, local part**: P07 phase 021 steps 1–5 (measure, fix, re-measure, gates). Runs in parallel with the owner's availability for C.
3. **Owner wake** (one wake for B, C and F): owner solves Turnstile with the Functions tail running.
4. **B**: worker-failure task and Jaeger scan.
5. **C**: AI triage E2E and `/api/runs/latest`.
6. **F**: read exporter counters across the runs of steps 4–5; repeat if the stack stays awake.
7. **D, publish**: `npm run catalog:gen`, `python scripts/check_full.py`, then after the owner's go `npx wrangler pages deploy dist --project-name diego-portfolio-ai --branch main` and `compare-deployed.py`.
8. **E**: owner decisions given 2026-12-18. Per campaign: fake-mode oracle and null-model reports, candidate freeze, root phase with `AUTHORIZATION.json` carrying the owner's literal go for that run, guard branch test, then dispatch. Order P02, P05 (author and freeze the 32-case split first), P01 Core.
9. **G, H**: write the decision list; schedule the screen-reader pass when a person is available.
10. New acceptance matrix; push root and touched projects.

allowed_write_paths: `.planning/projects/lab-triage/phases/004-close-all-20261218/**`, `docs/harness/portfolio/acceptance-matrix-*.md`. Each workstream writes only within its own phase's `allowed_write_paths`.

forbidden_changes: provider calls without an E authorization; production writes outside A/B/C; deleting or staging user-modified evidence; edits to `harness-kit/`; printing secrets.
