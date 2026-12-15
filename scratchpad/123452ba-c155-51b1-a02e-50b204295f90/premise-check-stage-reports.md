# pipeline

**Verdict: the pipeline DEPARTS from its premise at the hand-over into specification and has nothing at render.** On the committed database no parameter carries live rows through all seven stages. Specification is the first boundary with no live data: there are no live determinations, and for parameter 3 all 8 rows are retired. The richest cell, parameter 3 (ramp gradient) × MOB, cannot be computed: the engine refuses it, citing three questions that were referred back to the owner (OD-92, OD-99, OD-100). Where the engine does compute, most "stated ●" answers have no value.

World: a scratch copy at `/tmp/claude-0/s/131274634337/scratchpad/premise-pipeline/`, origin sha256 `d6b71054…f89f8ee`, user_version 171. The canonical sha256 was the same before and after. The ordinary account (O) is the standing design `workplan/2026-12-14-all-direction-pipeline-design.md`, read through its Corrections block and the ledger to "Carried out 2026-12-14". I reused it, so the prediction was not blind. I ran the engine on every lens cell that holds evidence (80), each on a fresh copy.

**Link table (pipeline level)**

| Link | Owner | Depth | Verdict | Cause |
|---|---|---|---|---|
| L1 base→research: work listed without the owner | `db.py cell-status` (owed pairs) | EXECUTES | FOLLOWS | — |
| L2 base→specification: a direction to choose the ideal | `base_parameters.accessibility_direction`; `assess_cell.py` | FIRES (3 of 21 parameters) | DEPARTS | COMPOSITION |
| L3 every search kept with a prior, empties included | `db.py log-search` | EXECUTES (N: no prior refused; zero results with no absence class refused; P written) | FOLLOWS. "Written before" is ASSERTED: no code can order it | — |
| L4 research→evidence: admitted by a search | `search_admissions` | FIRES: 69 of 71 P3 sources | FOLLOWS | — |
| L5 translation before judgment | `db.py add_lens_link`; `assess_cell.py` | neither reads `translations` (`grep -c translation scripts/assess/assess_cell.py` = 0) | DEPARTS | BEHAVIOUR |
| L6 Co-1 co-producers credited | `evidence_source_authors.role` (no CHECK, only `author`); `co1_provenance` (prose) | FIRES as prose only | DEPARTS | BEHAVIOUR |
| L7 judgment→synthesis→specification ("specify syntheses") | `assess_cell.py` | it reads no `conflicts`/`connections` and writes synthesis-stage `convergence_*` itself | DEPARTS (N=C: run-pipeline §5 says so) | COMPOSITION |
| L8 determination computed, not typed | `assess_cell.py` (only writer) | EXECUTES; repeat run gives byte-identical SQL; mirror holds (d465 = A-REACH) | FOLLOWS | — |
| L9 a figure is stored only with a value (OD-08) | `assess_cell.py` | EXECUTES | DEPARTS | EDGE, reachable on the ordinary path |
| L10 codes beside evidence, not as evidence | marker sweep | EXECUTES: code-only cells come out ○/⚠, never ● | FOLLOWS | — |
| L11 completion per term and per stage | `db.py cell-status` | EXECUTES | FOLLOWS. Judgment "owed" omits untranslated passages | — |
| L12 page→retrieval trace | `v_determination_provenance` → ref_id → `retrieval-log/*/manifest.jsonl` sha256 | FORMS by a file join | ASSERTED at render: no specification renderer (`ls scripts/generate`) | — |
| L13 empties, dissent, translator and reviewer on the page | — | — | UNREACHED (L12) | — |

**Play-back (positive control).** I took the most-studied measure, ramp steepness, for wheelchair users. The searches were all recorded with what was expected beforehand, and an empty search had to say why it was empty. The sources were admitted and the figures were read and tied to groups of people. When the machine was asked for the answer, it refused: three questions about how to grade an unverified source and sources that disagree have been waiting on the owner since November. For colour contrast for blind readers it gave a full-strength mark with no number at all. The one source behind that mark is a French factsheet that has no English rendering. Nothing turns any of this into a page.

**Worst findings, ranked**
1. **L9 DEPARTS.** 11 of the 23 computed answers are `stated ●` with no value, and 21 of the 23 have no value at all. This affects every parameter without a recorded direction (parameters 7, 8, 14, 16, 23 come out ●). The page would show a full-strength mark on nothing. Correction 9 then hides the row. Reproduce with `results2.txt` and `nonpend.txt` in the scratch folder.
2. **L5 DEPARTS.** Non-English figures that are judged into lenses and have no translation row: `select upper(lang_detected),count(*)…` (query in the transcript; it gave 104 of 228 non-English-or-unknown on 2026-12-14; re-run it rather than trust that figure). One of them, extraction 401, governs the ● above.
3. **L7 DEPARTS.** The synthesis stage is hollow. Its tables are empty or unread, and the engine computes "convergence" itself as `pending_assessment`.
4. **L6 DEPARTS.** For REF-01009, the eight disabled youth co-researchers exist only in a prose cell, not as credited rows. No view carries Co-1 credit toward render. `author_count`/`author_display` are NULL on all sources.
5. **L2.** Only parameters 3 and 12 can ever yield a value. This is a base hand-over defect that no gate flags.

**Maintainer fixes (listed, not built)**
- The engine should store no value-less determination (OD-08) and should refuse, naming `set-parameter-direction`.
- `add-lens-link`/`add-extraction` should refuse a non-English passage that has no current translation (2026-11-20 "translation runs before judgment"), or the engine should exclude such figures with a reason.
- `cell-status` judgment.owed should list missing translations.
- Fix the stage-map and run-pipeline disagreement over `extraction_relations` (judgment vs synthesis).

**Owner questions**
- OD-P1: OD-137 says "the grading is just the evidence tier for sources". Does that settle OD-92: when sources stating one value differ in grade, is each shown with its own mark beside it? Until answered, the ramp-gradient page for wheelchair users cannot exist.
- OD-P2: Should the answer be computed from your synthesis (agreements, conflicts, connections between measures)? If not, "synthesize then show" has no effect on any figure in the book.
- OD-P3: May a figure in another language decide an answer before anyone has rendered it in English? Today it can, so you could vet a page whose basis you cannot read.
- OD-P4: When a study's co-researchers are disabled people who are not listed authors, must the book name them? Today it names them nowhere.
- OD-P5: For a measure with no recorded "which way is better", should the book show nothing, or the graded range of what sources state?

