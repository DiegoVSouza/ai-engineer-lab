# Fly.io portfolio deployment

The lab runs in Fly.io's `iad` region. P00–P03 are reusable libraries and are installed into the P04/P05 products; they do not need separate web machines. P04 and P05 each run an API and a Redis Streams worker. P05's MCP endpoint is deployed as its own app.

## Apps

| App | Purpose | Public access | Idle policy |
| --- | --- | --- | --- |
| `supportops-lab-web` | P06 console | `https://supportops-lab-web.fly.dev` | Stops at idle and starts through Fly Proxy |
| `supportops-lab-p04` | P04 API and worker | API at `https://supportops-lab-p04.fly.dev` | API and worker stop at idle; a request wakes them |
| `supportops-lab-p05` | P05 API and worker | API at `https://supportops-lab-p05.fly.dev` | API and worker stop at idle; a request wakes them |
| `supportops-lab-mcp` | P05 MCP server | `https://supportops-lab-mcp.fly.dev/mcp` | Stops at idle and starts through Fly Proxy |
| `supportops-lab-idp` | Keycloak OIDC realm | `https://supportops-lab-idp.fly.dev/realms/supportops` | Stops at idle; image is prebuilt (`kc.sh build`, `--optimized`), cold start about 22 s |
| `supportops-lab-db` | PostgreSQL 16 + pgvector | Private 6PN only | Stops at idle; 10 GB encrypted volume |
| `supportops-lab-redis` | Authenticated Redis Streams | Private 6PN only | Stops at idle; 1 GB encrypted volume, AOF enabled |
| `supportops-lab-sns` | LocalStack SNS compatibility for P04 outbox events | Private 6PN only | Stops at idle; topics are recreated by the ready hook |
| `supportops-lab-jaeger` | P05 OpenTelemetry receiver and trace UI | Private 6PN and Flycast; use `fly proxy` for the UI | Stops at idle and starts on a Flycast connection to port 4317; trace storage is in memory |

Database and Redis have no public service bindings. Fly secrets hold all runtime passwords and signing keys. A local copy of the generated demo credentials is kept outside Git in the ACL-restricted checkpoint directory. Rotate those demo passwords before sharing the identity realm broadly.

## Machine sizing and cost

The API and MCP process groups use shared 1x/256 MB machines and Fly Proxy autostop with zero minimum warm machines. The PostgreSQL app is a self-managed Docker image on our Fly Machine, not Fly Managed Postgres; its volume remains persistent. PostgreSQL has been reduced to 256 MB after observing 126 MiB current memory use for this low-volume lab. Redis, SNS, Jaeger and P04's worker use 256–512 MB; the P05 worker now runs at 256 MB and completed a Redis-backed task after the change. SNS remains at 512 MB after its observed usage reached about 273 MiB. Keycloak was reduced to 1 GB; realm import, health checks, password-grant login and an authenticated P05 API request passed. The workers poll Redis Streams and cannot safely use request-based autostop; stopping them would leave queued work unprocessed.

Using Fly's official list prices checked on 2026-10-23, the machines total, if they were left running all month, about USD 21.34 per 30 days at the current sizes. The three volumes total 12 GB, about USD 1.80 per month, giving an idle baseline near USD 23.14 before stopped root filesystems and network traffic; API/MCP runtime adds compute while active. The earlier estimate of USD 28.93 was wrong: it used outdated machine prices and understated the baseline. Actual billing depends on usage. The 10 GB PostgreSQL volume currently holds about 84 MB; Fly volumes cannot be shrunk in place. Moving it to 1 GB requires a logical database migration and would save about USD 1.35/month.

Since 2026-12-22 the P05 machine has 2 GB, because its worker runs the embedding model in process (peak 763 MB). Autostop is unchanged, so the larger size is billed only while the demo is awake. The totals above predate this change.

## One-command lifecycle

`python scripts/stack.py fly-up` and `python scripts/stack.py fly-down` are the operator entry points; `fly-status` is read-only and `-DryRun` previews a change. All three wrap `ops/fly/deploy.ps1`, and every app name passes through the allowlist in `ops/fly/stack-apps.ps1`. See the README for the side-by-side table with the local commands.

