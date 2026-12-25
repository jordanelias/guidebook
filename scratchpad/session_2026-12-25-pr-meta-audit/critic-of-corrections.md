# Critic of the correction diff (first commit, 200e06b5); the repairs follow it in later commits

The reviewer's report as returned. Its claims are its own; the README and the pull request say what was acted on.

Eight findings, worst first. I do not propose repairs (my role forbids it); each block states the failing condition instead.

**1. HIGH: the derived session is usually not the pull request's own.** `/home/user/guidebook/scripts/run_checks.py:189-208`
- The docstring says "In a pull request that writes rows the newest migration is its own". The query filters `applied_by_session LIKE 'session%'`.
- 87 of the 125 data migrations applied since 2026-12-01 carry a NULL session. Replaying the last 120 migrations, the derivation named a different session for 79.
- Example: with run 14's rows newest, it returns `session_2026-12-24-research-run-9-topics-sv`, whose pass is closed, so `adversarial_pass_recorded` prints PASS with EXAMINED 498 for the wrong session.
- The cited ruling says "the changeset's data migrations"; the code reads the database's newest row.
- The selftest fixture (`:1045-1058`) has no NULL row, so it cannot go red on this.

**2. MEDIUM: OD-92 is flipped to ANSWERED while the lookup file still calls it open.** `/home/user/guidebook/references/project-standards.md:10702`
- `governance/owner-rulings-guide.md:238,364,376` say "open, delegated" and "its ledger status reads referred back".
- `governance/glossary.md:1025` says "answer OD-99".
- The guide also cites owner words of 2026-12-14 on OD-92, later than the 12-06 answer; the status entry does not say which governs.

**3. MEDIUM: OD-107 is marked answered on words that answer a different question.** `project-standards.md:10705`
- The registered question (`:8962-8970`) asks whether to restore the stage-transition recheck.
- The quoted answer, "Demote now, then delete", is about the `doctrine_recheck` check; "(OD-107)" is the recorder's parenthesis.
- The gate at `:5734` now reads OPEN (owner).
- Convention ACTION (3) at `:5743` puts the status line in the entry that records the answer; all four lines are in a separate, later entry.

**4. MEDIUM: OD-183 is not neutral.** `project-standards.md:10694`
- The 12-14 words delegate an adjudication ("Adjudicate whether these have been superseded") and name no skill; the six-skill list is an unratified reading.
- The recommendation calls that "your later statement" for keeping.
- It omits that on 12-06 the owner chose the resolver's recommendation over the proposer's lean, and that the answer repointed callers to `run-pipeline` and the `db.py` verbs.
- It omits that option (b) also folds in `gap-driven-mining` and requires merging 20 stranded commits.

**5. MEDIUM: the orient block can print nothing without having examined anything.** `/home/user/guidebook/.claude/commands/orient.md:27-39`
- It reads the 100 most recently updated closed pull requests with no pagination. #263 sits at index 60 and #258 at 66; 61 pull requests closed in the last 11 days, so both drop out in about a week.
- `2>/dev/null || continue` treats a rate limit or network error as a deleted branch.
- No "examined N" line exists, so a failed listing and "nothing stranded" look the same.
- Run today it does find all three stranded branches.

**6. LOW: "recorded after PR #263 had merged" is wrong.** `project-standards.md:10671`
- Commit `7a23af1d` is stamped 03:14:44Z; the merge was at 03:47:04Z. The entry was recorded after the pull request's last head (03:08) and before the merge.

**7. LOW: the pins are gone with nothing to notice drift.** `.github/workflows/ci.yml:64,187-254`
- pydantic is now unpinned, and `"3.13"` is a literal with nothing tying it to the session image.
- Five jobs install the union of dependencies, so a failed pymupdf wheel fails the governance job.

**8. LOW: stale prose remains.**
- `scripts/tests/test_db_integrity.py:556` still says "referred to the owner".
- `scripts/assess/assess_cell.py:1312-1313` still says "both the owner's".

