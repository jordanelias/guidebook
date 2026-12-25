# Adversarial check of PLAN.md (two Opus critics, 2026-12-25), as handed back

Critic 1 took parts P-4 to P-10 (scripts/db.py); critic 2 the rest and the plan as a whole.

---

## Critic 1

# Adversarial check of PLAN.md, parts P-4 to P-10

**Method.** I applied P-4 to P-10 to a clone at `b36eac50`, whose `scripts/` is identical to `f954fd69`. I implemented only some pieces, listed under "Not checked".
- I ran five test files before and after: issue_register, db_amend_writers, scan_contract, run_pipeline_refusals, translations.
- I also ran `translation_pointer_audit`, `derived_not_curated_audit`, a probe script and one `emit_batch_sql` capture.
- `test_db_amend_writers.py` already has two reds in an untouched clone (T126-29, T126-34). They are not caused by the plan.
- Nothing was written in `/home/user/guidebook`. Working files are in `/tmp/claude-0/s/312787703196/scratchpad/opus_b/` (`apply.py` holds the edit I tested, `out/` the test logs).

## Findings, worst first

**1. P-10 turns 12 correct, reviewed translations into failures, and a passing test red.**
- **Plan says:** risk is low; `translation_number_gaps` is read by "`record-translation` and the review path".
- **Actually:** its callers are `record_translation` (`scripts/db.py:16236`) and `scripts/audit/translation_pointer_audit.py:52`. The review path does not call it, and the plan never names the audit.
- **Failure case:** many live translations keep the source's form with spaces. The original "1m20" is rendered "1 m 20" (translation 1640, REF-01147). Today both sides read 1 and 20. After P-10 the original reads 1.20 and the spaced English still reads 1 and 20, because the pattern deliberately skips a spaced small `m`.
- **Measured:** the audit goes from PASS (2,906 examined) to 12 FAIL (translations 1633 to 1644). T049-86 in `test_translations.py` goes red. Both are registered advisory, so a merge would not be stopped.
- **Also:** `record-translation` would now refuse "1 m 30" for "1m30", which it accepts today: `translation_number_gaps("1m30","1 m 30")` gives `(['1.30'], ['1','30'])`. None of the plan's test cases covers this form.

**2. P-7(3) derives labels that name the wrong country.**
- **Plan says:** use the prefix most rows of the slug carry; ties go to the oldest.
- **Actually:** the prefixes in mixed slugs are mostly jurisdiction codes (`SE-`, `GB-`, `EU-`, `AU-`, `PT-`), not a slug's own scheme.
- **Failure cases, run:** `jurisdiction-matrix-accessibility-standards` gives `EU-84`, `visitability-residential-accessibility-minimum-standards` gives `SE-02` (a four-way tie), and `deaf-classroom-reverberation-time` gives `SE-0176`. The label is the same whatever country the new source is from, and it is copied into `citation_mining`'s key.
- **Ambiguous wording that matters:** "the parsed prefixes" does not say whether bare numbers (empty prefix) count. The existing variable `prefixes` (`db.py:14928`) excludes them.
  - Empty prefix counted: 3 of the 18 refused topics get a country label.
  - Empty prefix excluded: 17 of 18 do, including `accessible-circulation-geometry`, where bare numbers are the clear majority.
- **Wrong figure:** the plan says "24 of 44 topics" are refused. Calling `_next_local_ref_id` on every linked slug refuses 18 of 44.
- **Minor:** "rowid order" is not stable across a rebuild. The table's key is `(ref_id, slug)`.

**3. P-8 lets a title be corrected while its reviewed English is silently lost.**
- **Plan says:** the existing guard is enough for `pub_title`.
- **Actually:** a translation is tied to a hash of the title. After the correction, `translations_shown()` returns `original: null, "the original cell changed after it was translated"`. `_translations_owed` (`db.py:16300`) still counts the old reviewed row as held, so the title is not listed as owed. Only the advisory audit goes red.
- **Run on REF-01017,** which the plan itself names in (a)3: the correction succeeded, its English was no longer shown beside an original, and the owed list was `[]`.
- **Scale:** 70 translations point at titles of sources without a DOI. This touches the owner's second "never to be got wrong". The plan names neither the consequence nor the follow-up (`record-translation --supersedes`).

**4. P-8's title guard accepts any fragment of the source's text.**
- **Plan says:** the guard is "in the bytes logged for this very source".
- **Actually:** `_saved_text_has` tests only that the string occurs somewhere in the file, with four characters or more. I set REF-01017's `pub_title` to `asetus` ("decree") and it was accepted. A section heading or a title from the reference list would pass the same way.
- **What is lost:** today `correct-cell` cannot reach a DOI-less title at all. The change stops invented words, not a wrong title. The planned test (words not in the text) does not exercise this.

**5. P-6 drops the candidate's pointer but leaves the admission edge live.**
- **Plan says:** resolving ADMITTED to EXHAUSTED sets `resolved_ref_id` to NULL.
- **Actually:** nothing retires or mentions the `search_admissions` row. On candidate 107 the pointer became NULL while edge (exec 77, REF-01003) stayed live.
- **Failure case:** that is an edge no candidate supports, which `link_admission` refuses to create ("an attribution nobody recorded", `db.py:7538`). Integrity check S01 joins on `resolved_ref_id`, so it can no longer see the pair. `unlink-admission`'s `candidates_still_naming_this_search` also loses its trace.
- **Why it gets worse:** P-6 now writes the edge automatically on ADMITTED, so this state will be more common. The result and refusal text should at least name the live edge.

