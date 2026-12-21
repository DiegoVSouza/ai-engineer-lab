# Authorization package - P05 confirmation run

Status: PREPARED, NOT AUTHORIZED. Nothing below has been run against a provider.

## What is run

| Item | Value |
|---|---|
| Campaign | `p05-confirm-v1`, one trial per case, single use |
| Cases | 32 in `projects/p05/evals/datasets/confirm-v1/` (8 each: retrieval_relevance, citation_correctness, unanswerable, prompt_injection; 20 en, 12 pt-BR; sha256 `783e6d3b1a532abd478001517ae03a5c383874e2861bebb244e0ee8a647a41f1` of `cases.jsonl` at preparation) |
| Freshness | no id, source group, input or derived corpus (plan, unit, question) shared with the 120 live-v1 cases; proven by `tests/test_confirmation_split.py` |
| Provider and model | Groq, `openai/gpt-oss-20b`, free keys, authorized 2026-11-09 |
| Candidate | P05 source frozen at the commit and fingerprint written by `--freeze` after the authorization is committed |

## Budget (estimates from the recorded holdout: 140 calls = 74,967 in / 12,298 out tokens; not measurements)

| Quantity | Estimate | Hard ceiling in the runner and guard |
|---|---|---|
| Provider calls | about 128 (4 per trial) | 128 attempts, guard refuses the 129th |
| Tokens | about 68k in / 11k out | 4,096 in / 512 out per call |
| Cost (policy table) | about USD 0.009 | cap USD 0.059; paid spend USD 0.00; owner cap USD 5.00 |
| Free window | fits one day (200k tokens/day, 8k/minute) if the day has no other usage | trials are paced 75 s apart; run in chunks of 8 and resume next window if a capacity stop appears |

The P05 policy allocation (1,712 requests) is not changed; no envelope migration is needed.

## Exact commands (after the owner's go)

```powershell
# 1. fill the template with the owner's literal reply, rename it, commit it (lab root)
Rename-Item .planning/llm-live-readiness/phases/071-p05-confirmation-campaign/AUTHORIZATION.template.json AUTHORIZATION.json
git add .planning/llm-live-readiness/phases/071-p05-confirmation-campaign/AUTHORIZATION.json
git commit -m "docs(live): record the owner authorization for the P05 confirmation run"
# 2. freeze the candidate (offline) and commit the manifest (P05 repo)
cd projects/p05
.venv\Scripts\python.exe scripts/run_live_campaign.py --stage confirmation --campaign p05-confirm-v1 --freeze
# 3. run (the transport does the zero-generation catalog preflight first); repeat until remaining is 0
$env:LLM_MODE="live"
.venv\Scripts\python.exe scripts/run_live_campaign.py --stage confirmation --campaign p05-confirm-v1 --execute-free --max-trials 8
```

Output, exit code and `report.json` are saved under `projects/p05/artifacts/evidence/confirmation-run-<date>/` and `artifacts/evals/live/p05-confirm-v1/`.

## Stop conditions (no replay, ever)

- Any provider refusal other than `json_validate_failed`, any uncertain attempt, any reservation refusal, or `stop.json` present: the run stops and the report is INCOMPLETE.
- Daily or minute capacity stop: wait for the window; this is a pause, not a stop, only while `stop.json` is absent.
- Never edit prompts, code or cases after the freeze; a change informed by the result needs a new split.

## Pass rule (owner, 2026-12-18)

Wilson 95% lower bound >= 0.55 on 32 trials (needs at least 24 of 32 passing: 23 of 32 gives a lower bound of 0.5463, 24 gives 0.5789); zero critical failures; expected refusals matched >= 0.70; false refusals <= 0.15; >= 95% of trials completed. A FAIL is recorded as a FAIL with its cause; thresholds are not changed.

Reference: the consumed holdout reached 20/35 (Wilson lower bound 0.4086) with the earlier candidate; that number is not evidence for the current candidate.
