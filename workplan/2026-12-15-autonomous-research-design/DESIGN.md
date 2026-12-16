# Autonomous research: what would still go wrong, and a design for recording, choosing, minting and stopping (v2)

**Status: a reconciled delegated proposal for the owner's vetting. Not the owner's words. It builds nothing.**
Lineage: Fable-class design (`DESIGN-v1.md`), Opus-class interrogation (`CRITIQUE-1.md`, C1 to C20, S1 to S10), Fable
response (`RESPONSE-1.md`), Opus-class reconciliation (this file), under the owner's instruction "Opus to interrogate
Fable plan, discuss with Fable as to correctness/logic, reconcile and then rewrite accordingly." The original grant:
"fable agent to interrogate what would still go wrong in autonomous run. fable to decide how to properly record
research attempts, how to properly reference records to determine what next to search, how to work all directions to
mint new terms for searching and the implications of that, and to develop a saturation methodology for moving on."
Ledger convention: "Delegated resolution" (`governance/owner-rulings-guide.md` §0), within OD-79's limits.
STATUS: PROPOSED UNDER DELEGATION, RECONCILED. CHECK: pending (a different instance checks it before any part is relied on).

**How to read the figures.** `Q(sql)` means `sqlite3.connect('file:data/guidebook.db?mode=ro', uri=True).execute(sql)`.
Every figure is a command; the result beside it was read on 2026-12-15 at `PRAGMA user_version` 176 from a working tree
whose `data/guidebook.db` an open data batch was changing. Re-run each; trust none (rule 7a).

**Words.** The glossary marks **pair**, **mining**, **lead** and **independent** OWNER DECISION NEEDED, and **cell**
means a table cell only; so this document says "`lang_jur_map` row" (in scope: a row of `v_research_scope`) and
"citation-mining", and never "cell" for a unit of research.
[GAP] "Saturation", "search", "plan", "prior expectation", "screening" and "candidate" have no glossary entry.

**The unit** is a **research unit**: the term of one active `base_parameters` row by one in-scope `lang_jur_map` row. A
working name for this document only. Size: `Q("select count(*) from base_parameters p join v_research_scope v where
p.status = 'active'")` → 966. Provisions are not units yet (§3.1, C13).

**What changed from v1, in one paragraph.** v1 treated "derived from the search log" as "not typed by the run"; the log is
typed by the run. v2 ties each typed input it relies on to something the run does not write (the query text, the
harness ledger) or names it as an adversarial subject; drops the manifest plan line, `plan-search`, `plan_sha256`, the
proven-index and distinct-engine tests, the "fully screened" test, the cap row in `deferred_reason`, the state column in a
view, the 13-row fixture and the replay; and adds a two-hands condition, a jurisdiction condition and a lens condition at
the point of a thin claim. The full account is the reconciliation log at the end.

---

## 1. Interrogation: the run's loop, step by step

"#268" is the tooling pull request merged at `963d3ee4`. "Harm" is what reaches the book.

| Step | What goes wrong today | Reproduce | Harm | #268 |
|---|---|---|---|---|
| **1. Choose what to search** | The only derived list ties at the top, is keyed on slug and never on a term or parameter, and scores "unsearched" per slug, not per `lang_jur_map` row | `Q("select priority_score, count(*) from v_coverage_priority group by 1")` → (1, 112), (3, 1521), (5, 3040) | The routine picks by habit: English and the one deep topic. `Q("select upper(language), count(*) from search_executions group by 1 order by 2 desc limit 2")` → EN 179, SV 24 | Not closed (F37, "build nothing") |
| | A search with no jurisdiction is credited to no row, although an index search is not jurisdictional | `Q("select count(*) from search_executions where jurisdiction is null")` → 112; by engine: `Q("select engine, sum(jurisdiction is null), count(*) from search_executions group by 1")` | The index searches most likely to find Co-1, T2 and T1 work are credited nowhere and repeated | Not closed |
| **2. Plan, prior first** | The prior is written in the same call as the results | `scripts/db.py` `log_search` (one INSERT); R8's `resolution:` in `governance/research-contract.yaml` | A post-hoc prior reads as a real one; with no person watching, drift from it goes unseen | Not closed (F44) |
| | R1's order is not followed | `Q("select count(*) from (select 1 from search_executions where slug is not null group by slug, upper(language) having sum(target_evidence_type in ('co1','co2','sr_meta','standard_eb')) = 0)")` | Lived-experience and disabled people's organisations' evidence arrives last or never (T7) | Not closed; OD-150: build no refusal gate |
| **3. Run** | No new search records which vocabulary it fired; the old record is a retired joined cell | `Q("select count(*) from search_execution_forms")` → 0; `Q("select count(*) from search_executions where terms_used is not null")` → 12 (refused for new rows) | An attested term cannot be told from a model's guess, so an empty result cannot be read | Not closed |
| | A form id can be attached to a query that does not contain it | `log_search`, block "The forms this search fired, resolved BEFORE the execution row is written": refuses an unknown id and a language mismatch only | Every derived test that reads the forms reads the run's word (C1) | Not closed |
| | Attested vocabulary exists for few units, English included | units with any attested form: `Q("select count(*) from base_parameters p join v_research_scope v where p.status = 'active' and exists (select 1 from v_attested_term_forms f where f.term_id = p.term_id and f.language = v.language)")` → 111 of 966; by language `Q("select language, count(*) from v_attested_term_forms group by 1")` → DA 2, DE 1, EN 9, ES 2, FI 1, FR 2; aliases `Q("select attestation, count(*) from term_aliases group by 1")` → model_seed 1163, unrecorded 1218, other_source 23 | English-bias in term choice (OR-17, E4); and, if vocabulary gates searching, research stalls, against "There are no blockers." (2026-12-06) | Not closed |
| | MCP connector searches leave no harness ledger line | `.claude/hooks/record-command.py` `web_record` returns `None` outside `WEB_TOOLS = ("WebSearch","WebFetch")`; `Q("select count(*) from search_executions where exec_id not in (select exec_id from search_execution_artefacts)")` → 240 | For a connector search, a logged search that never ran cannot be told from one that did; a web search in that 240 is still witnessed by the ledger | Not closed |
| **4. Record, empties and failures** | The absence class is typed by the party being judged; `genuine_absence` has never been used | `Q("select absence_class, count(*) from search_executions group by 1")` → NULL 337, query_shape_failure 8 | A query-shape failure read as absence: "no literature" for a group never properly searched (R14) | Half closed: F41, F42 read the class; nothing tests it |
| **5. Screen** | One work staged several times; unread candidates pile up | `Q("select count(*) from (select lower(locator) from search_candidates where locator is not null group by 1 having count(*) > 1)")` → 5; `Q("select count(*), min(created_at) from search_candidates where disposition = 'PENDING-VERIFICATION'")` → 128, 2026-08-19 | One work counted in several languages; found-but-unread work hidden behind "searched" | F45 closed blank reasons; duplicates not closed (F46) |
| **6. Admit with retrieval proof** | Figures rest on readings that were not full | `Q("select extraction_method, count(*) from source_value_extractions where retired_at is null group by 1")` → skim 170; `Q("select text_scope, count(*) from source_scans group by 1")` → abstract 17 | Over-claiming from an abstract (P5) | Not closed here |
| | A field written from memory | `scripts/db.py` add-source calls `retrieval_log._presence_missing` for a VERIFIED source | An invented co-author; an erased Co-1 co-producer | Closed for persons (F21); corporate names and DOI-less titles advisory (F22) |
| | One work admitted twice | add-source refuses a held DOI | One study shown as two | Closed (F24) |
| **7. Mint terms** | Adjudication backlog; no second adjudication of a term's first form in a language | `Q("select outcome, count(*) from term_adjudications group by 1")` → DEFERRED 52; `Q("select count(*) from observed_terms o where not exists (select 1 from term_adjudications a where a.observation_id = o.observation_id)")` → 8 | Concept drift: one loose NAMES-EXISTING steers every later search in that language | Not closed |
| **8. Citation-mining and gaps** | Gap-driven searching has never run; most open gaps name no parameter | `Q("select count(*) from gap_mining")` → 0; `Q("select sum(parameter_id is not null), count(*) from gaps where status like 'OPEN%'")` → 22, 411 | A thin value's "call for targeted research" (PS:9910) reaches no list | Half closed: F02 files thin gaps |
| **9. Judge saturation** | `saturation_signal` is typed, undefined, and wrong on its face; its one reader is a view column nothing in `scripts/` reads | `Q("select count(*) from search_executions where saturation_signal = 'saturated' and results_admitted > 0")` → 13; `git grep -n saturation_signal -- scripts ':!scripts/migrations'` | "Research exhausted" by assertion; the thin rule (PS:9989) rests on it | Not closed (F47) |
| | Every input a computed rule would read is typed by the run | `Q("select count(*) from search_executions where results_screened = results_found")` → 269 of 345 | A run that wants a unit closed can type it closed: narrow queries, empties, dispositions (C3) | Not closed |
| **10. Stop or continue** | No bound and no record of stopping short | no column, no rule | An endless run, or a silent stop read later as exhaustion | Not closed |
| **11. Hand off a pull request** | A fresh clone has no `scratchpad/CURRENT` and no `pydantic`; two unmerged data pull requests can mint the same `ref_id` and migration number | `CLAUDE.md` §1, §7 | Command log misfiled; batch gate red for a missing dependency; colliding rows | Not closed |
| | The deny list names `mcp__Claude_Code_Remote__create_trigger`; the live tool is `mcp__claude-code-remote__create_trigger` | `grep -n create_trigger .claude/settings.json` | A deny that may not match (whether the harness matches case-insensitively is untested); rule 9's own subject is watching pull requests | Not closed |
| | Scope creep is logged, never stopped | `log_search` reports `in_research_scope`; `db.py coverage --slug` prints `searches_outside_scope` | Effort outside OD-04's set while in-scope rows wait | By design (R8) |