**6. P-4's new refusal leaves a problem fixed in the data with no honest closing.**
- **Plan says:** `CLOSED-FIXED` needs `commit` or `task`; everything else is `CLOSED-INVALID`.
- **Actually:** `_resolution_ref_refusal` (`db.py:734-736`) tells the operator the opposite. It says a data migration does not exist yet when the gap is closed, so "give the commit, the task or the reason".
- **Failure case:** gaps truly fixed by rewriting rows were closed this way, for example GAP-090, GAP-681 and GAP-864. Under P-4 their only route is `CLOSED-INVALID`, defined as "a refusal that was right, or a problem outside the tools", which is false for them.
- **Conflict in the plan:** (a)1 says to close 24 rows as fixed "with their commit … or migration". No `migration` kind exists.

**7. P-8's `term_id` move misses two dependents and overstates its cover.**
- **Label picks:** `term_label_picks.form_id` names the form that a term's label rests on. I moved form 3233 from TERM-490 to another term after a new adjudication. It was accepted, and TERM-490's pick then rested on another term's form. Four live picks have this shape, and no guard is planned.
- **Seed collision:** the plan says a collision with a form the target already holds is refused through `IntegrityError`. That is false when the target holds the same text as an unattested seed, because the unique index includes `observation_id`. I got two rows for one form under one term, which `add_alias`'s promotion rule exists to prevent.
- **No target term:** when the latest judgment is NOT-OURS or DEFERRED there is no term to move to. The blocking `alias_provenance_audit` then stays red. Its new message ("then move the alias to the term now named") cannot be followed, and the true words "no verb retires one yet" are deleted. Run 5's "sols glissants" was this case. Run 12's coat-hooks form was detached by hand because the new term already held it. Both needed hand edits to `observation_id`, `alias` or `attestation`, which P-8 still leaves by hand.

**8. P-9(2) writes a false instruction for `file_anchor` and `clause_id`.**
- **Plan says:** change the locator group's one shared string to end "corrected with db.py correct-cell …".
- **Actually:** that string also covers `file_anchor` and `clause_id` (`db.py:14390`). `correct-cell` refuses `file_anchor` ("is not correctable here"), and `clause_id` is not in its list either.
- **Constraint:** the plan forbids changing single members, because `_sve_locator_fields` compares strings. A literal implementation therefore cannot be correct.

**9. The caller sweeps miss tests that go red or stop testing.**

| Part | Test | What happens |
|---|---|---|
| P-6 | L03, L05 in `test_db_amend_writers.py:245-258` | Red. The fixture resolves ADMITTED, which now writes the edge, so `link_admission` returns `changed: False`. Not named in the plan. L03 is also the case that shows `link-admission` writing an edge and raising the count, so it needs a fixture that still reaches it. |
| P-6 | N04 (`:1819`) | The plan names the no-flag half only. It also expects `NOT-A-SLUG` to be refused as "is not in `slugs`". If the new "differs from the search's slug" test comes first, that half fails too. The order must be stated. |
| P-7 | S00 (`:607`) | `mixed` becomes `None` because it is found by the refusal. The whole `else` branch (S01 to S06 and what follows) is then skipped, not failed. If S01 is rewritten to succeed, S02 to S05 break, since they reuse the same unwritten `R1`. |
| P-7 | T026-16 (`test_scan_contract.py:1547`) | Goes red as expected, but the "legacy type" case is the base route (`alias=…, **base_kw`), not "the observation-route case". |
| P-5 | V06 (`test_run_pipeline_refusals.py:584`) | The only fixture of the old report shape. It is SKIPPED-NO-FIXTURE on today's data, so it will not go red. It must be edited by hand, or it breaks when a preliminary row appears. |
| P-4 | T013-21 | Goes red as the plan predicted. `closed144` resolves to `CLOSED-DECIDED`, so it is unaffected. |

**10. P-6(1) does not cover a candidate staged directly as ADMITTED.**
- `insert_search_candidate` sets `resolved_ref_id` itself when the locator's DOI is held (`db.py:15595`). It still tells the operator to run `link-admission`.
- The heading "admitting one writes its edge", and the claim that a blocking test no longer fails at the end of a run, hold only for `resolve-candidate`.

**11. Smaller points.**
- **P-6(2):** moving `found_under_slug` can make it equal a REHOME row's `suggested_slug`. `_check_rehome_destination` (`db.py:7312`) refuses that state elsewhere, and 24 live REHOME rows name a destination.
- **P-6(2):** if the exec changes and `--surfaced-in` is not given, the old `surfaced_in` and quote stay and describe the old search.
- **P-5:** `source_section` is amendable but is not in `_READ_CELLS`. A place changed after the reading still passes, although P-2 has the reader check "where".
- **P-5:** the specification covers JSON that does not parse, not JSON of the wrong shape. A packet object with no `rows` raises `KeyError` if implemented as written.
- **P-8, declinations:** the trail column is `reason` itself, so the cell becomes `new reason || CORRECTED 2026-12-25 by …: rewritten: why`. This matches how `basis_reason` works today, but the plan should say so.
- **P-7(2):** when the held link is `carried` or a replaceable `context` one and `--replaces` also names it, the plan does not say which retirement wording and which returned key win.

