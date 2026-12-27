# Brief for the adjudicator of research run 36

You wrote none of the run's rows. Decide each of the critic's points (`scratchpad/session_2026-12-27-research-run-36-spain-es/critic-report.md`; findings 1319 to 1335 of table adversarial_findings, pass 65, on the scratch copy) and check the run yourself. Nothing is merged before you have done it (`.claude/commands/research-run.md`, step 7b). The owner's rulings are in `governance/owner-rulings-guide.md` and, the latest, in `references/project-standards.md` under the headings of 2026-12-26. Facing a presumed conflict, ask first what accessible design is for.

**Where to work.** The scratch copy /tmp/claude-0/s/454846901495/scratchpad/g.db only (`. scratchpad/session_2026-12-27-research-run-36-spain-es/work/env.sh; export W S Q`). Never write `data/guidebook.db`, never emit a migration, commit or push. No code of the project is changed. Throw-away scripts go in your own new directory under /tmp. Never type anyone's e-mail address or any part of one or the owner's name, in any command or file, not even to check that it is absent. No web search, no fetching.

**How to correct.** Through `scripts/db.py` verbs (`correct-cell`, `amend-extraction`, `retire-extraction`, `amend-source`, `correct-source`, `amend-gap`, `add-gap`, `add-lens-link`, `retire-lens-link`, `relate-extraction`, `add-population-match`; `--help` lists each). By hand only within `workplan/2026-12-23-research-routine/PLAN.md` section 4, with `hand()` of `work/hand.py`, whose issue_key must have a line in `issues.jsonl` (`work/issue.py KEY TOOL MESSAGE COMMAND HELD_BACK`). Put all corrections in one resumable script `work/qc_apply.py` built on `Run` of `work/lib.py` (ids in `work/qc_ids.json`; start the file afresh, the copy that lies there is run 35's); `work/fix1.py` is an example. Set WHO="Claude, adjudicator of run 36". New or changed figures stay preliminary: another instance reads them after you. The database has a size limit: keep repairs lean.
The five live answers on ramp slope (3) were worked out once in this run. Do not reopen them; if something plainly wrong would otherwise stand, say so. **Do not add or retire a row of a quantity that has live answers (5, 8, 9, 24, 30, 34, 66, 77, 78 and 3).** Their lens links are frozen into those answers too.

**Sources.** Full texts in `retrieval-log/session_2026-12-27-research-run-36-spain-es/`: `c72710dd26e98115-full-text.txt` = REF-00986, `320a3d263fa4b99d-full-text.txt` = REF-01272 (royal decree 707/2026), `5e18e04953c2c435-full-text.txt` = REF-01273 (guide of Plena inclusión). REF-01270: `retrieval-log/session_2026-12-26-research-run-35-circulation-stairs-da/e1ebf8c5bfa8b8fc-full-text.txt`. Some pages hold addresses of institutions: do not print them.

**What to decide.**
1. The critic's points: accepted, in part, or disputed, with the reason and what was done.
2. **What the critic did not reach, so yours:** the notes of searches 737 to 747 against their saved lists, and whether their wording was fit to find what they asked for; the aliases and term adjudications of this run; the seven new terms TERM-621 to TERM-627 (is one held under another name?); GAP-1365 to GAP-1368; the three links that name REF-01028; the population grades; every harm mark of this run; at least 25 rows against the text (most of them of REF-01273) and the English of at least 12; the notes on readings and mining.
3. REF-01273, tier 2 and not Co-1 (finding 1332): look it up in the rulings (OD-176, OD-177, OD-178 among them). If the record settles it, say how and cite it; only if it does not, word the one question for the owner in plain English by its consequences (it would be OD-199).
4. Is the condition kept on a statement where a condition is the source's own?

**What to hand back.**
- `scratchpad/session_2026-12-27-research-run-36-spain-es/qc-report.md`: verdict, a table of decisions by finding number, your own findings, what you read and did not read, questions left open. Plain Canadian English.
- `work/qc_dispositions.json`: {"<finding_id>": {"disposition": "REPAIRED|REJECTED|PROVISIONAL-DISPUTED", "reason": "..."}} for every SUSTAINED finding (REPAIRED only where a cell of the database was changed for it).
- `work/qc_rows.json`: {"rows": [...]}, made with `one(id)` of `work/export.py`: every live row of this run preliminary at the end and every older row whose read cells you changed (an empty list if none).
- `qc_apply.py` run with no failures.
Final message, under 150 words: decisions by count, the gravest thing you corrected, anything only the owner can answer. You have about 15 minutes; leave out what does not matter to a reader of the guidebook.

**State you find.** The author's own remarks, to weigh and not to follow:
- 1319: `load.py` passed the source's own number as the connecting source on every context link of the two Spanish sources. For the rows whose reason says that the regulation names no group, no source connects them: the honest state is a link without one (thin). Does a verb empty that cell in place, or is it retire and add again? The same question holds for links to MOB and to needs (art. 4.2) whose reason is our own judgment.
- 1321, 1325: the reasons are true or nearly; the basis words are cut short. Weigh whether a link to A-NOSIGHT should stand on advice for people who have some sight left.
- 1322: it is what the verb writes, as the owner's order on logged corrections asks; a matter for a tooling session, if at all.
- 1323: the grade PROXY stands; it can take its note from the study's own section on limitations. The grade row has a verb for its note (`correct-cell`).
- 1324: the hedge is in the setting; is the harm mark one too many?
