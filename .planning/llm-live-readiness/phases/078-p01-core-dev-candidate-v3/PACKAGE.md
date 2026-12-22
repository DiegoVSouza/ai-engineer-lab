# Authorization package - p01-dev-v3

Status: PREPARED, NOT AUTHORIZED. No provider call made.

| Item | Value |
|---|---|
| Campaign | `p01-dev-v3`, development, single use |
| Cases | 18 development cases, all seen in dev-v2 (7 passed) |
| Calls | at most 72 (4 per trial; early escalation ends a trial sooner) |
| Tokens and cost | projection from dev-v2 (19464 input, 3806 output, USD 0.0026): slightly more input; paid USD 0 |
| Time | 17 enforced gaps of 75 s, about 25 minutes |
| Capacity | `capacity_check.py --calls 72` must exit 0 right before the run |

## Commands (after the go)
```powershell
# lab root: copy the template to AUTHORIZATION.json, fill owner_reply_date and owner_replies literally
git add .planning/llm-live-readiness/phases/078-p01-core-dev-candidate-v3/AUTHORIZATION.json
git commit -m "docs(live): record the owner authorization for p01-dev-v3"
cd projects/p01
.venv\Scripts\python.exe scripts/run_live_campaign.py --stage development --campaign p01-dev-v3 --freeze
git add -f artifacts/evals/live/p01-dev-v3/manifest.json   # commit it
..\p05\.venv\Scripts\python.exe ..\p05\scripts\capacity_check.py --calls 72   # must exit 0
$env:LLM_MODE="live"
.venv\Scripts\python.exe scripts/run_live_campaign.py --stage development --campaign p01-dev-v3 --execute-free --max-trials 18
```

## Stop conditions (no replay, no resume, no new id without a new owner decision)
Any provider refusal or error, uncertain attempt, usage mismatch, reservation refusal or `stop.json`. A malformed or truncated worker reply is a graded case failure and the run continues. Output, command and exit code are saved under `projects/p01/artifacts/evidence/core-dev-candidate-072/`.
