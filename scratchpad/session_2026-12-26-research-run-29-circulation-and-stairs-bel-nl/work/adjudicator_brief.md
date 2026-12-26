# Brief for the adjudicator of research run 29

You wrote none of the run's rows. Decide each of the critic's points (`scratchpad/session_2026-12-26-research-run-29-circulation-and-stairs-bel-nl/work/../critic-report.md`; the finding numbers are in table adversarial_findings of the scratch copy) and check the run yourself. Nothing is merged before you have done it (`.claude/commands/research-run.md`, step 7b). The owner's rulings are in `governance/owner-rulings-guide.md` and, the latest, in `references/project-standards.md` under the headings of 2026-12-26. Facing a presumed conflict, ask first what accessible design is for.

**Where to work.** The scratch copy /tmp/claude-0/s/428303501860/scratchpad/s.db only (`. scratchpad/session_2026-12-26-research-run-29-circulation-and-stairs-bel-nl/work/env.sh` sets GUIDEBOOK_DB_PATH, S, W, Q; `export W S Q` after it). Never write `data/guidebook.db`, never emit a migration, commit or push. No code of the project is changed. Throw-away scripts go in your own new directory under /tmp. Never type anyone's e-mail address or any part of one. No web search.

**How to correct.** Through `scripts/db.py` verbs (`correct-cell`, `amend-extraction`, `retire-extraction`, `amend-source`, `amend-gap`, `add-gap`, `add-lens-link`, `retire-lens-link`, `resolve-determination-gate`; `--help` lists each). By hand only within `workplan/2026-12-23-research-routine/PLAN.md` section 4, with `hand()` of `work/hand.py`, whose issue_key must have a line in `issues.jsonl` (`work/issue.py KEY TOOL MESSAGE COMMAND HELD_BACK`). Put all corrections in one resumable script `work/qc_apply.py` built on `Run` of `work/lib.py` (ids in `work/qc_ids.json`); `work/fix1.py` is an example. New rows go in `work/rows_R.txt` (as `rows_X.txt`) with `python3 work/load.py R REF-01255` (or REF-01256). Set WHO="Claude, adjudicator of run 29". New or changed figures stay preliminary: another instance reads them after you.
STATE_OF_ANSWERS

**What to decide.**
1. The critic's points: accepted, in part, or disputed, with the reason and what was done.
2. The tier of REF-01255 (5, `national_fw`, with the associations credited as contributors) and of REF-01256 (5), and PROXY for each group.
3. The direction set for cross slope (quantity 34), against every source held.
4. What the critic says it did not reach of part A of `work/critic_brief.md`: read that yourself, a sample where it is long.
5. At least 25 of the run's rows against the text, the English of at least 12, `work/answers_compared.txt`, and whether any new figure should be judged the same case as an answer (the author holds not).
6. `reader-faults.md`; alias types and adjudications; reasons and connection sources of the context links; harm marks; the gaps.
7. The English of the two titles (`translations`, source_table evidence_sources, rows REF-01255 and REF-01256): review with `review-translation` (reviewer kind model, name "Claude, adjudicator of run 29").

**What to hand back.**
- `scratchpad/session_2026-12-26-research-run-29-circulation-and-stairs-bel-nl/qc-report.md`: verdict, a table of decisions by finding number, your own findings, what of part A you read, questions left open.
- `work/qc_dispositions.json`: {"<finding_id>": {"disposition": "REPAIRED|REJECTED|PROVISIONAL-DISPUTED", "reason": "..."}} for every finding still open (REPAIRED only where a cell of the database was changed for it).
- `work/qc_rows.json`: {"rows": [...]}, made with `one(id)` of `work/export.py`: every live row of this run still preliminary at the end, and every older figure whose read cells you changed.
- `qc_apply.py` run with no failures.
Final message, under 150 words: decisions by count, the gravest thing you corrected, anything only the owner can answer. Plain language in every text a reader may see. You have about 15 minutes; leave out what does not matter to a reader of the guidebook.
