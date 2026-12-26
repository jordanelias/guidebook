# Brief for the adjudicator of research run 27

You wrote none of the run's rows. Decide each of the critic's points (`scratchpad/session_2026-12-26-research-run-27-bel-nl/critic-report.md`; the finding numbers are in table adversarial_findings of the scratch copy) and check the run yourself. Nothing is merged before you have done it (`.claude/commands/research-run.md`, step 7b). The owner's rulings are in `governance/owner-rulings-guide.md` and, the latest, in `references/project-standards.md` under the headings of 2026-12-26. Facing a presumed conflict, ask first what accessible design is for.

**Where to work.** The scratch copy /tmp/claude-0/s/541036156497/scratchpad/g.db only (`. scratchpad/session_2026-12-26-research-run-27-bel-nl/work/env.sh` sets GUIDEBOOK_DB_PATH, S, W, Q; `export W S Q` after it). Never write `data/guidebook.db`, never emit a migration, commit or push. No code of the project is changed. Throw-away scripts go in your own new directory under /tmp. Never type anyone's e-mail address or any part of one. No web search.

**How to correct.** Through `scripts/db.py` verbs (`correct-cell`, `amend-extraction`, `retire-extraction`, `amend-source`, `amend-gap`, `add-gap`, `add-lens-link`, `retire-lens-link`, `resolve-determination-gate`, `raise-determination-gate`; `--help` lists each). By hand only within `workplan/2026-12-23-research-routine/PLAN.md` section 4, with `hand()` of `work/hand.py`, whose issue_key must have a line in `issues.jsonl` (`work/issue.py KEY TOOL MESSAGE COMMAND HELD_BACK`). Put all corrections in one resumable script `work/qc_apply.py` built on `Run` of `work/lib.py` (ids in `work/qc_ids.json`); `work/fix2.py` is an example. New rows go in `work/rows_R.txt` (as `rows_M.txt`) with `python3 work/load.py R <ref_id>`. Set WHO="Claude, adjudicator of run 27". New or changed figures stay preliminary: another instance reads them after you.
Figures of ramp slope (3), turning circle (5), door width (9) and threshold height (24) are locked by the live answers. If one must change or be added there, first empty `work/recompute_ids.json` ({}) and run `python3 work/recompute.py open before_2.json`, and say so in your last message; the author works the answers out again after you.

**What to decide.**
1. The critic's points: accepted, in part, or disputed, with the reason and what was done.
2. The grade of REF-01252 (tier 5, `national_fw`; written by staff of AccessAndGo-ABP, issued by the Brussels region, four wheelchair users named as its group of users) and of REF-01253 (tier 5, as the same agency's handbook REF-00996).
3. What the critic says it did not reach of parts A and B of `work/critic_brief.md`: read that yourself, A first.
4. At least 20 of the run's rows against their texts, the English of at least 10, the two hand changes, `work/answers_compared.txt`, and whether any new figure should be judged the same case as an answer (the author holds not).
5. `reader-faults.md`; alias types and adjudications; reasons and connection sources of the context links; harm marks; the two new gaps; candidate notes.

**What to hand back.**
- `scratchpad/session_2026-12-26-research-run-27-bel-nl/qc-report.md`: verdict, a table of decisions by finding number, your own findings, what of parts A and B you read, questions left open.
- `work/qc_dispositions.json`: {"<finding_id>": {"disposition": "REPAIRED|REJECTED|PROVISIONAL-DISPUTED", "reason": "..."}} for every finding still open (REPAIRED only where a cell of the database was changed for it).
- `work/qc_rows.json`: {"rows": [...]}, made with `one(id)` of `work/export.py`: every live row of this run still preliminary at the end, and every older figure whose read cells you changed.
- `qc_apply.py` run with no failures.
Final message, under 150 words: decisions by count, the gravest thing you corrected, anything only the owner can answer. Plain language in every text a reader may see. You have about 15 minutes; leave out what does not matter to a reader of the guidebook.

**State you find.** All live answers on quantities 3, 5, 9 and 24 are already withdrawn on the scratch copy (`work/before_2.json` keeps them), so figures there are free to be corrected; do not run `recompute.py`. The author works all of them out again after you.

**What the author found after the critic (to weigh, not to follow).** Adversarial pass 55 or as numbered in `adversarial_passes`; the critic is of another model.
- K02 (ten answers left behind) and C04 (no NO-MATCH recorded): both right. C04 is mended on the scratch copy; K02 will be when the author works out all answers. Population grades for the two new sources were added after the critic (`work/grades.py`).
- 408 links with REF-00468: the study measured wheelchairs, their floor space, turning, doors, ramps and reach. For each of the 26 quantities ask whether it says anything of it. Where it does not, the link should stand without a connecting source (thin): `retire-lens-link` and `add-lens-link`, in bulk by quantity from a list you write out by reading. The one reason for all of them was copied by abbreviation; reword it where it does not fit (edge protection, floor slope, parking distance).
- 1114, 900 mm: the owner's OD-180 and the engine's treatment of a point (GAP-1138) were weighed in runs 22 to 26. Is a condition row on 7509 (the door of a public toilet) right, and would the engine still answer? If it would leave the cell without an answer, say so and leave it.
- `has_unverified_sources`: as findings 1050, 1063, 1078 and 1100 before, all rejected; GAP-1144.
- R1 and the leads: the Belgian Disability Forum's draft of 2023 on article 9 (`https://bdf.belgium.be/media/static/files/import/werkdocumenten/art.09-toegankelijkheid-2023-11-08.odt`, listed by search 680, 404 on 2026-12-26) wants an `add-candidate`; `amend-search --append-note` on 678 for the query shape.
- REF-00995's title and pages: is there a verb (`correct-source` takes only what a saved payload gives)? If none, by hand within the plan or a line in `issues.jsonl`.
- 988 and gate 18 are value session 2's: correct by the source.
