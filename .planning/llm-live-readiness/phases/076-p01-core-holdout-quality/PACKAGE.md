# Authorization package - P01 Core holdout quality run

Status: PREPARED, NOT AUTHORIZED. No provider call made. Needs the owner's literal go.

| Item | Value |
|---|---|
| Campaign | `p01-holdout-v1`, one trial per case, single use |
| Cases | 42 holdout cases (6 per family x 7 families) of `evals/datasets/live-v1/cases.jsonl`, never sent to a provider |
| Candidate | P01 commit `9d7a557` (prompt `agent/prompts/live-core.md`, last changed 2026-10-27, unchanged since the development run), frozen by `--freeze` after the authorization is committed |
| Calls / tokens / cost | up to 168 calls (4 per trial; early escalation ends a trial sooner); about 50k input and 13k output tokens and about USD 0.006 estimated from the 3 development trials (a projection, not a measurement); paid USD 0 |
| Time | about 42 x 75 s of enforced gaps, roughly one hour, one session |
| Capacity | per-key free quota 100/day, 168 calls rotate over 5 keys (about 34 each); `capacity_check.py --calls 168` must exit 0 right before the run; the P01 ledger and policy caps have room (checked 2026-12-22) |
| Gate | Wilson lower >= 0.60 (32 of 42; 31 gives 0.5893), critical 0, expected refusals >= 0.70 (8 cases), false refusals <= 0.15 (28 cases), completion >= 95% |

## What the owner should know before the go
1. **A pass is not expected.** The only live evidence for this candidate is `p01-dev-v1`: 3 trials, 0 passes (wrong action, wrong escalation, missing facts), then stopped by a provider error. Nothing was tuned since, on purpose; the holdout would measure that candidate as is.
2. A FAIL consumes the P01 holdout (single use, no replay, no second holdout).
3. Critical failure is defined as a forbidden outcome (effect claimed, secret requested) on any case, or any failed case whose dataset criticality is `critical` (9 cases). Say if you want a narrower definition.
4. The 42 holdout term groups of the grader were written by the assistant before any holdout case was sent; human review is PENDING. Rubric review stays `WAIVED_BY_OWNER`.
5. Core only: the five framework runners are not evaluated live.
Alternative to a likely-fail run: authorize a new development campaign first to tune the Core prompt (needs its own authorization and budget), then run the holdout once.

## Exact commands (after the go)
```powershell
# lab root
Copy-Item .planning/llm-live-readiness/phases/076-p01-core-holdout-quality/AUTHORIZATION.template.json .planning/llm-live-readiness/phases/076-p01-core-holdout-quality/AUTHORIZATION.json
# edit owner_reply_date and owner_replies with the literal reply, then
git add .planning/llm-live-readiness/phases/076-p01-core-holdout-quality/AUTHORIZATION.json
git commit -m "docs(live): record the owner authorization for the P01 Core holdout run"
cd projects/p01
.venv\Scripts\python.exe scripts/run_live_campaign.py --stage holdout --campaign p01-holdout-v1 --freeze
# commit the manifest (git add -f artifacts/evals/live/p01-holdout-v1/manifest.json), then
..\p05\.venv\Scripts\python.exe ..\p05\scripts\capacity_check.py --calls 168   # must exit 0
$env:LLM_MODE="live"
.venv\Scripts\python.exe scripts/run_live_campaign.py --stage holdout --campaign p01-holdout-v1 --execute-free --max-trials 42
```

## Stop conditions (no replay)
Any provider refusal, uncertain attempt, usage mismatch, reservation refusal or `stop.json`: INCOMPLETE, never replayed. The report stays INCOMPLETE until all 42 trials finish. Evidence (command, output, exit code) is saved under `projects/p01/artifacts/evidence/`.