**The failures a person catches and an autonomous model does not**, and the part that answers each:

| Failure | Answer | What it does not reach |
|---|---|---|
| Drift from the prior | §2.3: a `log-search --dry-run` line in the harness ledger before the search's own line | A peek by a variant query before the plan |
| Query-shape failure read as absence | §5.3: a counted empty fired a form its query contains, and its unit closes only with a counter-search by another instance | Index choice (named, §5.6) |
| One work counted in several languages | §5.1: "new" is keyed on the work, once | A URL-form duplicate (errs toward more searching) |
| English-bias in term choice | §4: a form is attested only when read in its own language; seed and label searches never count toward stopping | — |
| A field from memory | #268's presence refusal; C4 for what it does not reach | Corporate authors, DOI-less titles |
| Silent scope creep | §3: the list offers only in-scope units; an off-list search is `--origin incidental` and reported | — |
| Over-claiming from an abstract | Convention C5: admission on a `full` or `partial` reading only | — |
| Vocabulary echo | §4.4: the standards route is a second entry; citation-mining searches never count toward stopping | — |
| Declaring done to finish | §5: the state is computed from inputs tied to the query text and the harness ledger, closed only with a second hand (condition A); what stays typed is listed in §5.6 as adversarial subjects | Stratum labels, unstaged results |

---

## 2. How to record a research attempt

### 2.1 The record, and where each part lives

| Part of the record | Home today | State in v2 |
|---|---|---|
| What the search was for | `search_executions.slug`, `.parameter_id`, `.mined_ref_id`, `.gap_id`; lens in `.identity_code`, `.icf_code`, `.needs_code` | Held |
| Language, jurisdiction | `.language`, `.jurisdiction` | Held; jurisdiction optional, and a jurisdiction-less search is credited to every in-scope row of its language (§3.1) |
| Stratum sought | `.target_evidence_type`, `.target_tier`, `.target_scope` | Held; typed by the run (§5.6) |
| Query verbatim | `.query_text` | Held |
| Vocabulary fired | `search_execution_forms` → `term_aliases` | Table exists, never written; a fired form must occur in the query (G2) |
| Index | `.engine` | Free text; no CHECK is built, because nothing in v2 reads it as a vocabulary (§2.2) |
| Prior expectation, and its date | `.prior_expectation`; the harness ledger line of the dry run (§2.3) | Held; order witnessed by the harness |
| Result counts | `.results_found`, `.results_screened`, `.results_admitted` | Held, typed by the run |
| The result list | `search_execution_artefacts` → `retrieval-log/<session>/manifest.jsonl`; for a web search, the ledger line's `response_sha256` | Held where linked |
| Empty: why | `.absence_class` | Held; meaning fixed at search level (§5.3) |
| Not run: why | `.deferred_reason` | Held (R6, OD-45) |
| Screening | `search_candidates.disposition`, `.why_not_admitted`, `.surfaced_in`, `.surfaced_quote` | Held; reason free text (PLAN F45) |
| Work identity across searches | `search_candidates.locator`; `search_admissions.ref_id` | Admissions keyed; candidates by folded locator (G3) |
| Admission with retrieval proof | `search_admissions`; manifest line; `source_scans.file_sha256` | Held |
| Harm or failure found | `.harm_finding`, `.findings_note` | Held |
| Whether research is done | `.saturation_signal` | Writer flag retired; computed instead (§5) |
| Stopped at a bound | none | Derived, never stored (§5.4) |

### 2.2 The gaps, each by §8's order

- **G1, a prior dated before its run.** Do nothing: fails, because R8's only witness is a transcript no gate reads. Change
  a rule: R8 already says it. **Reuse (chosen):** the run calls `db.py log-search --dry-run` with the query, target, forms
  and prior **before** searching. `--dry-run` exists, runs every refusal, and writes nothing. The PostToolUse hook writes
  that Bash call to `commands.jsonl` with the hook's own `ts` and the full `command` text; the WebSearch call's own line
  follows; after the search the run calls `log-search` for real. **The one added code:** a FAIL rule in
  `scripts/audit/search_log_completeness.py` (registered, advisory): the first WebSearch ledger line matching a row's
  folded `query_text` has no earlier Bash ledger line of the session containing `log-search`, `--dry-run` and that
  folded query. Reads it: the batch gate, the hand-off (C9), the adversarial pass. Book without it: a prior that is a
  rationalisation, so a surprising absence or a confirming find is never questioned. Replaces: v1's `plan-search`, its
  manifest line and `plan_sha256` (withdrawn, C2). No column, no verb, no pending state.
- **G2, a form fired is a form in the query.** One refusal in `log_search`: a `--form-id` whose `alias`, folded by
  `retrieval_log.normalise_quote`, is not a substring of the folded `query_text` is refused. No exemption: an inflected,
  truncated or other-script variant is its own `term_aliases` row if a source attests it, and the run's own wording if
  none does. Reads it: every test in §5 and the `genuine_absence` rule below. Book without it: "no literature" resting on
  a form attached to a query that never used it. Because `--dry-run` runs the refusals, a bad plan fails at plan time.
- **G2a, `genuine_absence` needs an attested fired form.** One refusal in the same block: `--absence-class
  genuine_absence` with no fired form whose `attestation` is `instrument` or `other_source` (`v_attested_term_forms`). No
  new column. Book without it: an empty search on a guessed word classed as a well-formed search.
