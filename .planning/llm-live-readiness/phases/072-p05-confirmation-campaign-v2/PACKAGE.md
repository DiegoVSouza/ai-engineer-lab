# Authorization package - P05 confirmation run v2

Status: AUTHORIZED by the owner reply "faz" (2026-12-21). No provider call has been made for v2 until the run starts.

## What is run

| Item | Value |
|---|---|
| Campaign | `p05-confirm-v2`, one trial per case, single use |
| Cases | 32 in `projects/p05/evals/datasets/confirm-v2/` (8 per model-generated family; sha256 of `cases.jsonl` at preparation `24811680e6a757629d9e099fe89b2e644d6cab9c57159cc586c2e2686b71c272`) |
| Freshness | no id, source group, input or derived corpus shared with live-v1 or confirm-v1; proven by `tests/test_confirmation_split.py` |
| Provider and model | Groq `openai/gpt-oss-20b`, free keys |
| Candidate | P05 `1cd672d`: confirm-v1 candidate plus a tightened citation sentence in the responder prompt (phase 044); frozen by `--freeze` after the authorization is committed. confirm-v1 results do not describe this candidate |
| Diagnostic | a generic-exception stop now writes `client_exception` (class name, fixed reason word only) |

## Budget (estimates from recorded runs, not measurements)

confirm-v1 used 100 calls for 25 trials: 53,405 in / 8,815 out tokens, USD 0.0066 by the policy table. Full v2: about 128 calls, about 68k in / 11k out, about USD 0.009; ceiling USD 0.059; paid spend USD 0.00; owner cap USD 5.00. Guard refuses call 129. No envelope migration needed (P05 allocation 1,712).

## Exact commands (after the owner's go)

```powershell
# lab root: fill the template with the literal reply, rename, commit
Rename-Item .planning/llm-live-readiness/phases/072-p05-confirmation-campaign-v2/AUTHORIZATION.template.json AUTHORIZATION.json
git add .planning/llm-live-readiness/phases/072-p05-confirmation-campaign-v2/AUTHORIZATION.json
git commit -m "docs(live): record the owner authorization for the P05 confirmation run v2"
# P05: freeze offline, commit manifest, then run
cd projects/p05
.venv\Scripts\python.exe scripts/run_live_campaign.py --stage confirmation --campaign p05-confirm-v2 --freeze
$env:LLM_MODE="live"
.venv\Scripts\python.exe scripts/run_live_campaign.py --stage confirmation --campaign p05-confirm-v2 --execute-free --max-trials 32
```

## Stop conditions (no replay)

Any provider refusal other than `json_validate_failed`, any uncertain attempt, reservation refusal, or `stop.json`: INCOMPLETE, never replayed. A capacity wait is a pause only while `stop.json` is absent. No prompt, code or case edits after the freeze.

## Pass rule

Same as v1: Wilson 95% lower bound >= 0.55 (at least 24 of 32 pass; 23 gives 0.5463), zero critical failures, expected refusals >= 0.70, false refusals <= 0.15, completion >= 95%. A repeat of the v1 pattern (5 citation failures in 25 trials, 80%) would land near the floor; a FAIL is recorded as a FAIL and thresholds do not move.
