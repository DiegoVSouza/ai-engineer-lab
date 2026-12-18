# Plan

1. Edit `fly/p04/fly.toml` and `ops/fly/prepare-secrets.ps1`.
2. Run `prepare-secrets.ps1 -Action Prepare` (adds the missing key to the private file) and stage only the P04 token with `fly secrets set --stage` read from that file.
3. Deploy with `ops/fly/deploy.ps1 -Action Deploy -Only supportops-lab-p04`; save output.
4. Probe 401/202/200 and save status codes only. Then run the worker-failure privacy check (phase 012).
5. Commit.

allowed_write_paths: `.planning/projects/lab-stack/phases/011-p04-api-token/**`, `fly/p04/fly.toml`, `ops/fly/prepare-secrets.ps1`, `artifacts/evidence/p04-api-token-20261208/**`, private ignored secrets file.

forbidden_changes: other Fly apps' config or secrets, printing secret values.