- **G3, candidate identity.** Do nothing in schema: §5.1 compares `lower(trim(locator))`; a NULL locator counts as new; a
  URL-form duplicate counts twice. Both err toward more searching, never toward false exhaustion (S9).
- **`engine`.** Do nothing. v1's two readers of it as a vocabulary (the proven-index test and *E*) are withdrawn as
  vacuous (C4): `web` holds a live admission in 13 languages (`Q("select count(distinct upper(se.language)) from
  search_executions se join search_admissions sa using(exec_id) where sa.retired_at is null and se.engine = 'web'")`), and
  the column mixes indexes with methods (`Q("select engine, count(*) from search_executions group by 1")` → 25 values,
  among them `retrieval_log.fetch`, `manual`, `multi-index`). A CHECK built with no reader is machinery without a reader
  (§8). [GAP] filed: when a reader needs an index vocabulary (C12's connector witness may), mapping the live values is a
  judged data repair.
- **`saturation_signal`.** Retire the `--saturation-signal` flag in the writer. Leave `v_coverage_jurisdiction` as it is:
  its `saturated` column has no reader in `scripts/`, and recreating a view to drop an unread column is a migration for
  nothing (C18). The column stays because committed data migrations insert it (rule 5's drop order, S6). OD-151's "judged
  and recorded per search log" is met by a rule computed on the search log.

### 2.3 Decision: the witness is the harness ledger, and what it proves

The run writes the manifest and sets its stamps (`retrieval_log.fetch`, `derive`, `record_file` each take `stamp=`), so
line order in it proves only the order of two writes the run chose (C2, conceded). The harness ledger is written by the
PostToolUse hook, stamped by the hook, for every Bash, WebSearch and WebFetch call.

The critic's alternative (write the row first, fill results later) was checked and is not smaller: `amend_search` has no
flag that sets counts or admission edges (`grep -n 'def amend_search' -A6 scripts/db.py`); `log_search` refuses
`results_found = 0` without a class or deferral; and `_SEARCH_RAN` (`grep -n '^_SEARCH_RAN' scripts/db.py`) treats a row
with NULL `deferred_reason` and NULL `absence_class` as a search that ran, so a pending row would read as run in
`cell-status` and every coverage view until a new state, a recreated set of views and a new amend path existed.

What the ledger proves: that a command carrying the prior was issued before the search call whose query it names. What it
does not prove, stated rather than discovered later:

- **A peek.** A run can search a variant query, read the results, then plan and run the logged query. No mechanism here
  or in v1 can see that; the adversarial pass can (two near queries on one topic minutes apart in the ledger).
- **The ledger is a file.** `scratchpad/<session>/commands.jsonl` can be appended to or rewritten by a Bash command.
  Such a command is itself recorded, except that the hook skips any command whose text contains `git commit`, `git push`,
  a read-only git query string (`git status`, `git diff` …) or `session command log`, so an edit carrying one of those
  substrings leaves no line (`grep -n 'GIT_READONLY\|session command log' .claude/hooks/record-command.py`). The threat in
  scope is rationalisation, not fraud; editing a harness file is a deliberate act the adversarial pass reads the committed
  ledger for.
- **Connector searches** leave no line until C12's change lands (§6.1 rank 4). Until then a search that is to count runs
  through `WebSearch`; a connector search is logged, its finds are new, and it does not count toward stopping.
- **Success.** A Bash line proves a command was issued, not that it succeeded (the hook's own comment); issue is enough to
  date a prior.
- **The audit is advisory** (`grep -n -A12 'id: search_log_completeness' governance/check-registry.yaml`), so its FAIL
  stops nothing by itself. It is read by the hand-off (C9) and by the adversarial pass, which treats a row with an
  unwitnessed plan as not counted when it confirms a unit (§5.6).

[ASSUMPTION] Shell quoting in the dry-run command does not defeat the fold; a prior with awkward quoting can fail a true plan (loud, not silent). Settle by a scratch-session test of a non-ASCII query before the pilot.
[CONFIDENCE] High that the ledger is the right witness and that the pending-row route costs more; medium on the fold until that test is run.

---

## 3. Referencing the records to decide what to search next

### 3.1 The derived state, and the list

Facts from the tables, state from one function, order in one verb. Nothing is curated beside what it describes (rule 8).

**No view.** v1's `v_research_units` is withdrawn: a view cannot read `governance/research-contract.yaml`, so its `state`
could never have used the configured run length, and a Python test of a separate function would have been a second home
of the rule (C10). v2 builds **one module function**, `unit_state(conn, term_id, language, jurisdiction, config)`, that
reads the base and research tables and the configuration and returns the facts and the state. Read by: `db.py worklist`
and `cell-status`'s research `owed`. This is smaller than v1 (no schema migration, no rule-4 sweep) and is the critic's
second option in C10. Book without it: coverage by taste, English first, Co-1 last, "exhausted" by assertion.

**Units.** Active parameter terms by in-scope rows (`v_research_scope`). Terms that are not active parameters have no
reader of their state: the thin rule and any "no literature" statement are judged per parameter (C13). Provisions are in
the book ("the grading for sources concerns HOW to provide a hearing loop", OD-137) and are evidence
(`source_value_extractions.provision_term_id`, migration 170), but `specifications` is keyed on `parameter_id` only
(`Q("select name from pragma_table_info('specifications') where name like '%provision%'")` → none), so no determination
for a provision reads a unit's state. [GAP] Provision units join when a provision's determination has a key. Until then
provisions are searched as now, under their slug, and their searches reset nothing and close nothing.

**Membership.** A search belongs to a unit when (a) it fired a form of the unit's term in the unit's language (any
attestation; G2 makes "fired" a fact), and (b) it names the unit's jurisdiction, a sub-national code under it, or **no
jurisdiction**. A jurisdiction-less search, which is what an index search is, is credited to every in-scope unit of its
language; condition J (§5.2) keeps every jurisdiction addressed at least once. The term comes from the form fired, never
from the slug: the slug stays the topic a session logs under ("Slugs guide our searches", 2026-10-09). A search with no
form (a label or handle search) belongs to no unit; its finds still enter the corpus, so a later counted search that
re-finds them finds nothing new.

**Facts the function returns:** `attested_forms_required` and `unfired` (§5.2 V), `seed_forms`, `strata_run`, `counted`,
`run_no_new`, `families_in_run`, `counter_search_in_run`, `pending_candidates`, `standing_deferrals` (derived discharge,
§5.2 P), `names_jurisdiction` (J), `open_gaps` (gaps naming the parameter and this language or jurisdiction, or neither),
and `state`: `no_vocabulary`, `unsearched`, `open`, `saturated`, `stopped_at_cap`.

**Verb `db.py worklist [--parameter N] [--limit K]`** orders units. Keys, first to last:

1. **Open thin or pending gaps first** (the owner's "call for targeted research", PS:9910).
2. **Breadth before depth**: fewest `counted` first, so every in-scope row has its first searches before any is deepened.
   This removes the English lead without ranking any language.
3. **The owner's group** of the jurisdiction (§3.3), as a tie-break only.
4. **`PRIMARY` before `SECONDARY`** (`lang_jur_map.role`).
5. `term_id`, `language`, `jurisdiction`, so the list is the same on every run.

The order is a delegated ordering decision (OD-79; guide §4 row 155: "any finer order within it is an ordering decision
within the grant"), with this reason: v1's group-above-breadth order would offer no Japanese or Korean search until every
P1 and P2 unit closed (`Q("select language, jurisdiction from v_research_scope where language in ('JA','KO','ZH')")`),
against "English is not to be prioritized" (OM-12:1123) and research "performed in all listed jurisdiction languages"
(OM-12:1126). (C9, conceded.)

**The next search within a unit**, in R1's order: the first stratum of `strata_order` not in `strata_run`, with the first
unfired attested form. `strata_order` is one list under R1 in `governance/research-contract.yaml`: `co1`, `sr_meta`,
`standard_eb`, `co2` (R1's "Co-1 / T2 / Co-2", T2 being both `sr_meta` and `standard_eb`, `governance/tier-system.md` §1;
judge: R1), then the other required strata (§5.2 S). Order without a refusal, as OD-150 rules (S3).

### 3.2 Stop and skip

| State | The list does |
|---|---|
| `no_vocabulary` (no attested form of the term for the unit, §5.2 V) | Offers **both**, in R1's order: a seed or label search (on-list; finds count, empties do not, E4) and a vocabulary task (read the jurisdiction's instrument or a source in the language and attest a form, §4.2 routes A, B, E). Missing vocabulary blocks only the claim that the unit is done, never the searching ("There are no blockers.", 2026-12-06) |
| `unsearched`, `open` | Offers the next search |
| `saturated` | Skips; reopens by itself when a new attested form, a new open gap or a new pending candidate appears, because the state is derived |
| `stopped_at_cap` | Skips; returns only when a derived event reopens it or `cap_factor` is raised by a recorded decision; listed in the hand-off as stopped, not exhausted |
| A standing deferral on the unit | Offers its re-run first (OD-45) |
| `scope_status = 'scoped-out'` | Never listed (OD-04); never counted as searched |

### 3.3 The owner's groups

Answered by the record and the owner: the groups are P1 US UK AU CA DE NO SE ISO EU; P2 FR CH NL DK FI BE IE ES IT PT;
P3 JP SG NZ KR CN (`git show a291c6f4^:workplan/workplan-jurisdiction-sweep.md`, lines 29 to 33), and the owner's answer
of 2026-12-15 ("use these, include UN and ISO"; ledger "Owner answer 2026-12-15 (third)"). The ledger's reading there says
order within and between groups is not addressed, so v2 uses the group only as a tie-break (§3.1 key 3), P1 before P2
before P3, and an in-scope jurisdiction in no list (UN, TW: derive `Q("select distinct jurisdiction from v_research_scope")`
against the lists) after P3. That placement is delegated, with this reason: the answer includes UN without placing it,
and a tie-break cannot starve a unit that breadth already ranks.
The home: one column, `base_jurisdictions.research_priority`, CHECK `('P1','P2','P3')`, NULL for a jurisdiction in no
list, written by an existing-pattern verb citing "Owner answer 2026-12-15 (third)" (`db.py` `_owner_approval` needs an
owner entry naming each code). Reads it: `worklist` key 3. Book without it: the owner's stated groups ignored. Smaller
alternative weighed: a list in configuration, rejected because it would copy a fact about a jurisdiction out of the base
table that holds jurisdictions (rule 5).

### 3.4 "A pair not yet searched is not evidence of absence"

1. `unsearched` and `no_vocabulary` never roll up into anything that reads as "nothing found" (S5).
2. A parameter is **exhausted** only when every in-scope unit of it is `saturated`; one `stopped_at_cap`,
   deferred or `no_vocabulary` unit makes it **not exhausted**, and the thin rule and any "no literature" statement wait
   (PS:9989: "Otherwise it is a call to perform more research").
3. A scoped-out row is outside both numerator and denominator.
4. **`saturated` is a stopping state, never a finding.** A unit can saturate on searches that only re-find works first
   admitted under another unit (first edge wins, §5.1). That is right for stopping and must never be read as "no
   literature in this row".
5. **A group's absence is a further condition (L), read only where a thin claim for an unnamed group is about to be
   made.** The owner's rule: thin "if and only if there is no existing literature that can be found which connects the
   unnamed group to the figure" (PS:9896), with "All evidence recorded needs to be understood in context of all people
   ... across all lenses" (PS:9895) and R4's "Cross slug x EVERY lens" for searching. Condition L: the parameter is
   exhausted, and in each in-scope language there is a counted search of the parameter's term carrying that group's lens
   code (family roll-up as `dbcore.lens_families`). The lens code on a search is the run's assertion that the query
   addressed the group, and no form exists to test it against the query, because identity and access-need names by
   language have no home (`base_taxonomy_identity.display_name` is one English cell). So L is **an adversarial subject,
   not a derived test**, until such names are held (§4.2 route D). It is not a unit multiplier (S10), and it is rare: it
   is read only at exhaustion. Today `Q("select count(*) from search_executions where coalesce(identity_code, icf_code,
   needs_code) is not null")` → 5.
6. The measure is printed as its command (`db.py worklist --parameter N` and its state counts), never as a typed
   percentage.

---

## 4. Minting new terms in every direction

### 4.1 The rule that binds every direction

A form becomes a search term **in the language it was read in**, by the chain that exists: `observe-term` (verbatim, with
locator and a quote found in the saved bytes) → `adjudicate-term` at judgment (D-0173) → `add-alias --observation-id` or
`add-term --from-observation`; or, with no admitted source, the base route (`add-alias --alias --language --jurisdiction
--source-url --source-page|--source-clause --attestation`: "base grounds itself", 2026-11-06 seventh). No direction
translates. A concept is "an equivalence class of forms" (2026-11-06 sixth): the class is the `terms` row, its members
are `term_aliases` rows, and a member joins only when a text in its own language uses it. The writer already refuses a
new model seed (OR-17). (S4.)

**`terms.canonical_en` is a label, not a form.** Run-pipeline §1: "`terms.canonical_en` is our English descriptive label,
never a form" (E1). Its words may be searched with as a flagged aid, like a seed ("you obviously can have English words
for these rows", PS:5204): finds count, empties do not. The critic's case of a catalogue-minted label would reopen this,
and none exists (`Q("select count(*) from terms where catalogue is not null")` → 0). An English unit becomes countable
when an English form is attested from an instrument (CSA and ISO first, 2026-11-18) by the base route.

### 4.2 The directions

| | Direction | How, with what exists | What is missing |
|---|---|---|---|
| A | A found source → new terms | `observe-term` on the admitted source, in the source's language; adjudication names an existing term (a new member) or a new one | Nothing. Convention C6: the first form of a term in a language is adjudicated twice, the second time by a different instance |
| B | A term → other languages | **Aligned texts, never translation.** (1) An instrument issued officially in several languages attests each language's form at the same clause (ISO, EU, UN; BE, CA, CH). (2) A source printing its keywords or abstract in two languages attests both. (3) A language-neutral handle (a standard's designation, a clause number, a figure and unit) finds the other-language text; the form is then read from it. (4) Seeds stay flagged aids (E4) | A handle-only search fires no form; it is logged and never counts toward stopping |
| C | A parameter → terms | `base_parameters.term_id` is the class; `term_relations` kinds `element has parameter` and `element has provision` reach siblings | `Q("select count(*) from term_relations")` → 0: empty until relations are recorded |
| D | A gap or a group → terms | A gap's `parameter_id` gives the class; its lens columns give the group. A group's words in a language come from that language's disability organisations' own texts (route A on a Co-1 or T2 source) and, for ICF, WHO's official language editions | No home for identity and access-need names by language. Holding them is a schema choice within the grant (OD-79) and mapping a word to a group is "reasoned Opus judgment" (PS:9778); it is not the owner's question unless it adds or merges groups. Until built, condition L stays an adversarial subject (§3.4) |
| E | A jurisdiction's standards vocabulary → terms | The definitions clause of the instrument, base route with `--attestation instrument`; `mint-term-from-catalogue`; `research_code_leads` queues the instruments (`Q("select status, count(*) from research_code_leads group by 1")` → REFERENCE-ONLY 97, RETRIEVED 5) | Nothing in code; most instruments are not yet retrieved. The entry that does not depend on earlier finds |

[GAP] Identity and access-need vocabulary per language has no home; route D for a group is a base task before it is a search.
[UNVERIFIED] Which ISO, EU and UN instruments on `research_code_leads` are retrievable in each official language through this environment's proxy.

### 4.3 Implications

- **Growth.** Each new parameter adds one unit per in-scope row. Each new attested form reopens only the units it is
  required for (§5.2 V): its own jurisdiction's, or every unit of its language when it carries no jurisdiction.
- **Forms are per jurisdiction, not per language** (C15). `v_attested_term_forms` carries `jurisdiction` (`Q("select
  count(*), sum(jurisdiction is not null) from v_attested_term_forms")` → 17, 16). V requires the forms whose
  jurisdiction is the unit's (or a sub-national code under it) or NULL. A form of the same language attested elsewhere may
  be fired and the search counts; it is not required and reopens nothing outside its jurisdiction. Scripts need no rule:
  the jurisdiction on a form tells a TW form from a CN one, and G2 compares characters as written.
- **Vocabulary saturation** is reported, not gated: an unfired required form already blocks `saturated`.
- **Duplicate concepts.** `add-term` refuses a near match; there is no merge verb (T-129). Two terms for one concept carry
  their own units: wasted searches, nothing falsified. One form for two concepts is two `term_aliases` rows; a search
  counts for the term whose `form_id` it named.
- **The lens** enters a search through `search_executions`' three lens columns and a gap's; it does not multiply units
  (S10). Where it decides a claim, condition L applies (§3.4).
- **The glossary's words.** A source's phrase may collide with a project word ("axis", "population"); it is recorded as
  written; `v_term_names` decides what a page shows. The glossary does not change.
- **Who adjudicates, and what the owner sees.** Judgment, per D-0173, with the source in hand; a model at the Opus-class
  floor for identity, need and ICF mapping. The owner's check is the data pull request he reads (OR-17: "bulk, with me
  reading the PR"), so the hand-off lists every new term and form with its language, locator and adjudication. Each
  non-English form is shown beside an English rendering that went through `translations` (`request-translation`,
  `record-translation`, `review-translation`) pointed at `term_aliases.alias`, and **only a reviewed rendering** is
  listed, with who translated, who reviewed and when (`CLAUDE.md` three things (2); OD-30: reviewed by an Opus-class
  instance other than the translator). `dbcore.read_cell` accepts any text cell of a table with a single-column primary
  key, and `term_aliases.form_id` is one (`grep -n 'def read_cell' -A8 scripts/dbcore.py`). The rendering is for his
  reading and is never vocabulary. (C16.)
  [UNVERIFIED] Read, not run: no `translations` row yet points at `term_aliases` (`Q("select source_table, count(*) from translations group by 1")`).

### 4.4 Risks

| Risk | Mechanism | Guard, by §8's order |
|---|---|---|
| Concept drift | A loose NAMES-EXISTING adds a form naming a neighbouring concept; later searches follow it | Convention C6; equivalence "judged per occurrence" (2026-11-06 sixth, 5). No code |
| Vocabulary explosion | Every qualifier times every noun | `v_attested_term_forms` excludes NARROWER and BROADER; the cap bounds a unit; a `product_name` form is recorded and not offered (a rule in `worklist` reading `usage_type`) |
| Circular mining | Forms learned from the sources those forms found; saturation inside one citation cluster | "New" keyed on the work; citation-mining searches never count; route E is a second entry; condition A's counter-search by another instance. v1's "distinct engines" guard is withdrawn as vacuous (§2.2); index diversity is an adversarial subject (§5.6) |
| English by the back door | A form attested only in an English text about another country | A form's `language` is the language of the text it was read in |

---

## 5. A saturation methodology

The owner's rule: research ends when it "stops finding anything new" (answer 4, PS:9775), "in all
languages/jurisdictions" (PS:9989). The guide (§4, OD-151) makes a computed rule "a mechanism choice, delegable". This is
that choice.

### 5.1 What "new" means

A counted search **found something new** when either holds:

1. it has an admission edge to a work the corpus did not hold before it (`search_admissions.ref_id`, following
   `superseded_by_ref_id`; first edge by `exec_id` wins); or
2. it staged a candidate whose disposition is `PENDING-VERIFICATION`, `ADMITTED` or `EXHAUSTED` and whose
   `lower(trim(locator))` no earlier candidate or source holds; a NULL locator counts as new.

`OUT-OF-SCOPE`, `REHOME` and `MISCELLANEOUS` reset nothing: by R7's own meanings they are off-topic for the search that
surfaced them, so a broad query in a language rich in unrelated literature does not starve the unit (C14). That reuses a
judgment R7 already requires and adds none. Gaming by disposition stays possible and is an adversarial subject (§5.6).
(`Q("select disposition, count(*) from search_candidates group by 1")`.)

A result is judged new or not only once it is staged or admitted, so a counted search accounts for every result it
SCREENED (read), never for the engine's total hit count: an honest PubMed search records 3008 found and 25 screened, and
its 25 rows are what "nothing new" is judged on (§5.2, as built 2026-12-15).

A new figure, jurisdiction's value or term is found by reading, not searching; each feeds back as a derived reopening
(a new attested form; a new thin or pending gap), not as a second definition. A source repeating a known value is still
a new work: the page shows minimum, mode, median and maximum (OD-63).

### 5.2 Which searches count, and the stopping rule

A search **counts** toward a unit only if all hold; each reads an existing column:

| Test | Reads | Keeps out |
|---|---|---|
| It ran | `deferred_reason is null` | A blocked or reset request (OD-45) |
| Not a failed query | `absence_class` not `query_shape_failure`, not `wrong_index` | R14's failures |
| Logged as it happened | `backfill = 0` | Reconstruction |
| Fired an attested form of the term, required for the unit or of its language | `search_execution_forms` → `v_attested_term_forms`, with G2's refusal behind it | Seed, label and handle searches |
| Not a citation-mining search | `mined_ref_id is null` | The citation cluster |
| On the work list | `origin` is `planned` or `adversarial-pass` | Incidental lookups, lead-index and owner-supplied rows |
| Its own result list is saved, whatever it found | a `search_execution_artefacts` path under `retrieval-log/<the search's session>/` (where `retrieval_log.fetch` writes a session's pages and manifest lines), linked to no search of another session and to no search of a differently folded query | An empty no one can show was run; one old page linked to seven searches |
| Every result it screened is accounted for | `results_screened` is at least 1 when `results_found` > 0 (0 when it is 0) and at most `results_found`; its `search_candidates` rows plus `search_admissions` edges number at least `results_screened` | A result read and never staged, read as "nothing new" |
| A counter-search meets condition A | `_counter_search_faults` (below) | A forged or borrowed second hand |

Withdrawn from v1: "fully screened" (`results_screened = results_found` reads the engine's total, which an honest run
never reads to the end, C3); "the index is proven" and *E* (vacuous, C4); `plan_sha256` (C2). The plan is witnessed by the
ledger audit (§2.3), which the function does not read: an unplanned search is counted, and the audit and the
adversarial pass hold it. A search that does not count is neither a "no" nor a break in the run; if it finds something
new, the find resets the run all the same. The [GAP] of v2 (how the function knows a counted empty was run) is settled
on the saved result list above, for every search, not only an empty one.

**The stopping rule.** A unit is `saturated` when all hold:

- **V** every required attested form of the term (§4.3) has been fired in a counted search of the unit, and at least one
  exists;
- **S** each stratum in `required_strata` has a counted search of the unit;
- **J** at least one counted search names the unit's jurisdiction (or a sub-national code under it);
- **R** the last *N* counted searches found nothing new and fall in at least *F* distinct **query families**; a family
  is derived, not typed: (`target_evidence_type`, the set of `form_id` fired);
- **A** at least one of those *N* is a counter-search by a second hand that also found nothing new (T13: "whatever opus
  produces will need to have an antagonist audit"). One rule, `db.py _counter_search_faults`, read by `log-search` and
  `amend-search --set-origin adversarial-pass` (which refuse a search that fails it) and by `unit_state` (which credits
  none): the search has `origin = 'adversarial-pass'` and an `origin_pass_id` whose pass attacked this search's own
  session; whose reviewer models are none of its author models; whose reviewer transcript is a harness subagent
  transcript listed in its harness `index.json` (what `scripts/preserve_transcripts.py` writes) and backs no other pass
  (`record-adversarial-pass` refuses a reused one); which was recorded in a later minute than every search the session
  logged before the counter-search, and no later than the counter-search; the counter-search carries its own saved
  result list, and its folded query is none of the run's;
- **P** no candidate of the unit is `PENDING-VERIFICATION`, and no deferral of the unit stands. A deferred search
  **stands** unless a later counted search of the same unit and the same `target_evidence_type` exists. That discharge is
  derived in the function: `v_deferred_acts` lists every deferred search forever ("Not derivable today", its own
  comment), so v1's "no deferral stands" would have blocked a unit for good after one rate-limited request.

**Configuration, not constants** (S7). One block in `governance/research-contract.yaml`, read by the function:

| Key | Proposed | Why, and who judged it |
|---|---|---|
| `run_length` (*N*) | 3 | Borrowed from qualitative saturation: according to PubMed, Francis et al. (2010) propose an initial sample and a stopping criterion and demonstrate them with 10 and 3 ([DOI](https://doi.org/10.1080/08870440903194015)); Guest, Namey and Chen (2020) define base size, run length and a new-information threshold ([DOI](https://doi.org/10.1371/journal.pone.0232076)). V, S and J play the part of the base size. Judge: this delegation |
| `min_families` (*F*) | 2 | Three repeats of one query are one observation. Lowered from v1's 3 because condition A's counter-search carries no target stratum (`log_search` refuses a target with any origin but `planned`), so it forms its own family |
| `required_strata` | `co1`, `sr_meta`, `standard_eb`, `co2`, `clinical`, `code` | R1's four first (judge: R1, `governance/research-contract.yaml`; T2 is `sr_meta` and `standard_eb`, tier-system §1); then `clinical` (T1, co-primary with Co-1) and `code` (a code value alone grounds a `stated` specification, OD-96 answered 2026-12-14). Judge for the last two: this reconciliation, under delegation. `national_fw` and `grey` are searched where they apply and not required: requiring every value of the CHECK (Fable's answer to C5) makes an inapplicable stratum (`national_fw` for ISO, EU, UN) block saturation for good, because only a deferral can record it and P forbids a standing deferral |
| `cap_factor` | 2 | §5.4 |

**The limit, stated plainly.** A saturated state is a claim recorded for the reviewer: the tooling stops accidents and
shortcuts, not a deliberately forged record. A run controls its own inputs: it can write a transcript and an index line,
fetch a page under its own session, and log a search as a counter-search, and a forged record can meet every clause
above. The clauses raise the cost of a forgery (a borrowed pass, a hand-written transcript, a search relabelled after
the fact, a reused page, a claimed zero) and leave it visible; they do not prevent one. The control is the supervised
pull request (§6.2 C7: the owner reads and merges each research pull request).

**Research gaps.** A thin or pending gap (`gaps.category` `EG`) on the unit's parameter, in its language and
jurisdiction or naming neither, reopens a saturated or capped unit until a counted search of the unit is logged with that
gap's `--gap-id`. `log-search` takes a gap id only while the gap is open and only for a search whose subject agrees with
the gap's, so the search follows the gap by construction and no minute-resolution timestamp is compared; a search that
merely names the gap's jurisdiction does not address it. No gap column names a stratum today; when one does, the search
must target it.

[ASSUMPTION] Every in-scope jurisdiction issues something a `code` search can seek (ISO and EU their standards and directives; UN its instruments). Where not, that unit stops at the cap and reads "not exhausted", which errs toward more research.
[ASSUMPTION] A run of searches with no new work is a fair analogue of a run of interviews with no new theme. Only the two abstracts were read; neither paper is about literature searching.
[CONFIDENCE] Medium on *N* and *F* until the pilot's first units are read; high that they belong in configuration.

**What it costs.** At least `(required forms + 6 strata + 1 counter-search)` counted searches per unit before *N* can be
met, less what jurisdiction-less index searches share across the units of a language. The whole is bounded by the units:
`Q("select count(*) from base_parameters p join v_research_scope v where p.status = 'active'")` → 966, against
`Q("select count(*) from search_executions")` → 345 today. The counter-search load (Fable's fourth new defect) is one
search per unit that reaches the end of its run: at most one per unit, and per run at most the run's unit budget (C1).

### 5.3 Query-shape failure, wrong index, and empties

**`genuine_absence` is a fact about one search**: a well-formed query, fired with an attested form it contains (G2,
G2a), that returned nothing. It is not "no literature". "No literature" is a derived conclusion about a parameter at
exhaustion (§3.4, 2) or about a group under condition L (§3.4, 5), and it lives in no cell. The name is kept: a rename is a
schema migration and a sweep (`git grep -l genuine_absence -- scripts ':!scripts/migrations'`) for a word no page shows,
and the code already reads it at search level (`_SEARCH_RAN` counts a NULL class as `genuine_absence`). The prose that
reads it otherwise is OD-138's delegated decision (1), "only `genuine_absence` records that there is no literature" (ledger,
OD-138): to be read at search scope. [GAP] that sentence wants a correction in the ledger; this file does not edit it.

An empty that passes §5.2's tests counts exactly as a found-nothing-new search. An empty that fails any is kept (R8),
visible, and counts for nothing. Wrong-index protection is no longer derived from the log (C4); it rests on G2, the
witnessed-empty test, condition A, and the adversarial reading of a unit's final run.

### 5.4 Bounds

The cap is derived so it can never sit below what the rule needs: `cap = (required forms + len(required_strata) + N + 1)
× cap_factor`. `stopped_at_cap` is derived from the unit's distinct attempts against the cap: a distinct (stratum,
forms fired, folded query) of a counted search, or for a unit with no attested vocabulary of an on-list seed search.
An attempt fires at least one form: a label search, and every pre-design search that recorded no form, never caps a unit
(the work list had skipped TERM-001 "ramp gradient" in all ten English jurisdictions on such searches); **no row is written** (C8:
v1's prose prefix in `deferred_reason` was a joined cell, misused R6's "DELIBERATELY NOT SEARCHED", and looped because a
standing deferral is offered first). The next run skips a capped unit; it returns when a derived event reopens it (a new
required form, a new open gap) or `cap_factor` is raised by a recorded decision. The hand-off lists capped units from
`worklist`. A run also has a unit budget, given as an argument (C1), never held in logic.

### 5.5 How the methodology is itself checked

- **A test that can go red, against the thing that runs:** `scripts/tests/test_saturation.py` builds fixture rows in a
  scratch database through `db.py` (as `scripts/tests/test_search_log_completeness.py` does) and calls `unit_state` on
  them. Cases that must fail if the rule is weakened: three no-new searches of one family are not saturated; a
  `query_shape_failure` among them neither counts nor resets; a seed-only empty does not count; a form id whose alias is
  not in the query is refused (G2); one work found in two languages is new once; a `REHOME` candidate resets nothing; a
  new required form reopens a saturated unit, and a form of another jurisdiction does not; a pending candidate blocks; a
  deferral blocks until a later counted search of its stratum; a unit with no counter-search is not saturated; a unit
  served only by jurisdiction-less searches is not saturated (J); the cap yields `stopped_at_cap`, never `saturated`.
- **No fixture of the 13 historical rows and no replay** (C10): no historical search recorded a form, so none is counted
  and no unit exists to replay. **The pilot's first units are the only calibration**, and the adversarial pass reads them.
- **The adversarial pass** reads, for every unit a run moved to `saturated`, its final run (§5.6), and every
  `genuine_absence` in that run. Its subject is bounded by the units moved, not by the number of empties (C11).

[GAP] No calibration data exists for V, S, J, R, A or P.

### 5.6 What is typed by the run, and what checks it

| Condition | Reads | Typed by | Tied to |
|---|---|---|---|
| V, membership, "counted" | `search_execution_forms` | the run | `query_text` by G2's refusal |
| S | `target_evidence_type` | the run | nothing mechanical; adversarial subject |
| J | `jurisdiction` | the run | nothing mechanical; adversarial subject |
| R, an empty | `results_found = 0`, `absence_class` | the run | a result list saved by the search's own session (§5.2); nothing compares its bytes with the claimed zero: adversarial subject |
| R, nothing new | staged candidates, `disposition` | the run | `provenance_artefact_audit` checks a staged candidate against the bytes; nothing checks an unstaged result: adversarial subject |
| A | `origin`, `origin_pass_id` → `adversarial_passes` | the writer of the pass | a listed harness transcript, the pass's order, and the reviewer's own saved page (§5.2 A); a forged record is the supervised pull request's to catch |
| P | `disposition`, `deferred_reason` | the run | adversarial subject: every `OUT-OF-SCOPE`, `REHOME` and `MISCELLANEOUS` in a unit's final run |
| L (group absence) | lens columns | the run | adversarial subject until group names by language are held |
| the plan | prior, query | the run | the harness ledger (§2.3) |
| index diversity | `engine` | the run | adversarial subject (§2.2) |

v1's "the routine types nothing" is withdrawn. What stays typed is named here and read by a second hand.

---

## 6. What an autonomous routine must be given

### 6.1 Tooling, in rule 10's order (each a tooling-only pull request, merged before any research rows)

| Rank | Change | Reads it | Wrong thing in the book without it | Replaces or deletes |
|---|---|---|---|---|
| 1 | `log_search`: G2 (fired form must be in the query) and G2a (`genuine_absence` needs an attested fired form); stop accepting `--saturation-signal` | every test in §5; the batch gate R14 | "No literature" on a form the query never used, or on a typed signal | the writer flag; no view is recreated |
| 2 | `unit_state` (one function); `db.py worklist`; the configuration block and `strata_order` in `governance/research-contract.yaml`; `test_saturation.py`; `cell-status` research `owed` reads the function | the routine, `cell-status`, run-pipeline §2 | Coverage by taste; English first; Co-1 last; "exhausted" by assertion | nothing yet: `v_coverage_priority` stays while its readers do (`git grep -n v_coverage_priority -- scripts .claude skills`: `db.py coverage`, three test files, run-pipeline); delete it once `worklist` replaces `coverage`'s unsearched list and the sweep (rule 4, C19) is done |
| 3 | One FAIL rule in `search_log_completeness.py`: no dry-run line before the search's first ledger line; its test | the batch gate, the hand-off, the adversarial pass | A prior written after the fact | R8's "the transcript is the only witness" |
| 4 | Connector witness: `record-command.py`'s `web_record` and `WEB_TOOLS`, the PostToolUse matcher, the audit's `tool == "WebSearch"` reader and its query-field name, and their tests | `search_log_completeness.py` | A connector search that never ran, logged as run | nothing. Until it lands, connector searches do not count toward stopping (C12) |
| 5 | `base_jurisdictions.research_priority`, written citing "Owner answer 2026-12-15 (third)" | `worklist` key 3 | The owner's groups ignored | the history-only sweep file as the only record |

Measure each (one line): `git diff --shortstat origin/main -- scripts schemas .github skills ':!scripts/migrations'`.
Not built: a refusal of a `clinical` search before R1's strata (OD-150); a candidate identity table (G3); an
exclusion-reason vocabulary (F45); a slug-to-term table; a stored saturation state; a view of units; a CHECK on `engine`;
a lens multiplier on units (S10).

### 6.2 Conventions for a supervised pilot (no code)

| | Convention |
|---|---|
| C1 | **One parameter, named by `worklist`**, and a unit budget, per run. Research, evidence admission and term observation only; adjudications may be DEFERRED (R16 counts that). No determination, no lens mapping, no synthesis text |
| C2 | Only units `worklist` offers, seed and label searches for `no_vocabulary` units included. An off-list search is `--origin incidental` and counted in the hand-off |
| C3 | Every search: `log-search --dry-run` with the prior first; a counted search through `WebSearch` (or an index API fetched by `retrieval_log.fetch` in a Bash call); its `--form-id`s, each occurring in the query; its result list saved as an artefact |
| C4 | No bibliographic field without a payload in hand; a DOI-less or corporate-author source is listed in the hand-off for the adversarial pass |
| C5 | Admission on a `full` or `partial` reading only; an abstract-only find stays `PENDING-VERIFICATION`, which keeps its unit open |
| C6 | The first form of a term in a language is adjudicated twice, the second time by a different instance |
| C7 | **One research pull request open at a time.** The run's first act checks for an unmerged one and stops if it exists |
| C8 | Start as any session does: `ensure-deps.sh`, `/session-open`, scratch copy, the batch gate, `/adversarial` by a fresh instance, `/batch-done`, then the pull request, opened last and unsubscribed at once (rule 9) |
| C9 | The hand-off reports by stage, table and row (2026-09-28) and lists: units moved to `saturated`, each with its final run; units `stopped_at_cap`; every `genuine_absence`; every audit FAIL line of rank 3; every new term and form with its **reviewed** English rendering; every off-list search; every hand fix |
| C10 | Before a unit closes, the counter-search of condition A is run by a different instance, plan first, logged `--origin adversarial-pass` with its pass id |
| C21 | **Order.** In each run, before any admission (a candidate carried from an earlier run included), fire the unit's R1 strata not yet searched, each planned first with `log-search --dry-run`. The query is written literally, the same string, in the dry-run and in the command that fires it (no file or variable); `query_text` holds only the query or URL fired, and notes go in `--findings-note`. A prior is written before any call that prints a count for that search, a cited-by lookup included |
| C22 | **Reading.** Derive text only with `full_text.py`. A scan's `text_scope` and notes describe that derived text and what was read of it; "searched for" lists the strings searched; a page in a note is copied from the derived text's page marker; a figure read is said, and so is one not read |
| C23 | **Mining.** Log a citation pass with `--mined-ref-id` and `--mining-direction`. `log-mining --backward` only after every entry of the reference list is read |
| C24 | **Review.** One critic per batch, on its committed state; its sustained findings are repaired by verb, a second adjudication or a logged spot repair, or disputed with a reason, in the same batch; the repair is not reviewed again; the next batch's critic takes the previous batch's repair migrations into its subject (`.claude/commands/adversarial.md`) |

C21 to C24 are numbered past the reconciliation log's C1 to C20 so that no number has two meanings.

Supervision in the pilot means the owner merges each pull request before the next run starts (C7). Nothing else waits
on him. (S8.)

### 6.3 Questions that are the owner's

Looked up first in `governance/owner-rulings-guide.md`. OD-160 is answered (§3.3). None of the six points left in
dispute between designer and critic is the owner's: each is a mechanism, method or ordering choice within the grant
(OD-79), decided in the reconciliation log below. One question stands, carried from v1 with its number and reframed (C20):

- **OD-161. Do you want research runs to start on a schedule, or only when you start one?** Rule 9 concerns watching pull
  requests, not scheduling, and you can start a scheduled task yourself; the deny list in `.claude/settings.json` that
  would stop an agent scheduling one names a tool spelled differently from the live one, so it may not bind. **In the
  book:** on a schedule, evidence would arrive in pull requests you did not ask for one by one, and your reading of each
  (C7) would be the only checkpoint before it can ground a value. If you start runs by hand, nothing else here changes.

Next free number if another arises: `grep -rhoE 'OD-[0-9]+' references/project-standards.md workplan governance | sed
's/OD-//' | sort -n | tail -1`, plus one (read 163 on 2026-12-15, so 164; none is used here).

Decided under delegation, for vetting, not asked: the unit; membership and jurisdiction-less crediting; "new"; *N*, *F*,
the required strata, `cap_factor`; conditions J, A, L; what makes a parameter not exhausted; the ledger as the plan's
witness; R1 as order, no refusal; breadth above the owner's groups; UN and TW after P3.

[NULL] No finding on render: no renderer exists, so whether empty and capped searches reach a page (OD-152's display half) was not examined.
[NULL] No finding on citation-mining depth (R2) or on `gap_mining`'s JSON columns; the table is empty.
[CONFIDENCE] High on §1 (each row a command run or a symbol read). Medium on §§2 to 5 (designed against the schema and code, nothing built or run). Lower on §4.2 route B, which depends on what can be retrieved in each language.

---

## Reconciliation log

Verdict is the reconciler's; "where" names the v2 section.

| Item | Fable | Reconciled | Where in v2, and the deciding evidence |
|---|---|---|---|
| C1 fired form unchecked | concede | **Conceded** | §2.2 G2: substring refusal, no exemption; §6.1 rank 1 |
| C2 plan by manifest order | concede; disagreed on mechanism | **Amended: Fable's dry-run route** | §2.2 G1, §2.3. Checked: no amend flag sets counts (`amend_search`); `_SEARCH_RAN` reads a pending row as run; `--dry-run` exists and runs every refusal; the hook stamps Bash lines itself. Residues named: a peek by variant query; the ledger file is writable and the hook skips commands carrying git-query or `session command log` substrings; the audit is advisory |
| C3 typed inputs | concede, added A | **Conceded; A kept, priced** | §5.2 A, §5.6; "types nothing" withdrawn; "fully screened" dropped |
| C4 engine tests vacuous | concede; CHECK "after pilot" | **Conceded; CHECK neither now nor after the pilot** | §2.2: with *E* and proven-index withdrawn nothing reads `engine` as a vocabulary, so a CHECK has no reader (§8); filed as a gap for when one exists |
| C5 T2 half dropped | concede; all CHECK values | **Amended** | §5.2 `required_strata` = R1's four + `clinical` + `code`, judges named. Requiring every CHECK value conflicts with P: an inapplicable stratum can only be recorded as a deferral, which blocks saturation for good |
| C6 group absence | amend (typed) | **Amended as Fable says** | §3.4 (5) condition L, read only at a thin claim, an adversarial subject until group names by language are held; §4.2 D. The home of such names is a schema choice within the grant, not the owner's |
| C7 vocabulary blocks | amend; label not form | **Amended as Fable says** | §3.2 `no_vocabulary` offers seed or label search and vocabulary task; §4.1: `canonical_en` is a label (run-pipeline §1, E1); §1 step 3 restated with 111 of 966 |
| C8 cap as prose prefix | concede | **Conceded** | §5.4: derived cap, no row |
| C9 group above breadth | concede | **Conceded** | §3.1 keys; §3.3 UN, TW after P3 |
| C10 test, fixture, replay | concede (+ view cannot read YAML) | **Conceded; no view at all** | §3.1 one function; §5.5 test on a scratch database; no fixture, no replay |
| C11 `genuine_absence` | amend; keep name | **Amended; name kept** | §5.3: search-level meaning; "no literature" derived, in no cell; OD-138 (1) read at search scope, ledger correction filed as a gap; code already reads the value at search level |
| C12 rank 4 cost | concede | **Conceded** | §6.1 rank 4 restated; §2.3 connector searches do not count |
| C13 non-parameter units | amend (provisions) | **Amended** | §3.1: parameters only; provisions named as waiting on a reader (`specifications` has no provision key) |
| C14 "new" | amend | **Amended; `EXHAUSTED` added** | §5.1: `PENDING-VERIFICATION`, `ADMITTED`, `EXHAUSTED` reset; an unretrievable relevant work is still a find |
| C15 forms by jurisdiction | concede | **Conceded** | §4.3, §5.2 V |
| C16 rendering reviewer | concede | **Conceded** | §4.3: `translations`, reviewed only |
| C17 OD-160 | concede | **Conceded** | §3.3 from the answer; §6.3 derivation stated with its result |
| C18 `saturation_signal` | concede | **Conceded** | §2.2, §6.1 rank 1: writer flag only |
| C19 sweep | concede; weigh keeping view | **Conceded; view kept** | §6.1 rank 2: `v_coverage_priority` kept until `worklist` replaces its reader, then swept |
| C20 slips | concede | **Conceded** | §1 step 3 (`terms_used`), step 11 (deny list), connector row; §6.3 OD-161 reframed |
| New 1: jurisdiction-less searches | lean: every row of the language | **Adopted, with condition J** | §3.1 membership; §5.2 J, so no jurisdiction closes on index searches alone |
| New 2: view cannot compute state | found | **Adopted** | §3.1: no view |
| New 3: re-finds saturate | found | **Adopted** | §3.4 (4) |
| New 4: condition A unpriced | found | **Priced, kept** | §5.2 "What it costs": at most one per unit, bounded per run by the unit budget; T13 requires the second hand |
| New 5 (reconciler): standing deferrals never discharge | — | **Fixed** | §5.2 P: discharge derived from a later counted search of the same stratum |
| New 6 (reconciler): a counter-search cannot carry a stratum | — | **Fixed** | §5.2 *F* = 2; `log_search` refuses a target with origin other than `planned` |
| New 7 (reconciler): the ledger can be edited unseen | — | **Named** | §2.3 |
| S1 to S10 | — | **Kept** | S1 §1 figures; S2 §1 step 9; S3 §3.1; S4 §4.1; S5 §3.4; S6 §2.2; S7 §5.2; S8 §6.2; S9 §2.2 G3; S10 §6.1 "Not built" |

## What remains open

- **OD-161** (owner): scheduled runs or hand-started runs (§6.3).
- [GAP] The witnessed-empty test: artefact only, or the ledger match (§5.2).
- [GAP] Fold of a quoted non-ASCII query in the dry-run line, to be tested on a scratch session (§2.3).
- [GAP] Identity and access-need names by language: their home and attestation (§4.2 D); until then condition L is read by a second hand.
- [GAP] Provision units wait on a determination key for provisions (§3.1).
- [GAP] OD-138 (1)'s sentence, to be read and corrected at search scope in the ledger (§5.3).
- [GAP] An index vocabulary for `engine`, when a reader needs one (§2.2).
- [UNVERIFIED] Whether the harness's deny list matches tool names case-insensitively (§1 step 11).
- [UNVERIFIED] Whether `review-translation` accepts a `term_aliases.alias` row in practice (§4.3).
- [ASSUMPTION] Every in-scope jurisdiction issues something a `code` search can seek (§5.2).
- Calibration of *N*, *F* and `cap_factor`: the pilot's first units (§5.5).
