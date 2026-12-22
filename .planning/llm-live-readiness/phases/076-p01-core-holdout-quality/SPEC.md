# 076 - P01 Core holdout quality campaign (root phase)

Scope: one single-use live run, `p01-holdout-v1`, of the P01 Core runner on the 42 unopened holdout cases of `projects/p01/evals/datasets/live-v1/`. One trial per case, up to 4 provider calls per trial, 168 calls at most, Groq `openai/gpt-oss-20b`, free keys, paid spend USD 0.00, owner total-loss cap USD 5.00. Core only; the five framework runners are not run.

Gate (owner reply 2026-12-18): Wilson 95% lower bound >= 0.60 (32 of 42 passes), zero critical failures, expected refusals >= 0.70, false refusals <= 0.15, completion >= 95%.

Admission: the root guard admits `p01-holdout-v1` only from a git-committed, unmodified `AUTHORIZATION.json` in this folder whose fields match exactly (id `p01-core-holdout-quality-076-v1`, 168 attempts, single use, `holdout_funded` true). This folder holds only `AUTHORIZATION.template.json` until the owner gives the literal go.

Out of scope: P02, P05, the development split, any second holdout.
