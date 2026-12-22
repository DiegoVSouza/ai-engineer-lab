# 074 VERIFY
- `test_live_free_account.py` plus `test_live_provider_transport.py`: 107 passed, exit 0 (`projects/p05/artifacts/evidence/confirmation-v3-045/root-guard-per-key.txt`). Five new tests: per-key daily count, pooled rule without slots, unslotted attempts count for every key, preview predicts the reserve slot, one key's remaining requests do not block another.
- Capacity with the new rule: `capacity_check.py --calls 128` is ready, 80 free per key, 25 to 26 calls per key.
- Other project campaigns that go through the transport now also get per-key accounting for the day-request limit; their own tests are not part of this phase.
- Docker service gate not run.