## Per part
- **P-4:** sound with corrections (6, 9). The query change, the ordering and the twin list work, and `test_issue_register.py` stays green.
- **P-5:** sound with corrections (9, 11). It tightens the check and weakens nothing. Reading and marking use one transaction.
- **P-6:** sound with corrections (5, 9, 10, 11). The shared transaction works, dry-run leaves no edge, a retired edge is left alone, and `emit_batch_sql` captured the result as 1 insert and 2 updates.
- **P-7:** items 1, 2 and 4 are sound with corrections (9, 11). **Item 3 is not sound** (2).
- **P-8:** `study_population` and declinations are sound with corrections. **`term_id` and `pub_title`/`publisher` are not sound as written** (3, 4, 7).
- **P-9:** sound with the correction in 8. The `--help` grep prints 1, and `derived_not_curated_audit` stays CLEAN with `choices=[0, 1]`.
- **P-10:** not sound as written (1).

## Not checked
- **Not implemented, read only:** P-7(2) `--replaces`, P-7(4) the new sentence, P-6(2) `reattribute_candidate`, the `study_population` guard and the emptying refusals in P-8, P-9(4), and the split of the `notes` and `harm_finding` reasons.
- **P-5** was implemented and the suites run, but no case exercised a real packet and report.
- I did not apply a captured migration or run a full `--rebuild`. I read the emitter: it writes updates before inserts, which suits P-7(2)'s retire-and-replace.
- I did not run `scripts/preflight.sh`, `run_checks.py --selftest` or `research_batch_dod.py` on the edited copy.
- I did not make a systematic search of owner rulings for each part. I swept `project-standards.md`, `owner-rulings-guide.md` and the skills only for `local_ref_id`, and governance, skills and task files for `TRANSLATION`/T-107. I found no ruling on either, but `sessions/` was not searched.
- I did not recount the plan's occurrence figures, apart from the topics count in P-7 and the since-closed counts in P-4. The latter hold: 29 rows and 320 occurrences.
- Parts P-1 to P-3 and P-11 to P-13 were out of scope.

---

## Critic 2

# Adversarial check of PLAN.md: P-1, P-2, P-3, P-11, P-12, P-13 and the plan as a whole

I applied P-11, P-12 and P-13 literally to a copy at commit b36eac50 (`/tmp/claude-0/s/312787703196/scratchpad/anta/repo`) and compared it with an untouched copy (`anta/base`). Nothing was written in `/home/user/guidebook`.

## Findings, worst first

**1. Whole plan / handshake: GAP-388 is dismissed as "the owner's to decide". He has already decided it.**
- **Says:** `handshake.json` reassigns GAP-388 to RC-9 (no code, only the owner can answer). `AUDIT.md:84` says it "is yours to schedule". `PLAN.md` never mentions it.
- **Actual:** `references/project-standards.md:10656`, restored by 529b71ce and on main: "GAP-388: 'Yes, accept a figure with no lens'. `db.py add-extraction` stops refusing a figure that names no lens; judgment adds the groups later." `governance/owner-rulings-guide.md:241` also lists it as RULED.
- `scripts/db.py:13681-13686` still refuses: "an extraction must be stated in at least one lens".
- **Failure case:** the plan leaves standing a refusal the owner has overruled on a mission-critical row, and asks him again. It matters to the largest cause too: the refusal forces a loading script to supply some group for every figure. There are 8,735 live links with basis `context`.
- Only the first half of GAP-388 is answered. The mapping from domain to groups is still open.

**2. P-11: it does not fix one of its three cited cases, and its test text hides that.**
- **Says:** F-495 (a clause on slopes above 6 %) is caused by the page mark. The test text is `… 6 % Nei-\n[PDF page 12 of 30]\ngung ist ein Hublift …`. "GAP-760 closes."
- **Actual text**, `retrieval-log/session_2026-12-23-research-run-1-deu/efd0b35345a96a8b-full-text.txt`: `6 % Nei­\n\n[PDF page 14 of 29]\n- 14 - \n- Ausschuss für Arbeitsstätten – … www.baua.de - \nASR V3a.2\ngung ist die Nutzbarkeit…`. A page number and a three-line running head stand between the halves.
- With P-11 applied, the whole German sentence is still not found. The Korean braille duty (F-742, F-772) is found.
- **Failure case:** the test goes green on invented text while the real clause still cannot be quoted, and GAP-760 is closed. "Not covered" mentions running heads but not that they are the cited case. GAP-760's own text also names a footnote mark. `AUDIT.md` cause 2 ("one line") overstates in the same way.

**3. P-11: it breaks `test_scan_contract.py`, and the plan's sweep misses this.**
- **Says:** "nothing that verified before stops verifying"; the only tests to sweep are those pinning the mining message.
- **Actual:** the suite falls from 238/238 to 108/112 and aborts with a TypeError. I tried each of the four edited files alone; `retrieval_log.py` is the sole cause.
- The fixtures at `scripts/tests/test_scan_contract.py:1031-1032` use the page mark itself, `"[PDF page 2 of 3]"`, as the quote. E01, E02, E03 and XX fail, and everything after line 1060 never runs.
- The check is advisory (`governance/check-registry.yaml:1075-1083`), so CI will not stop it.
- The fixture strings need words from page 2. A literal implementer has no instruction to do this.

