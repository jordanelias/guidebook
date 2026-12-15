# Autonomous research: what would still go wrong, and a design for recording, choosing, minting and stopping

**Status: a Fable-class delegated proposal for the owner's vetting. Not the owner's words. It builds nothing.**
Ledger convention: "Delegated resolution" (`governance/owner-rulings-guide.md` §0), under "opus or fable to resolve the
issues identified for me" (2026-12-14) and the owner's instruction for this document: "fable agent to interrogate what
would still go wrong in autonomous run. fable to decide how to properly record research attempts, how to properly
reference records to determine what next to search, how to work all directions to mint new terms for searching and the
implications of that, and to develop a saturation methodology for moving on."
STATUS: PROPOSED UNDER DELEGATION. CHECK: pending (a different instance checks it before any part is relied on).

**How to read the figures.** `Q(sql)` means `sqlite3.connect('file:data/guidebook.db?mode=ro', uri=True).execute(sql)`.
Every figure is a command with the result read on 2026-12-15 from the working tree at `PRAGMA user_version` 176, while
a data pull request was changing `data/guidebook.db`. Re-run each command; trust none of the results (rule 7a).

**Words.** The glossary marks **pair**, **mining**, **lead** and **independent** OWNER DECISION NEEDED, and **cell**
means a table cell only; so this document says "`lang_jur_map` row" (in scope: a row of `v_research_scope`) and
"citation-mining", and never "cell" for a unit of research.
[GAP] "Saturation", "search", "plan", "prior expectation", "screening" and "candidate" have no glossary entry.

**The unit this design uses** is a **research unit**: one `terms` row by one in-scope `lang_jur_map` row. A working
name for this document only.

---

## 1. Interrogation: the run's loop, step by step

"#268" is the tooling pull request merged at `963d3ee4`. "Harm" is what reaches the book.

