# Authorization package - P05 confirmation run v3

Status: AUTHORIZED by the owner reply "faz" (2026-12-21). No provider call has been made for v3 until session 1 starts.

## What is run

| Item | Value |
|---|---|
| Campaign | `p05-confirm-v3`, one trial per case, single use, several sessions |
| Cases | the 32 cases of `projects/p05/evals/datasets/confirm-v2/` (sha256 of `cases.jsonl` `24811680e6a757629d9e099fe89b2e644d6cab9c57159cc586c2e2686b71c272`); fresh against live-v1 and confirm-v1, never sent to the provider |
| Provider and model | Groq `openai/gpt-oss-20b`, free keys, paid spend USD 0.00 |
| Candidate | P05 `1cd672d` plus the v3 preparation commit; frozen by `--freeze` after the authorization is committed. The confirm-v1 numbers do not describe this candidate |
| Why a new id | v2 is closed by its own stop. The split is unchanged and was never exposed |

## Budget and the real limit

The provider's free limit is 100 requests per rolling 24 hours (recorded `request_limit` 100). The campaign needs up to 128 requests (4 per case), so it cannot run in one window. Plan: session 1 of at most 24 trials (96 requests), session 2 of the remaining 8 (32 requests), about 24 hours apart. More sessions are fine. Tokens: about 68k in / 11k out in total against 200k per day; estimated cost about USD 0.009, ceiling USD 0.059, owner cap USD 5.00. The guard refuses request 129.

State at preparation (`capacity_check.py --calls 96`): 100 requests active in the window (all confirm-v1), so session 1 fits from 2026-12-22T19:27:12Z, about 20 hours after this was prepared. The time moves only if other accounted calls are made.

## Exact commands (after the owner's go)

```powershell
# lab root: fill the template with the literal reply, rename, commit
Rename-Item .planning/llm-live-readiness/phases/073-p05-confirmation-campaign-v3/AUTHORIZATION.template.json AUTHORIZATION.json
git add .planning/llm-live-readiness/phases/073-p05-confirmation-campaign-v3/AUTHORIZATION.json
git commit -m "docs(live): record the owner authorization for the P05 confirmation run v3"
# P05: freeze offline, commit the manifest
cd projects/p05
.venv\Scripts\python.exe scripts/run_live_campaign.py --stage confirmation --campaign p05-confirm-v3 --freeze
# every session: the check must say ready (exit 0) before the run; --calls is 4 x the trials of that session
.venv\Scripts\python.exe scripts/capacity_check.py --calls 96
$env:LLM_MODE="live"
.venv\Scripts\python.exe scripts/run_live_campaign.py --stage confirmation --campaign p05-confirm-v3 --execute-free --max-trials 24
# next session, once the check is ready for 32 requests (about 24 hours later)
.venv\Scripts\python.exe scripts/capacity_check.py --calls 32
.venv\Scripts\python.exe scripts/run_live_campaign.py --stage confirmation --campaign p05-confirm-v3 --execute-free --max-trials 8
```

The source tree must stay unchanged between sessions (the manifest binds it).

## Stop conditions (no replay)

Any provider refusal other than `json_validate_failed`, any uncertain attempt, reservation refusal or `stop.json`: INCOMPLETE, never replayed. Do not start a session the capacity check refuses. The report stays INCOMPLETE until all 32 trials are done; the gate verdict comes only from the complete set. No prompt, code or case edits after the freeze.

## Pass rule

Same as v1 and v2: Wilson 95% lower bound >= 0.55 (at least 24 of 32 pass), zero critical failures, expected refusals >= 0.70, false refusals <= 0.15, completion >= 95%. A FAIL is recorded as a FAIL and thresholds do not move.

## Update 2026-12-22: per-key accounting, one session

Phase 074 corrected the guard: each key has its own free quota of 100 requests per day (recorded per-slot feedback), and the guard now counts per key. `capacity_check.py --calls 128` is ready with 80 free on each key and about 26 requests per key, so the campaign runs in one session: `--max-trials 32`. The two-session plan above is only a fallback if the check says not ready. The candidate is frozen again after the guard commit.
