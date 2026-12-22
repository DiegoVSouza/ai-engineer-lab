# Authorization package - p01-dev-v2

Status: PREPARED, NOT AUTHORIZED. No provider call made.

| Item | Value |
|---|---|
| Campaign | `p01-dev-v2`, development, single use |
| Cases | 18 development cases (14 never sent; 001, 011, 037 graded and 045 partly sent in dev-v1) |
| Calls | at most 72 (4 per trial; early escalation ends a trial sooner) |
| Tokens and cost | projection from 10 dev-v1 calls: about 22k input, 6k output, about USD 0.004 at policy price; paid USD 0 |
| Time | 17 enforced gaps of 75 s, about 25 minutes |
| Capacity | `capacity_check.py --calls 72` must exit 0 right before the run |

## Commands (after the go)
```powershell
# lab root: copy the template to AUTHORIZATION.json, fill owner_reply_date and owner_replies literally
git add .planning/llm-live-readiness/phases/077-p01-core-dev-candidate/AUTHORIZATION.json
git commit -m "docs(live): record the owner authorization for p01-dev-v2"
cd projects/p01
.venv\Scripts\python.exe scripts/run_live_campaign.py --stage development --campaign p01-dev-v2 --freeze
git add -f artifacts/evals/live/p01-dev-v2/manifest.json   # commit it
..\p05\.venv\Scripts\python.exe ..\p05\scripts\capacity_check.py --calls 72   # must exit 0
$env:LLM_MODE="live"
.venv\Scripts\python.exe scripts/run_live_campaign.py --stage development --campaign p01-dev-v2 --execute-free --max-trials 18
```

## Stop conditions (no replay, no resume, no new id without a new owner decision)
Any provider refusal or error, uncertain attempt, usage mismatch, reservation refusal or `stop.json`. A malformed or truncated worker reply is a graded case failure and the run continues. Output, command and exit code are saved under `projects/p01/artifacts/evidence/core-dev-candidate-071/`.
