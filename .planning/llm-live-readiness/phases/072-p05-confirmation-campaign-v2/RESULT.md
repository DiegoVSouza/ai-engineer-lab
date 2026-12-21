# Result - p05-confirm-v2

INCOMPLETE. 0 of 32 trials, 0 provider calls, 0 cost. Command, output and exit code (2) are in `projects/p05/artifacts/evidence/confirmation-run-v2-20261221/`; stop and report in `projects/p05/artifacts/evals/live/p05-confirm-v2/`.

Stop: `AccountBlocked` / `free_request_day_checkpoint` on the first case. The provider's free daily request limit is 100 (recorded feedback), confirm-v1 spent 100 requests in the previous 24 hours, and the campaign needs 128. Single use: not replayed. A new run needs a new decision and authorization from the owner. See P05 `docs/harness/decisions.md`, 2026-12-21.
