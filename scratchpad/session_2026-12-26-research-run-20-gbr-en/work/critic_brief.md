# What the critic of research run 20 is to attack

Attack the committed state at HEAD of the current branch. Read `.claude/commands/research-run.md` (sections 3 to 7b) and `.claude/skills/run-pipeline/SKILL.md` sections 3 to 5 for what the rows are held to. The database is `data/guidebook.db`, opened read-only.

**This run's rows** (`created_by_session` or `updated_by_session` = 'session_2026-12-26-research-run-20-gbr-en'), in the migration of that name under `scripts/migrations/`.
- REF-01018, the Irish Technical Guidance Document M 2022 (tier 6), 180 pages, read whole. In the held PDF the lettered lists are pictures, which the older saved text lacks without a word. The new text, `retrieval-log/session_2026-12-26-research-run-20-gbr-en/e6042db0542ad404-page-text.txt`, was put together by `scratchpad/session_2026-12-26-research-run-20-gbr-en/work/pages.py`, `text.py` and `diagrams.txt` (OCR, and labels of drawings by eye). Is it faithful? Sample it against the PDF itself, `retrieval-log/session_2026-09-28-research-batch-22-selection/e6042db0542ad404.pdf`; page pictures are in `/tmp/claude-0/s/270341089238/scratchpad/pages/pNNN.png` (NNN from one, as in the text).
- **Start your sample with the cells no second reader was asked about:** the types of the new aliases (`term_aliases`) with their adjudications, the `stated` and `to_kind` of the relations, the topic links, the settings of the nine older rows of the source (81, 126, 127, 132 to 134, 229 to 231), the two directions set (parameters 8 and 70), the new gaps.
- Six web searches (notes against the saved result lists) and the sixteen candidates staged from them.
- The reports of the second readers, `scratchpad/session_2026-12-26-research-run-20-gbr-en/work/*_out.json`; faults not applied: `reader-faults.md` in the session folder. A figure changed after it was read must have been read again as it stands.
- What the source says that no row and no gap holds, sampled.
- Hand fixes: `spot-repairs.jsonl` of the session folder, if it exists.

**What was written to main or to this branch since the last research run's first migration, which no critic has read:** run 19's repairs, `data_20261226045931` and `data_20261226045933`, both of 2026-12-26-research-run-19-reading, with `scratchpad/session_2026-12-26-research-run-19-reading/spot-repairs.jsonl` and `qc-report.md`. Say plainly whether each holds.

Out of scope: economics; the grades of REF-01140, 01147, 01155, 01156, 01162, 01172, 01173, 01185, 01194; that statements on provisions stay preliminary (GAP-1054).

If you search the web, write what you expect to find before each search, in your report. Put any temporary script in your own new directory under /tmp. Never type an e-mail address, nor any part of one, nor search for one. Do not run full test suites. Rank findings worst first, give each the row or line and the words of the source that show it, and end with the `json adversarial-findings` block with every lens covered and at least one SURVIVED row naming a committed file. You have about ten minutes.
