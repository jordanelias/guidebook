# Repair adjudication: recurring failures and open defects of research runs 1 to 3 (parameter 8, LRV contrast)

Delegated adjudication by an Opus-class instance, read-only, 2026-12-16, under the owner's grant ("Opus to adjudicate
resolve ratify all issues identified for me. Just log decisions for my future vetting.", 2026-12-02; "opus or fable to
resolve the issues identified for me", 2026-12-14). Not an owner ruling; he may reverse any of it. Every count is
given as the command that computes it (rule 7a). The implementer follows this file; where it says "verify", the
implementer reads the bytes before writing and stops (filing a gap) if they disagree with this file.

Sessions: run 1 `session_2026-12-16-research-lrv-contrast`, run 2 `session_2026-12-16-research-run-2-lrv-contrast`,
run 3 `session_2026-12-16-research-run-3-lrv-contrast`. Findings: `select * from adversarial_findings where pass_id in (18,19,20)`.

## Outcome

1. **The diagnosis is mostly right, and three parts are wrong.** There is already a stopping rule for review (the
   2026-08-19 RULE, ACTION (5): one adversarial pass per research batch, "a pass on a pass is forbidden"); the runs broke
   it, they did not lack it. OD-170 is already settled by OD-133, DR-2026-06-10 Decision 2 and the owner's 2026-07-25
   ruling, and the Fable-class reviewer did independently re-check every tier and match grade. Coverage views counting
   `backfill = 1` searches is not a defect. Details in §6.
2. **The common root is that the gates could not go red on any of the recurring failures**, and two tools left a gap
   the runs filled by hand: `full_text.py` cannot derive Europe PMC XML (so run 3 wrote a lossy regex), and
   `search_log_completeness.py` matches only search lines that carry `query` (WebSearch and connectors), so every
   Python-fired search was unwitnessed. Conventions alone were already in place for most of these (C3, R1, R9) and
   failed three times running; where a few lines make an existing check or writer go red, that is the repair.
3. **Two pull requests, in rule 10's order.** PR 1 (tooling and process, merged first): seven small code changes, each
   to an existing file, and edits to four process documents. PR 2 (data repair): corrections through existing verbs,
   spot repairs under the owner's 2026-12-07 statement and OD-129 for cells no verb reaches, and a few verifications.
   No new table, view, verb or check is added.
4. **Nothing goes to the owner.** Every question found is answered by his record (§2, §5). No OD number is spent.
   Next free number if one arises: `grep -rhoE 'OD-[0-9]+' references/project-standards.md workplan governance
   scratchpad/*/HANDOFF.md | sed 's/OD-//' | sort -n | tail -1`, plus one.
5. **What stays residual** is what cannot be undone (order of past events, post hoc priors, immutable migration
   headers, append-only registers), text in rows no later stage reads (candidate notes and the candidate harm flag,
   which has no reader), and superseded scan rows whose correcting scan names them. Each is listed in §2 with its reason.

## 1. Recurring failures: verified diagnosis, ruling, class

Classes: (i) convention in an existing document; (ii) `CLAUDE.md` or governance edit; (iii) tooling; (iv) residual.

### A. Sequence (plan before search; R1 before admission; priors before counts)

- **Verified.** Admissions preceded the session's first Co-1 search in run 2 (REF-01086 at 04:17, execution 352 at
  04:23) and preceded the sr_meta, standard_eb, co2 and co1 searches in run 3 (admissions 06:36, searches 06:45 to
  06:47): `select ref_id, created_at from evidence_sources where created_by_session like 'session_2026-12-16-research%'`
  against `select exec_id, target_evidence_type, created_at from search_executions where created_by_session like
  'session_2026-12-16-research%'`. R1 in `scripts/audit/research_batch_dod.py` (`# --- R1`, inside `audit()`) only
  counts co1/co2 searches and sources, so it cannot see order. `search_log_completeness.py` already has a
  plan-before-search FAIL rule (DESIGN §6.1 rank 3 was built), but `unplanned()` finds a search's first line only among
  ledger lines carrying `query`; all three ledgers hold Bash lines only (`python3 -c "import json;print({json.loads(l).get('tool','Bash') for l in open('scratchpad/<stem>/commands.jsonl')})"`),
  so every row fell into the "NOT checked" count and the verdict was NOTHING-IN-SCOPE. A second cause makes even a
  Bash matcher blind: the runs built queries from files and variables (`$(cat $S/q_….txt)`, `urls.json`), so no ledger
  line holds the literal query (checked for every row of the three sessions: the fold of each `query_text` occurs in
  no Bash line except for executions 350, 351, 353 to 355). A third: `query_text` carried prose after the URL
  ("(works citing REF-01104, forward citation mining, depth 1)"), a joined cell (`CLAUDE.md` §4) that also defeats
  containment matching. Forward-pass priors were written after a `cited_by_count` lookup printed the counts (run 3
  ledger, 06:40:38), a peek DESIGN §2.3 already names as unclosable by mechanism.
