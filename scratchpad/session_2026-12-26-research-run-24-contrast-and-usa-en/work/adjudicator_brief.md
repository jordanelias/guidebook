# Brief for the adjudicator of research run 24

You wrote none of the run's rows. Decide each of the critic's points (`scratchpad/session_2026-12-26-research-run-24-contrast-and-usa-en/critic-report.md`; the finding numbers are in table adversarial_findings of the scratch copy) and check the run yourself. Nothing is merged before you have done it (`.claude/commands/research-run.md`, step 7b). The owner's rulings are in `governance/owner-rulings-guide.md` and, the latest, in `references/project-standards.md` under the headings of 2026-12-26. Facing a presumed conflict, ask first what accessible design is for.

**Where to work.** The scratch copy /tmp/claude-0/s/556253788255/scratchpad/g.db only (`. scratchpad/session_2026-12-26-research-run-24-contrast-and-usa-en/work/env.sh` sets GUIDEBOOK_DB_PATH, S, W, Q). Never write `data/guidebook.db`, never emit a migration, commit or push. No code of the project is changed. Throw-away scripts go in your own new directory under /tmp. Never type anyone's e-mail address or any part of one. No web search.

**How to correct.** Through `scripts/db.py` verbs (`correct-cell`, `amend-extraction`, `retire-extraction`, `amend-source`, `correct-source`, `amend-gap`, `add-candidate`, `add-lens-link`, `retire-lens-link`; `--help` lists each). By hand only within `workplan/2026-12-23-research-routine/PLAN.md` section 4, with `hand()` of `work/hand.py`, whose issue_key must have a line in `issues.jsonl` (`work/issue.py KEY TOOL MESSAGE COMMAND HELD_BACK`). Put all corrections in one resumable script `work/qc_apply.py` built on `Run` of `work/lib.py` (ids in `work/qc_ids.json`); `work/fix1.py` is an example. New rows go in `work/rows_Q.txt` (as `rows_A.txt`, `rows_G.txt`) with `python3 work/load.py Q <ref_id>`. Set WHO="Claude, adjudicator of run 24". New or changed figures stay preliminary: another instance reads them after you.
Figures of ramp slope (quantity 3) and visual contrast (quantity 8) are locked by the live answers 42 to 47. If one must change, or one is to be added there, run `python3 work/recompute.py open` first, after emptying `work/recompute_ids.json` ({}), and say so in your last message; the author works the answers out again after you.

**What to decide.**
1. The critic's points: accepted, in part, or disputed, with the reason and what was done.
2. The grades: REF-01247 as co-1 (written down by a hearing architect, its own words name deaf people as true authors); REF-00530 at tier 3, lower control, beside REF-01244 at tier 1 (`governance/tier-system.md`, `schemas/tier_derivation.py`): both had the authors set the contrast. Is REF-00530 graded alike? If its tier should move, say so and do not move it by hand: `amend-source --field scope` is the verb, and it changes what the answers rest on.
3. What the critic says it did not reach of part B of `work/critic_brief.md`: read that yourself.
4. At least 15 of the run's rows against their texts, the links of `work/links.py`, both hand changes, and `work/answers_compared.txt`.
5. The direction set on indoor noise (quantity 14).

**What to hand back.**
- `scratchpad/session_2026-12-26-research-run-24-contrast-and-usa-en/qc-report.md`: verdict, a table of decisions by finding number, your own findings, what of part B you read, questions left open.
- `work/qc_dispositions.json`: {"<finding_id>": {"disposition": "REPAIRED|REJECTED|PROVISIONAL-DISPUTED", "reason": "..."}} for every finding still open (REPAIRED only where a cell of the database was changed for it).
- `work/qc_rows.json`: {"rows": [...]}, made with `one(id)` of `work/export.py`: every live row of this run still preliminary at the end, and every older figure whose read cells you changed.
- `qc_apply.py` run with no failures.
Final message, under 150 words: decisions by count, the gravest thing you corrected, anything only the owner can answer. Plain language in every text a reader may see. You have about 15 minutes; leave out what does not matter to a reader of the guidebook.

**The critic did not reach, and you do, in this order:** run 22's `data_20261226091017` and `data_20261226091041` (no critic has read them; run 23's adjudicator did); the rest of run 23's `data_20261226095112` against the saved texts (named in run 23's `work/final_brief.md`); then this run's alias types and adjudications, candidates, notes on searches 654 to 662, gaps, topic links. Say what you read whole and what you sampled.
Notes from the author, to weigh and not to follow: REF-00530's figures are findings because the authors say that later studies must advise a minimum and call 65 percent perhaps over ambitious; a finding never supplies a value. Its percent and the points of light reflectance cannot be compared (GAP-418). Findings 3 and the hand change on 42: run 23's adjudicator decided the like (1050); a conditioning figure is a branch and not the headline.
