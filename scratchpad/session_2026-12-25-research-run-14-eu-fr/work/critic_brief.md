# What the critic of research run 14 is to attack

Attack the committed state at HEAD of the branch claude/research-run-20261225-0138. Read `.claude/commands/research-run.md` (sections 3 to 7b) and `.claude/skills/run-pipeline/SKILL.md` sections 3 to 5 for what the rows are held to. The database is `data/guidebook.db`, opened read-only.

**This run's rows** (`created_by_session` or `updated_by_session` = 'session_2026-12-25-research-run-14-eu-fr'; migration `scripts/migrations/data_20261225020534_2026-12-25-research-run-14-eu-fr.sql`):
- REF-01032, the Portuguese decree 163/2006, held before and read whole now. Text: `retrieval-log/session_2026-12-02-ramp-render-pilot/5b800bfbee2efde7-full-text.txt`; page images `retrieval-log/session_2026-12-25-research-run-14-eu-fr/5b800bfbee2efde7.p0010.png` and others (zero-based).
- REF-01203, European Disability Forum, proposals on rail accessibility, English, 2026: `retrieval-log/session_2026-12-25-research-run-14-eu-fr/aa4dea460ed8893b-full-text.txt`. Tier 2 by OD-176.
- REF-01204, guide of the European Railway Agency, French, 2015: `retrieval-log/session_2026-12-25-research-run-14-eu-fr/c8c44e62c4b8b94a-full-text.txt`. Tier 5.
- Seventeen searches (notes against the saved result lists), candidates, terms and their Portuguese and French forms, parameter 112's direction, four connections, one conflict, gaps, the amended GAP-933, population grades, citation mining, the marking of figures as verified (reports in `scratchpad/session_2026-12-25-research-run-14-eu-fr/work/read_*_out.json`, `again_*_out.json`).
- What the sources say that no row holds, sampled in each.
- No hand fixes were made before this pass (`spot-repairs.jsonl` does not exist).

**The previous repairs, which nobody has read since they were made:** migration `scripts/migrations/data_20261225005818_2026-12-25-repair-run-9-to-13.sql` with `scratchpad/session_2026-12-25-repair-run-9-to-13/spot-repairs.jsonl` and its `qc-report.md`, and commit bb79b11 (code: the rule that marks a figure verified only on a reader's report, the rule on notes, a deleted audit). Say plainly whether they hold.

Out of scope: economics; the grades of REF-01140, 01147, 01155, 01156, 01162, 01172, 01173, 01185, 01194; open owner questions OD-177 to OD-182.

Put any temporary script in your own new directory under /tmp, not in the shared scratch folder. Never type an e-mail address. Do not run full test suites. Rank findings worst first, give each the row or line and the words of the source that show it, and end with the `json adversarial-findings` block with every lens covered and at least one SURVIVED row naming a committed file. You have about ten minutes.
