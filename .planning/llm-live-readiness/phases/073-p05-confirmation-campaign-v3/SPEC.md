# 073 - P05 confirmation campaign v3

## Why
`p05-confirm-v2` stopped before any provider call (`free_request_day_checkpoint`): the provider's free daily request limit is 100, confirm-v1 had used 100 in the previous 24 hours, and a full campaign needs 128 requests. v2 is closed (`stop.json`, `replay_allowed: false`) and is not replayed.

## What
`p05-confirm-v3` runs the same 32-case split as v2 (`confirm-v2`, hash-pinned, never sent to the provider) under a new campaign id and its own single-use authorization, in two or more sessions. `--max-trials` bounds each session so it stays under 100 requests per rolling 24 hours, and the runner resumes from completed trials. `projects/p05/scripts/capacity_check.py` (read-only, no provider call) says whether a session fits before it starts.

## Out of scope
No new cases, thresholds or gate. No paid tier. P01 and P02 campaigns. Publish, push, deploy.
