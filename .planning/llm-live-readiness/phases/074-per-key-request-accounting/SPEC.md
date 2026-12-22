# 074 - Per-key request accounting in the shared account guard

## Problem
`scripts/harness/live_free_account.py` counted free daily requests across all credentials together and clamped the day limit to the provider's reported `request_limit` (100). `.planning/llm-live-readiness/AUTHORIZATION.md` and phase 006 assumed keys share one organization limit. Recorded provider feedback of `p05-confirm-v1` shows otherwise: five credential slots, 20 calls each, and each slot's first call reported 99 of 100 requests remaining, then 80 at the end. Each key has its own quota. The pooled count stopped `p05-confirm-v2` with 0 provider calls (`free_request_day_checkpoint`).

Evidence: `projects/p05/artifacts/evidence/confirmation-v3-045/per-key-quota.txt`.

## Change
- History keeps the credential slot of each attempt.
- When the slot of the next call is known (the transport passes its key slots to `preview` and `reserve`; the slot is the same round robin `reserve` already used), the daily request count and the provider's `remaining_requests` checkpoints are kept per credential. Attempts with no recorded slot count against every key.
- Unchanged and still pooled: requests per minute, all token windows, the cost and request caps per project and campaign, cooldown after a quota error, and everything when no slots are passed.
- A key at its daily limit refuses the call; it is not redirected to another key.

## Out of scope
Paid tier, a higher spend cap, or any change to `shared/policies/groq-free-campaign.json`. A key mapping to organizations is still not documented; the per-key counters are the evidence.
