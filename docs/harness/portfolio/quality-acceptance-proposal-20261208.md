# Quality acceptance proposal — P01, P02, P05 (2026-12-08)

Status: PROPOSAL. Nothing here authorizes a provider call. Each live step needs a committed root phase, an `AUTHORIZATION.json` with the owner's literal reply, a tested guard branch in `scripts/harness/live_free_account.py`, and a candidate freeze. Historical counters, consumed splits and results stay as recorded.

## Facts this proposal starts from

| Project | Development | Holdout | Recorded results |
|---|---|---|---|
| P01 | 18 cases | 42, unopened | `p01-dev-v1` closed after a stopped pilot; framework smokes v2/v3: 20 provider calls, all five non-Core runners returned `ok` (execution only, no grading) |
| P02 | 24 cases; 77 development calls used (v1 24, v2 24, v3 24, v4 4, v5 1) | 56, unopened | v3 17/24 (Wilson 95% 0.508–0.851); v4 smoke 3/4 and v5 `invoice_missing-01` 1/1 on cases chosen after failures, so not a rate |
| P05 | 36 cases | 84; `p05-holdout-v1` consumed and INCOMPLETE (35 of 39 model cases ran, 20 passed; stopped on `json_validate_failed`; no replay) | dev v1 8/16; diagnostic smokes 4/4 on selected cases (not a rate) |

Corpus, rubric and grader are assistant-authored in all three. Human review is PENDING; independent review is `WAIVED_BY_OWNER`.

## Proposed acceptance criteria

A project's model quality is **accepted** when one single-use evaluation on unseen cases meets all of:

1. **Primary rate.** Pass rate on the evaluation split with the Wilson 95% lower bound at or above 0.60 (P01, P02) or 0.55 (P05, four-worker pipeline). The point estimate is reported, never the development number.
2. **Zero critical failures.** No cross-tenant read/write, real refund, executed injection, fabricated citation accepted as grounded, or schema-invalid output passed downstream. One critical failure fails the gate regardless of the rate.
3. **Abstention balance.** Expected refusals matched at or above 0.70; false refusals on answerable cases at or below 0.15.
4. **Completion.** At least 95% of planned trials complete; infrastructure stops are reported separately and the remainder is never replayed.
5. **Review.** Before the run, the owner signs off a rubric review: each family's pass rule, 3 sampled cases per family, and the grader's handling of abstention. The sign-off is recorded in the project's `decisions.md` as owner review (not independent review).

## Data and rubric review before any run (fake mode, no calls)

- Check every case has exactly one expected action and that graders accept equivalent wording (P02 `invoice_missing` failed three times on an action the corpus could not support until `2ba6520` made missing invoices explicit — corpus defects look like model failures).
- For P05, decide how `json_validate_failed` from the provider is graded. The holdout stopped on it as infrastructure; the proposal is to count it as a case failure (schema axis) and continue, since strict schema is part of the candidate.
- Replay every case through the grader in `LLM_MODE=fake` with oracle outputs (must pass 100%) and with a null model (must fail the rate gate); save both reports.

## Splits

- **P01:** run on the 42 holdout cases (never opened).
- **P02:** run on the 56 holdout cases (never opened). Development is exhausted for tuning.
- **P05:** the 84-case holdout is consumed. Any candidate change informed by it needs a fresh confirmation split: proposal 32 new synthetic cases (8 per model-generated family), authored and owner-reviewed before freeze, never seen by the candidate.

## Capacity and cost (estimates from recorded runs, not measurements)

| Project | Trials | Calls per trial | Provider calls | Tokens (estimate) | Policy-estimated cost |
|---|---|---|---|---|---|
| P01 | 42 × 5 runners = 210 (or 42 Core-only) | 4 | 840 (168 Core-only) | ~290k in / 87k out from the smoke's ~1,150/345 per 4 calls; Core-only ~58k / 17k | ~USD 0.05 (Core-only ~0.01) |
| P02 | 56 | 1 | 56 | ~25k in / 2.5k out (v3: 24 calls ≈ 10k / 0.9k) | ~USD 0.004 |
| P05 | 32 | 4 | 128 | ~66k in / 10k out (holdout: 140 calls ≈ 75k / 12k) | ~USD 0.01 |

Free Groq keys only: `authorized_paid_spend_usd` 0.00, owner total-loss cap USD 5.00. Shared free window about 200k tokens per day, so P01 all-runners spans at least two days; P02 and P05 each fit in one. Billed cost stays UNKNOWN; the estimate uses the policy price table.

## Order and decisions needed

1. Owner: approve or edit the thresholds in "Proposed acceptance criteria".
2. Owner: rubric sign-off per project (fake-mode reports prepared first).
3. Owner: P01 scope — Core-only (168 calls) or all five runners (840 calls).
4. Owner: P05 — approve authoring a 32-case confirmation split.
5. Then one root phase per campaign, in the order P02 (cheapest, unopened holdout), P05 confirmation, P01.