**Disclosures**
- [GAP] No specification renderer exists, so L12 and L13 are untestable.
- [GAP] OD-92, OD-99 and OD-100 are referred back to the owner and block the richest cell.
- [UNVERIFIED] Whether owner question 12 (2026-11-06 round 3, on engine reading connections) was ever answered.
- [ASSUMPTION] `--slug accessible-circulation-geometry` was used for every cell. The engine says the slug does not select evidence.
- [ASSUMPTION] The stage-map's table-to-stage assignment is taken as authoritative. It is "JUDGED, NOT DERIVED".
- [CONFIDENCE] High on L5, L7 and L9: each was measured by running the engine and the writers on scratch copies.
- [NULL] I wrote no fixture rows beyond one test search and engine outputs on throwaway copies. Nothing was emitted, committed or filed as a gap.
- Glossary entries marked OWNER DECISION NEEDED that touch these links: **evidence**, **adjudicate**, **stated**, **grey**, and the pending part of **pending**. L8 and L9's "stated" is therefore partly AMBIGUOUS.


---

# base

**Verdict: base mostly does what the owner's words say. Four links depart. The worst: ICF codes and names missing from the fetched WHO file are accepted, and a "reviewed" translation can be reviewed by the same model in the same session that wrote it.**

World: scratch copies of data/guidebook.db in /tmp/claude-0/s/131274634337/scratchpad/premise-base/ (g.db, r1.db, r2.db). Origin sha256 d6b71054…f89f8ee, user_version 171. The canonical sha256 was the same before and after. Fixtures stayed in the scratch copies; nothing was emitted or committed. O is the standing design (workplan/2026-12-14-all-direction-pipeline-design.md: Base card, §2.1, §5, read through its Corrections block). I reused it, so the prediction was not blind. Premise: "base is a stage insofar as it supplies the base information upon which research can perform its task…" (PS:2302), plus the owner's 2026-11-20 words: base substitutes for asking for a topic, records all translation work, readies the identity/need/ICF mapping, and converts units.

| Link | Owner (file, symbol) | Depth | Verdict | Cause |
|---|---|---|---|---|
| L1 next research cells from base alone | `v_coverage_priority`; `db.py coverage` | EXECUTES; not FORMS (every verb or skill needs a `--slug`) | INERT | BEHAVIOUR |
| L2 reviewer is never the translator | db.py `review_translation` (casefold name compare) + CHECK | EXECUTES | DEPARTS | EDGE/WORD |
| L3 ICF code or name not in the fetched file is refused | db.py `insert_icf_code` | EXECUTES | DEPARTS | BEHAVIOUR |
| L4 identity -> needs + ICF codes, names, warrants | db.py `lens_crosswalk`, `v_lens_crosswalk` | EXECUTES | FOLLOWS for BLIND; empty for MOB, SCI, LMB, MOVE, VES; unknown code is silent | EDGE |
| L5 1:12 read as % and degrees, nothing stored | dbcore `to_canonical`/`from_canonical`, `base_units` | EXECUTES | % FOLLOWS; degrees DEPARTS | BEHAVIOUR |
| L6 scope by owner heading | db.py `set_pair_scope` | EXECUTES | DEPARTS (warrant discarded) | BEHAVIOUR |
| L7 original beside rendering | db.py `translations --show` | EXECUTES/FIRES | FOLLOWS | - |
| L8 figure kept in translation | db.py `record_translation` | EXECUTES | FOLLOWS for numerals; spelt-out numbers unchecked | EDGE |
| L9 observe-term / adjudicate-term | db.py `adjudicate_term`, `insert_term` | EXECUTES/FIRES | FOLLOWS | - |
| L10 returns into base | contract `base.re_entry` | - | lists 1 of the design's 6 kinds; new terms reach base through `add-term --from-observation` | STALE-PROSE / AMBIGUOUS |
| L11 no curated duplicate (rules 5/8) | dbcore `NON_QUANTITY_DOMAINS`; `base_icf.component`/`is_range` | - | DEPARTS (minor) | BEHAVIOUR |

**Positive control, in plain words.** A Swedish sentence from a building rule ("a ramp may have a slope of at most five percent") was waiting for translation. A model's English version was recorded with its translator's name, then marked reviewed under a different reviewer name. The reader's listing then showed the Swedish original and the English side by side, with who translated it, who reviewed it, and when. I ran it on two fresh copies and got the same result. But the English I entered was a placeholder that said nothing about five percent, and it was still accepted and shown. The tool checks numbers written as digits, not numbers written as words.