**4. P-12: the hazard is described wrongly, and most of it is not covered.**
- **Says:** "A correction merged to main while a run works is silently written back to its old value by that run's migration"; the change "refuses a scratch copy that main has moved past". `AUDIT.md` cause 4 says the same.
- **Actual:** the capture compares the scratch with the local `data/guidebook.db`, never with `origin/main`. Results from my copy:

| Situation | With P-12 |
|---|---|
| Repair merged on GitHub only, local file unmoved | Emits. The old value is NOT written back, because the local base is equally old. |
| Branch merged main or applied the repair locally, scratch older | Refused. This is the only case it catches. |
| Migration already emitted, main then moves before the merge | Not covered. The run's UPDATE carries no old value (GAP-065) and lands on top. |
| Scratch taken from a newer base than the local file | Emits another session's rows as this session's. |
| **Two scratches in one session.** A yields M1; a correction from B is applied under the same stem; A is captured again. | **Emits an UPDATE restoring the old value**, because the own-stem exemption lets it through. |

- The last row is a realistic path. The command logs of runs 3, 5, 7 and 8 show more than one copy taken, and some adjudication work used its own copy. A run's own repairs are what it can silently undo.
- **Failure case:** GAP-065 and GAP-359 are reported as answered. P-3's new sentence ("refuses a scratch taken before another session's data migration was applied") leads a run to believe it is protected against main. It is true only of the local file.

**5. P-12: wrong refusals.**
- **`scratchpad/CURRENT` absent or changed.** It is untracked, so a resumed session in a fresh clone has none. The session's own first migration then counts as foreign and the second capture is refused. The same happens if the stem is renamed mid-session, or if one branch carries two sessions, as #305 did (od-172 and od-176). The message would blame "other sessions" for the session's own work.
- **Stem comparison.** The plan strips only `session_`. Migration ids are built by `emit_data_migration.slugify_session` (line 635), which also drops `.md`, lowercases and replaces `_`. A stem with a capital or underscore is refused; I tested this. Every stem in the window is lowercase, so this is latent.
- **Not wrongly refused:** run then critic then second capture, recording the pass, `/batch-done` (never calls it), rebuild, and CI (selftest databases have no ledger table). `test_db_amend_writers`, `test_run_pipeline_refusals`, `test_issue_register` and the emitter selftest give the same results with all edits applied. The two failures in `test_db_amend_writers` (T126-29, T126-34) are on untouched code too.
- Run 5 and run 8 merged main mid-run, and neither merge brought in another session's data migration. By the history, no run in the window would have been refused.

**6. P-1 item 7: the new query still misses most repairs.**
- **Says:** changing `=` to `>=` returns "the repairs made since the last research run's critic".
- **Actual:** it returns only the migration named by a finding marked `REPAIRED`.
- For the repair of runs 9 to 13 that is one of three migrations (`…005818`). It misses `…003232`, which held the second reading and the repairs. It also misses code repairs filed as `PROVISIONAL-DISPUTED` with a commit.
- `repair-1-register`, `repair-2-queue` and `qc-adjudication` (76 cells fixed by hand) recorded no pass at all, so the query can never return them.
- The adjudicator's own corrections under step 7b are not listed as such either.
- The test ("today returns run 14's only") cannot show the gap. Cause 5 of the audit is only partly stopped.

**7. The largest cause (RC-1) has no answer beyond asking, and one of its four proofs is wrong.**
- The constants are to be replaced by an instruction to the same author, and nothing reads the result. P-2's list of fault fields is quote, value, unit, comparator, subject, setting, where, role, echo_of, harm, english, groups.
- P-1 names other judged cells that no reader is asked about: `root_type`, `root_ref_id`, `measurement_paradigm`, `device_class`, a relation's `stated`, and an alias's type. The critic would again meet them by sample after the commit. An author who puts one constant in every line of the rows file complies in form.
- `AUDIT.md` cause 1 and P-1 say a constant decided "what kind of synonym a word is" for every row. The `terms.py` of all 14 runs types it per word. Run 14's file refers to SYNONYM 65 times, NARROWER 17 and BROADER 9; every run's file mixes types except run 3's, which has no NARROWER. `topdown.md` itself says "typed beside every form". Those 43 cells were misjudgments. P-3 item 3 and P-9 item 4 address them; P-1's bullet does not.

**8. P-1 item 7 and P-2: they take the session record away from the only thing that checks it.**
- **Says:** the session record, its attestation and the `gap_handfixes` rows are "not its subject", and the sentence also goes into `antagonist.md`.
- **Actual:** critics found false statements in records (F-525, F-665 "52 log lines, not 49"). The passes' own group C-N6 says a critic's reading "is how every one of these was found". `CLAUDE.md` rules 7 and 7a say no gate reads such prose.
- The next run's critic is told to read only what is listed as unread, so the document the owner reads would have no reader.
- **Contradiction with item 5:** the owner's question must be written "in the session record in the same commit as the first cell that cites it", which is before the critic. Item 7 says the record is written after it.
- `gap_handfixes` rows are loaded at close, but the plan's section 4 has the critic reread every hand fix. The brief must still hand over `spot-repairs.jsonl`.