- **Ruling.** (iii) T1 and T2 below, plus (i) convention C21. R1 stays an order, never a writer refusal (OD-150).
  The peek stays an adversarial subject (DESIGN §2.3); C21 states the rule so the reviewer can hold it.

### B. Reading honesty

- **Verified.** Scans 155 to 157 claim readings that did not happen; scans 158 to 160 correct them
  (`select scan_id, text_scope, method, substr(notes,1,200) from source_scans where scan_id between 155 and 160`).
  **Root cause not in the diagnosis:** `scripts/research/full_text.py` derives only `.pdf` and `.html`
  (`_DERIVABLE`), and REF-01106's only retrievable text was Europe PMC `fullTextXML`; the run wrote its own regex over
  the XML and it dropped paragraphs. Claims of "searched for terms" when two strings were looked up, and "read in
  full" over an unread remainder, are honesty failures no mechanism can see.
- **Wrong in the diagnosis:** "no verb amends a scan note, slug-link rationale, observation locator ... so wrong text
  stays forever." The owner's statement of 2026-12-07 ("spot repairs can touch canonical database though? we just have
  to log what we spot repaired to pass on for future tool correction", ACTION (1) and (2)) and OD-129 ACTION (1)
  ("A failed write is correct content that a writer cannot take for a reason other than the rule it enforces (no field,
  no verb ...). It may be fixed by hand, and logged in three places") already provide the route. Adjudication
  rationales are corrected by a second `adjudicate-term` row: the verb writes one and "the latest one is the standing
  judgment (T-074)". So no new amend verb is built.
- **Ruling.** (iii) T6 (XML derivation). (i) C22 (reading claims). Wrong text in rows a later stage reads is repaired in
  PR 2 by spot repair or a second adjudication; wrong text superseded by a later event row that names it (scans 155 to
  157) is (iv) residual, as T12 ("Record everything; retire, never delete") wants.

### C. Identity at staging (R9)

- **Verified.** Candidates whose `locator` DOI is a held source's DOI were staged as new: 219 and 225 (REF-00522),
  231 (REF-01104), 236 (REF-01006, a T1 `co1` source, first recorded as showing no Co-1 warrant), 238 (REF-01105):
  `select c.candidate_id, e.ref_id from search_candidates c join evidence_sources e on lower(trim(e.doi)) =
  lower(trim(c.locator)) where c.created_by_session like 'session_2026-12-16-research%'`. `insert_search_candidate`
  (`scripts/db.py`) has no identity check, while `insert_locator` already refuses a held DOI ("THE DUPLICATE-IDENTITY
  REFUSAL"). Re-found held works were then filed inconsistently (EXHAUSTED for 231 and 238, ADMITTED with
  `resolved_ref_id` for 219, 225, 236).
- **Wrong in the diagnosis:** "the same work sits under several candidate rows" is by design: each search accounts for
  what it screened, and DESIGN §5.1 counts a work new once by its locator. Only the held-source case is a defect.
- **Ruling.** (iii) T3: the candidate writer refuses a held DOI unless staged ADMITTED, and derives `resolved_ref_id`
  itself (rule 8: never ask an operator to retype what the machine knows). No convention is added; the writer holds it.

### D. Record fidelity

- **Forms fired but not recorded.** Verified: executions 359 and 362 contain "luminance contrast" (form 158) and 362
  "colour contrast" (form 160), recorded only 2404 (`select * from search_execution_forms where exec_id in (359,362)`).
  `log_search` resolves only the `--form-id`s given. Ruling (iii) T4: derive the forms of the same term(s) from the
  query. Existing rows: PR 2 spot repair.
