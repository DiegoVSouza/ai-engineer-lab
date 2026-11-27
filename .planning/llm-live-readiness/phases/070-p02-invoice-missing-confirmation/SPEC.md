# P02 Invoice Missing Confirmation

## Problem

The P02 cumulative development authorization is fully used at 76 calls. Phase 067 corrected the prompt and deterministic evidence for missing invoices, but that correction has not been observed against the live model.

## Authorized scope

- Raise the P02 cumulative development ceiling from 76 to exactly 77 provider calls.
- Add one new sealed campaign with exactly one development trial: `invoice_missing-01`.
- Use the committed phase 067 candidate and the root accounted Groq transport.
- Paid spend authorized: USD 0.00. Holdout and confirmation splits remain unopened.
- No retries, replay, substitution, or additional cases. Any uncertain or non-OK provider attempt consumes the one-call allocation and stops.

## Acceptance criteria

- The root guard admits one new P02 attempt only when the committed phase 070 authorization and exact campaign scope match.
- The P02 runner selects only `invoice_missing-01` and refuses a trial count other than one.
- Fake regressions prove the exact root capacity extension and case selection.
- The candidate is source-bound and committed before live execution.
- The live result and usage reconcile to a final cumulative maximum of 77 attempts.
