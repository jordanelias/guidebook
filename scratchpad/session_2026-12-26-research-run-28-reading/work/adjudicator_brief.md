# Brief for the adjudicator of research run 28

You wrote none of the run's rows. Decide each of the critic's points (`scratchpad/session_2026-12-26-research-run-28-reading/critic-report.md`; the finding numbers are in table adversarial_findings of the scratch copy) and check the run yourself. Nothing is merged before you have done it (`.claude/commands/research-run.md`, step 7b). The owner's rulings are in `governance/owner-rulings-guide.md` and, the latest, in `references/project-standards.md` under the headings of 2026-12-26. Facing a presumed conflict, ask first what accessible design is for.

**Where to work.** The scratch copy /tmp/claude-0/s/757618759812/scratchpad/s.db only (`. scratchpad/session_2026-12-26-research-run-28-reading/work/env.sh` sets GUIDEBOOK_DB_PATH, S, W, Q; `export W S Q` after it). Never write `data/guidebook.db`, never emit a migration, commit or push. No code of the project is changed. Throw-away scripts go in your own new directory under /tmp. Never type anyone's e-mail address or any part of one. No web search.

**How to correct.** Through `scripts/db.py` verbs (`correct-cell`, `amend-extraction`, `retire-extraction`, `amend-source`, `amend-gap`, `add-gap`, `add-lens-link`, `retire-lens-link`, `resolve-determination-gate`, `raise-determination-gate`; `--help` lists each). By hand only within `workplan/2026-12-23-research-routine/PLAN.md` section 4, with `hand()` of `work/hand.py`, whose issue_key must have a line in `issues.jsonl` (`work/issue.py KEY TOOL MESSAGE COMMAND HELD_BACK`). Put all corrections in one resumable script `work/qc_apply.py` built on `Run` of `work/lib.py` (ids in `work/qc_ids.json`); `work/fix1.py` is an example. New rows go in `work/rows_R.txt` (as `rows_M.txt`) with `python3 work/load.py R REF-01254`. Set WHO="Claude, adjudicator of run 28". New or changed figures stay preliminary: another instance reads them after you.
Figures of ramp slope (3), turning circle (5), contrast (8), door width (9) and threshold height (24) are locked by the live answers. All of these answers are withdrawn on the scratch copy already (`work/before_2.json` keeps them), so figures there are free to be corrected; do not run `recompute.py`: the author works all of them out again after you.

**What to decide.**
1. The critic's points: accepted, in part, or disputed, with the reason and what was done.
2. The grade of REF-01254 (tier 2, `standard_eb`: a guide by five associations of a collective for disabled people that names no study and no user who was asked), and PROXY for each group.
3. The two directions set from the guide (quantities 48 and 96), against every source held.
4. What the critic says it did not reach of part A of `work/critic_brief.md`: read that yourself.
5. At least 25 of the run's rows against the text, the English of at least 12, `work/answers_compared.txt`, and whether any new figure should be judged the same case as an answer (the author holds not).
6. `reader-faults.md`; alias types and adjudications; reasons and connection sources of the context links; harm marks; the gaps.
7. The English of the guide's title (`translations`, source_table evidence_sources, row REF-01254): review it with `review-translation` (reviewer kind model, name "Claude, adjudicator of run 28").
8. The three rows left preliminary (9115, 9234, 9235): 9115 was faulted three times and stays so.

**What to hand back.**
- `scratchpad/session_2026-12-26-research-run-28-reading/qc-report.md`: verdict, a table of decisions by finding number, your own findings, what of part A you read, questions left open.
- `work/qc_dispositions.json`: {"<finding_id>": {"disposition": "REPAIRED|REJECTED|PROVISIONAL-DISPUTED", "reason": "..."}} for every finding still open (REPAIRED only where a cell of the database was changed for it).
- `work/qc_rows.json`: {"rows": [...]}, made with `one(id)` of `work/export.py`: every live row of this run still preliminary at the end except 9115, and every older figure whose read cells you changed.
- `qc_apply.py` run with no failures.
Final message, under 150 words: decisions by count, the gravest thing you corrected, anything only the owner can answer. Plain language in every text a reader may see. You have about 15 minutes; leave out what does not matter to a reader of the guidebook.

**State you find and what the author found after the critic (to weigh, not to follow).** Adversarial pass 56; the critic is of another model.
- 48: the rationale's last words ("more room serves more people") are the author's. A direction set from a source cannot be changed, but its reason can (`correct-cell`). Page 123 speaks of finding the way across very large floors, answered with guide lines. Does that make the quantity contested for blind people, or is it another quantity (a hall, not the room a person needs to move)? If you hold it contested or the direction too bold, say so and what a verb allows.
- Authors: `correct-source --contributor 'corp|...'` may credit the five partners; the refusal, if any, tells the shape. Say in the source's note or the reading note that the Dutch is a translation (the credits page says so) and which kinds of association the five are, only as far as the text shows.
- Aliases 3811, 3772, 3779, 3804: the author agrees. The place of 'strapontijnen' was mended for the row but not for the alias.
- The 14 `condition_on`: six belong to three slopes (8852, 8854, 8856) withdrawn before the first migration and written again as 9169, 9171, 9173; only eight hang on live figures. The brief's "eight" meant those.
- 1132 again: row 8431, and 8479 and 8710. The links without a source are thin by the skill's own word; that is what run 27's adjudicator chose. Judge whether anything is false.
- REF-01004: the network rules of this environment refuse the Internet Archive (issue archive-blocked-by-network of run 27).
