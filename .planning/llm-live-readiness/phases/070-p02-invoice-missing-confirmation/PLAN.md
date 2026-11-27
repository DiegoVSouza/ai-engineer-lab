# Plan

## Allowed write paths

- `scripts/harness/live_free_account.py`
- `scripts/harness/test_live_free_account.py`
- `.planning/llm-live-readiness/phases/070-p02-invoice-missing-confirmation/**`
- `projects/p02/scripts/campaign_execution.py`
- `projects/p02/scripts/run_live_campaign.py`
- `projects/p02/evals/live-execution.json`
- `projects/p02/tests/test_campaign_execution.py`
- `projects/p02/.planning/phases/068-invoice-missing-confirmation/**`
- New output under `projects/p02/artifacts/evals/live/p02-dev-v5-invoice-missing/`
- Root evidence under `artifacts/evidence/p02-invoice-missing-confirmation/`

## Forbidden

No edits to historical live reports, ledgers, datasets, holdout data, or unrelated work. No retries or use of any case besides `invoice_missing-01`. Maximum one new provider request and USD 0.00 paid spend.

## Tasks

1. Add root guard and P02 runner regressions for the exact 76-to-77 allocation and one-case/one-trial restriction; run them red.
2. Add the explicit root authorization, narrowly scoped guard admission, and sealed P02 campaign selection; run focused and full fake suites.
3. Commit root authorization/guard, then commit the P02 candidate and phase; freeze the candidate and verify its exact case, source fingerprint, and one-call limits.
4. Run the single live confirmation once, reconcile the provider ledger, record exit/output evidence, update verification, and commit results.

## Validation and stop conditions

- Root: `uv run --project . --with pytest python -m pytest scripts/harness/test_live_free_account.py -q`
- P02: `uv run --with pytest python -m pytest tests/test_campaign_execution.py -q`
- P02 full suite: `uv run --with pytest python -m pytest tests -q`
- Stop on any candidate, account, source, model access, rate-limit, reservation, receipt, or usage uncertainty. Do not replay or retry.