**9. P-1 item 2: the rule on sources found without a search contradicts R17 and the skill.**
- **Says:** admitted only through "citation mining, or the candidate's own search".
- **Actual:** R17 (`governance/research-contract.yaml`) says a source from a list is logged with `log-search --origin lead-index`. `skills/run-pipeline_SKILL.md:214` says `--origin owner-supplied` or `lead-index`. Read literally, a source the owner supplies, a lead from an index, or the `clear_first` source has no permitted route.

**10. P-3: line-wrapped text makes a check vacuous.**
- "never hand SQL" is split over two lines (`skills/run-pipeline_SKILL.md:37-38`). `grep -c "never hand SQL"` therefore **prints 0 today**, so P-3's proof passes with nothing changed.
- The same phrase in the caller sweep finds nothing.
- The strings to replace in items 1 and 5 are wrapped too; an exact match fails.
- `.claude/skills/run-pipeline/SKILL.md` is a symbolic link to `skills/run-pipeline_SKILL.md`. `grep -r .claude/skills` does not follow it, and P-7's `grep -n … .claude/skills` answers "Is a directory". The sweeps must name `skills/`. The PR will show the `skills/` file.

**11. Wayback: P-1 item 2 and P-3 item 6 change an owner rule before he answers.**
- `CLAUDE.md` section 7 says to retry once and try the other form before concluding. R10 says a block "is NOT a terminal answer". P-1 forbids the second form, while OD-188 is still to be asked.
- The premise holds: the manifests of 23 to 25 December show 23 failed snapshot fetches and no success.
- P-3 edits "both mentions" in section 3. A third, at line 582 ("A blocked source: Wayback, else admit UNVERIFIED"), is left.

**12. P-13: it covers identity groups only, though its title and P-1's bullet say "every group".**
- `add-population-match` accepts identity codes alone (skill line 410). A run obeying "every group that figures … are linked to has a grade" will try access-need and ICF codes and be refused. 52 live figures of tier 1 to 3 sources have only such links and stay unexamined.
- Any grade satisfies the gate, `MISMATCH` included, so a figure may stay linked to a group its source is graded not to fit.
- P-1's "a group linked only by context takes PROXY" conflicts with four existing pairs graded PARTIAL. The basis of a link is about the wording; the grade is about who was studied.
- The docstring at line 101 and R13's hook text ("on every admission") would no longer describe the check. The plan names only the registry notes.

