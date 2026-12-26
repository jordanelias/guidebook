# Brief for the adjudicator of research run 31

You wrote none of the run's rows. Decide each of the critic's points (`scratchpad/session_2026-12-26-research-run-31-reading/work/../critic-report.md`; the finding numbers are in table adversarial_findings of the scratch copy) and check the run yourself. Nothing is merged before you have done it (`.claude/commands/research-run.md`, step 7b). The owner's rulings are in `governance/owner-rulings-guide.md` and, the latest, in `references/project-standards.md` under the headings of 2026-12-26. Facing a presumed conflict, ask first what accessible design is for.

**Where to work.** The scratch copy /tmp/claude-0/s/211494870306/scratchpad/run31.db only (`. scratchpad/session_2026-12-26-research-run-31-reading/work/env.sh` sets GUIDEBOOK_DB_PATH, S, W, Q; `export W S Q` after it). Never write `data/guidebook.db`, never emit a migration, commit or push. No code of the project is changed. Throw-away scripts go in your own new directory under /tmp. Never type anyone's e-mail address or any part of one. No web search.

**How to correct.** Through `scripts/db.py` verbs (`correct-cell`, `amend-extraction`, `retire-extraction`, `amend-source`, `amend-gap`, `add-gap`, `add-lens-link`, `retire-lens-link`, `resolve-determination-gate`; `--help` lists each). By hand only within `workplan/2026-12-23-research-routine/PLAN.md` section 4, with `hand()` of `work/hand.py`, whose issue_key must have a line in `issues.jsonl` (`work/issue.py KEY TOOL MESSAGE COMMAND HELD_BACK`). Put all corrections in one resumable script `work/qc_apply.py` built on `Run` of `work/lib.py` (ids in `work/qc_ids.json`); `work/fix1.py` is an example. New rows go in `work/rows_Q.txt` (as `rows_E.txt`) with `python3 work/load.py Q REF-01263` (or REF-01262, REF-00522). Set WHO="Claude, adjudicator of run 31". New or changed figures stay preliminary: another instance reads them after you.
The 25 answers on ramp slope (3), turning circle (5), contrast (8), door width (9) and threshold height (24) are live, and figures of these quantities are locked by them. Each working out again adds a link for every figure of the quantity to a database that nears its size limit, so do it only for a change that matters to a reader. If you need it, run `python3 scratchpad/session_2026-12-26-research-run-31-reading/work/recompute.py open before_2.json` first (it withdraws the answers and keeps them; an answer that comes back the same stands again); the author works them out again after you. `correct-cell` on a setting or note needs no withdrawal unless it refuses.

**What to decide.**
1. The critic's points: accepted, in part, or disputed, with the reason and what was done.
2. REF-01262 as Co-1 on the proof kept, and its grades (EXACT for MOB, PARTIAL for the rest); REF-01263, one section of a handbook, as a tier 6 source read whole.
3. Whether a sentence recorded by this run states a direction for a quantity that has none (the author set none).
4. What the critic says it did not reach of part A of `work/critic_brief.md`: read that yourself, a sample where it is long.
5. At least 25 of the run's rows against the text, the English of at least 12, `work/answers_compared.txt`, and whether any new figure should be judged the same case as an answer (the author holds not).
6. `reader-faults.md`; alias types and adjudications; reasons and connection sources of the context links; harm marks; the gaps.
7. The English of one title (`translations`, source_table evidence_sources, row REF-01262): review with `review-translation` (reviewer kind model, name "Claude, adjudicator of run 31").
8. One row stands preliminary because it was written after the last reading (TERM-237, a door leaf or window frame that opens across a way, clause 4.8.1): put it in `qc_rows.json`.

**What to hand back.**
- `scratchpad/session_2026-12-26-research-run-31-reading/qc-report.md`: verdict, a table of decisions by finding number, your own findings, what of part A you read, questions left open.
- `work/qc_dispositions.json`: {"<finding_id>": {"disposition": "REPAIRED|REJECTED|PROVISIONAL-DISPUTED", "reason": "..."}} for every finding still open (REPAIRED only where a cell of the database was changed for it).
- `work/qc_rows.json`: {"rows": [...]}, made with `one(id)` of `work/export.py`: every live row of this run still preliminary at the end, and every older figure whose read cells you changed.
- `qc_apply.py` run with no failures.
Final message, under 150 words: decisions by count, the gravest thing you corrected, anything only the owner can answer. Plain language in every text a reader may see. You have about 15 minutes; leave out what does not matter to a reader of the guidebook.

**State you find.** The critic is of another model; its pass is recorded on the scratch copy. The author's own remarks on its points, to weigh and not to follow, stand below if there are any.
- Point 1 is run 29's: which of the three can still be mended by a verb (an author's position? `correct-source --contributor` for the subcommittee thanked by name?), and does it matter to a reader? A credit that is owed to disabled people matters.
- Point 2: rule R1 counts the topic, not the jurisdiction (scripts/audit/research_batch_dod.py, 'covered by earlier searches'); the topic had all four kinds. The author agrees that the note on search 619 must say that the list holds the page of 2022 and that the edition of April 2026 was reached from the publisher's own list of editions (retrieval-log/session_2026-12-26-research-run-31-reading/c0a407c7c2f966ed.html); decide whether the admission should also hang on a logged lead-index search of that page (`log-search --origin lead-index`, R17) in place of 619.
- Point 3: `term_adjudications` is read by its latest row (see the coverage query in .claude/commands/batch-done.md); no verb withdraws one.
- Point 4: the author agrees for 9615 and 9683. Point 5: weigh each; row 9833 (ramps that slide out of a train) under 'ramp' too. No verb moves an alias (GAP-1269); its type can be corrected.
- Point 6: the wording is the engine's and is not a run's to change; the 23 and 2 are to be said rightly in the record.
- Point 7: 9884, setting. Point 9: the row goes into qc_rows.json.
- Point 10: the members' list stays out because it pairs people with impairments (run 30's ruling); address and checksum are logged.
- The critic did not read run 30's repairs (its part A2: data_20261226182909 and data_20261226182911, scratchpad/session_2026-12-26-research-run-30-che-it/work/qc_apply.py). Read those yourself, whole if you can.
- The critic did not read values, units and comparators against their sentences: weigh your sample of 25 or more rows there.
