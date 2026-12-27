# Brief for the adjudicator of research run 35

You wrote none of the run's rows. Decide each of the critic's points (`scratchpad/session_2026-12-26-research-run-35-circulation-stairs-da/critic-report.md`; findings 1294 to 1318 of table adversarial_findings, pass 64, on the scratch copy) and check the run yourself. Nothing is merged before you have done it (`.claude/commands/research-run.md`, step 7b). The owner's rulings are in `governance/owner-rulings-guide.md` and, the latest, in `references/project-standards.md` under the headings of 2026-12-26. Facing a presumed conflict, ask first what accessible design is for.

**Where to work.** The scratch copy /tmp/claude-0/s/618598023252/scratchpad/guidebook.db only (`. scratchpad/session_2026-12-26-research-run-35-circulation-stairs-da/work/env.sh; export W S Q`). Never write `data/guidebook.db`, never emit a migration, commit or push. No code of the project is changed. Throw-away scripts go in your own new directory under /tmp. Never type anyone's e-mail address or any part of one or the owner's name, in any command or file, not even to check that it is absent. No web search, no fetching.

**How to correct.** Through `scripts/db.py` verbs (`correct-cell`, `amend-extraction`, `retire-extraction`, `amend-source`, `correct-source`, `amend-gap`, `add-gap`, `add-lens-link`, `retire-lens-link`, `relate-extraction`, `resolve-determination-gate`, `raise-determination-gate`; `--help` lists each). By hand only within `workplan/2026-12-23-research-routine/PLAN.md` section 4, with `hand()` of `work/hand.py`, whose issue_key must have a line in `issues.jsonl` (`work/issue.py KEY TOOL MESSAGE COMMAND HELD_BACK`). Put all corrections in one resumable script `work/qc_apply.py` built on `Run` of `work/lib.py` (ids in `work/qc_ids.json`); `work/fix1.py`, `work/fix2.py` and run 34's `qc_apply.py` are examples. Set WHO="Claude, adjudicator of run 35". New or changed figures stay preliminary: another instance reads them after you. Many links can share one mended reason: change the reason in place if a verb allows it, rather than retiring and rewriting; the database is near its size limit.
The 29 live answers on ramp slope (3), contrast (8), cross slope (34), path slope (66), protrusion (77) and lowest edge (78) were worked out once in this run. Reopen them only if something plainly wrong would otherwise stand, once at most (`work/recompute.py`).

**Sources.** Full texts in `retrieval-log/session_2026-12-26-research-run-35-circulation-stairs-da/`: `e1ebf8c5bfa8b8fc-full-text.txt` = REF-01270 (the Danish road directorate's handbook, 2023), `83ba686fdfdc7e28-full-text.txt` = REF-01271 (survey of mobility teachers, 2020). REF-01269's text is in run 34's folder of retrieval-log, `c0c043b0b5fec5b5-full-text.txt` (page 118 holds personal addresses: do not print it).

**What to decide.**
1. The critic's points: accepted, in part, or disputed, with the reason and what was done.
2. **What the critic did not reach, so yours:** every harm mark of this run (`harm_finding`, and the `insufficient` relations); at least 25 of the run's rows against the text, the English of at least 12; the rationales of the term adjudications; the six declined quantities; the population grades of REF-01271; terms TERM-614 to TERM-620 with parameter 162; GAP-1356 to GAP-1358 and the change to GAP-1331; `work/answers_compared.txt`; the swap in table 6 told in `reader-faults.md`.
3. REF-01270 tier 5 and REF-01271 tier 3, neither Co-1 (finding 1303): look it up in `governance/owner-rulings-guide.md`, the rulings of the ledger on co-production, and `sessions/` with `git grep`. If the record settles it, say how and cite it; only if it does not, word the one question for the owner in plain English by its consequences (the author gives it the number).
4. Is the condition kept on a figure where a condition is the source's own?

**What to hand back.**
- `scratchpad/session_2026-12-26-research-run-35-circulation-stairs-da/qc-report.md`: verdict, a table of decisions by finding number, your own findings, what you read and did not read, questions left open. Plain Canadian English.
- `work/qc_dispositions.json`: {"<finding_id>": {"disposition": "REPAIRED|REJECTED|PROVISIONAL-DISPUTED", "reason": "..."}} for every SUSTAINED finding (REPAIRED only where a cell of the database was changed for it).
- `work/qc_rows.json`: {"rows": [...]}, made with `one(id)` of `work/export.py`: every live row of this run preliminary at the end and every older row whose read cells you changed (an empty list if none).
- `qc_apply.py` run with no failures.
Final message, under 150 words: decisions by count, the gravest thing you corrected, anything only the owner can answer. You have about 15 minutes; leave out what does not matter to a reader of the guidebook.

**State you find.** The author's own remarks, to weigh and not to follow:
- 1294, 1308: the content of the links holds for most rows, the stated reason does not; row 11070's link to people with cognitive impairment has no ground in its section. Some rows the critic names (10960, 11007, 11008, 11190) are already withdrawn or rewritten.
- 1295: retype them (PART or the like, from the column's own CHECK) or withdraw them.
- 1298: `amend-gap` GAP-1342; the gate's own figures hold.
- 1299: credit the maker of the drawings as run 34 did for REF-01269. `add-source` takes no ISBN (GAP-1352).
- 1300, 1301: say it in a note where a verb takes one; no column holds a maker's organisation.
- 1312: the brief of these runs says to record `no-full-text` where a publisher refuses and no open copy is had, and the permission check denied the request to the Internet Archive, which may not be tried another way. A gap may keep the source in sight.
- 1314: the 2023 edition replaces sections 1, 2, 3, 6 and 7; sections 4, 5, 8 and 9 went to another handbook the project does not hold (GAP-1358). Superseding is by whole source; say whether that is enough or what the reader would lose.
- 1316, 1317: facts of order and of another run's report; no cell is wrong.
- 1318: page labels, one relation's quote and one definition can be mended.