- **COMPLETE over NULL fields.** Verified for run 2 only: `python3 scripts/research/retrieval_log.py --verify-authors
  --session session_2026-12-16-research-run-2-lrv-contrast` exits 1 (REF-01086, REF-01087: pages, publisher, issn);
  for run 3 it exits 0 (repaired in run 3 after finding 393). `/batch-done` never runs it per session;
  `author_fidelity` is corpus-wide and red on `main`, so it cannot go red on a batch. Ruling (i): add the per-session
  line to `/batch-done` (T8). Rows: PR 2 `correct-source`.
- **`&amp;` in `journal_name`.** Wrong in the diagnosis as a per-row defect: every `journal_name` holding an ampersand
  holds the entity form (`select count(*) from evidence_sources where journal_name like '%&%' and journal_name not like
  '%&amp;%'` returns 0), and correct-source and the verifier compare byte-for-byte with the payload, which carries it.
  It is a rendering question. Ruling (iv), filed as one gap naming the bibliography renderer as the place to unescape.
- **Population-match note needs a grade round trip.** Wrong in detail: `amend_population_match` does not refuse an
  unchanged grade, it returns `changed: False` and writes nothing. Same consequence: the run wrote two fake re-gradings
  (PARTIAL to PROXY to PARTIAL). Ruling (iii) T5: an unchanged grade appends the reason as a dated note.
- **Counts and page numbers typed from memory** (migration headers, notes). Rule 7a already forbids it. (i): C22 names
  the page rule; headers are immutable and stay (iv).

### E. Mining

- **Verified.** `citation_mining.backward = 1` was written for REF-01105 and REF-01106 while their notes said the lists
  were partly read (`select global_ref_id, backward, substr(notes,1,300) from citation_mining where created_by_session =
  'session_2026-12-16-research-run-3-lrv-contrast'`); repaired in run 3 by reading to the end. The C08 state trap of
  run 2 was caught by `test_db_integrity.py` C08 and cleared: the test worked.
- **Missed by the diagnosis:** forward-mining executions 356 to 358 were logged with `mining_direction` and
  `mined_ref_id` NULL (`select exec_id, mining_direction, mined_ref_id from search_executions where exec_id between 356
  and 358`), so they read as ordinary planned searches. `amend-search --set-mined-ref-id` refuses with direction NULL.
- **Ruling.** (i) C23. Rows: PR 2 spot repair for 356 to 358.

### F. Review loop