**Attacked and held**
- The restored entry is byte-identical to the branch (2,516 characters); all five quotes are in the owner's turn at 03:12:26Z; tip `6e1c458a` is right.
- OD-183 is unused on main and on both open branches.
- Three push runs on main were cancelled between 12-15 and 12-24, as the workflow comment says.
- `env` is a valid context in `steps.with`.
- Every dependency's pip name imports under the same name; the Actions exit path is reachable.
- No live reader of `requirements.txt` remains; the hits are frozen records and migration 057.
- No scheduled workflow exists, and the contract hook sync check passes.
- The selftest passes.
- An absolute `GUIDEBOOK_DB_PATH` resolves correctly.
- Both CURRENT checks are advisory, so they cannot block.
- `test_saturation.py` passes 67/67 and `test_db_amend_writers.py` 410/410 on their own copies.
- The `assess_cell.py` change is text only; the tests match on OD ids.

[NULL: bibliographic fields — the diff writes none]

```json adversarial-findings
[
{"lens":"S4-sequence","subject_table":"data_migrations","subject_key":"applied_by_session","claim_attacked":"the newest data migration names the pull request's own session","method":"replayed the derivation over the last 120 data migrations and compared it with each migration's own slug","artefact":"scripts/run_checks.py","verdict":"SUSTAINED","severity":"HIGH"},
{"lens":"L6-contrary","subject_table":null,"subject_key":"selftest C10","claim_attacked":"the selftest guards the derivation","method":"read the fixture; it has no NULL-session row","artefact":"scripts/run_checks.py","verdict":"SUSTAINED","severity":"MEDIUM"},
{"lens":"S3-containment","subject_table":null,"subject_key":"OD-92","claim_attacked":"the status change is complete","method":"git grep of governance for prose restating the status","artefact":"governance/owner-rulings-guide.md","verdict":"SUSTAINED","severity":"MEDIUM"},
{"lens":"L2-fidelity","subject_table":null,"subject_key":"OD-107","claim_attacked":"item 7 answers OD-107","method":"read the registered question against the quoted answer","artefact":"references/project-standards.md","verdict":"SUSTAINED","severity":"MEDIUM"},
{"lens":"L7-recognition","subject_table":null,"subject_key":"OD-183","claim_attacked":"OD-183 states both owner statements neutrally","method":"compared the text with both restored entries","artefact":"references/project-standards.md","verdict":"SUSTAINED","severity":"MEDIUM"},
{"lens":"L8-query-shape","subject_table":null,"subject_key":"orient.md","claim_attacked":"the block lists stranded work","method":"ran it with tracing and measured the 100-row window and swallowed errors","artefact":".claude/commands/orient.md","verdict":"SUSTAINED","severity":"MEDIUM"},
{"lens":"S2-mismatch-note-vs-payload","subject_table":null,"subject_key":"7a23af1d","claim_attacked":"the entry was recorded after PR 263 merged","method":"compared the commit time with merged_at from the API","artefact":"references/project-standards.md","verdict":"SUSTAINED","severity":"LOW"},
{"lens":"L1-existence","subject_table":null,"subject_key":"restored entry","claim_attacked":"the entry is word for word from the branch and matches the owner's turn","method":"byte-compared the section with the branch file and matched five quotes in the transcript","artefact":"references/project-standards.md","verdict":"SURVIVED"},
{"lens":"L3-independence","subject_table":null,"subject_key":"requirements.txt","claim_attacked":"the dependency list has one home","method":"git grep of the tree at HEAD for remaining readers","artefact":".claude/hooks/ensure-deps.sh","verdict":"SURVIVED"},
{"lens":"L4-tier","subject_table":null,"subject_key":null,"claim_attacked":"n/a","method":"Not reached because the diff changes no tier or evidence type.","artefact":null,"verdict":"NOT-ATTACKED"},
{"lens":"L5-population","subject_table":null,"subject_key":null,"claim_attacked":"n/a","method":"Not reached because the diff writes no population grade.","artefact":null,"verdict":"NOT-ATTACKED"},
{"lens":"S1-harm-reached-row","subject_table":null,"subject_key":null,"claim_attacked":"n/a","method":"Not reached because the diff writes no database rows.","artefact":null,"verdict":"NOT-ATTACKED"}
]
```
