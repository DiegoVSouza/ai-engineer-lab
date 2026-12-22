# 081 - P01 Core diagnostic campaign p01-diag-v1 (root phase)

Single-use live diagnostic run of the unchanged Core candidate v5 prompt on the same 18 development cases, saving the answers to these synthetic tickets on the owner's machine: at most 72 calls, Groq `openai/gpt-oss-20b`, free keys, paid USD 0.00, total-loss cap USD 5.00. Holdout untouched. No quality gate.

allowed_write_paths: scripts/harness/live_free_account.py, scripts/harness/test_live_free_account.py, this folder.

Admission only from a committed, unmodified `AUTHORIZATION.json` here (id `p01-core-diagnostic-081-v1`).

## Exception to the lab storage rule
The lab live-readiness SPEC (section 6) says synthetic answers are reviewed in a temporary local view and completions are not persisted. The owner agreed on 2026-12-22 to a round that saves the answers. The exception covers this campaign only: synthetic development tickets, on the owner's machine, git-ignored. `answers.jsonl` and `review.md` are deleted after the owner closes the review; only `comparison.json` (case IDs, counts, fixed labels) is kept and committed.