| Step | What goes wrong today | Reproduce | Harm | #268 |
|---|---|---|---|---|
| **1. Choose what to search** | The only derived list ties at the top, is keyed on slug and never on a term or parameter, and scores "unsearched" per slug, not per `lang_jur_map` row | `Q("select priority_score, count(*) from v_coverage_priority group by 1")` → (1, 112), (3, 1521), (5, 3040) | The routine picks by habit: English and the one deep topic. `Q("select upper(language), count(*) from search_executions group by 1 order by 2 desc limit 2")` → EN 179, SV 24 | Not closed (F37, classed "build nothing") |
| | A search with no jurisdiction discharges no row | `Q("select count(*) from search_executions where jurisdiction is null")` → 112 | Work done that the list never credits; repeated | Not closed |
| **2. Plan, prior first** | The prior is written in the same call as the results; no record exists before the run | `scripts/db.py` `log_search` (one INSERT); R8's own `resolution:` in `governance/research-contract.yaml` | A post-hoc prior is indistinguishable from a real one; with no person watching, nobody notices drift from it | Not closed (F44) |
| | R1's order is not followed | `Q("select count(*) from (select 1 from search_executions where slug is not null group by slug, upper(language) having sum(target_evidence_type in ('co1','co2','sr_meta')) = 0)")` → 23 topic-language groups with no such search | Lived-experience evidence arrives last or never (T7) | Not closed; OD-150 rules "build no refusal gate" |
| **3. Run** | No search records which vocabulary it fired | `Q("select count(*) from search_execution_forms")` → 0 | Nobody can tell an attested term from a model's guess, so an empty result cannot be read | Not closed |
| | The vocabulary outside English is almost all unattested | `Q("select attestation, count(*) from term_aliases group by 1")` → model_seed 1163, unrecorded 1218, other_source 23; `Q("select group_concat(distinct language) from v_research_scope where language not in (select language from v_attested_term_forms)")` → IT, JA, KO, NL, NO, PT, SV, ZH | English-bias in term choice: a seed is English thought in another language's words (OR-17, E4) | Not closed |
| | Connector searches leave no harness ledger line | `.claude/settings.json` PostToolUse matcher is `WebSearch\|WebFetch`; `Q("select count(*) from search_executions where exec_id not in (select exec_id from search_execution_artefacts)")` → 240 with no linked result list | A logged search that never ran cannot be told from one that did | Not closed |
| **4. Record, empties and failures** | The absence class is typed by the party being judged; `genuine_absence` has never been used | `Q("select absence_class, count(*) from search_executions group by 1")` → NULL 337, query_shape_failure 8 | A query-shape failure read as absence: "no literature" for a group that was never properly searched (R14; owner 2026-12-14) | Half closed: F41 and F42 make `cell-status` and `v_coverage_priority` read the class; nothing tests the class |
| **5. Screen** | One work staged several times; unread candidates pile up | `Q("select count(*) from (select lower(locator) from search_candidates where locator is not null group by 1 having count(*) > 1)")` → 5; `Q("select count(*), min(created_at) from search_candidates where disposition = 'PENDING-VERIFICATION'")` → 128, 2026-08-19 | The same work counted in several languages; found-but-unread work hidden behind "searched" | F45 closed blank exclusion reasons; duplicates not closed (F46) |
| **6. Admit with retrieval proof** | Figures rest on readings that were not full | `Q("select extraction_method, count(*) from source_value_extractions where retired_at is null group by 1")` → skim 170; `Q("select text_scope, count(*) from source_scans group by 1")` → abstract 17 | Over-claiming from an abstract (P5: "you should be reading your sources btw.") | Not closed here; the engine names skims as owing a reading |
| | A field written from memory | `scripts/db.py` add-source now calls `retrieval_log._presence_missing` for a VERIFIED source | An invented co-author; an erased Co-1 co-producer | Closed for persons (F21); corporate names and DOI-less titles stay advisory (RECHECK-3, F22) |
| | One work admitted twice | add-source refuses a held DOI | One study shown as two | Closed (F24) |
| **7. Mint terms** | Adjudication backlog; no second adjudication of a term's first form in a language | `Q("select outcome, count(*) from term_adjudications group by 1")` → DEFERRED 52 of the rows; `Q("select count(*) from observed_terms o where not exists (select 1 from term_adjudications a where a.observation_id = o.observation_id)")` → 8 | Concept drift: one loose NAMES-EXISTING becomes a search term and steers every later search in that language | Not closed |
| **8. Citation-mining and gaps** | Gap-driven searching has never run; most open gaps name no parameter | `Q("select count(*) from gap_mining")` → 0; `Q("select sum(parameter_id is not null), count(*) from gaps where status like 'OPEN%'")` → 22, 411 | A thin value's "call for targeted research" (PS:9910) reaches no list | Half closed: F02 files thin gaps; nothing ranks them |
| **9. Judge saturation** | `saturation_signal` is typed, undefined, read by one view, and wrong on its face | `Q("select count(*) from search_executions where saturation_signal = 'saturated' and results_admitted > 0")` → 13 searches that admitted a new source and declared saturation in the same row; `grep -rn -i saturat skills .claude/skills governance/pipeline-contract.yaml` → no rule | "Research exhausted" claimed by assertion; the thin rule ("if research has been exhausted in all languages/jurisdictions", PS:9989) rests on it | Not closed (F47) |
| **10. Stop or continue** | No bound and no record of stopping short | no column, no rule | Either an endless run or a silent stop read later as exhaustion | Not closed |
| **11. Hand off a pull request** | A scheduled fresh clone has no `scratchpad/CURRENT`, no `pydantic`, and cannot be scheduled by an agent | `CLAUDE.md` §1, §7, rule 9; `.claude/settings.json` `permissions.deny` | Command log misfiled; the batch gate red for a missing dependency; two unmerged data pull requests minting the same `ref_id` and migration number | Not closed |
| | Scope creep is logged, never stopped | `log_search` reports `in_research_scope` and refuses nothing; `db.py coverage --slug` prints `searches_outside_scope` | Effort spent outside OD-04's set while in-scope rows wait | By design (R8) |

[UNVERIFIED] The deny list names `mcp__Claude_Code_Remote__create_trigger`; this session's tool is `mcp__claude-code-remote__create_trigger`. Whether the deny matches the live name was not tested.

**The failures a person catches and an autonomous model does not**, and the part that answers each:

| Failure | Answer |
|---|---|
| Drift from the prior | §2.3: the plan is a manifest line written before the result artefact |
| Query-shape failure read as absence | §5.3: an empty counts only with an attested form fired and an index proven for that language |
| One work counted in several languages | §5.1: "new" is keyed on the work (`ref_id`, else normalised locator), once |
| English-bias in term choice | §4: a form is attested only when read in its own language; seed-only searches never count toward stopping |
| A field from memory | #268's presence refusal; §6.2 C4 for what it does not reach |
| Silent scope creep | §3: the list offers only in-scope rows; C2: an off-list search is `--origin incidental` and reported |
| Over-claiming from an abstract | C5: admission on a `full` or `partial` reading only |
| Vocabulary echo | §4.4: the standards route is a second entry; citation-mining searches never count toward stopping |
| Declaring done to finish | §5: the state is computed; the routine types nothing |

---

## 2. How to record a research attempt

### 2.1 The record, and where each part lives

