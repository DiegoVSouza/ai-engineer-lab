# Specification

Close the anonymous P04 task API on Fly (owner: "pode fazer tudo isso", 2026-12-08, answering the finding that `POST /tasks` on `supportops-lab-p04` needs no credential). P04 phase 044 added the bearer-token guard. This phase wires it into the Fly stack.

Acceptance: `fly/p04/fly.toml` sets `P04_REQUIRE_API_TOKEN=1`; `ops/fly/prepare-secrets.ps1` generates `P04_API_TOKEN` (also for an existing private secrets file) and stages it for `supportops-lab-p04`; after deploy, `POST /tasks` without the token returns 401 and with it 202; `/openapi.json` health check stays 200. The token is never printed or committed.
