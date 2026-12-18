# Verification

Status: PASS on the isolated local Compose stack.

| Check | Evidence in `artifacts/evidence/guided-demo-account/` |
|---|---|
| `python -m unittest discover -s scripts/harness -p test_idp_clients.py -v` | `idp-tests.txt`, `idp-tests-exit-code.txt` |
| `docker compose --progress plain -p supportops-guided-demo up -d --build web worker` | `compose-up.txt`, `compose-up-exit-code.txt` |
| `docker compose -p supportops-guided-demo run --rm --no-deps idp-clients` | `idp-resync.txt`, `idp-resync-exit-code.txt` |
| P05 `scripts/seed_demo_knowledge.py` in the local API container | `seed-knowledge.txt`, `seed-knowledge-exit-code.txt` |

Keycloak 26.8.1 ignores unmanaged attributes. Provisioning now registers
`tenant_id` as an admin-managed attribute before creating the demo user.
The existing attribute rule must permit edits only to admins. The successful
P06 browser journey signed in through Keycloak and used the same identity to
request and decide the simulated refund.

## Hosted release prerequisites

1. Apply the existing Keycloak client sync with `IDP_DEMO_PASSWORD` supplied
   from the operator secret store. The hosted admin route is required for the sync.
2. Apply the P05 release and seed its demo knowledge. Release the updated P06 console.
3. Configure Pages `DEMO_ACCOUNTS` with one entry for `demo` using the
   matching credential, then publish P07 and verify the browser journey.