| Part of the record | Home today | State |
|---|---|---|
| What the search was for | `search_executions.slug`, `.parameter_id`, `.mined_ref_id`, `.gap_id`; lens in `.identity_code`, `.icf_code`, `.needs_code` | Held |
| Language, jurisdiction | `.language`, `.jurisdiction` | Held; jurisdiction optional |
| Stratum sought | `.target_evidence_type`, `.target_tier`, `.target_scope` | Held |
| Query verbatim | `.query_text` | Held |
| Vocabulary fired and its source | `search_execution_forms` → `term_aliases.attestation`, `.source_url`, `.observation_id` | Table exists; **never written** |
| Index | `.engine` | Held as free text, no CHECK |
| Prior expectation | `.prior_expectation` | Held; **not provably before the run** |
| Plan (query, prior, target, before running) | none | **Gap G1** |
| Result counts | `.results_found`, `.results_screened`, `.results_admitted` | Held, typed |
| The result list itself | `search_execution_artefacts` → `retrieval-log/<session>/manifest.jsonl` | Held where linked |
| Empty: why | `.absence_class` | Held, typed, untested (**G2**) |
| Not run: why | `.deferred_reason` | Held |
| Screening: what was set aside and why | `search_candidates.disposition`, `.why_not_admitted`, `.surfaced_in`, `.surfaced_quote` | Held; reason free text (kept so: PLAN F45 "No vocabulary is added") |
| Work identity across searches | `search_candidates.locator`; `search_admissions.ref_id` | Admissions keyed; candidates not (**G3**) |
| Admission with retrieval proof | `search_admissions`; manifest line (`url`, `retrieved_at`, `status`, `bytes`, `sha256`); `source_scans.file_sha256` | Held |
| Harm or failure found | `.harm_finding`, `.findings_note` | Held |
| Whether research is done | `.saturation_signal` | Typed; **to be retired** (§5) |
| Stopped at a bound | none; a deferred search can say it | Convention (§5.4) |

### 2.2 The gaps, each by §8's order

- **G1, a plan dated before its run.** Do nothing: fails, because the only witness is a transcript no gate reads and an
  autonomous run has no person watching. Change a rule: R8 already says it. Reuse: the manifest. **Smallest change:**
  `db.py plan-search` appends one line to the session's `manifest.jsonl` through `scripts/research/retrieval_log.py`
  (the query, language, jurisdiction, engine, target, form ids, prior, `planned_at` from the tool's clock, and the
  sha256 of those fields); `log-search --plan <sha256>` reads the query and prior from that line (they are not typed a
  second time), refuses unless the plan line precedes every linked result artefact's line, and stores the hash in one
  new column, `search_executions.plan_sha256`. Reads it: `log-search`, R8's enforcer in
  `scripts/audit/research_batch_dod.py` (which today says its PASS proves nothing about order). Book without it: a
  prior that is a rationalisation, so a surprising absence or a confirming find is never questioned.
- **G2, the absence class is untested.** One refusal in `log_search`: `genuine_absence` needs at least one fired form
  whose `attestation` is `instrument` or `other_source` (`v_attested_term_forms`). No new column. Book without it:
  "no literature" resting on a model's guessed word.
- **G3, candidate identity.** Do nothing in schema: §5 counts a work once by comparing `lower(trim(locator))` in the
  view. A URL-form duplicate still counts twice; it errs toward more searching, never toward false exhaustion.
- **Vocabulary fired.** No schema change: the table exists. Convention plus consequence: a search that names no
  `--form-id` is kept (R8) and never counts toward stopping (§5.2).
