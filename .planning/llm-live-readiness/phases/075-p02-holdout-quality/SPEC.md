# 075 - P02 holdout quality campaign (root phase)

Scope: one single-use live run, `p02-holdout-v1`, of the latest tuned P02 candidate (prompt v3) on the 56 unopened holdout cases of `projects/p02/evals/datasets/live-v1/`. 56 provider calls, one per case, Groq `openai/gpt-oss-20b`, free keys, paid spend USD 0.00, owner total-loss cap USD 5.00.

Gate (owner reply 2026-12-18): Wilson 95% lower bound >= 0.60 (41 of 56 passes), zero critical failures, expected refusals >= 0.70, false refusals <= 0.15, completion >= 95%.

Admission: the root guard admits `p02-holdout-v1` only from a git-committed, unmodified `AUTHORIZATION.json` in this folder whose fields match exactly (id `p02-holdout-quality-075-v1`, 56 attempts, single use, `holdout_funded` true). This folder holds only `AUTHORIZATION.template.json` until the owner gives the literal go.

Out of scope: P01, P05, development splits, any second holdout.