The console is published at https://supportops-lab-web.fly.dev with demo accounts and `LLM_MODE=fake`. Stop it with `python scripts/stack.py fly-down` when testing ends, because running machines cost money.

## Idle behavior (accepted 2026-10-31)

Every app stops at idle and starts on demand through Fly Proxy or Flycast, so an unused stack costs only volumes and stopped root filesystems. `python scripts/harness/fly_idle_probe.py` watches the stack go idle and times one wake request.

| Check | Result | Evidence |
| --- | --- | --- |
| All nine apps stopped after the last request | 671 s | `artifacts/evidence/fly/idle-acceptance/idle-probe.json` |
| One request wakes the web app to `/readyz` 200 | 16 s | same file |
| Keycloak cold start with the prebuilt image | 22 s, then 200 in under 1 s | `artifacts/evidence/fly/idp-optimized/cold-start.txt` |
| Console OIDC client applied after the IdP is healthy | `Applied OIDC client supportops-web` | `artifacts/evidence/fly/idp-optimized/reconcile.txt` |
| Jaeger Flycast `supportops-lab-jaeger.flycast:4317` from P04 | connected in 0.01 s and started the stopped machine | `artifacts/evidence/fly/jaeger-flycast/flycast.txt` |

The deploy warning "does not have a public or private IP address" for Jaeger is harmless: the app has a private ingress address only.

A worker that is stopped does not consume its Redis stream until something wakes it. Start the whole stack before a demo with `python scripts/stack.py fly-up` or `./ops/fly/deploy.ps1 -Action Reconcile`, and stop it explicitly with `python scripts/stack.py fly-down` or `./ops/fly/power.ps1 -Action Stop`.

While stopped, the 12 GB of persistent volumes cost about USD 1.80 per month. Current snapshots total about 400 MiB, below Fly's first 10 GB monthly snapshot allowance. The stopped machine root filesystems add roughly USD 0.18 per month at Fly's stopped-rootfs price. The estimated idle floor is about USD 2 per month, plus any account-specific usage. Actual billing appears in the Fly dashboard.

## Backups and restore

The local checkpoint at `artifacts/checkpoints/pre-fly-final-20261023/` contains a verified PostgreSQL cluster dump, Redis RDB, all 12 local Compose volume archives and Git bundles. It is excluded from Git and protected by a Windows ACL. Fly's Postgres, Redis and P05 graph volumes use daily snapshots with 14-day retention; manual acceptance snapshots are also created after deployment checks.

List and create Fly snapshots with:

```powershell
fly volumes list --app supportops-lab-db
fly volumes snapshots list <volume-id> --app supportops-lab-db
fly volumes snapshots create <volume-id> --app supportops-lab-db
```

Restore by creating a replacement volume from a selected snapshot with `fly volumes create <new-name> --app <app> --region iad --size <gb> --snapshot-id <snapshot-id> --yes`, then attach it to a replacement machine. Never replace a live volume as a routine check. Volume snapshots are regional recovery points, not an independent offsite backup. Jaeger uses in-memory storage and loses old traces when its machine restarts.

## Model quality options

The deployed runtime uses `LLM_MODE=fake`. This keeps authorization and queue behavior deterministic; it does not measure model quality. Model evaluation remains `PENDING`.

1. Replay evaluation compares prompt/configuration changes against recorded cassettes. It is repeatable and has no provider charge, but only tests the captured examples.
2. Live evaluation sends a fixed, redacted dataset to a provider and compares task quality, latency, failures and cost. This requires provider credentials and a separate spend decision; no live provider calls are enabled in this deployment.
3. Self-hosting an open model provides control over weights and requests, but is not suitable for these minimum CPU machines. It needs a GPU-capable host or a separate inference service and a larger cost envelope.

Start with replay, then run a small live comparison only after choosing a provider and dataset. Keep model score claims `PENDING` until those runs are recorded in project artifacts.
