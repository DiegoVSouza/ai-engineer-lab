# Specification

Consolidate the proof of the public SupportOps demo journey P07 (Pages entry) -> P06 (console on Fly) -> P05 (API on Fly) that the owner and a Codex session performed on 2026-11-29, without re-running production.

The only saved artifact was `projects/p06/test-results/.last-run.json` (`passed`, no spec name, target or log). The command, its target and its output exist only in the Codex session log `~/.codex/sessions/2026/11/23/rollout-2026-11-23T18-03-45-01a20a38-cef3-7321-843d-69bfe35161cf.jsonl`. This phase extracts a redacted, content-limited excerpt into `artifacts/` so the result is bound to a dated execution.

Acceptance:

1. Each step has a timestamped record: stack sleeping before, owner start through the Pages Turnstile UI, stack awake, console/API health, Playwright run (command, target, exit code, output).
2. No demo password or token appears in the evidence (redaction checked by a scan).
3. The evidence states exactly what the test verified and what it did not (AI triage, run visualization, Turnstile server-side verification log).
4. No production action, no model call, no publish.