- **Verified.** Run 1 ran three reviews (two on uncommitted states), run 2 two (the second unrecorded, transcript
  `transcripts/harness_72731884/subagents/2026-12-16T05-08-45_adversarial_af548b51.jsonl`), run 3 one. Repairs
  introduced errors (run 3's repair migration `data_20261216071055_…` writes a correction and then a note withdrawing it).
- **Wrong in the diagnosis:** "There is no stopping rule." The 2026-08-19 RULE (`references/project-standards.md`,
  "RULE: Adversarial review is a truth-instrument") ACTION (3) closes each sustained finding by row correction in the
  same pass or caps it with a recorded dispute, and ACTION (5) reads "Budget: at most one adversarial pass per research
  batch. A pass on a pass is forbidden — defects in a pass are the next batch's pass's business." `record-adversarial-pass`
  enforces the recording half. The extra reviews were the defect.
- **Ruling.** §4. (i) one paragraph in `.claude/commands/adversarial.md` (T9).

### G. Model floor

- **Verified.** Author transcripts are Sonnet-class; reviewers Fable-class
  (`select pass_id, reviewer_models, author_models from adversarial_passes where pass_id in (18,19,20)`).
- **Wrong in the diagnosis:** this was not unreviewed. The reviewers re-checked tiers and match grades against the
  sources and `governance/tier-system.md` and they survived (findings 363, 383, 386, 409, 410), which is the
  "blind-then-compare" re-grade the 2026-08-19 RULE names. Ruling in §5.

### H. Items carried from run 2 and run 3

| Item | Verified | Ruling |
|---|---|---|
| GAP-435 (RNIB and Approved Document M attach the 200 lux condition to opposite figures) | Gap open, `category = 'CONF'` | Not a repair defect. PR 2 checks extractions 179 and 180 against REF-00992's logged text; the conflict is closed by reading BS 8300, the norm both cite, in the next research run. |
| Adjudication 204 | Outcome right, second sentence false: "tactile walking surface indicators" occurs only in the title of reference [21] (run 1 derived text `retrieval-log/session_2026-12-16-research-lrv-contrast/8762e118792f2a59-full-text.txt`) | PR 2: second row (D1). |
| `test_run_pipeline_refusals` red | Run on 2026-12-16: `FAILED` nonzero. `_live_abstract()` picks any source with an abstract-scope scan, though a later full scan exists | T7: delete `_live_abstract`, use the built fixture. |
| Coverage views count `backfill = 1` | True. Not a defect: the views answer "which searches ran", `unit_state` answers "which searches may close a unit"; a reconstructed log is still of a search that ran | (iv). No change. `v_coverage_*` retire with `db.py coverage` once `worklist` replaces it (DESIGN §6.1 rank 2). |
| EN/GBR `open` via execution 352 (GBR typed, no UK term) | True; now moot for J (359 to 362 carry UK terms) but the typed column is false | PR 2 spot repair `jurisdiction` to NULL. J stays an adversarial subject (DESIGN §5.6); no name-list check (rule 8 forbids a curated list of country names by language). |
| Forms 158, 160 held but `unrecorded` | True | Not a defect of these runs; attesting them from REF-00530 (form 158) is the next run's vocabulary step. T4 records them when fired. |

## 2. Outstanding defects in committed rows

Verbs are `python3 scripts/db.py …` with `GUIDEBOOK_DB_PATH` on a scratch copy and `--session <repair stem>`. "Spot
repair" means the 2026-12-07 ACTION: hand SQL on the scratch copy, one line per repair in
`scratchpad/<repair stem>/spot-repairs.jsonl` (statement, the missing-verb sentence with the grep that shows it,
reason), named in the migration header, and one gap in the `FAILED / WORKAROUND / PROPOSED` form per missing verb
(OD-129 ACTION (1)). OD-129 ACTION (3) still binds: no identifier, vocabulary value, computed column or adversarial row
by hand.

| # | Defect (finding) | Decision |
|---|---|---|
| D1 | Adjudication 204 rationale (369; run 1 hand-off) | `adjudicate-term --observation-id 212 --outcome NAMES-EXISTING --term-id TERM-010 --rationale "Form 141 of TERM-010 ('tactile ground surface indicator', en, AUS) is the singular of the paper's 'tactile ground surface indicators' (PDF p.4, 1 Background). The phrase 'tactile walking surface indicators' occurs only in the title of the paper's reference [21] (ISO 23599:2019), not in its text. Replaces the rationale of adjudication 204, whose second sentence said otherwise."` |
| D2 | Adjudication 202 says the graphs use both metrics (Figure 6 is Michelson only) | Verify every figure caption in the run 1 derived text, then a second `adjudicate-term --observation-id 210 --outcome DEFERRED` row whose rationale quotes the captions and says which metric each figure uses. |
| D3 | Adjudication 210 says RNIB "uses points only" (PDF p.9 gives luminance in per cent) | Verify PDF p.9 in REF-01092's derived text; second `--observation-id 218 --outcome DEFERRED` row stating both. |
| D4 | REF-01092 observations missing for "colour contrast", "lighting contrast", "Luminance" (run 2 item 12) | `observe-term` each with verbatim `--context-quote` and `--locator` from the derived text; `adjudicate-term … --outcome DEFERRED` each. |
| D5 | REF-01092 population-match note ("addresses buildings", "no cited evidence") | After T5: `amend-population-match --match-id session_2026-12-16-resea-REF-01092-BLIND --match-grade PROXY --reason "<the guide addresses print, screen, products and websites, buildings being examples; it lists further-reading items>"` (the grade stays). |
| D6 | Slug-link `relevance_note` of REF-01086 (376, 387), REF-01087 (377), REF-01092 ("the first source ... to state"), REF-01105 ("say" for "felt"; the supporting quote is about tactile markers, 403) | Spot repair each `relevance_note`, wording taken from the source text and the findings. |
| D7 | Scan 153 truncates the authors' sentence (377) | Spot repair `source_scans.notes` of 153 to carry the full sentence. Scans 155 to 157 (389): (iv), superseded by 158 to 160, which name them. |
| D8 | Observation 223 locator says "also the abstract"; the sentence is not in the abstract (403) | Spot repair `observed_terms.locator` of 223, dropping that clause. |
| D9 | Locators: REF-01088 (403 unverified; entry is in Appendix 4, excluded studies, 378); REF-01096, REF-01097, REF-01102 `recovered_from` pages (PDF p.27 and p.76, not p.28 and p.85) | Verify pages in the Edwards preprint text, then spot repair the text cells. |
| D10 | Forms fired, not recorded (397) | Spot repair: insert `search_execution_forms` (359, 158), (362, 158), (362, 160), each first confirmed by `db._form_in_query(alias, query_text)`; stamped with the repair session. |
| D11 | Execution 352 jurisdiction (372) | Spot repair `jurisdiction` to NULL; `amend-search --exec-id 352 --append-note "<why>"`. |
| D12 | Executions 356 to 358 not marked as mining | Spot repair `mining_direction = 'forward'` and `mined_ref_id` (356 REF-01104, 357 REF-01105, 358 REF-01106: the OpenAlex ids in each `query_text` map so in the run 3 ledger at 06:40:56). |
| D13 | REF-01086, REF-01087 COMPLETE over NULL fields | `correct-source --ref-id REF-01086 --field publisher --field issn --field pages --log-session session_2026-12-16-research-run-2-lrv-contrast`, the same for REF-01087, adding `--field article_number` where the payload carries `article-number`. Done when `--verify-authors` for run 2 exits 0. |
| D14 | Pre-existing: `source_locators` row REF-00530 holds a Chinese book's authors and title beside Manandhar's DOI | Find the writing migration (`git grep -n "周燕珉" scripts/migrations`). If the book is a lead that lost its own row, stage it with `add-locator`. Correct the REF-00530 row's cells only from a Crossref payload for 10.3233/WOR-210997 fetched and logged in the repair session (OD-129 ACTION (4)), then re-run `--verify-authors`. |
| D15 | Pre-existing: REF-00522 year (2025 vs an index's 2026); REF-00530 postprint citing Work 70(4) 2021 vs stored 73(4) 2022 | Fetch and log both Crossref records; `correct-source --field pub_year` (or volume, issue, pages) only where the payload disagrees with the row. Agreement is a result; write nothing. |
| D16 | Non-English titles used without translation: candidates 198 and 232 (the Hungarian dissertation, read and mined) | `request-translation`, `record-translation`, then `review-translation` by a different Opus-class instance (OD-30). If the verbs refuse a `search_candidates` cell, file a gap and stop. Candidate 203 was set aside unused: (iv). |
| D17 | GAP-435 | Read REF-00992's logged text for the 200 lux clause. If extractions 179, 180 match it, `amend-gap --gap-id GAP-435 --append-note` that RNIB's reversal is RNIB's; if not, `amend-extraction` from the bytes. Closing waits on BS 8300 (next run). |
| D18 | Withheld findings 369, 406 (model floor) | After the ledger entry of §5 lands (PR 1), `dispose-adversarial-finding --finding-id 369 --disposition REJECTED --reason "<resolved under delegation as OD-170, ledger entry 2026-12-16>"`, likewise 406. If the writer refuses a WITHHELD row, leave it and say so. |
| D19 | `journal_name` entity form | (iv). `add-gap` (category per the gap CHECK) naming the bibliography renderer as where to `html.unescape`. |
| — | Residual, with reason | R1 order in runs 2, 3 (371, 391) and post hoc priors (398, run 2 item 2): past order cannot be undone, now visible to T1 and T2. Candidate harm flags (358, run 2 item 4) and notes on unadmitted candidates (200, 208; 359): `search_candidates.harm_finding` has no reader (`git grep -n harm_finding -- scripts ':!scripts/migrations'`), and a candidate is re-read before admission (C5). Migration header miscounts (381, run 2 item 12): files immutable. Generic refusal reasons (380): append-only register. Grade round trips: the notes record them honestly. Run 1's and run 2's extra reviews (354; run 2 item 12): transcripts tracked; one pass per batch. Coverage views (351) and worklist P (353): true, not defects. REF-00530 `processing_blocked_reason` and `pending` mining: by design, `v_scan_ledger` lets a full reading outrank the block (the `processing_blocked_reason` comment in `_AMENDABLE` of `scripts/db.py`). Extraction debt, figures 1 to 7, mining leads in REF-00530's gap prose, pending candidates: research work for the next run, not repairs. |

Dispositions already set cannot be changed (`disposed_by_session` is set once); the PR 2 migration header names the
finding ids each repair answers.

## 3. Sequenced plan

### PR 1, tooling and process (merged before PR 2; no data rows)

Code (each names what reads it, what reaches the book without it, what it deletes):

- **T1 `scripts/audit/search_log_completeness.py`.** In `unplanned()`, when no `query` line matches a held row, take as
  its first search line the first Bash line that is not a `log-search` command and whose command, after
  `urllib.parse.unquote_plus` and `fold`, contains the row's `query_text` after the same treatment; plan lines are
  sought before it as now. A held row with no such line is a FAIL ("unwitnessed: no ledger line carries this query
  literally"), replacing the "NOT checked" count; count matched Bash lines into `EXAMINED`. Read by `/batch-done` line 3
  and the adversarial pass. Without it, "planned first" is asserted and coverage built on unplanned searches reaches the
  worklist. Deletes the unchecked-count branches and their prose in the docstring and `/batch-done` lines 33 to 38.
  Test in `scripts/tests/test_search_log_completeness.py`: (a) dry-run line, then a Bash fetch line carrying the
  literal URL: PASS; (b) fetch before dry-run: FAIL; (c) the query read from a file: FAIL. Red on the defect: run 1 to
  3's ledgers hold no literal query for 346 to 349, 352, 356 to 362, so each would FAIL.
- **T2 `scripts/audit/research_batch_dod.py`, R1.** For a session audit with no `CO1-NOT-APPLICABLE` waiver: for each
  stratum of R1's `strata_order` (read through `research_config()` in `scripts/db.py`, never retyped) that the session searched, FAIL
  when an `evidence_sources` row of the session has `created_at` earlier than that stratum's first non-deferred search
  of the session. One selftest fixture: a co1 search one minute after an admission makes R1 fail. Read by
  `/batch-done`. Without it, Co-1 can come last while R1 reads PASS (the CRPD Art 4.3 commitment). Red on the defect:
  run 2 (04:17 before 04:23), run 3 (06:36 before 06:45).
- **T3 `scripts/db.py`, `insert_search_candidate`.** If `dbcore.single_doi_in(locator)` equals `lower(trim(doi))` of a
  live (`superseded_by_ref_id IS NULL`) `evidence_sources` row: refuse unless `--disposition ADMITTED`, naming the
  ref_id and the next call (`link-admission --exec-id E --ref-id R`); when ADMITTED, set `resolved_ref_id` to that
  ref_id. Reuse the pattern of `insert_locator`'s duplicate-identity refusal. Without it, a held Co-1 source is set
  aside as having "no Co-1 warrant". Makes the run-3 convention "run DOI pre-checks at staging" unnecessary. Test (in a
  test file that is green on `main`; run it first): a held DOI staged PENDING is refused; staged ADMITTED gets
  `resolved_ref_id`. Red on the defect: candidates 219, 225, 231, 236, 238 would have been refused.
- **T4 `scripts/db.py`, `log_search`.** After resolving the given `--form-id`s, add every `term_aliases` row of the same
  `term_id`s and the search's language for which `_form_in_query(alias, query_text)` is true; print the added ids. No
  new flag. Without it, V and the forms record understate what a search fired. Test in `scripts/tests/test_saturation.py`:
  a query holding two forms of one term, logged with one `--form-id`, records both.
- **T5 `scripts/db.py`, `amend_population_match`.** On an unchanged grade, append the reason with
  `dbcore.append_dated_note(…, "NOTE", …)` and return `changed: True` with the grade unchanged. Deletes the round-trip
  workaround. Test: same-grade amend appends the note, grade unchanged.
- **T6 `scripts/research/full_text.py`.** Add `.xml` to `_DERIVABLE` and to the non-PDF candidate pick; extend `_BLOCK`
  with the JATS closers `/title`, `/sec`, `/caption`, `/list-item`, `/ref`; say "markup" where the messages say HTML.
  Without it, the run hand-rolls an extraction and records a reading of text that was dropped. Test in
  `scripts/tests/test_scan_contract.py` (red on `main` on C01b and C02; report the new case by its id): a JATS fixture
  with nested `<sec><p>` yields every paragraph.
- **T7 `scripts/tests/test_run_pipeline_refusals.py`.** Delete `_live_abstract()`; set `ABSTRACT_REF, HTML_SHA =
  _built_abstract()`. A fixture that reads research data turns red when research proceeds. Done when the test prints
  `FAILED: 0`.

Process documents (no owner sign-off: process, not doctrine):

- **T8 `.claude/commands/batch-done.md`.** Add `python3 scripts/research/retrieval_log.py --verify-authors --session
  "$(cat scratchpad/CURRENT)"` to the gate block (exit 1: a source stamped COMPLETE over a field its payload supplies;
  fix with `correct-source`). Rewrite the I5 paragraph to match T1.
- **T9 `.claude/commands/adversarial.md`, step 1.** Add: one critic per batch, on the committed batch (2026-08-19 RULE
  ACTION (5)); no second critic on the repair; the next batch's critic brief names the previous batch's repair
  migrations as part of its subject.
- **T10 `workplan/2026-12-15-autonomous-research-design/DESIGN.md` §6.2**, conventions C21 to C24 (numbered past the
  reconciliation log's C1 to C20 to avoid a second meaning):
  - **C21 Order.** In each run, before any admission (including candidates carried from earlier runs), fire the unit's
    R1 strata not yet searched, each planned first. The query is written literally, the same string, in the dry-run
    and in the command that fires it (no file or variable); `query_text` holds only the query or URL fired, notes go in
    `--findings-note`. A prior is written before any call that prints a count for that search, a cited-by lookup
    included.
  - **C22 Reading.** Derive text only with `full_text.py`; a scan's `text_scope` and notes describe that derived text
    and what was read of it; "searched for" lists the strings searched; a page in a note is copied from the derived
    text's page marker; a figure (image) read is said, one not read is said.
  - **C23 Mining.** Log a citation pass with `--mined-ref-id` and `--mining-direction`; `log-mining --backward 1` only
    after every entry of the reference list is read.
  - **C24 Review.** §4 of this adjudication.
- **T11 `references/project-standards.md`.** Append a delegated-resolution entry for OD-170 (§5), with `OD-170 STATUS:
  RESOLVED UNDER DELEGATION` and `OD-170 CHECK: pending` (a different instance checks it, 2026-11-12 convention). The
  hand-offs are frozen records and are not edited; this entry is where their OD-170 line is answered.

Gate for PR 1: `bash .claude/hooks/ensure-deps.sh`, then `scripts/preflight.sh` and `python3 scripts/run_checks.py
--selftest` once, when ready. Each new test case must be shown failing with its code change reverted and passing with
it (a test that cannot go red is not a repair). Measure: `git diff --shortstat origin/main -- scripts schemas .github
skills ':!scripts/migrations'`; the PR body names each change's reader, the wrong thing it prevents, and what it deletes.

### PR 2, data repair (after PR 1 merges; C7: no other research PR open)

A new session (`/session-open`, stem e.g. `session_2026-12-17-lrv-repairs`), scratch copy, D1 to D19 in table order,
`emit_batch_sql.py` → `emit_data_migration.py` → `migrate_db.py`. Must show: `research_batch_dod.py --session <stem>`
(a carry-only batch may be red only on R1, R9a, R9b: say so); `--verify-authors --session
session_2026-12-16-research-run-2-lrv-contrast` exits 0; `refusal_register.py classes` exits 0; every hand statement
of the migration has a `spot-repairs.jsonl` line and a gap; `migration_reproducibility` passes. One adversarial pass on
the committed repair batch, recorded as that batch's pass; its findings are repaired or disputed in the same batch and
not reviewed again (§4). Then `/batch-done`, PR opened last and unsubscribed at once (rule 9).

### What the implementer must not do

Write `data/guidebook.db` other than through `migrate_db.py`; edit a committed migration; re-dispose a disposed finding;
record a second pass for runs 1 to 3; hand-write an identifier, a CHECK vocabulary value, a computed column (tier) or an
adversarial row; change any tier, evidence type or match grade; extract, determine, map lenses or write synthesis; add
a verb, table, view, check or registry entry beyond T1 to T7; mix PR 1 and PR 2; edit `CLAUDE.md`; type a count or a
model identifier into any artefact; run `run_checks.py --all`; push after opening a PR except a deliberate change.

## 4. Stopping rule for the review loop

**One adversarial pass per research batch, on its committed state; its sustained findings are repaired (by verb, a
second adjudication, or a logged spot repair) or disputed with a reason in the same batch; the repair is not reviewed
again in that batch; the next batch's pass takes the previous batch's repair migrations into its subject.** This is the
2026-08-19 RULE, ACTIONs (3) and (5), already ruled; nothing new is decided here except where the next look happens.

Why it is enough: every pass so far found new defects, so another pass will too; a loop that stops on "no new findings"
never stops. What can reach the book from a research row passes later readings first: admission needs a full or partial
reading (C5), extraction reads the bytes again, determinations are computed and vetted on the rendered page. The pass's
lenses cover the cells that skip those readings (identity, tier, population, sequence: `close-adversarial-pass` refuses
until every lens is covered). The acceptable residual is what that one pass did not sustain plus the disputed list in
the hand-off. Who decides: the owner, by merging ("always assume I Ratify if I merge it unless I explicitly note
otherwise", 2026-07-24) and by vetting the rendered page; "a successful Claude session is allowed to find no problems
or issues" (2026-12-12) forbids reviewing until something turns up.

## 5. OD-170

**Settled by the record; resolved under delegation, not put to the owner (P1).** The question: does a Fable-class
review satisfy the floor for research-stage tiers, match grades and DEFERRED adjudications, or must an Opus-class
instance re-read them?

- Those acts are not under the floor. `CLAUDE.md` §6 reserves "judged synthesis text" and "a determination's
  contextual choice"; DR-2026-06-10 Decision 2 leaves "Evidence inventories, reasoning-doc drafting, per-population
  logging, and all Pass-1 facts work ... unrestricted by model tier"; OD-133 (delegated, checked "confirmed with
  corrections applied") lets a Sonnet-class orchestrator author queries, priors, admissions, bibliographic fields from
  a payload, scans and gaps, and reserves to the Opus class `direction_rationale`, statements across sources,
  contested readings, delegated resolutions and the adversarial review. A tier is computed from a judged type and scope
  ("od70 yes", 2026-11-17); a DEFERRED adjudication decides nothing.
- Fable meets the floor: "best_practice_synthesis can be fable as well" (2026-07-25); "opus or fable to resolve the
  issues identified for me" (2026-12-14).
- The owner's "Double check your work carefully with a fresh Opus" (2026-12-02) was met: a fresh Fable-class reviewer
  re-checked each tier and grade against the source (findings 363, 383, 386, 409, 410, SURVIVED).
- **What OD-133 leaves open:** it was written "in this batch", so applying it here is by analogy `[reading,
  unratified]`; and a NAMES-EXISTING term adjudication is a judgment-stage crossing that no ruling assigns a floor.
  Conservative default meanwhile: any NAMES-EXISTING or NAMES-NEW adjudication by a below-floor author is re-read by a
  different instance before it governs (C6 already requires a second adjudication for a term's first form in a
  language). For adjudication 204 that re-read is this file's D1.

## 6. Unverified, and where the diagnosis was wrong

Wrong or overstated in the diagnosis: F (a stopping rule exists and was broken); G and OD-170 (settled; the reviewer
did re-check tiers and grades); B's "wrong text stays forever" (the spot-repair route and second adjudication rows
exist); C's "same work under several candidate rows" (by design); D's "verb refusing an unchanged grade" (it is a silent
no-op) and `&amp;` as a per-row defect (consistent entity storage); D's COMPLETE-over-NULL as recurring into the
committed state (repaired in run 3; run 2 only remains); H's coverage-view item (not a defect); A's "the gates cannot
see order" for plans (the plan rule exists; it only cannot see Bash-fired searches, and the runs hid the literal
query). Missed by the diagnosis: `full_text.py` cannot derive XML (B's root cause); `query_text` carrying prose;
executions 356 to 358 not marked as mining; the run-1 Hungarian title being used untranslated.

- [UNVERIFIED] Figure 6 of REF-00530 is Michelson only (D2), RNIB PDF p.9 per-cent figures (D3), the Edwards preprint
  page numbers (D9): taken from findings and hand-offs; the implementer verifies each against the derived text first.
- [UNVERIFIED] `test_run_pipeline_refusals`'s failing case ids are V05 and D02 (I saw `FAILED` nonzero, not the ids);
  whether `_live_full()` has the same fragility (change it only if T7 leaves the test red).
- [UNVERIFIED] Whether `dispose-adversarial-finding` accepts a WITHHELD-FOR-OWNER row (D18), and whether the
  translation verbs accept a `search_candidates.title` cell (D16).
- [UNVERIFIED] Whether the Crossref payload for REF-01087 carries `article-number` (D13), and Crossref's year for
  REF-00522 (D15).
- [UNVERIFIED] Whether scans 158 to 160 are rightly `method = 'full-read'` given run 3's own statement that the derived
  texts were not read line by line; left to PR 2's critic.
- [UNVERIFIED] The run 2 `migration_reproducibility --deep` FAIL that did not recur; not reproduced here.
- [GAP] How the REF-00530 locator row came to hold another work's identity (D14) is not traced here.
- [GAP] No mechanism sees a peek (a count read before the prior); it remains the critic's subject (DESIGN §2.3).
