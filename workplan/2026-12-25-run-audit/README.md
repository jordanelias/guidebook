# Audit of the research runs of 23–25 December 2026

**Purpose** (owner, 2026-12-25): collate every register, log, error, issue, solution and hand edit of the
research sessions of the past days; audit them top-down and bottom-up with the two passes reconciled;
plan the code changes; have them checked adversarially; then make them.

**Run:** `python3 workplan/2026-12-25-run-audit/collate.py` (window and paths in `config.json`).

| Path | What it is |
|---|---|
| `derived/items.jsonl`, `derived/register.md` | generated; never edited. Sources: the database register (`gaps`, `gap_occurrences`, `gap_handfixes`, `adversarial_findings`), `scratchpad/*/` logs, `transcripts/` |
| `AUDIT.md`, `handshake.json` | the audit and the reconciliation of its two passes |
| `PLAN.md` | the planned code changes |
| `CRITIC.md` | the adversarial check of the plan |

**Not covered:** research run 15, still running when this was collated; re-run `collate.py` to take it in.
