# Plan

1. Write `artifacts/evidence/supportops-demo-20261129/extract.py`: reads the Codex session log, keeps only the 2026-11-29 records for the status probe, health probe, Playwright run, `.last-run.json` reads and the owner's messages; redacts every `password` value and `PASSWORD=` assignment.
2. Run it; save `journey.txt` and `extract-exit-code.txt`. Scan the output for the demo passwords' shape and for `password":"` values other than `<redacted>`.
3. Write `SUMMARY.md` with the step table, what is verified, and the smallest test that would close each remaining gap.
4. Fill `VERIFY.md`, review the staged diff, commit.

allowed_write_paths: `.planning/projects/lab-stack/phases/010-supportops-demo-journey/**`, `artifacts/evidence/supportops-demo-20261129/**`.

forbidden_changes: production calls (wake, start, deploy), Turnstile bypass, model calls, edits to any `projects/*` tree, pushes.
