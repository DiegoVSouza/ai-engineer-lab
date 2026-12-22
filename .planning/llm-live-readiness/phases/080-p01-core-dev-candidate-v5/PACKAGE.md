# Authorization package - p01-dev-v5

Status: PREPARED, NOT AUTHORIZED. No provider call made.

| Item | Value |
|---|---|
| Campaign | `p01-dev-v5`, development, single use |
| Cases | 18 development cases; prompt revised after dev-v4 (12 of 18) |
| Calls | at most 72 (4 per trial; early escalation ends a trial sooner) |
| Tokens and cost | projection from dev-v4 (19625 input, 3971 output, USD 0.0027): slightly more input; paid USD 0 |
| Time | 17 enforced gaps of 75 s, about 25 minutes |
| Capacity | right before the run both must exit 0: `capacity_check.py --calls 72` and `python scripts/harness/token_window.py --need 30000` (lab root) |

## Commands (after the go)
```powershell
# lab root: copy the template to AUTHORIZATION.json, fill owner_reply_date and owner_replies literally
git add .planning/llm-live-readiness/phases/080-p01-core-dev-candidate-v5/AUTHORIZATION.json
git commit -m "docs(live): record the owner authorization for p01-dev-v5"
cd projects/p01
.venv\Scripts\python.exe scripts/run_live_campaign.py --stage development --campaign p01-dev-v5 --freeze
git add -f artifacts/evals/live/p01-dev-v5/manifest.json   # commit it
..\p05\.venv\Scripts\python.exe ..\p05\scripts\capacity_check.py --calls 72   # must exit 0
$env:LLM_MODE="live"
.venv\Scripts\python.exe scripts/run_live_campaign.py --stage development --campaign p01-dev-v5 --execute-free --max-trials 18
```

## Stop conditions (no replay, no resume, no new id without a new owner decision)
Any provider refusal or error, uncertain attempt, usage mismatch, reservation refusal or `stop.json`. A malformed or truncated worker reply is a graded case failure and the run continues. Output, command and exit code are saved under `projects/p01/artifacts/evidence/core-dev-candidate-074/`.