- **`saturation_signal`.** Retire the writer flag and recreate `v_coverage_jurisdiction` without it; the column stays
  because committed data migrations insert it (rule 5's drop order).

### 2.3 Decision: proving order by the manifest, not a hash chain

A hash chain proves that record B was made knowing record A. It does not prove when, and it is new machinery with its
own verifier. The manifest is append-only, written by the tool and never by the model, stamped to the second,
committed with the batch, and already pointed at by `search_execution_artefacts` and `source_scans.file_sha256`. Line
order in one file is an ordering; `plan_sha256` makes a later edit of the plan line detectable. The threat is
rationalisation, not forgery: forging needs hand-written SQL, which rule 3 forbids.
[ASSUMPTION] Every search of an autonomous run saves its result list as an artefact (`retrieval_log.record_file` for a connector's response), so a plan always has a later line to precede. Convention C3 in §6 requires it.
[CONFIDENCE] High that manifest order is sufficient for the stated threat; medium that connector responses can always be saved, since that path was read and not run.

---

## 3. Referencing the records to decide what to search next

### 3.1 The derived list

Facts in one view, order in one verb. Nothing is curated beside what it describes (rule 8).

**View `v_research_units`** (replaces `v_coverage_priority`, which is deleted once its callers are swept: `db.py
coverage`, `cell_status`, run-pipeline §2, the views in `sqlite_master`; rule 4). One row per `terms` row by
`v_research_scope` row, from base and research tables alone:

| Column | Derived from |
|---|---|
| `term_id`, `language`, `jurisdiction`, `role` | `terms` × `v_research_scope` |
| `is_parameter` | `base_parameters.term_id`, `status = 'active'` |
| `attested_forms`, `attested_forms_unfired` | `v_attested_term_forms` for the term and language, less those in `search_execution_forms` for the unit |
| `seed_forms` | `term_aliases` with `attestation in ('model_seed','unrecorded','owner_supplied')` |
| `strata_run` | distinct `target_evidence_type` over the unit's counted searches (§5.2) |
| `counted`, `run_no_new` | §5.2 |
| `pending_candidates`, `standing_deferrals` | `search_candidates`; `v_deferred_acts` |
| `open_gaps` | `gaps` naming the term's parameter and this language or jurisdiction, or neither |
| `state` | §5: `no_vocabulary`, `unsearched`, `open`, `saturated`, `stopped_at_cap` |

A search belongs to a unit when it fired a form of that term in that language and names that jurisdiction (rolled to
its country, as the coverage views do). The term comes from the form fired, never from the slug: the slug stays as the
topic a session logs under ("Slugs guide our searches", 2026-10-09), and no slug-to-term table is built.
[ASSUMPTION] "a large list of concepts/terms to research across languages and jurisdictions" (owner, PS:9757) makes the term the thing listed; the glossary's **slug** ("A research topic") names how searches are grouped. A delegated reading, for vetting.

**Verb `db.py worklist [--parameter N] [--limit K]`** orders the view's rows. The order keys, first to last:

1. **Open thin or pending gaps first**: a unit with `open_gaps` on a parameter (the owner's "call for targeted research").
2. **Parameters before other terms** (`is_parameter`): a determination is keyed on a parameter.
3. **The owner's priority tier** of the jurisdiction (§3.3), where recorded.
4. **Breadth before depth**: fewest `counted` first, so every in-scope row has its R1 searches before any row is deepened. This is what removes the English lead without ranking any language.
5. **`PRIMARY` before `SECONDARY`** (`lang_jur_map.role`).
6. `term_id`, `language`, `jurisdiction`, so the list is the same on every run.

Within a unit the verb names the **next search**, in R1's order: the first stratum of `strata_order` not in
`strata_run`, with the first unfired attested form. `strata_order` is one list in `governance/research-contract.yaml`
under R1 (the contract is R1's single source; the values are the column's own CHECK; who judged the order: R1). This is
order without a refusal, as OD-150 rules: the list never offers a `clinical` search while a `co1`, `sr_meta` or `co2`
search is un-run for the unit, and `log-search` refuses nothing new.

### 3.2 Stop and skip

| State | The list does |
|---|---|
| `no_vocabulary` (no attested form of the term in the language) | Offers a **vocabulary task**, not a search: read the jurisdiction's instrument and attest a form (§4.2 routes B and E). A seed search may run and its finds count; its empties do not |
| `unsearched`, `open` | Offers the next search |
| `saturated` | Skips; reopens by itself when a new attested form, a new open gap or a new pending candidate appears, because the state is derived |
| `stopped_at_cap` | Skips for this run; listed in the hand-off as stopped, not exhausted |
| A deferred search stands | Offers its re-run first (OD-45) |
| `scope_status = 'scoped-out'` | Never listed (OD-04); never counted as searched |

### 3.3 The owner's P1, P2, P3

No column holds it. The only record is prose: `workplan/2026-10-30-ramp-spec-pages/HANDOFF.md` §3 lists one line of
codes in three groups divided by semicolons, and `governance/jurisdiction-philosophy.md` points there. The list needs
one column, `base_jurisdictions.research_priority` with CHECK `('P1','P2','P3')`, NULL for a jurisdiction the record
does not place, written by an existing-pattern verb that cites the owner's ledger entry. Jurisdiction is the owner's
(`CLAUDE.md` §8) and `db.py` `_owner_approval` needs an entry naming each code, which OD-04's entry does not do: hence
OD-160 (§6.3). Until answered, key 3 is skipped and the list is still total (keys 4 to 6).
[ASSUMPTION] The three semicolon-divided groups in the HANDOFF line are P1, P2 and P3 in that order.

### 3.4 "A pair not yet searched is not evidence of absence"

For the list this means four things. (1) `unsearched` and `no_vocabulary` are states of their own and never roll up
into anything that reads as "nothing found". (2) A parameter is **exhausted** only when every one of its in-scope units
is `saturated`; one `stopped_at_cap`, deferred or `no_vocabulary` unit makes it **not exhausted**, and the thin rule
and any "no literature" statement wait (PS:9989: "Otherwise it is a call to perform more research"). (3) A scoped-out
row is outside both the numerator and the denominator. (4) The measure is printed as its command (`select state, count(*) from v_research_units where term_id = ? group by 1`), never as a typed percentage.

Size today: `Q("select count(*) from base_parameters p join v_research_scope v where p.status = 'active'")` → 966 parameter units.

---

## 4. Minting new terms in every direction

### 4.1 The rule that binds every direction

A form becomes a search term **in the language it was read in**, by the chain that already exists: `observe-term`
(verbatim, with locator and a quote found in the saved bytes) → `adjudicate-term` at judgment (D-0173) → `add-alias
--observation-id` or `add-term --from-observation`; or, with no admitted source, the base route (`add-alias --alias
--language --jurisdiction --source-url --source-page|--source-clause --attestation`: "base grounds itself", 2026-11-06
seventh). No direction translates. A concept is "an equivalence class of forms" (2026-11-06 sixth): the class is the
`terms` row, its members are `term_aliases` rows, and a member joins only when a text in its own language uses it.
The writer already refuses a new model seed (`add-alias --seed model_seed` is withheld, OR-17).

### 4.2 The directions

| | Direction | How, with what exists | What is missing |
|---|---|---|---|
| A | A found source → new terms | `observe-term` on the admitted source, in the source's language; adjudication names an existing term (a new member form) or a new one | Nothing. Convention C6: the first form of a term in a language gets a second adjudication by a different instance (`adjudicate-term` permits divergent rows) |
| B | A term → other languages | **Aligned texts, never translation.** (1) An instrument issued officially in several languages attests each language's form at the same clause: ISO, EU and UN hold `lang_jur_map` rows, and BE, CA and CH hold several languages. (2) A source that prints its own keywords or abstract in two languages attests both in one document. (3) A language-neutral handle in the query (a standard's designation, a clause number, a figure and unit) finds the other-language text without any word of ours; the form is then read from it. (4) The held seeds stay flagged search aids (E4): a seed search's finds are real and its empties prove nothing | A search made only of handles fires no form; it is logged and never counts toward stopping |
| C | A parameter → terms | `base_parameters.term_id` is the class; `term_relations` kinds `element has parameter` and `element has provision` reach sibling terms | `Q("select count(*) from term_relations")` → 0, so this direction is empty until relations are recorded |
| D | A gap → terms | A gap's `parameter_id` gives the class; its lens columns give the group. The group's words in a language come from that language's disability organisations' own texts (route A on a Co-1 or T2 source) and, for ICF, from WHO's official language editions (base route) | No home was verified for identity and access-need names by language (`base_taxonomy_identity.display_name` is one English cell). An identity label translated from English would be the effacement T9 forbids |
| E | A jurisdiction's standards vocabulary → terms | The definitions clause of the jurisdiction's instrument, base route with `--attestation instrument`; `mint-term-from-catalogue` for the permitted catalogues; `research_code_leads` queues the instruments (`Q("select status, count(*) from research_code_leads group by 1")` → REFERENCE-ONLY 97, RETRIEVED 5) | Nothing. This is the entry that does not depend on what earlier searches found |

[GAP] Identity and access-need vocabulary per language has no verified home; route D for a lens is a base task before it is a search.
[UNVERIFIED] Which of the ISO, EU and UN instruments on the `research_code_leads` list are retrievable in each official language through this environment's proxy.

### 4.3 Implications

- **Growth of the term set and the list.** Each new `terms` row adds one unit per in-scope row; each new attested form
  adds one unfired form to every unit of its language and reopens those that were `saturated`. Reopening is correct:
  saturation is true only of the vocabulary it was reached with.
- **Vocabulary saturation.** A unit's vocabulary is settled when its last *N* `full` readings in that language (§5.2's
  run length) yielded no new form for the term. It is reported, not gated: an unfired form already blocks `saturated`.
- **Duplicate concepts.** `add-term` refuses a near match; there is no merge verb (T-129), so two terms for one
  concept each carry their own units. That wastes searches and falsifies nothing. One form for two concepts ("lift")
  is two `term_aliases` rows; a search counts for the term whose `form_id` it named.
- **The lens.** A term is a design concept, not a group. A unit is not multiplied by identity, need and ICF; the lens
  enters a search through `search_executions`' three lens columns and a gap's, and "zero links after judgment is a
  defect" stays a judgment rule. Multiplying units by lens would repeat the traversal D-0184 rejected.
- **The glossary's words.** A source's phrase may collide with a project word ("axis", "population"). It is recorded
  as written; `v_term_names` (CSA and ISO first, 2026-11-18) decides what a page shows. The glossary does not change.
- **Who adjudicates.** Judgment, per D-0173, with the source in hand; a model at the Opus-class floor for the
  identity, need and ICF mapping (answer 7). The owner's check is the data pull request he reads (OR-17: "bulk, with
  me reading the PR"), so the hand-off lists every new term and form with its language, locator and adjudication.
  He reads English only, so each non-English form is shown beside an English rendering that names who rendered it; the
  rendering is for his reading and is never vocabulary.
  [UNVERIFIED] `translations` holds renderings for `evidence_sources.pub_title` and `source_value_extractions` columns only (`Q("select source_table, source_column, count(*) from translations group by 1,2")`); whether it accepts a `term_aliases.alias` row was not tested.

### 4.4 Risks

| Risk | Mechanism | Guard, by §8's order |
|---|---|---|
| Concept drift | A loose NAMES-EXISTING adds a form that names a neighbouring concept; every later search in that language follows it | Convention C6 (second adjudication of a first-in-language form); equivalence "judged per occurrence, by the sense the source gives" (2026-11-06 sixth, 5). No code |
| Vocabulary explosion | Every qualifier ("accessible", "barrier-free", "inclusive") times every noun | `v_attested_term_forms` already excludes NARROWER and BROADER; the cap in §5.4 bounds a unit; a `product_name` form is recorded and not fired (a rule in the `worklist` verb reading `usage_type`) |
| Circular mining | Forms learned from the sources those forms found; saturation reached inside one citation cluster | "New" is keyed on the work, so re-finding adds nothing; citation-mining searches never count toward stopping; the no-new run must span distinct engines; route E is a second entry |
| English returning by the back door | A form attested only in an English-language text about another country | A form's `language` is the language of the text it was read in; an English form never satisfies another language's `no_vocabulary` |

---

## 5. A saturation methodology

The owner's rule: research ends when it "stops finding anything new" (answer 4), "in all languages/jurisdictions"
(third correction). The rulings guide (§4, OD-151) makes a computed rule "a mechanism choice, delegable". This is that
choice.

### 5.1 What "new" means

Research-stage novelty is judged on the search log (guide, OD-151), so it must be something a search can know before
the source is read. A counted search **found something new** when either holds:

1. it has an admission edge to a work the corpus did not hold before it (`search_admissions.ref_id`, following
   `superseded_by_ref_id`, first edge by `exec_id` wins); or
2. it staged a candidate, disposition other than `OUT-OF-SCOPE`, whose `lower(trim(locator))` no earlier candidate or
   source holds.

A new figure, a new jurisdiction's value and a new term are found by **reading**, not searching. They feed back as
derived reopenings, not as a second definition: a new attested form reopens its language's units (§4.3); a new thin or
pending gap reopens its parameter's units (§3.1 key 1). A source that repeats a known value is still a new work: the
page shows minimum, mode, median and maximum (OD-63), and a repeat moves the mode.

### 5.2 The unit, and which searches count

The unit is the research unit (term by in-scope row). A parameter's research is exhausted when all its units are
(§3.4). A search **counts** toward a unit's stopping run only if all hold; every test reads an existing column:

| Test | Reads | Keeps out |
|---|---|---|
| It ran | `deferred_reason is null` | A blocked or reset request (OD-45) |
| Not a failed query | `absence_class` not `query_shape_failure`, not `wrong_index` | R14's failures |
| Logged as it happened | `backfill = 0`, `plan_sha256` present | Reconstruction |
| Fired an attested form of the term, in the unit's language | `search_execution_forms` → `v_attested_term_forms` | Seed-only and handle-only searches |
| Not a citation-mining search | `mined_ref_id is null` | The citation cluster |
| Fully screened | `results_screened = results_found` | A result list too long to read: narrow the query |
| The index is proven for the language | some search on the same `engine` and `language` has a live admission edge | A wrong index that was never classed so (§5.3) |

A search that does not count is neither a "no" nor a break in the run. If it finds something new, the find resets the
run all the same.

**The stopping rule.** A unit is `saturated` when all hold:

- **V** every attested form of the term in the language has been fired in a counted search, and at least one exists;
- **S** each stratum in `required_strata` has a counted search;
- **R** the last *N* counted searches found nothing new, are of at least *F* distinct **query families**, on at least
  *E* distinct engines. A query family is derived, not typed: the triple (`engine`, `target_evidence_type`, the set of
  `form_id` fired);
- **P** no candidate of the unit is `PENDING-VERIFICATION`, and no deferral stands on it.

**Configuration, not constants.** One block in `governance/research-contract.yaml`, read by the verb and the test:

| Key | Proposed | Why |
|---|---|---|
| `run_length` (*N*) | 3 | The run-length idea is borrowed from qualitative saturation. According to PubMed, Francis et al. (2010) propose an initial analysis sample and a stopping criterion and demonstrate them with 10 and 3 ([DOI](https://doi.org/10.1080/08870440903194015)); Guest, Namey and Chen (2020) define base size, run length and a new-information threshold ([DOI](https://doi.org/10.1371/journal.pone.0232076)). Conditions V and S play the part of the base size |
| `min_families` (*F*) | 3 | Three repeats of one query are one observation |
| `min_engines` (*E*) | 2 | One index's blind spot is not the world's |
| `required_strata` | `co1`, `sr_meta`, `co2`, `clinical`, `code` | R1's three, then research and the regulatory stratum; each value is from the column's CHECK |
| `cap_per_unit` | 12 | §5.4 |

[ASSUMPTION] A run of searches with no new work is a fair analogue of a run of interviews with no new theme. Only the two abstracts were read, as returned by PubMed; neither paper is about literature searching, and neither is cited for the value 3 as a finding about this project.
[CONFIDENCE] Medium on *N* = 3 until the replay in §5.5 is run; high that the value belongs in configuration.

### 5.3 Query-shape failure, wrong index, and empties

The class is typed by the searcher, so the count must not rest on it alone. Three derived guards: `genuine_absence` is
refused without an attested fired form (G2); an engine never shown to return an admitted work in that language cannot
supply a counted empty (the "proven index" test, which derives wrong-index from the log instead of asking the model);
and R's *F* and *E* mean no single malformed query shape can fill a run. An empty that passes all three counts exactly
as a found-nothing-new search does. An empty that fails any of them is kept (R8), visible, and counts for nothing.

### 5.4 Bounds

`cap_per_unit` is the hard bound on searches offered for one unit. At the cap the routine writes one deferred search
for the unit (`log-search --deferred-reason "cap reached: <which of V, S, R, P is unmet>"`): R6's own meaning,
"deliberately not searched", so no new column and no new state is stored. The view derives `stopped_at_cap` from the
count and that row. It surfaces in `v_deferred_acts` and `cell-status`, is listed in the hand-off, and makes the
parameter not exhausted (§3.4). A run also has a budget of units, given to it as an argument, never held in logic.

### 5.5 How the methodology is itself checked

- **A test that can go red:** `scripts/tests/test_saturation.py` over a pure function
  `unit_state(searches, forms, candidates, deferrals, config)` with plain values. Cases that must fail if the rule is
  weakened: three no-new searches of one family are not saturated; a `query_shape_failure` among them neither counts
  nor resets; a seed-only empty does not count; one work found in two languages is new once; a new attested form
  reopens a saturated unit; a pending candidate blocks; an engine with no admission in the language supplies no
  counted empty; the cap yields `stopped_at_cap`, never `saturated`.
- **A falsification replay on live data:** over the one deep topic (`Q("select count(*) from search_executions where
  slug = 'accessible-circulation-geometry'")` → 168), compute where rule R alone would first have fired and count the
  new works admitted after it. Any such work is a measured miss and raises *N* before a pilot. V and the plan test
  cannot be replayed: no historical search recorded a form or a plan.
- **A standing fixture:** the 13 rows of §1 step 9 (typed `saturated`, with a new admission) must not be `saturated`
  under the rule.
- **The adversarial pass** reads every unit a run moved to `saturated` and every `genuine_absence` it wrote.

[GAP] No calibration data exists for conditions V, S and P; the pilot's first units are the calibration.

---

## 6. What an autonomous routine must be given

### 6.1 Tooling, in rule 10's order (each its own tooling-only pull request, merged before any research rows)

| Rank | Change | Reads it | Wrong thing in the book without it | Replaces or deletes |
|---|---|---|---|---|
| 1 | `log_search`: refuse `genuine_absence` without an attested fired form; stop accepting `--saturation-signal`; recreate `v_coverage_jurisdiction` without it | `v_research_units`, the batch gate R14 | "No literature" for a group on a guessed word or a typed claim | The typed signal |
| 2 | `v_research_units`; `db.py worklist`; the configuration block and `strata_order` in `governance/research-contract.yaml`; `test_saturation.py`; `cell_status` research `owed` reads the view | the routine, `cell-status`, run-pipeline §2 | Coverage by taste; English first; Co-1 last; "exhausted" by assertion | `v_coverage_priority`; `db.py coverage`'s unsearched list |
| 3 | `plan-search`, `log-search --plan`, column `search_executions.plan_sha256` | `log-search`, R8's enforcer | A prior written after the fact | R8's "the transcript is the only witness" sentence |
| 4 | PostToolUse matcher widened to the search connectors (one pattern in `.claude/settings.json`) | `scripts/audit/search_log_completeness.py` | A logged search that never ran | nothing |
| 5 | `base_jurisdictions.research_priority`, after OD-160 | `worklist` key 3 | The owner's stated priority ignored | the HANDOFF line as the only record |

Not built: a refusal of a `clinical` search before R1's strata (OD-150); a candidate identity table (G3); an
exclusion-reason vocabulary (PLAN F45); a slug-to-term table; a stored saturation state (it is derived).

### 6.2 Conventions for a supervised pilot (no code)

| | Convention |
|---|---|
| C1 | **One parameter, named by the list**, and a unit budget, per run. Research, evidence admission and term observation only; adjudications may be DEFERRED (R16 counts that as an answer). No determination, no lens mapping, no synthesis text |
| C2 | Only units the `worklist` offers. An off-list search is logged `--origin incidental` and counted in the hand-off |
| C3 | Every search saves its result list as an artefact and names its `--form-id`s; the plan line comes first |
| C4 | No bibliographic field without a payload in hand; a DOI-less or corporate-author source, which #268's refusal does not test, is listed in the hand-off for the adversarial pass |
| C5 | Admission on a `full` or `partial` reading only; an abstract-only find stays a `PENDING-VERIFICATION` candidate, which keeps its unit open |
| C6 | The first form of a term in a language is adjudicated twice, the second time by a different instance |
| C7 | **One research pull request open at a time.** The run's first act is to check for an unmerged one and stop if it exists; otherwise two runs mint the same `ref_id` and migration number |
| C8 | Start as any session does: `ensure-deps.sh`, `/session-open` (a fresh clone has no `scratchpad/CURRENT`), scratch copy, the batch gate, `/adversarial` by a fresh instance, `/batch-done`, then the pull request, opened last and unsubscribed at once (rule 9) |
| C9 | The hand-off reports by stage, table and row (2026-09-28), and lists: units moved to `saturated`; units `stopped_at_cap`; every `genuine_absence`; every new term and form with its English rendering; every off-list search; every hand fix |

Supervision in the pilot means the owner merges each pull request before the next run starts (C7). Nothing else waits
on him.

### 6.3 Questions that are the owner's

Looked up first in `governance/owner-rulings-guide.md`; these two are what it leaves open. Next free number:
`grep -rhoE 'OD-[0-9]+' references/project-standards.md workplan governance | sed 's/OD-//' | sort -n | tail -1` → 156, so 157.

- **OD-160. Which jurisdictions are P1, which P2, which P3?** The only record is one line in
  `workplan/2026-10-30-ramp-spec-pages/HANDOFF.md` §3: "US UK AU CA DE NO SE ISO EU; FR CH NL DK FI BE IE ES IT PT; JP
  SG NZ KR CN". Is the first group P1, the second P2, the third P3, and where do the jurisdictions admitted since
  (UN, TW and any other in-scope code not on that line) sit? **In the book:** which countries' evidence a parameter's
  page fills in first, and so which countries a reader sees values for while research is still under way. Without an
  answer the list still works and treats all in-scope jurisdictions alike.
- **OD-161. May a research run be started on a schedule?** `CLAUDE.md` rule 9 and `.claude/settings.json` forbid an
  agent to schedule anything, in your words about not watching pull requests. Only you can start a scheduled run or
  lift the block for it. **In the book:** content would arrive in pull requests you did not ask for one by one, and
  your reading of each (C7) would be the only checkpoint before its evidence can ground a value. If no, the pilot
  runs when you start it by hand and nothing else here changes.

Decided here under delegation, for vetting, not asked: the unit (§3.1); "new" (§5.1); *N*, *F*, *E*, the strata and the
cap (§5.2); what makes a parameter not exhausted (§3.4); order proven by the manifest (§2.3); R1 as order, no refusal.

[NULL] No finding on render: no renderer exists, so whether empty and capped searches reach a page (OD-152's display half) was not examined.
[NULL] No finding on citation-mining depth (R2) or on `gap_mining`'s JSON columns; the table is empty.
[CONFIDENCE] High on §1 (each row is a command that was run or a symbol that was read). Medium on §3 and §5 (designed against the schema, nothing built or run). Lower on §4.2 route B, which depends on what can be retrieved in each language.


## Addendum 2026-12-15 (orchestrator): OD-160 is answered by the record

The groups are defined in `workplan/workplan-jurisdiction-sweep.md`, in history only (`git show a291c6f4^:workplan/workplan-jurisdiction-sweep.md`, lines 29 to 33): P1 US UK AU CA DE NO SE ISO EU; P2 FR CH NL DK FI BE IE ES IT PT; P3 JP SG NZ KR CN; P4 and P5 the Global South groups. See the ledger entry "Where the P1, P2 and P3 jurisdiction groups are defined". What the record does not settle: the order within a group and whether "bucket 1/2" cuts across the P groups. The column the design asks for would hold the group (from this definition), not a typed rank.

Owner, 2026-12-15: OD-160 answered: the three lists as given, plus UN and ISO ("use these, include UN and ISO"); ledger "Owner answer 2026-12-15 (third)". The live in-scope set already matches, with TW the one addition.
