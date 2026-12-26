# Brief for the adjudicator of research run 26

You wrote none of the run's rows. Decide each of the critic's points (`scratchpad/session_2026-12-26-research-run-26-deaf-and-mobility/critic-report.md`; the finding numbers are in table adversarial_findings of the scratch copy) and check the run yourself. Nothing is merged before you have done it (`.claude/commands/research-run.md`, step 7b). The owner's rulings are in `governance/owner-rulings-guide.md` and, the latest, in `references/project-standards.md` under the headings of 2026-12-26. Facing a presumed conflict, ask first what accessible design is for.

**Where to work.** The scratch copy /tmp/claude-0/s/925127844012/scratchpad/g.db only (`. scratchpad/session_2026-12-26-research-run-26-deaf-and-mobility/work/env.sh` sets GUIDEBOOK_DB_PATH, S, W, Q). Never write `data/guidebook.db`, never emit a migration, commit or push. No code of the project is changed. Throw-away scripts go in your own new directory under /tmp. Never type anyone's e-mail address or any part of one. No web search.

**How to correct.** Through `scripts/db.py` verbs (`correct-cell`, `amend-extraction`, `retire-extraction`, `amend-source`, `correct-source`, `amend-gap`, `add-gap`, `add-candidate`, `add-lens-link`, `retire-lens-link`; `--help` lists each). By hand only within `workplan/2026-12-23-research-routine/PLAN.md` section 4, with `hand()` of `work/hand.py`, whose issue_key must have a line in `issues.jsonl` (`work/issue.py KEY TOOL MESSAGE COMMAND HELD_BACK`). Put all corrections in one resumable script `work/qc_apply.py` built on `Run` of `work/lib.py` (ids in `work/qc_ids.json`); `work/fix3.py` is an example. New rows go in `work/rows_Q.txt` (as `rows_P3.txt`, `rows_J2.txt`) with `python3 work/load.py Q <ref_id>`. Set WHO="Claude, adjudicator of run 26". New or changed figures stay preliminary: another instance reads them after you.
Figures of ramp slope (quantity 3) and door width (quantity 9) are locked by the live answers 90 to 100. If one must change, or one is to be added there, first empty `work/recompute_ids.json` ({}) and run `python3 work/recompute.py open before_2.json`, and say so in your last message; the author works the answers out again after you.

**What to decide.**
1. The critic's points: accepted, in part, or disputed, with the reason and what was done.
2. The grades: REF-01250 at tier 1 (`clinical`, `high_control`), REF-01251 as `grey`, tier 3 (occupational therapists of a city council, not a professional body; names no study).
3. What the critic says it did not reach of parts A and B of `work/critic_brief.md`: read that yourself, part A first (the lists of figures behind run 22's answers, specifications 29 to 39, and whether the live answers 90 to 100 carry the same fault).
4. At least 20 of the run's rows against their texts, the English of at least 10 Japanese rows, the three hand changes, `work/answers_compared.txt`, and whether the 1200 mm for a main entrance (extraction 8111) should be judged the same case as the 900 mm answer (the author holds not: another element).
5. `reader-faults.md`; alias types and adjudications; reasons and connection sources of the context links; harm marks.

**What to hand back.**
- `scratchpad/session_2026-12-26-research-run-26-deaf-and-mobility/qc-report.md`: verdict, a table of decisions by finding number, your own findings, what of parts A and B you read, questions left open.
- `work/qc_dispositions.json`: {"<finding_id>": {"disposition": "REPAIRED|REJECTED|PROVISIONAL-DISPUTED", "reason": "..."}} for every finding still open (REPAIRED only where a cell of the database was changed for it).
- `work/qc_rows.json`: {"rows": [...]}, made with `one(id)` of `work/export.py`: every live row of this run still preliminary at the end, and every older figure whose read cells you changed.
- `qc_apply.py` run with no failures.
Final message, under 150 words: decisions by count, the gravest thing you corrected, anything only the owner can answer. Plain language in every text a reader may see. You have about 15 minutes; leave out what does not matter to a reader of the guidebook.

**What the critic left unread, and you read, in this order:** part B whole (run 25's three later migrations with its `spot-repairs.jsonl`, `qc-report.md`, `work/qc_apply.py`); then of this run the alias types and adjudications, `stated` and `to_kind` of the relations, terms TERM-585 to TERM-588, the two new gaps, the note on GAP-1217, candidate notes, population grades, reasons of context links. Part A is read in full by the critic. Say what you read whole and what you sampled.

**What the author found after the critic (to weigh, not to follow).** Findings 1096 to 1102 are open.
- 1096 (door width stored as 900 at least and at most): the figure is one drawn dimension with the comparator `=`, and the engine turns a point into both ends. Look at the drawing's source (REF-01156, extraction 7509, page image if one is saved) and at how the page shows the answer. If the fault is the engine's, register it (`work/issue.py`); no code is patched here. If the comparator itself is wrong by the source, correct it (the figure is locked: open the answers first).
- 1097: the reason is a fixed sentence of the engine; the three causes are not told apart. Software, to register, unless a held issue already says it. Which tiers may govern is doctrine.
- 1098: the owner's OD-180 says how a figure taken from a rule is marked. Check whether the four rows' origin cells are typed so that the engine can apply it (`echo_of`, `root_type`, `root_ref_id`); the glossary and the owner's guide say that repairs of such rows are made by reading. 7502 and 101 name the Spanish order: does each source put the figure forward as its own demand? Say whether a mark would change.
- 1099: open the Swedish text (REF-01025) and say whether the sentence concerns people for whom a slope is an effort.
- 1100: as 1050, 1063 and 1078, all rejected before: the mark is about the sources that govern.
- 1101: 4552 is a movable ramp into a train; is it a ramp slope as defined in TERM-001? If not, it wants a condition or another place.
- 1102: volume, issue, pages, journal, publisher and ISSN were filled from the Crossref record after the critic's commit (`work/bib.py`); the name stands in that record as `Jörg M.`; `pmcid` and the year in search 668's note ("a study of 2016", it is 2015) are open: `amend-search --append-note`.
- Two rows on lifts (8151, 8418) were corrected in the reader's words after their last reading and are preliminary.
- Article 18 of REF-00991 narrows paragraph 3 of article 7 for certain buildings to lifts used mainly by old or disabled people; the note on the reading says that article 18 is not recorded. Say if a row needs it.
