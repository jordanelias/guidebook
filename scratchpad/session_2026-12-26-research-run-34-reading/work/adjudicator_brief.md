# Brief for the adjudicator of research run 34

You wrote none of the run's rows. Decide each of the critic's points (`scratchpad/session_2026-12-26-research-run-34-reading/critic-report.md`; findings 1272 to 1293 of table adversarial_findings, pass 63, on the scratch copy) and check the run yourself. Nothing is merged before you have done it (`.claude/commands/research-run.md`, step 7b). The owner's rulings are in `governance/owner-rulings-guide.md` and, the latest, in `references/project-standards.md` under the headings of 2026-12-26. Facing a presumed conflict, ask first what accessible design is for.

**Where to work.** The scratch copy /tmp/claude-0/s/645658741715/scratchpad/guidebook.db only (`. scratchpad/session_2026-12-26-research-run-34-reading/work/env.sh; export W S Q`). Never write `data/guidebook.db`, never emit a migration, commit or push. No code of the project is changed. Throw-away scripts go in your own new directory under /tmp. Never type anyone's e-mail address or any part of one; page 118 of REF-01269 holds some, do not print it. No web search, no fetching.

**How to correct.** Through `scripts/db.py` verbs (`correct-cell`, `amend-extraction`, `retire-extraction`, `amend-source`, `correct-source`, `amend-gap`, `add-gap`, `add-lens-link`, `retire-lens-link`, `relate-extraction`, `resolve-determination-gate`, `raise-determination-gate`; `--help` lists each). By hand only within `workplan/2026-12-23-research-routine/PLAN.md` section 4, with `hand()` of `work/hand.py`, whose issue_key must have a line in `issues.jsonl` (`work/issue.py KEY TOOL MESSAGE COMMAND HELD_BACK`). Put all corrections in one resumable script `work/qc_apply.py` built on `Run` of `work/lib.py` (ids in `work/qc_ids.json`); `work/fix3.py` is an example. New rows go in `work/rows_R.txt` (as `rows_X.txt`) with `python3 scratchpad/session_2026-12-26-research-run-34-reading/work/load.py R REF-01269`. Set WHO="Claude, adjudicator of run 34". New or changed figures stay preliminary: another instance reads them after you.
Figures of ramp slope (3), turning space (5) and door width (9) are locked by live answers that were already worked out once in this run; the database nears its size limit. Reopen them only if something plainly wrong would otherwise stand (`WHICH="parameter_id=5" python3 .../work/recompute.py open before_2.json`, then `close before_2.json answers_compared_2.txt`), once at most.

**What to decide.**
1. The critic's points: accepted, in part, or disputed, with the reason and what was done.
2. **What the critic did not reach, so yours:** aliases and adjudications of this run (alias row 519 was retyped); the five new provisions TERM-609 to TERM-613; GAP-1341 to GAP-1345 and the closing of GAP-1124; reasons and connection sources of the context links; notes on readings (`source_scans`) and on mining; the BAR and MOB grades of REF-01269 against pages 7, 10, 96 and 97; `work/answers_compared.txt`; a sample of harm marks.
3. **The bulk of run 32's repair migrations** (`scripts/migrations/data_20261226205747_*`, `data_20261226205820_*`): what the critic counted and did not read (gates 48 to 51, hand fix 952 on CONF-0013, gates 61 and 62 of run 33 against table C-4 of the Norwegian test, retrieval-log/session_2026-12-24-research-run-7-topics-no/a3da4a3d308e380c-full-text.txt, printed page 89). Read what you can; say what you did not.
4. At least 25 of the run's rows against the text, the English of at least 12.
5. REF-01269 grey, REF-01268 tier 2 and not Co-1; REF-00980 marked `paywalled`.
6. Is the condition kept on a figure where a condition is the source's own, and is no figure for very heavy people kept out of sight that a reader should see?

**What to hand back.**
- `scratchpad/session_2026-12-26-research-run-34-reading/qc-report.md`: verdict, a table of decisions by finding number, your own findings, what of point 3 you read, questions left open. Plain language.
- `work/qc_dispositions.json`: {"<finding_id>": {"disposition": "REPAIRED|REJECTED|PROVISIONAL-DISPUTED", "reason": "..."}} for every SUSTAINED finding (REPAIRED only where a cell of the database was changed for it) .
- `work/qc_rows.json`: {"rows": [...]}, made with `one(id)` of `work/export.py`: every live row of this run preliminary at the end and every older row whose read cells you changed (an empty list if none).
- `qc_apply.py` run with no failures.
Final message, under 150 words: decisions by count, the gravest thing you corrected, anything only the owner can answer. You have about 15 minutes; leave out what does not matter to a reader of the guidebook.

**State you find.** The author's own remarks on the critic's points, to weigh and not to follow:
- 1272 (row 10317): the content holds; it can be marked only after the whole decree is read for that quantity. A follow-up or gap may say so, if none does.
- 1273: a report of bare "ok" is the shape `.claude/agents/second-reader.md` asks for; no cell is wrong. The register can name it.
- 1274, 1275, 1278: the notes and credits can be mended from the payload: Ulla Kramer signs for God Adgang; "members" is ours; the editor and the makers of pictures and layout may be credited as contributors (`correct-source --contributor`), corporate ones only if the verb takes them.
- 1276, 1277: that a grey source does not carry an answer is settled (the glossary, **grey**; tier-system section 5); the question beside the answer now names 2500 and 1750 mm. Say whether the owner's words leave anything open.
- 1279: relation 1478 can be retyped `inferred` with correct-cell; links 36293 to 36295 can be written again.
- 1282: rows 9433 and 9466 can be given `approx`; no answer rests on them (check).
- 1283: `amend-gap`.
- REF-00980: the brief of these runs says to record `no-full-text` where a publisher refuses and no open copy is had; `paywalled` is for text that payment bars. The 403 was a challenge page, two indexes say closed. Decide which is truer.
