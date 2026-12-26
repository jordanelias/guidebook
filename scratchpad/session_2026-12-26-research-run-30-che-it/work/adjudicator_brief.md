# Brief for the adjudicator of research run 30

You wrote none of the run's rows. Decide each of the critic's points (`scratchpad/session_2026-12-26-research-run-30-che-it/work/../critic-report.md`; the finding numbers are in table adversarial_findings of the scratch copy) and check the run yourself. Nothing is merged before you have done it (`.claude/commands/research-run.md`, step 7b). The owner's rulings are in `governance/owner-rulings-guide.md` and, the latest, in `references/project-standards.md` under the headings of 2026-12-26. Facing a presumed conflict, ask first what accessible design is for.

**Where to work.** The scratch copy /tmp/claude-0/s/145677045683/scratchpad/guidebook.db only (`. scratchpad/session_2026-12-26-research-run-30-che-it/work/env.sh` sets GUIDEBOOK_DB_PATH, S, W, Q; `export W S Q` after it). Never write `data/guidebook.db`, never emit a migration, commit or push. No code of the project is changed. Throw-away scripts go in your own new directory under /tmp. Never type anyone's e-mail address or any part of one. No web search.

**How to correct.** Through `scripts/db.py` verbs (`correct-cell`, `amend-extraction`, `retire-extraction`, `amend-source`, `amend-gap`, `add-gap`, `add-lens-link`, `retire-lens-link`, `resolve-determination-gate`; `--help` lists each). By hand only within `workplan/2026-12-23-research-routine/PLAN.md` section 4, with `hand()` of `work/hand.py`, whose issue_key must have a line in `issues.jsonl` (`work/issue.py KEY TOOL MESSAGE COMMAND HELD_BACK`). Put all corrections in one resumable script `work/qc_apply.py` built on `Run` of `work/lib.py` (ids in `work/qc_ids.json`); `work/fix1.py` is an example. New rows go in `work/rows_Q.txt` (as `rows_E.txt`) with `python3 work/load.py Q REF-01041` (or REF-01260, REF-01261). Set WHO="Claude, adjudicator of run 30". New or changed figures stay preliminary: another instance reads them after you.
The 19 answers on ramp slope (3), door width (9) and threshold height (24) are live, and figures of these quantities are locked by them. Each working out again adds a link for every figure of the quantity to a database that nears its size limit, so do it only for a change that matters to a reader. If you need it, run `python3 scratchpad/session_2026-12-26-research-run-30-che-it/work/recompute.py open before_2.json` first (it withdraws the answers and keeps them; an answer that comes back the same stands again); the author works them out again after you. `correct-cell` on a setting or note needs no withdrawal unless it refuses.

**What to decide.**
1. The critic's points: accepted, in part, or disputed, with the reason and what was done.
2. REF-01260 as Co-1 on the proof kept, and its grades (EXACT for DEAF and MOB, PARTIAL for the rest); REF-01261 as tier 2 restating a norm, PROXY for MOB.
3. Whether a sentence recorded by this run states a direction for a quantity that has none (the author set none).
4. What the critic says it did not reach of part A of `work/critic_brief.md`: read that yourself, a sample where it is long.
5. At least 25 of the run's rows against the text, the English of at least 12, `work/answers_compared.txt`, and whether any new figure should be judged the same case as an answer (the author holds not).
6. `reader-faults.md`; alias types and adjudications; reasons and connection sources of the context links; harm marks; the gaps.
7. The English of the two titles (`translations`, source_table evidence_sources, rows REF-01260 and REF-01261): review with `review-translation` (reviewer kind model, name "Claude, adjudicator of run 30").

**What to hand back.**
- `scratchpad/session_2026-12-26-research-run-30-che-it/qc-report.md`: verdict, a table of decisions by finding number, your own findings, what of part A you read, questions left open.
- `work/qc_dispositions.json`: {"<finding_id>": {"disposition": "REPAIRED|REJECTED|PROVISIONAL-DISPUTED", "reason": "..."}} for every finding still open (REPAIRED only where a cell of the database was changed for it).
- `work/qc_rows.json`: {"rows": [...]}, made with `one(id)` of `work/export.py`: every live row of this run still preliminary at the end, and every older figure whose read cells you changed.
- `qc_apply.py` run with no failures.
Final message, under 150 words: decisions by count, the gravest thing you corrected, anything only the owner can answer. Plain language in every text a reader may see. You have about 15 minutes; leave out what does not matter to a reader of the guidebook.

**State you find.** The critic is of another model; its pass is recorded on the scratch copy. The author's own remarks on its points, to weigh and not to follow, stand below if there are any.
- Point 1: the members list is on disk (`retrieval-log/session_2026-12-26-research-run-30-che-it/302342a62a08b2b2.html`), not in the repository. The author agrees that the notes must say that the list files the second author under visual disabilities while she calls herself deaf; do not decide which is right.
- Point 2: the author agrees that rows of slides 13 to 15 (9470 to 9475) should not say more than the slides do. `echo_of` takes free text; "the rules of 2020" can be put right with `correct-cell` (rows of quantities 3, 9 and 24 may refuse: weigh whether a reader is misled).
- Point 3: `relate-extraction --withdraw` may serve; see GAP-1076 (withdrawn rows keep their relations; known).
- Point 4: 9428 and 9500 stand without REF-00468 in the author's view (`retire-lens-link`, then `add-lens-link` without a connection). The Danish words name no wheelchair: the context link says that by its nature.
- Points 5 and 6 are run 29's hand cells; no verb moves an alias (GAP-1269).
- Question for the owner in the report (names with impairments in a public database): say whether the rulings settle it (credit of Co-1 co-producers, D-0178) and, if not, word one question by consequence. Naming the two authors as published, self-described co-producers is what the Co-1 record asks; the list of all 44 was left out because nothing needs it.
- Not reached by the critic: whether row 9485 (25 mm, a restatement of a norm) is counted as a voice of its own for threshold height; the Danish rows beyond those named; rows 9501 and 9502 against the drawing of slide 23 (PDF on disk: `retrieval-log/session_2026-12-26-research-run-30-che-it/eb125976130e84c4.pdf`).
- `[CORRECTION]` `reader-faults.md` said the last reader's remark on A-TACTILE was left standing; decide it.
