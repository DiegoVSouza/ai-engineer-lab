# Guided demo release

The owner approved publication on 2026-12-18. Deploy the P05 API and MCP
runtime at `13f5ec1`, the P06 console at `e1caa28` and the P07 portfolio at
`d255c40` from clean source snapshots.

1. Provision the public demo identity through a temporary Fly machine on the
   private network. Keep Keycloak's public admin API disabled. Stop the
   temporary machine once provisioning finishes.
2. Deploy MCP, P05 and P06 with their existing settings. Seed the synthetic
   knowledge and confirm production health.
3. Update the Pages demo account binding and publish the portfolio. Verify the
   Portuguese entry and one browser journey from analysis to a simulated refund
   within the existing demo provider budget.

allowed_write_paths: this phase, `artifacts/evidence/guided-demo-release/`.

Status: PUBLISHED AND VERIFIED on 2026-12-18.

| Target | Release or check | Evidence in `artifacts/evidence/guided-demo-release/` |
|---|---|---|
| Fly MCP | `deployment-01MA5N1E2PYVF7QEEP72DN5P6H` | `fly-mcp-deploy.txt`, exit 0 |
| Fly P05 | `deployment-01MA5N475BGZT6YBA9X943ED4V` | `fly-p05-deploy.txt`, exit 0 |
| Fly P06 | `deployment-01MA5N62GYNRPNNBE1Z3362M8N` | `fly-web-deploy.txt`, exit 0 |
| Keycloak | Private provisioning succeeded. Public OIDC discovery returned HTTP 200, the public Admin API returned HTTP 404, and zero maintenance machines remained. | `idp-provision.txt`, `idp-postcheck.txt` |
| Demo knowledge and budget | Six synthetic chunks loaded in `tenant-demo`. The retrieval probe returned three sources. The existing ledger covered the four-call upper reservation bound. | `p05-seed-budget.txt`, exit 0 |
| Pages | `9b02dd91.diego-portfolio-ai.pages.dev` deployed to production branch `main`. The production alias matched 122 build files with zero differences. | `pages-deploy.txt`, `pages-compare.txt`, both exit 0 |
| Browser | The Portuguese portfolio showed one account. One public Keycloak sign-in revealed Atendimento and Aprovações. One live analysis returned four model calls and three sources. Approving the request led to a confirmed simulated refund of 2,500 cents in the same session. The stack was started by the operator for this run. | `live-browser.txt`, exit 0, and the three 390 px screenshots |

The maintenance machine used `--rm`. Fly removed it before the CLI stop
wait observed a stopped state, so that command reported `not_found`. The
follow-up confirmed removal. A Pages secret attempt from the lab root picked
up the wrong authentication context. The successful update and deploy ran
from P07 using the clean worktree's build.