**Worst findings, ranked:**
1. L3: the code d4651 is not in the fetched WHO tabulation. `add-icf-code --icf-code d4651 --title '…' --title-source memory` is accepted (as unverified). The design says this must be refused.
2. L2: in the canonical database, 108 of the 110 current reviewed translations were reviewed in the session that created them. 90 of them have a reviewer name that is just the translator's name plus a suffix. The tool also accepts a reviewer kind of `person` with a model's name, which corrupts the "human reviewed" column the owner asked for (answer 2).
3. L6: `set-pair-scope` checks that an owner heading exists, then stores neither the heading nor the session nor a date. Any owner heading passes, whatever it is about (I used OD-04's to scope out EN/AU). No record says why a pair is out.
4. L5: no unit for degrees exists, although the gradient definition names degrees. The canonical database holds 4 figures in "degrees" that cannot be compared.
5. L1: 3,040 of the next-cell rows tie at the top score. The owner's P1, P2, P3 order is not held anywhere.
6. L11: `terms.domain` has no CHECK, and a typed list in code gives its values meaning. 17 terms carry the retired "functional_axis" domain.

**Maintainer's fixes (listed, not built):**
- Refuse an ICF code or title that is not in the fetched payload.
- Refuse a reviewer whose session or model is the translator's, and refuse kind `person` with a model id.
- Store the approval heading, session and date on scope changes.
- Add a degrees unit, with the non-linear conversion done by function.
- Add a no-slug next-work verb, ranked by priority tier.
- Add a CHECK on `terms.domain`.
- Mark unknown identities in `lens-crosswalk`.
- Fix stale prose: run-pipeline's "until scope_status is recorded" (it is now filled), and the contract's base re-entry list.

**Owner questions:**
- OD-B1: Must a translation's reviewer be a separate session or instance, or is the same model under another name enough? Today most shown translations would fail the stricter test.
- OD-B2: Should a pair being left out of scope carry its reason on the record, so an unsearched pair is never read as "no literature"?
- OD-B3: Should the next-work list follow your priority order (P1, P2, P3) and run by term, or stay by topic as it is now?

[GAP] No base "done" computation, so a returned term cannot hold a term open.
[GAP] Unit-cell joins: `claimed_unit` holds conditions in parentheses.
[UNVERIFIED] Whether `to_canonical` parses units like "rise:run ratio (maximum…)".
[ASSUMPTION] "the base has to record all the translation work" names the base stage, not just "the database". The glossary entry "pair" is OWNER DECISION NEEDED, which makes the L6 wording AMBIGUOUS.
[CONFIDENCE] High on L2, L3, L5 and L6 (run). Medium on L1 and L10 (read).
[NULL] Lang_jur_map orphan codes: left to the other agent.


---

# research

**Verdict: the research stage only partly follows the owner's premise.** It refuses a search logged without a prior expectation, and it keeps and classifies a search that found nothing. It does not enforce the order of searching, it does not count one work once, it does not make exclusion reasons honest, and it does not compute when research is "done". Two links were not tested: whether an empty search appears on the page, and the work list for a pending determination.

**World.** Scratch copy at `/tmp/claude-0/s/131274634337/scratchpad/premise-research/g.db`, with a repeat on `g2.db`. Origin sha256 is d6b71054…f8ee and `PRAGMA user_version` is 171. The canonical sha256 was the same before and after. Nothing was emitted, committed or filed. O is reused from the standing design (`workplan/2026-12-14-all-direction-pipeline-design.md`: Research card, §2.2, §3.4, §5), read through its Corrections block (item 4: OD-138 and answers 1 and 4). Because O was reused, the prediction was not blind.

| # | Link | Owner (file:symbol) | Depth | Verdict | Cause |
|---|---|---|---|---|---|
| 1a | A search with no prior is refused | `scripts/db.py:log_search` | EXECUTES, FORMS (run-pipeline §2) | FOLLOWS (FIRES: older rows have no prior) | — |
| 1b | A plan dated after its run is refused | NO OWNER. There is no plan record: the prior is written in the same call as the results, and `--backfill 1` with "written after seeing results" was accepted | — | ASSERTED / DEPARTS | BEHAVIOUR (R8's own resolution admits it) |
| 2 | A T1 search before any Co-1, T2 or Co-2 plan is refused | NO OWNER at write time. `research_batch_dod.py` R1 only counts Co-1/Co-2 per batch and is waived by the string `CO1-NOT-APPLICABLE` | EXECUTES (accepted) | DEPARTS | BEHAVIOUR |
| 3 | A zero-result search is kept and visible in provenance | `log_search` keeps it and requires an absence class (R14). No render owner: run-pipeline §7 and the reference pages never mention empty searches | EXECUTES at write; ASSERTED at render | FOLLOWS / ASSERTED | — |
| 3b | Empty means empty in the work list | `db.py:cell_status` counts `results_admitted=0` as `examined_empty` | EXECUTES | INVERTED | WORD + BEHAVIOUR |
| 4 | An exclusion with no reason, or a reason outside the vocabulary, is refused | `insert_search_candidate`. OUT-OF-SCOPE with no reason, and EXHAUSTED with the reason "didn't like it", were both accepted | EXECUTES | DEPARTS | BEHAVIOUR |
| 5 | One work found in two languages is one candidate | NO OWNER. The same DOI gave 4 rows from 2 searches, with contradictory dispositions and a URL-form duplicate. No view joins candidates | EXECUTES | DEPARTS | BEHAVIOUR |
| 6 | A pending determination's work list names unsearched cells and strata | `cell_status` names language/jurisdiction pairs only, never strata, and is not keyed on a determination. No live specification exists | EXECUTES (pairs) | UNREACHED for the determination; DEPARTS on strata | COMPOSITION |
| 7 | "Done" for research is computed (saturation, answer 4) | `saturation_signal` is stored and only `v_coverage_jurisdiction` reads it. No done-test exists | — | ASSERTED | BEHAVIOUR |

The repeat control matched: the T1-first search wrote identical rows on both copies, timestamps aside. The subject was confirmed: rows were counted before and after each act.

**Play-back of the positive control.** I asked the system to record a search on ramp slope in Danish, with my expectation written in. It accepted the search and stored my words with it. I recorded a second Danish search that found nothing and said why. That was kept too. Then I recorded a Swedish search that turned up the same paper as before. The system filed the paper twice as two separate finds, and it later let me set one copy aside without giving a reason. When I asked what research was still owed, it listed every search as "looked and found nothing", including the three that had found papers.

**Worst findings, ranked.**
1. INVERTED (3b): `cell-status` reports searches that found results as "examined, empty", because it reads admissions rather than results. Canonical holds a large share of such rows (`select count(*) from search_executions where deferred_reason is null and results_found>0 and coalesce(results_admitted,0)=0`). This is a sibling of the OD-138 (4) defect.
2. DEPARTS (2): searching Co-1, T2 and Co-2 first is unenforced at write time.
3. DEPARTS (5): no candidate identity exists across languages, so one study can be counted more than once.
4. DEPARTS (4): the exclusion reason is optional free text.
5. ASSERTED (1b, 3 at render, 7): a prior written before the run, empty searches on the page, and research "done".

**Maintainer's fixes (listed, not built).**
- Make `cell_status` split on `results_found`.
- Have `insert_search_candidate` require a reason from a CHECK vocabulary for non-ADMITTED dispositions.
- Normalise the DOI/URL and refuse or point a duplicate candidate at the existing one.
- Add an order refusal in `log_search` for `target_tier=1` without prior Co-1/T2/Co-2 rows for the subject.
- Fix the stale prose of R8, R1 and run-pipeline §2 once these are built.

**Owner questions.**
- OD-R1: Should a controlled-research search be refused until lived-experience, synthesis and OT-guideline searches exist for the same topic and language? If not, Co-1 work can arrive last or never, and the book's evidence base tilts toward lab studies.
- OD-R2: What makes research on a topic "done": a session declaring saturation, or a computed rule such as N consecutive searches adding nothing new? Without one, the book cannot say a gap is real rather than unsearched.
- OD-R3: Is a prior expectation written in the same act as the results acceptable? If not, a separate plan record is needed. Otherwise post-hoc priors stay indistinguishable from real ones.
- OD-R4: Should empty searches appear on the rendered page? Without them, readers cannot tell absence from neglect.

[GAP] No plan or hit record exists, and there is no candidate de-duplication or exclusion vocabulary.
[GAP] `cell-status` misreports searches with results as empty.
[GAP] No render path shows zero-yield searches.
[UNVERIFIED] The Q6 premise could not be tested, because no live determination (pending or otherwise) exists.
[ASSUMPTION] OUT-OF-SCOPE and EXHAUSTED dispositions stand in for "exclusion".
[ASSUMPTION] Treated target_tier 2 and sr_meta as the T2 stratum.
[CONFIDENCE] High on links 1a, 2, 3b, 4 and 5, which were run. Medium on the render absence, which rests on a search of the skills and reference pages.
[NULL] The words research, search, plan, prior expectation, screening, exclusion, candidate and zero-yield have no glossary entry. Lead and mining are OWNER DECISION NEEDED, so link 7's mining part is AMBIGUOUS. No later sessions/ words supersede the premise.


---

# evidence

**Verdict: the evidence stage does not keep its promise at its boundary.** It does refuse passages that aren't in the retrieved copy, figures that aren't in their passage, and "verified" sources with no retrieval record. But at write time it accepts an invented co-author and the dropping of a Co-1 co-producer. It accepts English units on a Dutch figure, and the same source three times over. Nothing performs a blind second reading, and the determination engine ignores a figure marked contradicted.

World: a scratch copy at /tmp/claude-0/s/131274634337/scratchpad/premise-evidence/g.db. Its origin sha256 is d6b7105491ed445f72f3881342f92fd4aaad47c86c81a36aa17b75cd1f89f8ee, user_version 171, HEAD 190c904. The canonical sha256 was the same before and after. All payloads were local fixtures in that folder's `rl/`, with no network fetches. O was reused from the standing design (Evidence card, §2.3, §5) and read through Corrections 2026-12-14, so the prediction was not blind. Premise sources: the spine sentence (ledger "you research slugs") and the owner statements of 2026-11-28 (fifth and sixth). The glossary marks **evidence** and **locator** OWNER DECISION NEEDED.

| # | Link | Owner (file, symbol) | Depth | Verdict | Cause |
|---|---|---|---|---|---|
| 1a | Invented author refused | `db.py` add-source dispatch (no payload check); `retrieval_log.py` `_verify_presence`, registry `author_fidelity` (advisory) | EXECUTES (flags it after the write, exit 1) | DEPARTS | BEHAVIOUR: detected afterwards by an advisory check, not refused |
| 1b | Dropped co-author refused | same | EXECUTES | DEPARTS (EDGE) | Presence mode prints "cannot detect an omitted author"; a Co-1 source with one co-producer removed passed |
| 2 | No retrieval record refused | `db.py` add-source VERIFIED guard | EXECUTES | FOLLOWS | A source stored as unverified, with no retrieval, is accepted (the owner's 2026-11-14 keep-with-⚠). No attempts are recorded |
| 3 | Passage not in payload, or figure not in passage, refused | `db.py` add-extraction verbatim and numeral checks | EXECUTES | FOLLOWS | Both refused, with readable reasons |
| 4 | English in an original field refused | add-extraction verbatim check; `record-translation` | EXECUTES | DEPARTS | An English quote is refused only indirectly (not in the payload; the exemption is refused while body text is held). `claimed_unit` "percent" and "per cent" accepted for "5 procent" |
| 5 | Blind disagreement raises a return and stops the determination reading that figure | NO OWNER for the blind reading; `assess_cell.py` | EXECUTES | ASSERTED / DEPARTS | `extraction_status=contradicted` left the result unchanged: same `derivation_sha` (91ca6c49…) with and without it. `raise-follow-up` reasons have no "disagreement" value |
| 6 | Co-producers credited with a locator and named on the page | `co1_provenance` (free text); author `role` has no CHECK and every row reads `author` | EXECUTES | DEPARTS / UNREACHED | `--co1-provenance "x"` accepted; no locator column. No renderer on main, so "named on the page" is untested |
| B | Boundary: passages live at evidence | none; the quote is held only on judgment's figure row, which demands a disability-lens | — | AMBIGUOUS | COMPOSITION; the owner's fifth statement says judgment supplies what evidence cannot |

**Play-back of the positive control.** A two-author Dutch field study was saved as a local copy, and its title and authors were checked against that copy. Its statement that disabled people co-designed it was recorded as the reason it counts as co-produced evidence. The sentence "De helling mag niet meer dan 5 procent bedragen" was accepted only after the copy was read and a page location given. The 5 was confirmed to appear in that sentence. An English rendering was stored beside the Dutch, marked machine-made. Then the engine made this single two-sentence fixture the sole basis of the live wheelchair-user ramp-gradient result, shown as ● but capped at provisional by an open gate.

**Worst findings, ranked**
1. Dropping a Co-1 co-producer is not caught at all (1b). This is CLAUDE.md §5(c)'s worst failure, still open.
2. A figure marked contradicted still governs the determination (5).
3. An invented author is written, and only an advisory check reports it later (1a).
4. The same source (same URL and title) was admitted three times as REF-01086, REF-01087 and REF-01089 with no refusal, so one study can be counted three times.
5. English units are accepted into `claimed_unit` (4). The engine then reported the three entries as "different units" ('%', 'per cent', 'percent').
6. The Co-1 warrant accepts "x" and has no locator (6).

**Maintainer's fixes (listed, not built)**
- Run the presence diff inside add-source, refusing any person absent from the payload.
- Give the JSON/byline route a check for authors left out.
- Refuse an add-source whose URL, DOI or title matches an existing source.
- Have the engine exclude contradicted or contested figures, and add a disagreement reason or return.
- Require a locator for the Co-1 warrant and verify it against the payload.
- Refuse a `claimed_unit` absent from base or from the passage.
- Refuse a translation identical to its original (one was accepted).

**Owner questions**
- **OD-E1.** Should the book refuse a source at the moment it is recorded when a named author is not in the retrieved copy? Today it is accepted and flagged later by a check nothing blocks on, so an invented co-author can reach a page.
- **OD-E2.** Do verbatim passages belong to evidence (recorded before any group is attached) or to judgment? Today a passage cannot be recorded without naming a disability group, so evidence cannot "record our research as found."
- **OD-E3.** When a second reading of a figure disagrees, should that figure leave the determination until someone settles it? Today the page would still rest on it.
- **OD-E4.** Must the page name co-producers individually, with where the source says so, or is a phrase enough? Today "x" is accepted.

[GAP] No blind double-extraction mechanism and no disagreement return kind.
[GAP] No renderer on main, so link 6's page half is UNREACHED.
[UNVERIFIED] Whether `--verbatim-exempt` lets English into `claim_text` when no body text is held (a standards PDF): not run.
[UNVERIFIED] FIRES depth was not measured against committed batches.
[ASSUMPTION] CLAUDE.md goal item 2 is treated as owner words for `claimed_unit`.
[CONFIDENCE] High on links 1, 3, 5 and the duplicate admission; medium on 4 (the unit field's intended content is not fixed).
[NULL] No live fetches, no migration, no commit, no gap filed; the untracked `retrieval-log/session_2026-12-14-lang-jur-map-codes/` was already there and is not mine.


---

# judgment

**Verdict: the judgment stage DEPARTS from its premise.** It holds the lens rule, keeps tier blind to language and checks numerals against the passage. It does not refuse a statutory code reclassed as T1 or Co-1. It lets a non-English claim be written and adjudicated before any English rendering exists. It accepts an English value the source never wrote. It has no stale or "judgment done" state, and no code enforces the model floor.

World: scratch copies of `data/guidebook.db` (origin sha256 `d6b7105491ed445f72f3881342f92fd4aaad47c86c81a36aa17b75cd1f89f8ee`, user_version 171, HEAD 190c904) in `/tmp/claude-0/s/131274634337/scratchpad/premise-judgment/`. The canonical sha256 was the same before and after. I reused the standing design as O (read through its Corrections block), so the prediction was not blind. Glossary: **claim**, **adjudicate** and **admission** (open item 17) are OWNER DECISION NEEDED. **judgment**, **soundness**, **weight** and **supersede** have no entry.

| Link | Owner (file, symbol) | Depth | Verdict | Cause |
|---|---|---|---|---|
| J1 non-English claim, no rendering | `scripts/db.py` `insert_extraction`; `translations --due-at judgment` | EXECUTES (accepted); FORMS (listed as owed only afterwards) | DEPARTS / AMBIGUOUS (claim) | COMPOSITION: the translation is keyed to the claim row, so it cannot come before the claim |
| J2 typed value vs figure pointer | `insert_extraction` numeral check; `amend_extraction` | EXECUTES; FIRES | numeric FOLLOWS; qualitative DEPARTS | BEHAVIOUR |
| J3a Co-1 with no co-producer row | `amend_source` / `_retype_source` (free-text `co1_provenance` only) | EXECUTES; FIRES | DEPARTS | BEHAVIOUR |
| J3b T1–T3 for a code | `_retype_source` → `derive_tier` | EXECUTES | INVERTED | BEHAVIOUR |
| J4 population-match grade required | none in `insert_extraction`; engine flag `needs_population_assessment` | FORMS (a flag, not a refusal) | DEPARTS / AMBIGUOUS (admission) | BEHAVIOUR + WORD |
| J5 language changes no tier | `schemas/tier_derivation.py` `derive_tier`; `assess_cell.py` | EXECUTES (mirror) | FOLLOWS | — |
| J6 superseded figure → claim stale, judgment not done | NO OWNER | — | ASSERTED | WORD + BEHAVIOUR |
| Lens: at least one of three | `insert_extraction`; `retire_lens_link` refuses the last link | EXECUTES; FIRES (0 live claims unlinked) | FOLLOWS | — |
| Zero links after judgment is a defect | no done computation; 8 of 207 observed terms unadjudicated | EXECUTES | INERT | BEHAVIOUR |
| Model floor for judged text | NO OWNER (the reviewer's class is recorded by name, not verified) | — | ASSERTED | — |

Measured results behind the table:
- **J3b:** one `amend-source --field evidence_type --replacement clinical --scope high_control` call moved statutory code REF-01010 (`source_type=code`) from tier 6 to tier 1. A free-text "consulted in drafting" warrant moved it to Co-1, with no co-producer credited.
- **J3a, live case:** REF-01084 is Co-1 at tier 1, but its own warrant says "the bytes do not state that the authors are blind." Every author row in the database has role `author`, so no co-producer role exists.
- **J2:** a French passage took the typed value "reverberation must be very short for everyone". 12 of 12 live non-English qualitative rows hold a value absent from their passage.
- **J5:** I flipped 54 sources' language to English. The engine output was identical (●, stated).
- **J6:** a claim's passage cannot be amended, which is good. Retiring a claim silently hides its links. `supersede-source` folds the source: n_sources went 3→2 with an unchanged `derivation_sha`. Nothing marks a claim stale.
- **Repeat control:** two fresh copies wrote identical rows.

**Play-back (positive control).** I took a French grey report on meeting-room acoustics that the project has already read and verified. I recorded that it specifies 0.6 seconds of reverberation, quoting its French sentence and section, and tied it to Deaf and hard-of-hearing people by reasoning from its mention of hearing loops. The system checked that the number appears in the quoted words and that the quote and section were given. It accepted the claim. Only afterwards did the work list show that this sentence still owes an English translation. Nothing asked how well the study's people match the people served, and nothing asked who or what model made the judgment.

**Worst findings, ranked**
1. INVERTED: one call lifts a statutory code to T1 or Co-1. The wall exists only for figures' locators, not for a source's type.
2. DEPARTS: Co-1 rests on free text; there is no credited co-producer row (REF-01084 is live).
3. DEPARTS: qualitative values are typed English the source did not write (12 live rows).
4. DEPARTS: claims are judged before any English rendering exists.
5. DEPARTS/AMBIGUOUS: the population-match grade is optional, per source not per claim, and identity-only, so ICF and access-need links can never be graded.
6. ASSERTED: no stale state, no "judgment done", no model floor, no soundness or appraisal column.

**Maintainer's fixes (listed, not built)**
- Refuse a `code`, `standard` or `guideline` source_type moving to an evidence_type that derives T1–T3.
- Require a co-producer credit (an author role plus a locator) for Co-1.
- Refuse a qualitative `claimed_value` not found in the passage, or key it to a span of the passage.
- Put the passage, and its translation, at evidence before the claim.
- Grade population match per claim and lens.
- Add a computed judgment-done view: unrendered, ungraded, retired or folded inputs, unadjudicated terms.
- Fix the glossary: add entries for judgment and soundness; `superseded` on sources means a duplicate.

**Owner questions**
- OD-J1: Should the book refuse to judge a foreign passage until some English rendering exists? Today a claim can govern before you could read it.
- OD-J2: May a qualitative finding carry a summary in our own words? If so, readers may see words no source wrote.
- OD-J3: Does Co-1 standing require named co-producers recorded as credited people? Should REF-01084 keep ● as it stands?
- OD-J4: Must every claim carry a graded match between the people studied and every group it is linked to before it can shape a page? Or is a per-source grade on identity alone enough?
- OD-J5: When a source is withdrawn or folded into another, should its claims show as stale and hold the page back until re-judged?

[GAP] No soundness or appraisal-tool column and no verdict (admit / exclude / not salient) at judgment.
[GAP] No co-producer author role.
[UNVERIFIED] Whether any registry check (e.g. `adjudication_integrity`) would go red on J3b. I did not run the suite.
[UNVERIFIED] Whether an unchanged `derivation_sha` after a fold is intended.
[ASSUMPTION] "The figure under a claim" maps to source supersession or claim retirement, because figure and claim are one row here.
[CONFIDENCE] High on J1–J5 and the lens results (run). Medium on J6 and the model floor (absence found by search).
[NULL] I could not test the population-match flag on parameter 3: the engine refused that cell on OD-92 and OD-99.


---

# synthesis

**Verdict: the synthesis stage DEPARTS from its premise.** Convergence (agreement among sources) is computed reliably, but inside the specification engine. Nothing the synthesis stage itself writes (connections, conflicts) is read by any later stage. Independence (counting one study or author group once) is not counted by author group. Conflicts between groups are never found by the machine. The model floor and the membership refusals are only partly held.

**World.** Scratch copies of `data/guidebook.db` in `/tmp/claude-0/s/131274634337/scratchpad/premise-synthesis/` (g.db, rep.db, ren.db, f.db). Origin sha256 `d6b7105491ed445f72f3881342f92fd4aaad47c86c81a36aa17b75cd1f89f8ee`, `user_version` 171. The canonical sha256 was the same before and after. O is the standing design `workplan/2026-12-14-all-direction-pipeline-design.md` (Synthesis card, §2.5, §5), read through its Corrections block. I reused it, so the prediction was not blind.

**Glossary.** "independent" and "claim" are OWNER DECISION NEEDED, so link 1 is AMBIGUOUS from the start. "synthesis" and "convergence" are RULED (convergence means values within 2%, evidence of common practice). "conflict", "finding", "connection", "harm", "failure", "weighing" and "cross-slug" have no entry.

| # | Link | Owner (file, symbol) | Depth | Verdict | Cause |
|---|---|---|---|---|---|
| 1 | Two claims by one author group count once | `assess_cell.gather_sources` (DISTINCT ref_id); view `v_value_independence` (root_ref_id, typed by hand). Nothing reads `evidence_source_authors` for this | EXECUTES | DEPARTS / AMBIGUOUS | BEHAVIOUR + WORD |
| 2 | Non-overlapping lens ranges raise a conflict candidate with no agent noticing | NO OWNER (no overlap code in `assess_cell.py`, `db.py`, `dbcore.py`); `add-conflict` is hand-only | — | ASSERTED | BEHAVIOUR |
| 3 | Synthesis text below the model floor refused | `db.py` `add-connection` hard-codes `opus_reviewed: 0`; no writer sets it; no model check | EXECUTES (accepted) | DEPARTS | BEHAVIOUR |
| 4a | Finding with one member refused | `db.py` `insert_connection` arity | EXECUTES | FOLLOWS for CROSS-PARAMETER, CROSS-POPULATION, COMPOUND-INTERACTION; DEPARTS for METHODOLOGY (one member accepted, CON-0001) | DELIBERATE in N, not in O |
| 4b | Non-admitted member refused | same | EXECUTES (accepted) | DEPARTS: an extraction whose source has no admission row was accepted (CON-0003) | BEHAVIOUR |
| 5 | Three languages on one parameter in one view with converted values | `dbcore.to_canonical`/`bound_on_scale`, used only inside the engine for the shown value | EXECUTES (engine) / FORMS: none | DEPARTS: no per-claim cross-language view; the report carries no language; `evidence_sources.language` is empty on all 97 rows | BEHAVIOUR |
| Exit | Specification reads synthesis | the engine writes its own convergence row; "No code reads `connections`, `connection_targets` or `conflicts`" (run-pipeline SKILL §5) | FIRES: 0 connections, 0 conflicts | INERT | COMPOSITION |
| Returns | rejudge, link_attention | `pipeline-contract.yaml`: synthesis has no `re_entry`, and none names `from_stage: synthesis` | — | ASSERTED | BEHAVIOUR |
| M | Reorder or renumber inputs changes nothing; two groups with the same evidence come out the same | `assess_cell.determine` | EXECUTES | FOLLOWS: A-REACH and d465 (same 36 figures) give the same value, state, marker and sources. Renumbering every figure id changed only ids and `derivation_sha`. A repeat on a fresh copy reproduced the sha | — |

**Play-back (the positive control).** For the ramp-gradient quantity, read for people who need to reach, the machine gathered every recorded figure tied to that group. That came to 36 figures from 12 building-code documents. It placed their figures on one scale and found a ceiling of 5 percent, which it also showed as 1 in 20. Because only codes supported it, it graded the result as a weaker, provisional basis. It gave the warning mark because no recorded source links this group to these figures, and it listed those figures as owing targeted research. The same evidence read for the matching activity group gave the identical answer. For wheelchair users the machine refused to answer, naming the owner questions that block it.

**Worst findings, ranked**
1. Exit is INERT: written connections and conflicts reach neither the determination nor the page, so synthesis' own output never reaches the book.
2. Conflicts between groups exist only if an agent notices them. Disagreement can therefore go unshown, against correction 6 ("disagreement is shown").
3. Independence counts sources, or roots typed by hand, not author groups. Two papers by one team count as two.
4. Any session or model can write synthesis text. `opus_reviewed` can never be 1.
5. Members from non-admitted sources are accepted, and a METHODOLOGY finding needs only one member.
6. No cross-language side-by-side view. Language is held only in `lang_detected`, in mixed case (`FR`/`fr`).
7. Smaller defects: `conflicts` uses the identity lens only, against the three-lens ruling of 2026-08-28. `convergence_assessment` keeps JSON arrays beside `convergence_sources` (rule 5).

**Maintainer's fixes (listed, not built)**
- A view per parameter comparing lens ranges, to raise conflict candidates.
- Author-group overlap feeding independence.
- A model check on `add-connection`/`add-conflict`, or drop `opus_reviewed`.
- Refuse members from unadmitted sources.
- A per-parameter view of claims with language and canonical value.
- Re-entry carriers from synthesis.
- Lens columns on `conflicts`.
- Drop the JSON array columns.

**Owner questions**
- OD-S1: Should the determination read recorded conflicts and connections? If not, synthesis findings never change or annotate a page.
- OD-S2: Do two papers by one research team count as one basis? Until you rule on what "independent" means, one team can look like agreement.
- OD-S3: May a methodology finding stand on one member? If so, one source's method note reads as a synthesis.

[GAP] No machine detection of non-overlapping lens ranges, and no synthesis re-entry carriers.
[GAP] Synthesis outputs have no downstream reader.
[UNVERIFIED] The "move the stronger tier to the other side" mirror and renumbering of source ids were not run.
[ASSUMPTION] "Non-admitted" means no `v_source_admission` row. An UNVERIFIED but admitted source was not treated as non-admitted.
[CONFIDENCE] High on links 2, 3, 4 and Exit (run); medium on link 1 (code search plus live data, no author fixture).
[NULL] `connections` and `conflicts` hold 0 rows in the canonical database. FIRES: NOT OBSERVED.


---

# specification

**Verdict: the specification stage keeps three of its four promises (no model types a value, codes are never marked ●, the same rows always give the same answer), but it departs from the owner's words on the ordinary path.** For every parameter with no recorded direction of benefit, it writes answers marked "stated ●" or "provisional" that name no value and file no gap. That contradicts the owner's "determine the ideal … and consequently what to choose" (PS:7212) and the project's own run-pipeline §6 ("A cell with no direction stays `pending` and names `set-parameter-direction` in its gap").

**World.** Scratch copies of `data/guidebook.db` (origin sha256 d6b7105491ed445f72f3881342f92fd4aaad47c86c81a36aa17b75cd1f89f8ee, user_version 171) under /tmp/claude-0/s/131274634337/scratchpad/premise-specification/. The canonical sha256 was the same before and after. Expectations (O) were taken from the standing design `workplan/2026-12-14-all-direction-pipeline-design.md`, read through its Corrections 2026-12-14. I reused it, so the prediction was not blind. Writability, by derivation: `specifications` is writable. None of its foreign-key targets is empty (base_parameters, gaps and the lens tables all hold rows), and the UNWRITABLE probe flags only `connection_targets`. The committed DB holds 8 retired pilot-3 rows and 0 live ones.

| Link | Owner (file, symbol) | Depth | Verdict | Cause |
|---|---|---|---|---|
| L1 No command lets a model type a value, state or marker | `scripts/assess/assess_cell.py` argparse; `db.py` has only `retire-specification` and `raise-determination-gate` | EXECUTES, FORMS (run-pipeline §6 "Do not hand-assign"); FIRES not observed | FOLLOWS | Contextual choice has no home: DELIBERATE (OD-136) |
| L2a Same rows give the same output | `assess_cell.sha` | EXECUTES | FOLLOWS: two fresh copies gave byte-identical SQL and JSON | — |
| L2b Change one admitted claim | retire-extraction, then retire-specification and re-run | EXECUTES | FOLLOWS: ● stated became pending with a gap; the old row was kept, retired, with its sha | — |
| L2c The sha identifies the snapshot | `sha()` payload | EXECUTES | DEPARTS: recording a direction changed the value from none to 70% with an identical `derivation_sha` | WORD/DELIBERATE (docstring; `stale_determinations` is the safeguard) |
| L3 T4–T6 only is never ● | `tier_derivation.band`; CHECK on `marker` | EXECUTES | FOLLOWS: T1–T6 sweep matches §5; all 12 code-only rows are ○ or ⚠ | — |
| L4a Every pending answer is listed as a gap | `assess_cell` main | EXECUTES | FOLLOWS: 56 of 56, each with a distinct gap | — |
| L4b A stated answer chooses a value | `assess_cell` value step, around line 890 | EXECUTES | **DEPARTS**: 11 ● stated rows and 9 provisional rows with no value and no gap | BEHAVIOUR (N agrees with O) |
| L5 One code source gives a value at ○ | regulatory-floor rule (needs ≥2 T4–T5 sources from distinct jurisdictions) | EXECUTES | DEPARTS: pending, "none qualified to anchor" | N=C, O differs: owner question |
| L6 Code-only answer gets state `provisional` | `assess_cell` | EXECUTES | AMBIGUOUS | glossary §7 items 47, 48 |
| L7 Entry: ramp gradient × mobility | OpenQuestion refusal | EXECUTES | Refused, naming OD-92, OD-99 and OD-100 | DELIBERATE (referred) |
| L8 Exit to render | `v_best_practice`, `v_pending` | EXECUTES; no renderer | ASSERTED at the page; the view passes no-value stated rows through | COMPOSITION |
| L9 Return: thin → research | `thin_extractions` in the report only | FORMS | INERT: no gap row is written | reading unratified |

Mirror: identical evidence in three lenses gave identical answers (parameters 8, 16, 23). Reordering inputs was not run.

**Play-back (positive control).** For surface contrast for blind people, the engine collected the recorded figures and found one evidence-based standard (graded T2) giving 70%. It graded that full-strength and called the answer stated, but showed no number, because nobody had recorded whether more contrast is better. When that direction was recorded from the same source and the answer re-run, it showed 70% with the full circle. When that figure was withdrawn instead, the answer became "not yet known" and a gap was opened asking for evidence.

**Worst findings, ranked**
1. L4b: "stated ●" with no value is on the ordinary path. 18 of 21 parameters on this copy have no direction (derive: `select count(*) from base_parameters where accessibility_direction is null`). The book would show a full-strength mark beside nothing.
2. L5: a single code value, which the owner calls "the gentlest value … exists in practice", is withheld as pending.
3. L8 + L4b: the view render reads passes these empty answers through.
4. L9: thin links owe research but leave no gap.
5. L2c: one `derivation_sha` covers two different published values.

**Maintainer's fixes (listed, not built)**
- When there is no direction, make the engine write `pending` with a gap naming `set-parameter-direction`, as run-pipeline §6 says.
- Either hash the direction (and its source) into `derivation_sha`, or rename the column so it is not read as an answer fingerprint.
- File a gap for each thin link.
- Have `v_best_practice` exclude or flag rows with no value.

**Owner questions**
- OD-D1: When strong evidence exists but nobody has recorded whether more or less is better, should the page show the answer as settled at ● with no number, or hold it as a gap until the direction is recorded?
- OD-D2: When one code is the only source, should its value appear at ◐/○, marked as a single source, or stay hidden until two jurisdictions agree?
- OD-D3: Is an answer resting only on codes "provisional" (thin, OD-10) or "stated" at ○? The page's wording depends on it.
- OD-D4: Answering OD-92, OD-99 and OD-100 unblocks ramp gradient for mobility, the pilot page's headline answer.

[GAP] No renderer exists; the exit link was tested only at the views.
[GAP] Thin links leave no gap row.
[UNVERIFIED] `raise-determination-gate --trigger-tier` lets a session assert a strength without a source. Not run.
[UNVERIFIED] The mirror control's input reordering was not run.
[UNVERIFIED] The engine's refusal of the canonical DB was not exercised; I did not risk the blob.
[ASSUMPTION] "Every determination is marked" excludes pending, per the CHECK.
[CONFIDENCE] High for L1–L4, measured on the scratch copies. Medium for L5 and L6, which turn on unratified readings.
[NULL] Not one live determination in the committed record: FIRES is not observed for every link.


---

# render

**Verdict: the render stage does not meet its premise. There is no page to vet: no specification renderer exists, and `ls scripts/generate/` shows only the context map and the owner's table browser.** The database underneath can mostly carry what a page needs. One link is INVERTED: every English rendering attached to the figures behind the test determination is the English of a different sentence.

**World.** I worked on scratch copies at `/tmp/claude-0/s/131274634337/scratchpad/premise-render/` (`g.db`, `g2.db`), both copied from `data/guidebook.db`. Origin sha256 is `d6b71054…f89f8ee` and user_version is 171. The canonical sha256 was the same before and after. I reused the standing design (`workplan/2026-12-14-all-direction-pipeline-design.md`, Render card, §2.7 and §5) as O, read through its corrections 3 and 9, so the prediction was not blind. Fixtures: on the scratch copy I determined ramp gradient for ICF d465 (`assess_cell.py`), retired an extraction and that determination (`retire-extraction`, `retire-specification`), then determined it again. Subject: canonical has 8 determinations, all retired, and `v_best_practice` has 0 rows. On the scratch copy there is 1 live determination resting on 36 governing figures from 12 sources.

| Link | Owner (file, symbol) | Depth | Verdict | Cause |
|---|---|---|---|---|
| Entry: specification hands over live determinations | `v_best_practice`, `v_determination_provenance` | EXECUTES; FIRES: 0 live in canonical | FOLLOWS (not observed in the record) | — |
| 1 Figure → retrieval record → sha256 | ref_id → `source_scans.file_sha256` → `retrieval-log/*/manifest.jsonl` (29 of 29 hashes found) | EXECUTES | DEPARTS | COMPOSITION: the headline "≤5 %" sits in typed `value_max` and the JSON `value_notations` with no pointer to its figure; 5 governing figures read "5", one of them in cm/m; `file_anchor` is empty on 36 of 36 |
| 2 Non-English figure shows original, English, translator, reviewer, date | `translations`, `db.py translations --show` | EXECUTES | **INVERTED** | BEHAVIOUR: 26 of 36 governing figures (all non-English) have only an open request. All 10 that have English are another sentence's (264's "pente des rampes" → "acoustic [treatment]…"). Corpus-wide 39 translated rows carry a `source_sha256` that matches the extraction 97 ids above their row key (sessions 2026-12-06/07). Also, `--show` prints reviewed rows only, which conflicts with answer 2 ("accept machine translation") |
| 3 Zero-yield searches, harm, dissent, gaps appear | `search_executions`, `harm_finding`, `gaps`, `conflicts`, `v_divergence` | data EXECUTES; page: NO OWNER | ASSERTED at page; AMBIGUOUS for dissent | WORD/EDGE: 263 of 345 searches have no parameter, so a parameter's page reaches 1 zero-yield search (slug reaches 9 of 168). `conflicts` and `v_divergence` hold 0 rows. 5–12 % figures are all "governing"; no row marks dissent. The engine's "thin" finding left the new determination with no gap |
| 4 Supersede and re-render changes the page; no committed page authoritative | `retire-extraction` refusal; `superseded_by_specification_id`; `derivation_sha` | EXECUTES | FOLLOWS for data; page ASSERTED | Refusal in plain English; a fresh copy reproduces sha `08c3183c` |
| Render table / input-hash snapshot (OW-1, OD-12) | NO OWNER | — | ASSERTED | — |
| First screen curated; rows with no value hidden, their gap stated (note 9) | NO OWNER | — | ASSERTED | — |
| Exit: owner vets on the page | NO OWNER (`owner_browser_build.py` browses tables, not pages) | — | ASSERTED | — |

**Play-back.** I asked the machinery what a ramp's steepest slope should be for people whose difficulty is moving around. It weighed twelve building codes from France, Taiwan, Italy, Germany, Denmark and Sweden. It answered "at most 5 %, also written 1:20", graded it weak and unverified, and could reproduce that answer exactly a second time. I tried to withdraw one of the figures it relied on. It refused until the answer itself was withdrawn, then gave a fresh answer that no longer used that figure. Nothing showed any of this as a page. Where the codes were not in English, most had no English at all. The ten that did would have shown an English sentence about acoustics, signs or contrast beside a French or Chinese sentence about ramps.

**Worst findings, ranked**
1. INVERTED: mismatched English renderings beside 10 of 36 governing figures, 39 corpus-wide. The hash makes them detectable, but nothing that would display them checks it.
2. DEPARTS: a headline value cannot be traced to its particular figure, only to the set of figures behind it.
3. ASSERTED: the renderer, render table, snapshot, first screen and the owner's vetting page have no code.
4. WORD/EDGE: searches keyed to a topic rather than a parameter. Dissent has no stored form.

**Maintainer's fixes (listed, not built)**
- Retire and re-request the 39 translations whose stored hash disagrees with their row.
- Make `--show` (and any page) refuse a row whose hash differs from its original.
- Align `--show` with answer 2: show unreviewed machine translations, labelled as unreviewed.
- Give a determination's value a pointer to the figure(s) it names.
- Record a gap when the engine reports "thin".
- Correct `run-pipeline` §7 "Translation … waits on the owner (OW-1b)", since OD-12 has resolved it.

**Questions for the owner**
- OD-W1: should a page show an unreviewed machine translation beside the original now? If not, most foreign-language figures will show no English at all.
- OD-W2: should a page list only the searches tied to its parameter, or every search under its topic? The first hides almost all empty searches.
- OD-W3: is a spread of code values (5–12 %) dissent to be shown side by side, or the normal set of figures? Until you say, nothing marks disagreement.

[GAP] The renderer, render table and snapshot have no owner, so no page can show the chain.
[GAP] 39 translations are attached to the wrong rows.
[UNVERIFIED] Which writer let the translation row keys drift.
[UNVERIFIED] The returns link (`owner_query`) was not tested.
[ASSUMPTION] Correction 3 means an unreviewed translation may be shown, labelled.
[CONFIDENCE] High on the translation mismatch (hash-proven). Medium on the search-scope reading.
[NULL] The glossary has no entry for first screen, provenance, translation, rendering or dissent.
