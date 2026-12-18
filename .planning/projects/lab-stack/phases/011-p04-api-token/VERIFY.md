# Verification

Status: COMPLETE (2026-12-18).

| Check | Result | Evidence |
|---|---|---|
| `P04_API_TOKEN` staged for `supportops-lab-p04` only, value not printed | exit 0, "Secrets have been staged" | `artifacts/evidence/p04-api-token-20261208/stage-secret.txt` |
| Deploy `ops/fly/deploy.ps1 -Action Deploy -Only supportops-lab-p04` (P04 `5c131ae`) | exit 0, machine 78452edf349568 in good state | `deploy.txt` |
| `GET /openapi.json` | 200 | `probe-401.txt` (2026-12-18T10:20:35Z) |
| `POST /tasks` without token / with wrong token | 401 / 401 | `probe-401.txt` |
| `POST /tasks` with token | 202; `GET /tasks/{id}` 401 without token, 200 with | `artifacts/evidence/p04-worker-failure-20261218/probe.txt`, `probe-2.txt` |
| Token value absent from evidence | 12 files scanned, 0 hits | this session |