**13. P-13: what it would have done, 23 to 25 December (run on today's database).**

| Session | New R13 result |
|---|---|
| research-run-norway | red, 4 of 8 pairs (REF-01156 BLIND, REF-01060 MH, REF-01105 MOB and TALL) |
| run 8, Sweden | red, 3 of 5 |
| run 13 | red, 2 of 5 (REF-00468 LMB, LPA) |
| run 5 | red, 1 of 8 (REF-01060 MH) |
| qc-adjudication | red, 1 of 12 (REF-01127 LMB) |
| all others, run 14 included | green |

- "10 of 58" is correct. `ref_id` and `source_ref` are filled and equal on all 203 rows.
- `sessions/LATEST-RESEARCH` names run 14, so the blocking `research_dod_session` check stays green on merge. Run 15's branch (at d32bc131) has no ungraded pair.
- `--selftest` passes but does not exercise the new test: its seeded R13 case fires through the old half. The new half can rot unseen unless its own seed is added.
- In `--all`, the 10 are hidden under a baseline of 494.

**14. P-1 item 9 with P-4: closing.**
- "A run closes no other row" also forbids closing a research gap the run's own evidence answers, though item 2 tells it to log searches made to close one. "Register row" needs defining as software rows.
- P-4 refuses `CLOSED-FIXED` with `reason` in every category. GAP-084, GAP-681, GAP-715 and GAP-864 were answered by evidence or by rewriting rows, not by a commit. The refusal would send them to `CLOSED-INVALID`, which is false.

**15. AUDIT.md: "847 cells were changed by hand" is not this window's figure.**
- 847 is the whole table. 103 of them belong to four sessions of 6 to 16 December. The window has 744, which the by-session table in `register.md` gives.
- "Fell from as many as 108 in a run to 5" leaves out that runs 4 and 10 had 7 and 8 with 40, 40 and 33 after them. The plan says so in part; the audit for the owner does not.

**16. Smaller points.**
- **P-1 item 1:** the schema command runs (98 lines, 24 KB). `scratchpad/<session>/work/` is not created by `/session-open`, so the redirect fails on a new session. The file is committed again every run.
- **P-2 tools:** the agent has no Write tool, yet must write its answer file. It can through Bash; the brief must say so.
- **P-2 path:** P-5 accepts a packet path only in the form `scratchpad/…`. P-2 says "as given", so an absolute path would warrant no mark. State "repository-relative".
- **Restored answers:** the one of 2026-12-05 (item 2) says a session record is "no longer required for every session" and retires `LATEST-RESEARCH`. The one of 2026-12-06 (item 1) retires `multilingual-research`, which run step 3 names. The later run instruction may govern, but the plan puts more duties on the record without mentioning either.

## Checked and correct
- **Field names agree.** P-2 and P-5 use the same `packet`, `rows`, `id`, `ok` and six cell names, equal to `_READ_CELLS` (`scripts/db.py:14551`). Run 14's packets used `value`, `unit`, `role`, so the change is real.
- **The OD-number command** works and gives OD-182.
- **Flags and `--dry-run`** that P-1 relies on exist on the verbs I checked.
- **Audit figures that hold:** 29 rows with 320 recurrences; 453 waiting against 62 admitted; 1,759 preliminary; 616 and 443 statements; 58, 25, 43 and 15 cells; 58 software rows closed as fixed by reason only.
- **`handshake_check.py`:** 929 items, 0 problems. It tests coverage, not whether a dismissal is right.

## Per part
- **P-1:** not sound as written (findings 6, 7, 8, 9, 11, 14).
- **P-2:** sound with the corrections above (7, 8, 16).
- **P-3:** sound with the corrections above (10, 11, and the P-12 sentence in 4).
- **P-11:** code sound for a plain page break; tests, claim on F-495 and closing of GAP-760 not sound (2, 3).
- **P-12:** not sound as described; the check does less than claimed and has a hole for a session's own work (4, 5).
- **P-13:** sound with the corrections above (12, 13).
- **Whole plan:** not ready. GAP-388 is wrongly dismissed; RC-1, RC-7 and RC-8 are only partly stopped.

## What the plan would stop

| Cause | Stopped? |
|---|---|
| RC-1, script decides judged cells | Asked for, not checked |
| RC-2, second reading | Yes for the six cells, if P-5 holds |
| RC-7, stale copy | One of four ways |
| RC-8, unread repairs | Partly |
| Page breaks | Plain breaks only |

## Not checked
- P-4 to P-10, beyond where they touch my parts.
- GitHub's handling of the binary database conflict when main moves after a run has emitted.
- `run_checks.py --selftest`, `preflight.sh`, `skill_vocabulary_audit` on the new prose, and `test_db_integrity`.
- The audit's "fourteen findings were faults in earlier repairs", and the passes' "no change" groups read item by item, other than A-N7, A-N8 and C-N6 in part.
- Whether the network refuses the Internet Archive today; I relied on logged failures.


---

# Second round: the revised plan re-checked

## Critic 1, second check

# Second check: revised P-4 to P-9, and P-14

**Method.** I applied the revised text of P-14 and P-4 to P-9 to a fresh clone of HEAD (`0db05420`), abbreviating some refusal messages. P-5's function was copied verbatim.
- I ran seven test files, and the whole data battery on a database with and without groupless figures.
- One groupless figure sat on a parameter and one on a provision. I also ran the engine, the K01 check, and a capture replayed into a copy of the canonical database.
- Nothing was written in the repository. The edit is `apply2.py` in `/tmp/claude-0/s/312787703196/scratchpad/opus_b/`; probes are `n2.py` and `m.py`, test logs are in `out/`.

## Must be fixed before the implementer starts, worst first

**1. P-6, test (e) refuses a candidate that has no search.**
- The plan's code sets `search_slug = None` when no `--exec-id` is given. Test (e) then refuses any given slug, because the slug differs from `None`.
- Run on both versions with `found_under_slug='mobility-built-environment'` and no `exec_id`: accepted today; after the edit, refused with "differs from the slug of exec None (None)".
- `--exec-id` is optional (`scripts/db.py:2741`), and 40 live candidates have none. A user who omits the slug instead meets (b), so such a candidate cannot be filed at all.
- No existing test goes red on this. Condition (e) must apply only when `search_slug is not None`, and it needs a test.

**2. P-14 misses a test that goes red: T078-22.**
- `scripts/tests/test_db_amend_writers.py:4640` runs `test_db_integrity.py` and requires the line `[✓] T018-05`, which P-14 change 4 deletes.
- It is not among the five tests in change 5. The plan says to stop and report on any other red, so the implementer halts here.
- The comment at line 4617 also names T018-05.

**3. P-14, T018-09b as placed turns the next cases red.**
- `nf, nl = n_figures(), n_links_now()` is set once at line 2086. T018-10 to T018-15 compare against it (lines 2095, 2106, 2137, 2148, 2158, 2168).
- T018-09b writes one figure and then one link, so those comparisons fail. The plan tells the implementer to re-read a baseline only for T018-02.
- The text must say: re-read `nf, nl` after T018-09b.

**4. P-8, rewriting an alias's note can destroy or forge its provenance.**
- For an alias with attestation `unrecorded` and no observation, `classify()` in `scripts/audit/alias_provenance_audit.py` reads the provenance from words inside the note: `VERIFIED-GLOSSARY`, `VERIFIED-NATIVE`, `curated`, `model-generated`.
- 338 live aliases created since the cutoff are in that state.
- **Run:** form 965's note ended `[VERIFIED-GLOSSARY]`. `correct-cell --set notes='a clearer note'` was accepted, the marker was lost, and the **blocking** audit went to exit 1 ("carry no provenance marker").
- **The reverse is worse and silent (from reading `classify()`, not run):** typing `VERIFIED-NATIVE` into such a note makes the form count as verified by a native speaker.
- The plan calls the note "the recorder's own words" and the risk low. Neither holds for these rows. Either refuse the edit when attestation is `unrecorded`, or drop P-8.

**5. P-14, a groupless statement about a provision is listed nowhere, and the new NOTE says it is.**
- `cell_status` takes a parameter, and `groups_unrecorded` filters on `e.parameter_id = ?`.
- **Run:** groupless provision row 4701 was written, printed "cell-status lists it under groups_unrecorded", and is in no list.
- Provision rows are 1,759 of the live rows. P-1's command counts them but gives no ids, so "they are listed" is false for them, and so is P-14's point (c).
- At minimum the NOTE must differ for a provision row, and P-1 needs a command that prints ids.

**6. P-7 puts its tests in another implementer's file.**
- P-7 tells implementer 2 to add cases to `test_scan_contract.py`. The work table gives that file to implementer 3 only and says "No file is shared between implementers".

**7. P-14 leaves one false sentence on the owner's page.**
- `governance/owner-browser.yaml:62` describes the link table: "A link can be retired, never the last one." It is missing from the consumer table and from every implementer's file list.

**8. P-9's `--distinct-from` test can pass without testing anything.**
- `add-gap --dry-run` does not print what was kept, and a gap with no typed subject never reaches the twin query. As worded, the case passes on today's code.
- It must use two open gaps on one typed subject, name each with its own flag, and assert exit 0. Today only the last flag is kept, so that call is refused.

**Minor, no code consequence.** The P-14 table says `_print_identity_proposals` prints nothing without a link. It prints its header and a "(none: ...)" line for each such figure.

## What P-14 gets right (run)
- **Writer:** a figure and a provision row with no group are accepted. A warrant with no group is refused.
- **Engine:** the groupless figure is linked `excluded` with the reason the plan quotes, and the cell is still determined.
- **K01:** clean before the group is added, FAIL for that specification once it is added, clean again when the link is retired.
- **Views and triggers:** the only view that reads the link table is `v_live_lens_links`. No trigger touches it, and nothing in the schema requires a link.
- **Data battery:** the same checks pass and fail with and without the two groupless figures.
- **Capture:** `emit_batch_sql` output replays into a copy of the canonical database with no foreign-key error, and both figures arrive without a group.
- **Unaffected tests:** `test_assess_cell_pilot.py`, `test_db_integrity.py`, `test_scan_contract.py`, `test_translations.py` and `test_issue_register.py` stay green.
- **Red as listed:** T018-02, T018-09, T018-16, T126-07, T078-27, N04 and V06, plus the two known reds (T126-29, T126-34). T078-22 is the only extra one.
- **Skills and commands:** no skill or command other than those the plan lists states the old rule.

## Per part

| Part | Result |
|---|---|
| P-14 | **Not confirmed** until 2, 3, 5 and 7 are fixed. The `db.py` changes themselves are correct. |
| P-4 | **Confirmed.** |
| P-5 | **Confirmed.** Run with real packet files: a matching packet is accepted; a changed `setting`, a packet with no `rows`, and a row lacking the cells are each refused without a traceback. |
| P-6 | **Not confirmed** (1). Part 2 (wording, the pointer refusal, `edge_owed`) is sound; L03 and L05 stay green. |
| P-7 | **Confirmed** as to the code; the test's file assignment must be fixed (6). |
| P-8 | **Not confirmed** (4). |
| P-9 | **Confirmed** as to the code; the test must be specified (8). |
| P-10 | Dropping it is right. |

## Not checked
- I did not write the rewritten tests themselves, only the code they test. Findings 3 and 8 come from reading the test code.
- `edge_owed` was read, not implemented.
- I did not run `preflight.sh`, `run_checks.py --selftest` or a full `migrate_db.py --rebuild` on the edited copy.
- P-1 to P-3 were read only where they touch groups or the packet. P-11 and P-12 were not read.

## Critic 2, second check

# Confirmation of the revised PLAN.md: P-1, P-2, P-3, P-11, P-12, order and ownership

I checked against the current tree (35f38ad7, which now includes run 15). Code changes were applied in my own copy, `/tmp/claude-0/s/312787703196/scratchpad/anta/r2`. Nothing was written in the repository.

## What would make an implementer go wrong, worst first

**1. P-2, check 5: the rule on origin is backwards and would damage correct rows (PLAN.md:200-202).**
- **Says:** "`echo_of`, `root_type` and `root_ref_id` name the work the source takes the figure from, and are empty when it states the figure as its own. Report a wrong one as a fault."
- **Actual:** a figure the source states as its own carries `root_ref_id` = the source's own number, and always a `root_type`, because `root_type` holds a kind (`committee_assertion`, `measurement_primary` and so on), not a work.
  - Of the live rows written since 24 December, 2,907 claims alone have `committee_assertion` with their own source as root. No row in that group-by has an empty `root_type`.
  - Run 14's script writes it so: `load_rows.py:48`, `["--echo-of", …] if … else ["--root-ref-id", ref]`.
  - Command: `select figure_role, root_type, case when root_ref_id=ref_id then 'SELF' … end, count(*) … group by 1,2,3`.
- **Failure case:** the reader faults nearly every correct row. P-1 item 4 orders every fault applied, so the author clears the roots (`amend-extraction --clear`). `v_value_independence` counts distinct `COALESCE(root_ref_id, root_id)` and its condition asks for a root to be present, so the source's own figures drop out of the count of independent origins.
- Only `echo_of` is empty for a source's own figure. The skill's rule for figures taken from elsewhere is at `skills/run-pipeline_SKILL.md:397-405`.

**2. P-11: the test rewrite, followed literally, stays red (PLAN.md:653-656).**
- **Says:** replace both quotes "by four or more words that the fixture text holds on page 2 (add a sentence to the fixture text if page 2 holds none)".
- **Actual:** page 2 does hold such words, so nothing is added. The two claims have the values 3 and 2, and the writer needs the number in the quote. The page mark was chosen because it "carries the digits" (docstring of `claim()`, about line 998 of `scripts/tests/test_scan_contract.py`).
- **Run:** with "the clear width of a corridor route is measured here" the suite is still 108/112, with E01, E02, E03, XX and the TypeError. After adding `Fixture limits: 2 mm and 3 mm.` to the page-two text (line 254) and quoting `Fixture limits: 2 mm and 3 mm` in both claims, it is 238/238.
- The text must say that the quote states both 2 and 3. "Same total" (line 657) is also wrong once the new cases are added: it is the old total plus the new cases.

**3. The ownership table is wrong: `scripts/tests/test_scan_contract.py` is shared (PLAN.md:44, 46, 573-575).**
- The table gives it to implementer 3 and says "No file is shared between implementers". P-7, implementer 2's part, tells him to add two cases to it and perhaps change assertions.
- **Failure case:** two people edit one file at once, or implementer 2 skips P-7's test because the file is not on his list. While P-11's fixture is red, everything after line 1060 never runs, so P-7's result may not be seen.

**4. P-1 item 3 (with P-14): the command given to find figures without a group misses statements about provisions (PLAN.md:98-103).**
- **Says:** `cell-status --parameter-id N` "lists them".
- **Actual:** P-14's query filters on `e.parameter_id = ?`. The refusal P-14 removes is common to figures and provision rows (`scripts/db.py:13681`), so a provision row with no group becomes writable. It has no parameter, so no `cell-status` call can list it.
- There were 1,759 live provision rows before run 15. The count command does include them, so a run could report a number it cannot trace to rows.
- P-1 needs a query that lists ids over the whole run. P-14's sentence "They are listed" is untrue for provisions.

**5. P-1 item 4: an order that cannot be kept (PLAN.md:133-135).**
- **Says:** every fault is "applied or answered in the pull request text, before the critic".
- **Actual:** the pull request is opened last (step 9 of `research-run.md`), after critic, adjudication and close. At the time of the critic that text does not exist, so he cannot see an answer to a disputed fault. It needs a place that exists then, such as a file in the session folder.

**6. P-1's proof no longer matches the database (PLAN.md:170-171).**
- Run 15 has been merged. The step 7 command works and is right, but now prints run 15's five later migrations (`…032645`, `…032649`, `…032712`, `…032747`, `…032822`), not run 14's three.
- An implementer told to follow literally would see a mismatch. State the expected result as "every migration applied after the first one of the last research run that has a recorded pass".

**7. Small.**
- P-1 item 2 says "add three bullets" and lists four; the fourth is the moved e-mail sentence.
- P-3 and P-1 both add the word `groups_unrecorded`. `skill_vocabulary_audit` is already red with 42 words and goes to 44, one for the skill and one for `research-run.md`. P-3 foresees this for the skill only.

## Checked and right
- **Replacement texts.** Every old text I tested in P-3 items 1 to 6 and P-1 items 2, 5 and 7 occurs exactly once when line breaks are ignored. P-1's step 1 sentence is literal. P-3's two `grep -c` proofs print 1 today.
- **Commands.** The step 1 column lookup, the count of figures without a group (0 today), the step 7 query and the OD-number command (checked earlier today) all run.
- **`1 m 30`.** The number check accepts it for `1m30` and refuses `1.30 m`. Translations 1633 to 1644 are written so.
- **P-2 and P-5.** The names `packet`, `rows`, `id`, `ok` and the six cells agree, and the path form is the same.
- **P-11 code and the new mining message; P-12.** `test_issue_register` 42/42, emitter selftest 19/19, `migrate_db` selftest 14/14, `run_checks.py --selftest` pass. `test_db_amend_writers` was not run again; on the earlier copy it had only the two known failures.
- **Dropped parts.** None of the drops in my scope (P-13, the stale-copy refusal, the Wayback sentences, the session-record sentence) is wrong. P-12 now says the hazard stays open, which is true.

## Per part
- **P-1:** not confirmed until 4, 5 and 6 are corrected. All else in it is confirmed.
- **P-2:** not confirmed (1).
- **P-3:** confirmed.
- **P-11:** code confirmed; test instruction not confirmed (2).
- **P-12:** confirmed.
- **Order and ownership:** not confirmed (3).

## Not checked
- The substance of P-4 to P-9 and P-14, beyond where they touch these parts.
- `preflight.sh`.
- The three new P-11 cases as test code. I ran the same kind of case by hand earlier: a plain break is found, and the real German file with its running head is not.

