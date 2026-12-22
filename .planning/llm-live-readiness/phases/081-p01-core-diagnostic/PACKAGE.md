# Authorization package - p01-diag-v1

Status: PREPARED, NOT AUTHORIZED. No provider call made.

| Item | Value |
|---|---|
| Campaign | `p01-diag-v1`, development, single use |
| Cases | 18 development cases; unchanged dev-v5 prompt (11 of 18); answers saved locally |
| Calls | at most 72 (4 per trial; early escalation ends a trial sooner) |
| Tokens and cost | projection from dev-v5 (19666 input, 3719 output, USD 0.0026); paid USD 0 |
| Time | 17 enforced gaps of 75 s, about 25 minutes |
| Capacity | right before the run both must exit 0: `capacity_check.py --calls 72` and `python scripts/harness/token_window.py --need 30000` (lab root) |

## Commands (after the go)
```powershell
# lab root: copy the template to AUTHORIZATION.json, fill owner_reply_date and owner_replies literally
git add .planning/llm-live-readiness/phases/081-p01-core-diagnostic/AUTHORIZATION.json
git commit -m "docs(live): record the owner authorization for p01-diag-v1"
cd projects/p01
.venv\Scripts\python.exe scripts/run_live_campaign.py --stage development --campaign p01-diag-v1 --freeze
git add -f artifacts/evals/live/p01-diag-v1/manifest.json   # commit it
..\p05\.venv\Scripts\python.exe ..\p05\scripts\capacity_check.py --calls 72   # must exit 0
$env:LLM_MODE="live"
.venv\Scripts\python.exe scripts/run_live_campaign.py --stage development --campaign p01-diag-v1 --execute-free --max-trials 18
```

## Stop conditions (no replay, no resume, no new id without a new owner decision)
Any provider refusal or error, uncertain attempt, usage mismatch, reservation refusal or `stop.json`. A malformed or truncated worker reply is a graded case failure and the run continues. Output, command and exit code are saved under `projects/p01/artifacts/evidence/core-diagnostic-075/`.

## After the run
`.venv\Scripts\python.exe scripts/diagnostic_review.py sheet` writes `artifacts/evals/live/p01-diag-v1/review.md` for the owner to mark; `compare` then lists where the owner and the grader disagree. `answers.jsonl` and `review.md` are git-ignored and temporary: they are deleted after the owner closes the review, and only `comparison.json` is kept.
