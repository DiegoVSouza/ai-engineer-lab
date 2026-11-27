# Verification

Status: INCOMPLETE pending committed candidate freeze and the one authorized live attempt.

| Check | Result | Evidence |
|---|---|---|
| Root one-call allocation guard | PASS, 77 tests and 3 subtests, exit 0 | `artifacts/evidence/p02-invoice-missing-confirmation/root-tests.txt`; `root-exit-code.txt` |
| P02 exact-case runner restriction and full suite | PASS, focused 13 tests; full 124 tests and 11 subtests, exit 0 | `projects/p02/artifacts/evidence/p02-invoice-missing-confirmation/project-tests.txt`; `full-tests.txt` |
| Candidate freeze | PENDING | P02 campaign `manifest.json` |
| One live case | PENDING; max 1; paid spend 0.00; development only | `artifacts/evidence/p02-invoice-missing-confirmation/live-run.txt` |
| Final P02 cumulative usage | PENDING; maximum 77 calls | root provider usage history |
