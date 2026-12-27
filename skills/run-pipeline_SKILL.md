---
name: run-pipeline
description: >
  Run the Accessible Built Environments pipeline end to end for a topic: research across languages and
  jurisdictions, evidence admission, judgment, synthesis, specification, render, then an adversarial audit
  of accuracy, logic and sequence. Variant `from-evidence` starts at evidence (sources already held, in
  hand or named by ref_id) and skips discovery searching only. ALWAYS use when asked to "run the pipeline",
  "research <slug> end to end", "process these sources through to specifications", "evidence and beyond", or
  "from evidence onward". Not for single-stage work: use the stage's own skill or `db.py` verb.
---
**Invocation.** `/run-pipeline <slug-or-topic>` runs everything. `/run-pipeline from-evidence <ref_ids | file | DOI list>`
starts at stage 3. A stage is finished when its verification passes, not when its rows are written. Re-entry is
normal (a new lead goes back to research, a new concept to base); record why, at the moment of return, in the
session record `sessions/<STEM>.md` (with `attestations/sessions_<STEM>.json`, validated against
`schemas/attestation.schema.json`, CLAUDE.md rule 2), and commit both at the next natural break (rule 6). The
returns the contract has ruled, each with the row that carries it, are the `re_entry:` lists of
`governance/pipeline-contract.yaml` (read the list of the stage you are returning to); no other return has a marker in
the database, so the record and `scratchpad/<STEM>/commands.jsonl` are its trace. `session-consolidator` is a prior-version procedure and is not
run. Derive every figure; paste no counts.

| Variant | Starts at | Skips |
|---|---|---|
| `full` (default) | stage 1 | nothing |
| `from-evidence` | stage 3 | discovery searching only; every later gate still applies |

**Where a cell stands:** a run started mid-pipeline reads `python3 scripts/db.py cell-status --parameter-id <id> [--identity|--icf|--needs <code>] [--jurisdiction <code>] [--language <L>]` first (read-only): per stage, row ids held, examined and found empty, never examined and owed (a search that found results and admitted none is held as screened; one whose query failed, `query_shape_failure` or `wrong_index`, is owed, and so is its pair; judgment's owed lists the cell's figures whose `claim_text` is due an English translation), so work already done is not repeated and work owed is not skipped.

**Open once:** `/session-open` first (it sets `scratchpad/CURRENT` before the first Bash call), then
`bash .claude/hooks/ensure-deps.sh`, then `/orient`. Work on a scratch DB (CLAUDE.md §4): `cp data/guidebook.db $S/guidebook.db`
and `GUIDEBOOK_DB_PATH=$S/guidebook.db` inline on every call. `--session` takes the bare stem, the content of
`scratchpad/CURRENT` (the writer strips a trailing `.md`). Research batches are serial: copy the scratch from the current `main`, not from an older base. `emit_batch_sql.py` refuses a scratch that
lacks rows the canonical DB holds, but it does NOT see a value `main` has since corrected, and it emits an UPDATE that reverts it; a batch captured from an
older base is regenerated from the new `main`, never emitted as it stands. This file orders the work; the research contract
(`governance/research-contract.yaml`, rule ids `R1`…`R17`, rendered by the SessionStart hook), CLAUDE.md §2 and
`governance/pipeline-contract.yaml` are the law. **`python3 scripts/db.py <verb> --help` is the one home of a verb's
flags and vocabularies** (rule 8: every `choices=` is read from the column's own CHECK); this file names only the flags
that carry a rule. If a verb or field you need does not exist, file the problem (`issues.jsonl`) and go on. A cell no verb
can write is fixed by hand only as `.claude/commands/research-run.md` step 6 allows (OD-123, OD-129): logged, on the
scratch copy, never a way past a refusal that was right. If two rulings conflict, stop, name both and ask; the later live
owner statement wins (rule 0), recorded in the ledger.

**Posture (DR-2026-07-21; owner 2026-10-30: "simply PRESENTING information without claiming correctness").** The
guidebook is a thinking tool, not an authority. Describe and attribute; show derivation, strength and disagreement;
never call a value correct, safe or adequate.

**Scope (OR-8, OR-12a, ledger 2026-10-30).** Exhaustion is per parameter, per bucket member (a jurisdiction **with its
associated language**, a `lang_jur_map` row). Read it per parameter from `v_coverage_parameter_via_admission` (one row per active
parameter and owed pair: `searches_ran_in_pair` says whether anything was searched there, `searches_reaching_parameter` and
`sources_admitted` say what reached THIS parameter through a published, unsuperseded figure; a row with `searches_ran_in_pair` above 0
and the rest 0 is searched and found nothing, not unsearched; `jurisdiction_registered` 0 is a pair no search can be logged in). In scope: P1+P2+P3 (ledger 2026-10-30 item 7; list in
`workplan/2026-10-30-ramp-spec-pages/HANDOFF.md` §3); Arabic, Bengali, Hindi and Swahili are scoped out for now (a pair's scope is recorded by `set-pair-scope --approval-ref '<ledger heading>'`, which checks the owner's entry and stores its heading in `lang_jur_map.scope_approval_ref`; a pair scoped before migration 173 holds NULL there, and an unrecorded pair is owed). What
is owed has one home, the view `v_research_scope`: every `lang_jur_map` row not recorded `scoped-out` in `scope_status`
(column added by migration 122; the view by migration 123); a NULL is owed, so an unrecorded scope never shrinks the requirement, and the fill of the column is a
data PR. `db.py coverage --slug` reads it and reports slug_status and merged_into, pairs_required, pairs_searched, pairs_unsearched (the
`[language, jurisdiction]` pairs still owed), searches_outside_scope (logged searches whose pair is not owed) and
jurisdictions_unreachable (owed rows `base_jurisdictions` does not hold: a search there cannot be logged, so
they stay unsearched). `complete` is false while anything owed is unsearched or refused by the declared vocabulary,
and false over an empty requirement (open owner question 5 of the 2026-11-06 round-3 adjudication,
`workplan/2026-11-06-run-pipeline-round-3-adjudication.md`). For a slug whose slug_status is neither `ACTIVE` nor
`STUB` it also reports owes_searches false: the slug named in merged_into owes them, so search there. **Current
editions only.** T4–T6 values are accepted as baselines; do not trace their history.

## 1. base — read before touching a source
The catalogue every source is read against: `base_parameters` + `terms`/`term_aliases`, the lenses
(`base_taxonomy_identity`, `access_needs`, `base_icf`),
`slugs`, `lang_jur_map`. Codes AND names; no bare axis codes or population umbrellas.
- **Equivalence before minting.** Search terms and aliases first. A phrase a source uses for a term we hold is an
  alias, reached only through the chain `observe-term` (its `--context-quote` must be found byte-for-byte in a file
  saved for the source: a `scripts/research/full_text.py` derivation or the fetched page) → `adjudicate-term
  --outcome NAMES-EXISTING --term-id` → `add-alias --alias-type` (from the CHECK; it writes `attestation`, `other_source`
  unless `--attestation instrument`). SYNONYM only if the phrase alone, without its sentence, names the term and nothing
  wider; a general word used for it in context is BROADER. A definition says what the thing is, never why it is asked
  for. A form read where no observation exists takes the base route (`add-alias --alias
  --language --jurisdiction --source-url --source-page|--source-clause --attestation`; the pair must be in `lang_jur_map`);
  a search aid with no locator takes `--seed owner_supplied --approval-ref '<ledger heading naming it>'` and is never vocabulary (`--seed model_seed` is refused, OR-17).
  A row of `term_aliases` is one OCCURRENCE (T-028): the same form in another source, jurisdiction or locator is a new
  row with its own `form_id`; the usage of a form goes in `--usage-type` (DOMAIN, like TRANSLATION and DEPRECATED, is a
  legacy value no route writes). A search names the forms of its own language it fired with `log-search --form-id
  <form_id>`, never the label, and only forms its query contains (refused otherwise). `terms.canonical_en` is our English descriptive label, never a form; the name a page shows
  is derived by `v_term_names` (E1). A comparator ("not steeper than")
  or a value is not a name for the concept: adjudicate it `NOT-OURS`. The name rule is the writer's own: `add-term
  --canonical-en` and `rename-term --canonical-en` refuse a name carrying a digit, a comparison symbol, a `min` or
  `max` word, or a comparator word (`than`, `at least`, `at most`, `no more`, `no less`, `no fewer`, `no greater`,
  `not exceeding`, `exceed`); a definition is checked for digits, symbols and `min`/`max` only, because a definition is
  ordinary English. A duplicate parameter → `merge-parameter`; otherwise a new concept.
- **A new concept arises while a source is in hand** (`observe-term` needs `--ref-id` and a persisted quote), so base
  is re-entered from stages 3–4. **Claude never generates a phrase, name or alias** (OR-17): it is the source's own
  wording, present in its jurisdiction and language. `add-term --from-observation` mints the term and its NAMES-NEW
  adjudication together, and writes the observed phrase as the concept's first form (`unrecorded` until its quote is
  verified, then promoted by `add-alias`); the English label must sit inside the phrase only when the phrase is English.
  A concept met in a located form with no observation is minted by `add-term --first-form` with its language,
  jurisdiction, locator and `--attestation`, an English descriptive `--canonical-en`, and `--judge`. Both refuse a phrase whose observation is judged to name no term, a label
  another term holds, a form another term holds attested in the same language, and a near match (shared tokens with an
  attested form of the same language, or with a label when the name is English; a seed never counts, E4; a word in
  another language is another name, OD-68) unless `--distinct-from TERM-ID` names it and the rationale says why.
  `rename-term` takes one warrant (`--from-form <form_id>`, an attested English member form of the term; `--from-observation`, which rests on the term's form of that phrase, so record it with `add-alias --observation-id`
  first; or `--ruling-quote`) and `--judge`, and records the former label in `term_label_picks`, the observation's
  source kept there as `ref_id`, provenance only (OD-71). `adjudicate-term` never writes NAMES-NEW. Owner approval is the data
  PR the owner reads (OR-17: "bulk, with me reading the PR"); `add-parameter` and `decline-parameter` take no
  approval flag; `--approval-ref` is the flag of the verbs that record an approval (derive them: `grep -n -F -- '"--approval-ref"' scripts/db.py`). `add-parameter` takes instead `--quantity-kind` (T-020), the kind of quantity from `base_quantity_kinds`, and its warrant held on the parameter's own row (OD-71, T-083): `--quantity-kind-quote`, the source's words stating a value of it (they must hold a digit), `--quantity-kind-source-url` with `--quantity-kind-source-page` or `--quantity-kind-source-clause`, where it states it, and `--quantity-kind-ref-id`, provenance only. A parameter that already exists gets its kind, once, from `set-parameter-kind`.
- **Three places record a likeness, and a fact lives in one of them.** `term_aliases` relates a **phrase** to a term, by
  its `alias_type` (the column's own CHECK holds the values). `term_relations` relates a **term to another term**, by its
  `kind` (the column's own CHECK holds the values; the migration's DDL comment defines each kind and which way it reads).
  T-032's relation rows relate a **provision to a provision** at synthesis, judged at the Opus floor (OD-25).
  `add-term-relation --from-term --kind --to-term` writes one row grounded in the base's own cells (OD-71): where a
  source says so (`--source-url` with `--source-page` or `--source-clause`, and `--source-line`), required for every
  kind but `distinct`, which rests on its `--reason` (a provision is never justified by a reason alone, OD-56); the
  source's `--ref-id` is provenance only and nothing reads it. `retire-term-relation --relation-id --reason` changes
  it (a relation is retired, never UPDATEd); `element-parameters --element` reads an element's parameters (a merged one followed to the parameter that
  stands) and provisions. There is no `equivalent` kind: two terms that name one concept are merged (T-129), not pointed at, and
  until that merge verb exists (T-129) they are left as they are and listed. A provision whose question is whether it is present
  (a hearing loop, a visual alarm) is related to its element by `element has provision` and is never made a parameter
  (OD-56).
- `set-parameter-direction --ref-id` records which way is better **from an admitted source** that holds an
  extraction for the parameter (ledger 2026-10-30, ACTION 6; stored in `base_parameters.direction_ref_id`). Where no
  source states it, `--our-judgment` records the project's own (owner 2026-12-26, OD-187): accepted only where every
  figure held for the parameter sets the limit on the same side, never where a conflict not withdrawn names the
  parameter or for `contested`, with the reason in `--rationale`. A direction that names no source is the project's judgment (derive: `SELECT parameter_id FROM
  base_parameters WHERE accessibility_direction IS NOT NULL AND direction_ref_id IS NULL`); it gives way to a source's
  statement, and the engine stops using it when a figure stops setting the limit on that side or a conflict is
  recorded on the parameter. `contested` always names the
  source that says the opposite. Without a direction stage 6 cannot select a value and says so in its gap.
- Checks: `scripts/validate_parameters.py`, `scripts/audit/schema_reference_audit.py`,
  `scripts/audit/identifier_floor_audit.py`.

## 2. research — by topic, across languages and jurisdictions *(skipped by `from-evidence`)*
- Coverage is slug × bucket member, bounded by Scope above. In-language terms come from `term_aliases` and the source's
  own words (R11); never from memory or back-translation. Co-1 / T2 / Co-2 first (R1). Skills: `multilingual-research`,
  `functional-deficit-researcher`.
- **What a scheduled run takes next: `db.py next-run`** (read-only; `/research-run`): every jurisdiction and every topic in every language once, before any
  unit below.
- **What to search next: `db.py worklist [--parameter N] [--limit K]`** (read-only). A unit is an active parameter's
  term × an in-scope `v_research_scope` row; its state is derived by the function unit_state in `scripts/db.py`, never stored: no_vocabulary
  (no attested form of the term for the unit), unsearched, open, saturated, stopped_at_cap. Which searches belong to a
  unit and which count toward stopping is the docstring of unit_state (`grep -n 'def unit_state' scripts/db.py`), read
  there, not restated here. What a run must do so its searches count: fire an attested form of the term (`--form-id`,
  the form in the query as whole words), save the result list this session fetched (`--result-artefact
  retrieval-log/<this session>/<file>`, one page per query) for every search, empty or not, record the engine's true
  hit count in `--results-found` and the results actually read in `--results-screened`, stage every result screened as a
  candidate or admission, give each required stratum its own query, log a gap's search with its `--gap-id` (the next
  step names it), and leave the counter-search to a second hand: `--origin adversarial-pass --origin-pass-id P`, logged
  after pass P is recorded (`record-adversarial-pass`, from the reviewer's harness transcript as
  `scripts/preserve_transcripts.py` lists it, in a later minute than the run's searches). The rule it is held to is
  `_counter_search_faults` in `scripts/db.py` (log-search and amend-search refuse one that fails), read there.
  A saturated state is a claim recorded for the reviewer: the tooling stops accidents and shortcuts, not a deliberately
  forged record; the control is the supervised pull request (the owner reads and merges each research PR). The values
  are the `saturation:` block of `governance/research-contract.yaml`. The order is worklist_key's docstring: units with
  vocabulary first (open thin or pending gaps, fewest counted, the owner's group, PRIMARY), then no_vocabulary units
  (the owner's group, fewest attempts), each offered a seed or label search and a vocabulary task and stopped at the cap
  of seed searches (a label search never caps it). Each offered unit carries its next search in R1's strata_order (a
  standing deferral's re-run first). Nothing is refused (OD-150). A pair never searched is owed,
  not absent; saturated is a stopping state, never a finding; a parameter is `exhausted` only when every unit is
  saturated (`worklist --parameter N`).
  `cell-status`'s research `owed` reads the same state.
- **Log every query before screening:** `log-search --prior-expectation … --slug … --language … --jurisdiction …`
  (R8). **Plan it first:** the same call with `--dry-run` and the query as you will run it, before the search; the harness
  ledger's line of that call is the only witness that the prior came first, and `search_log_completeness` FAILs a logged
  search with none before it. A search names what it looked for (`--slug`, `--parameter` or `--mined-ref-id`); `--slug` must exist and
  `--parameter` must be active. `--language` is a two-letter code from `lang_jur_map` (derive: `SELECT DISTINCT
  language FROM lang_jur_map`), folded to upper case on write, and a language the map does not hold is refused (the map is the vocabulary of research
  languages; a new one is a doctrine change, owner question 5: `add-lang-jur-pair --approval-ref <the owner's dated ledger entry>` admits it; `observe-term --language` and `add-source --lang-detected` are held to the same map and stored in its spelling); `--jurisdiction` is a code `base_jurisdictions`
  holds (a sub-national code counts toward its parent country in `coverage`; admit one with `add-jurisdiction`). The pair is not checked: a search in any declared jurisdiction is logged, and the result's
  in_research_scope says whether the pair counts toward what `coverage` owes (`v_research_scope`). A search outside it
  is counted apart (searches_outside_scope), never refused (R8). `--result-artefact retrieval-log/<session>/<file>`
  (repeatable) links a persisted payload whose URL carries the query's host and identifying value; the path is the
  manifest's own pointer shape, resolved against the repository's `retrieval-log/` whatever `GUIDEBOOK_RETRIEVAL_LOG`
  says. A WebSearch's result list is saved by the harness hook, and its line in `scratchpad/<STEM>/commands.jsonl` names the file
  (result_artefact; the logged query must be the one fired). A search connector (PubMed, Consensus, Scholar Gateway) has no payload, and
  `scripts/audit/search_log_completeness.py --session <STEM>` reads the harness ledger for it. Keep empties. R14's class (query-shape / wrong index / genuine absence) is a column,
  REQUIRED by `log-search` when `--results-found` is 0 (a request that returned no result list was not run: log it with
  `--deferred-reason` instead, T-080): `--absence-class`, where `genuine_absence` needs an attested fired form (both verbs refuse it otherwise) (or, for a row already written, `amend-search --exec-id N --append-note … --set-absence-class`; `--append-note` is
  required on every `amend-search`, the class is write-once, and only a search that found nothing takes it). A row
  already written as run whose request returned no result list takes `amend-search --exec-id N --append-note …
  --set-deferred-reason '<the failure>'` instead (OD-45; write-once, refused on a row that found, admitted or was
  classed, and a deferred row takes no class). The batch
  gate reads `deferred_reason`. `coverage --slug` and `v_coverage_priority` (the unsearched language × jurisdiction anti-join)
  show what a slug's searches have not touched; whether a unit is done is `worklist`'s.
- **Citation mining** of every confirmed T1–T3 anchor, backward and forward, to the depth R2 requires: `citation-miner`,
  yields via `scripts/research/mining_screen.py`; open gaps via `gap-driven-mining`. `unmined --slug` prints each
  source's `ref_id`; `is-mined --slug … --ref REF-NNNNN` and `log-mining --slug … --ref REF-NNNNN --direction
  backward|forward` name the slug and the reference id (a label is refused). A `deferred` source
  with a `deferred_reason` is on the `unmined` worklist and is not a violation (owner 2026-09-18);
  `scripts/audit/citation_mining_completeness.py` reports violations only.
- Candidates: `add-candidate`, `resolve-candidate` (a candidate staged or resolved `OUT-OF-SCOPE` or `EXHAUSTED` is refused without
  `--why-not-admitted`: a candidate set aside says why, OM-11:8); leads: `add-locator` (omit `--ref-id`: the writer computes it, as
  `db.py next-id ref` shows; a given id must equal it), `add-code-lead`.
- Checks: `scripts/audit/search_log_completeness.py --session <STEM>`, `scripts/audit/citation_mining_completeness.py`.

## 3. evidence — admit, then read the whole source against the whole catalogue
- **Admit** after R9 (DOI pre-check) and R10 (re-retrieve; a block is not terminal, Wayback per CLAUDE.md §7). Persist
  with `scripts/research/retrieval_log.py`. Omit `add-source --ref-id`: the writer computes it. If exactly one staged,
  non-`RETIRED` locator matches the new source (same DOI, PMID, PMCID, ISBN, standard number or URL, else the same
  normalised title) the source lands under that locator's id, so a lead staged by `add-locator` keeps the id it was
  given; none matches, it takes `db.py next-id ref`; several match, the writer refuses and names them (retire the
  duplicate lead with `update-locator --status RETIRED`). A given id must equal what omitting it yields, and any other
  id, another staged lead's included, is refused naming the lead it was staged for. Then `update-locator --ref-id …
  --status PROMOTED`.
  **Unretrievable:** admit with `--verification-status UNVERIFIED --source-type <from the CHECK> --processing-blocked-reason <from the CHECK>` and
  marker ⚠. The reason is for text that could not be obtained or read, and only the values the BLOCKED case of
  `v_scan_ledger` lists count as that (derive: `SELECT sql FROM sqlite_master WHERE name = 'v_scan_ledger'`, the header
  and the BLOCKED case); the view is the one home of that classification, and the writers and gates read its status,
  never the column. Such a source shows as `BLOCKED` rather than as reading debt, no extraction can be written on it
  until it is VERIFIED, and it is never described as read. Set the reason at admission, or later with `amend-source
  --ref-id … --field processing_blocked_reason --replacement <value> --reason <why>`. **Nothing clears it:** `record-scan`
  writes the reading (`source_scans`, and its clause inventory) only, and the column stays as the retrieval record. The ledger alone says whether a pair is still
  blocked. A full reading outranks the block (the pair reads READ-NOTHING-FOUND, or EXTRACTED once a row is written). A
  partial, fragment or abstract reading does not: the pair reads `BLOCKED` with that reading's scan beside it, which is not
  reading debt. "Abstract read, full text paywalled" is recorded as the abstract `record-scan` plus the reason, and the
  full text stays owed while it can be obtained (Wayback first, CLAUDE.md §7). A reading put off on purpose, with the text
  obtainable, is `defer-reading --ref-id … [--parameter …] --reason …` (no `--parameter`: the whole-source catalogue reading);
  the pair stays owed in the ledger and the deferral lists in `v_deferred_acts` with the date it was first recorded. It
  ends, with no write to the deferral, when nothing is owed any longer: `full` readings cover the pair (every active
  parameter, for a whole-source deferral), or the ledger reads the source `BLOCKED`. A merged parameter's deferral is its
  survivor's and a superseded source's is its successor's, with the same date. The verb refuses a source the ledger reads
  `BLOCKED` and a pair a `full` reading covers. The writers refuse the two values that
  restate a typed fact: `no-quantified-claims` (a source read with nothing found is the reading, `record-scan
  --text-scope full`, and no extraction row; the ledger derives READ-NOTHING-FOUND from that) and `superseded` (the typed
  home is `evidence_sources.superseded_by_ref_id`, written by `supersede-source --ref-id A --by B --reason …`).
  `out-of-scope` and `tier-not-required`, and `no-doi` and `not-indexed`, are in the CHECK and the ledger reads them as no
  reason, so the source still owes its reading (open owner question 8, extended, of the 2026-11-06 round-3
  adjudication). Log the admission as a search (R17): `log-search --origin owner-supplied` or `lead-index`.
- **Bibliographic data.** `add-source` takes authors, year, title, standard number, institution, report and series
  number, publisher, book title, pages, DOI/PMID, URL, tier, evidence type, Co-1 provenance and verification; it requires `--source-type` and `--verification-status` and refuses without them (T-007).
  `correct-source --field <f> --log-session <retrieval-log session>` then sets the payload-backed fields **from the
  persisted payload** (the list is `correct-source --help`, derived from the payload-field table in
  `scripts/research/retrieval_log.py`), and `scripts/research/retrieval_log.py --verify-authors --session <that session>` diffs authors and those fields for
  every source whose payload the session logged (session-wide, not per source). A payload whose author array repeats a
  name is a malformed deposit (an affiliation filed as an author, or an author filed twice): `--verify-authors` reports it MALFORMED-PAYLOAD and
  still compares the stored rows against the payload's family-named (human) authors, so a damaged byline is a cross
  there too; `correct-source --field authors` refuses to write from it. Never type one of them from memory. A field
  the source does not carry stays empty and prints "not recorded". Every author is kept; Co-1 co-authors are the warrant.
- **`--verify-authors` diffs a byline only against a JSON payload.** Bytes it cannot parse (a `.doc`, say) are listed under
  NOT INGESTED, and a source with no DOI under UNEXAMINABLE; compare the bytes by hand and record that limit in the
  source's notes. It is not verification there. `--verify-authors --all-sessions` (the `author_fidelity` check) reads
  every source against every session's retrievals: a page or a PDF's text gets the presence check and is printed
  NOT-DETECTABLE, because an omitted author (a Co-1 co-producer deleted) cannot be seen without a JSON byline.
- **VERIFIED needs a logged retrieval.** `add-source` and `amend-source` refuse VERIFIED unless a usable manifest line
  names the source's ref_id, URL or DOI; without one, admit it UNVERIFIED (shown ⚠). A VERIFIED source is also
  refused when a stored surname or its title does not occur in the bytes logged for it (the same comparison
  `--verify-authors` makes; a source whose bytes cannot be read here, a PDF with no text extraction, is left to that
  pass): use the wording the bytes carry.
- **The source writers also refuse** (each refusal names its ruling and what to do instead): a `--source-type code`
  (a statute or building code) with an `--evidence-type` whose derived tier is above the regulatory stratum (file it
  under a regulatory type, or correct `source_type` first; `amend-source --field source_type` and `--field
  evidence_type` hold the same rule); a second live source with the same normalised title and year as one already
  admitted (link the held `ref_id`, or retire a wrong copy with `supersede-source`); and Co-1 (`add-source`, or
  `amend-source --field evidence_type` to `co1`) unless one of its author or contributor rows names a person or
  organisation found in its logged bytes (delegated resolution 2026-12-14, OD-146 remainder: `grep -n -F "OD-146
  remainder" references/project-standards.md`; a source whose co-producers are credited only as contributors is
  admitted under the type its byline supports, credited, then moved to `co1`). A co-researcher the source credits as a contributor, not on the
  byline, is credited with `correct-source --ref-id … --contributor 'Last|Given' --session …` (repeatable; refused
  unless the name occurs in the source's logged bytes; `--log-session` is needed only with `--field`); the byline
  (`v_evidence_authors`) prints authors only, and `correct-source --field authors` replaces the authors and leaves
  contributors credited. A source's language has one home, `lang_detected` (the empty `language` column was dropped,
  migration 172); a wrong or missing one is corrected with `amend-source --field lang_detected --replacement <code>
  --reason …`, held to `lang_jur_map`'s spelling. A figure of a source with no recorded language is excluded at stage 6.
- **The slug guides the search, not the reading.** Derive full text: `python3 scripts/research/full_text.py --ref-id R
  --session <STEM>` (PDF and HTML only; `--artefact <file>` when it reports AMBIGUOUS). It writes the derivation under
  `retrieval-log/<STEM>/`, which is tracked and committed — an R10 artefact, not scratch. Point `GUIDEBOOK_RETRIEVAL_LOG`
  at a scratch root only for a rehearsal, seed that root with the held session directories, and give the same variable to
  `record-scan`, `add-extraction` and `observe-term` alike (each reads its bytes from it); `log-search
  --result-artefact` does not, as above. Mint the terms and parameters the reading found before the catalogue `record-scan`.
  Read the derivation against **every** parameter and lens, then `record-scan
  --mode catalogue --text-scope … --file-sha256 … --method …`; the other scopes are the column's CHECK (`record-scan
  --help`).
  `full` is refused over a fetched file (a landing page is a record about the document, not the document: derive the
  text first) and over a derived text carrying fewer pages than the document. Over a derived text with no page markers
  it lands as the operator's claim: the result says uncounted, the row keeps `pages_read` empty, and `scan_debt` prints
  a count of such readings ("full readings nothing counted") for the adversarial pass to read. Derive the text from the
  PDF with `full_text.py` where the pages can be counted. A second reading of a source is normal
  (ledger 2026-10-30, ACTION 2), and kept few (OD-23, "minimize duplicate reads"): before reading a source, list every
  pair owed for it (`scripts/audit/scan_debt.py --reread`) and read once for all of them (`catalogue`); use `targeted`
  only when exactly one parameter is owed; never re-read a pair a `full` scan of the same `file_sha256` covers; a
  re-read is allowed when the earlier scan was not `full`, the file changed, or the pair is flagged (`reread`). The open
  pass of a `full` reading records the source's clauses (`record-scan --mode catalogue --method full-read --open-pass-done --clauses <json>`,
  one string per cell; a clause's text is stored as given and its letters and digits must be a passage of the file read); a later parameter is matched against them (`inventory`), then the retained
  text is swept, and only where neither reaches is a source already read in full read again (a source never read in full owes a first
  reading, not a re-read). A figure read from an
  inventoried clause is written with `add-extraction --clause-id` and no `--loc-*` flag. The clause text is never shown. A scan row records that a reading happened at a catalogue version, not what it found;
  what it found is in `observe-term` (verbatim), extractions (stage 4, including an `absent` extraction with its quoted
  passage for a parameter the source is silent on) and `link-source-slug --rationale` (the relevance note per slug;
  `add-source --slug` leaves it empty, this fills it once and refuses to overwrite grounds). Debt:
  `scripts/audit/scan_debt.py`, `v_scan_ledger`.
- Case studies go in their table (R12). Economic findings are ignored for now (owner, 2026-12-23): search for none, record none.
- **Text you cannot read** (a quotation, a term or a title in another language): `request-translation --source-table
  ... --source-column ... --source-row-id ... --target-language ... --stage <this stage>` points at the cell, then
  `record-translation` files the translation in `translations`; it is refused if it adds, drops or changes a number of
  the original. Never write a paraphrase into a source column, and never retype the original: a translation is a row
  that points at the cell. `--target-language` has no default (OD-02); one shown to a reader is reviewed with
  `review-translation` by an Opus-class instance other than its translator (OD-30). `--reviewer-kind` says who
  reviewed: `person` is for a human reviewer only (owner 2026-12-14, answer 2: "we will note in database column if
  human reviewed, but for now we will bypass this and accept machine translation"); a model's review is `model` (a
  tool's, `tool`), with its name. The writer records the class by name and cannot verify it, so you are the gate.
- Checks: `scripts/audit/provenance_artefact_audit.py`,
  `scripts/audit/observation_verbatim_audit.py`.

## 4. judgment — populations, access needs, ICF codes; figures stored so later stages can use them
*(Your "evidence stage" adjudication lives here: CLAUDE.md §6 records the owner's 2026-08-27 ruling that the lens
crossing is judgment's output, and the owner's "yes lens in judgment" (2026-11-14) keeps it here, fixing only its
timing for a code value: its lens is judged in the call that records it (`grep -n -F "(sixteenth set, last)"
references/project-standards.md`; `grep -n -F "Correction and registration 2026-11-15" references/project-standards.md`).
The judgment stage may later confirm a context link (nothing to write) or replace it: `add-lens-link` on the same code
with its own warrant on another basis retires the context link in the same call; it never copies a lens elsewhere.)*
- **Translate before you judge** (owner 2026-11-20, "yes, translation runs before judgment"). `db.py translations
  --due-at judgment` lists every open request and every cell owed one (a non-English source's `pub_title`, a live
  figure's `claim_text`); the default stage is the translation rule's in `governance/pipeline-contract.yaml`, and a
  request may carry its own `--due-stage`. Record each with `record-translation`; a different model reviews it with
  `review-translation`. The English never goes into `claimed_value` or `claimed_unit`; read it through
  `v_translations_current`, beside the original. A judgment pass is not finished while `translations --due-at judgment`
  lists a cell of its sources; an English rendering never goes into `notes`.
- **A code value's lens, at recording** (guidance for your judgment, not a lookup any code consults: the owner's
  "typically"; OD-65, "use contextual judgment"). *When you record a value from a code (a tier 4 to 6 source), give it
  its lens in the same call, from the clause and its context, with its warrant: the ICF link, the access-need link, and
  an identity link for each group you judge the value serves.* If the clause names the users, the function or the need,
  use `named_in_text`; if its heading names the group, `heading` (OD-31); otherwise `--lens-basis context`, with
  `--lens-basis-text` the source's words that state the context and `--lens-basis-reason` your judgment
  (`add-lens-link --basis context --basis-text ... --basis-reason ...` for a stored figure). `context` is open to a
  figure of any tier (owner 2026-12-14: `grep -n -F "Owner answers 2026-12-14 (third)" references/project-standards.md`):
  every recorded figure is read against every group it may affect. Where a recorded source establishes the connection
  between the group and the figure, name it (`--lens-connection-ref REF`, or `--connection-ref` on `add-lens-link`);
  without one the link is **thin**: nothing in the repository connects them, the value it alone carries takes `⚠`, the
  determination engine names it among its thin figures, and it is a call for a targeted search and connection mining. Read the context from what you already hold: the clause and its heading (`--claim-text`, `--source-section`),
  the source's scope, application or purpose clause (its saved file), the building type or use and interior or exterior
  (`--setting`), and the jurisdiction (`evidence_sources.jurisdiction`: it locates the code and gives no lens).
  **The proposals are where you start, never where you stop.** Before writing, `add-extraction` and `add-lens-link`
  print the groups the maps (`identity_icf_map`, and the b/d rows of `access_need_icf` for a need) tie to the ICF codes
  and needs on the figure, each with its confidence, mechanism and provenance, the live `identity_need_icf` triples
  naming those codes or needs with their state (pending ones too: the owner corrects the crosswalk later), and each need's own registry text, and
  their JSON result lists the groups proposed beside the groups written. Read them as the owner's "populations still get
  coded as a result": confirm each group the clause serves and write it, by `context` with your reason; leave out a
  group the clause does not serve, however high the map's confidence (one activity code can propose several groups:
  `select icf_code, group_concat(distinct identity_code) from identity_icf_map where retired_at is null group by icf_code having count(distinct identity_code) > 1`); and
  add a group no map proposes when the clause serves it. A proposal is never written because it was proposed. A code
  value left with ICF or need links and no identity while the maps propose one prints `WARNING: maps propose`, and
  `scripts/audit/code_value_identity_audit.py` lists it.
  **Worked defaults (the owner's, 2026-11-14).** A value that concerns a **mounting height** (a control, a counter, a
  fixture, a mirror) or **any clearance** (height, width, depth, clear floor space, turning space; knee and toe
  clearance) takes, by default, the ICF code and the access need of reach and seated use, and the wheelchair-user
  identity, one link each, with `--lens-basis context`, `--lens-basis-text` the clause's own words for the quantity (for
  example `mounting height`, `knee clearance`) and `--lens-basis-reason` `typically concerns wheelchair users` (the
  owner's warrant, "mounting height; typically concerns wheelchair users", in its two cells). Derive the codes from the
  live registries when you record, never from this page. The ICF codes, from the maps and the registry (`base_icf.title`
  says what a code is; where it is NULL, as for most codes, the map row's `mechanism` is the only recorded account of
  it): `python3 -I -c "import sqlite3;c=sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True);print(c.execute(\"select m.icf_code, b.title, m.mechanism, m.identity_code from identity_icf_map m join base_icf b using(icf_code) where m.retired_at is null and m.identity_code in (select identity_code from base_taxonomy_identity where status='active' and lower(display_name||' '||coalesce(description,'')) like '%wheelchair%') union all select a.icf_code, b.title, 'via need '||a.need_code, null from access_need_icf a join base_icf b using(icf_code) where a.icf_type<>'e' and a.need_code in (select need_code from access_needs where lower(coalesce(design_obligation,'')) like '%reach%' or lower(coalesce(design_obligation,'')) like '%seated%') order by 1\").fetchall())"`
  (for a mounting height, the most specific reach code it prints, with a posture code where the clause concerns use
  from a seated position; for a clearance, the code for moving around using equipment; write no code the query does
  not print: where it prints none for what the clause concerns, that is a map gap, and the session
  records the ICF code it can derive here or none, never one from memory). The access need: `python3 -I -c "import sqlite3;print(sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True).execute(\"select need_code, substr(design_obligation,1,90) from access_needs where lower(coalesce(design_obligation,'')) like '%reach%' or lower(coalesce(design_obligation,'')) like '%seated%' or lower(coalesce(design_obligation,'')) like '%turning%'\").fetchall())"`
  (the need whose obligation names seated-height controls and turning clearance; the range-of-bodies need where the
  clause concerns the range of body sizes). The identity, the most specific live wheelchair-user code: `python3 -I -c "import sqlite3;print(sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True).execute(\"select identity_code, display_name, parent_code from base_taxonomy_identity where status='active' and lower(display_name||' '||coalesce(description,'')) like '%wheelchair%'\").fetchall())"`
  (the mobility family until the wheelchair-user child is minted). The default writes the identity whether or not a
  map proposes it yet. **Overridden where the clause names another group:** an overhead or protruding-object clearance
  (headroom, a protruding object's projection) whose clause concerns people who are blind or have low vision takes
  that group, by `named_in_text` or `heading`, and not the default's links.
  **A clause whose context names no group and no worked default applies** (OD-47, still the owner's): the ICF and
  access-need links of the function the clause serves, by `context` with the reason stated, and an identity link for
  each group you judge the clause serves, from the proposals or beyond them, by `context` with its reason. Never `ALL`.
  If you judge that it serves no proposed group, write none; the warning and the audit record the omission. This is a
  default pending OD-47; an answer replaces the links through `add-lens-link` and `retire-lens-link`, never by edit. A
  provision whose only warrant is a heading that names no group keeps OD-31's answer: no identity, only its ICF and
  access-need lenses.
- `adjudicate-term` for every observed phrase (`NOT-OURS` and `DEFERRED` are answers). `add-extraction` per stated
  figure: parameter, and each group the passage or its context warrants (`--identity`, `--icf` code and name, `--needs`).
  A figure that settles no group is written with no lens flag (owner, 2026-12-06, GAP-388) and judgment adds the groups
  with `add-lens-link`; `cell-status` lists under judgment those of a parameter still without one. A statement about a provision (how to place or install it, that it be
  present; owner 2026-12-09) is `add-extraction --provision-term-id <term>` in place of `--parameter-id`, with a lens
  as for a figure, `--claim-type` qualitative, framework or absent, and no unit or comparator: a number it states is a
  figure, written under its parameter. Its source needs a catalogue reading. It is written preliminary and marked
  `verified` as a figure is, once a second reader has been shown its words and the provision it is filed under and found
  it right; the source's catalogue reading must be full and read, not pre-screened (owner 2026-12-26, OD-191). Each flag repeats, one link per code in `extraction_lens_links` (the
  figure's own lens columns are held NULL), and `--lens-basis` with `--lens-basis-text` (the figure's own words that
  name the group, or, for a code value's `context` basis, the words that state its context, with `--lens-basis-reason`)
  are required with any lens flag; a code with a different warrant, or a judged one that replaces a carried link, is
  `add-lens-link`, and `retire-lens-link` retires one. Value and unit (a number the source writes in words, or with an ambiguous
  mark, is entered as a numeral in `--claimed-value` with the source's own wording in `--value-as-written`;
  `--comparator` for a numerical figure, `=` for a point; the comparator is read from what the wording says about direction, owner 2026-11-14: "at most" and "maximum" are a ceiling, `<=`; "minimum" and "at least" a floor, `>=`; "within" followed by two figures is both ends, `between`, and followed by one figure is a ceiling on that figure's own quantity, `<=` (a deviation: "within 5 mm"); this is a starting list, not a vocabulary, so map any other wording by the same test (a ceiling, a floor, both ends, a point, a deviation), and where the wording does not make the direction clear, keep it in `--value-as-written` and `--claim-text`, guess no comparator, and let the writer's refusal of a value-supplying numerical row without one stop it (raise the question as a gap); ledger: `grep -n -F "Owner statement 2026-11-14 — convergence means values coming together" references/project-standards.md`), `--claim-text`
  verbatim, locator, `--figure-role`,
  `--claim-type`, and `--relation` (**required**; `none` for an absolute figure). `add-extraction --help` prints every
  vocabulary, each read from its own column: `claim_type`, `extraction_method`, `extraction_status`, `root_type`,
  `measurement_paradigm`, `device_class`, `figure_role` and `comparator` of `source_value_extractions`; `relation`,
  `to_kind`, `stated` and `input_role` of `extraction_relations`. **The writer refuses:** a source not `VERIFIED`; a
  (source, parameter) no `source_scans` row covers (record the reading first); `--extraction-status verified`
  (its writer is its only reader; `amend-extraction` marks it, given a full-scope covering reading (OR-11a) and, in `--reason`, the path of
  the second reader's report, `{"packet": "scratchpad/<session>/<file>.json", "rows": [{"id": N, "ok": true}]}`, whose shape and whose packet's are in `.claude/agents/second-reader.md`; a figure read as wrong is corrected and read again, and a change of its value, unit,
  comparator, role, setting, `echo_of`, `root_type` or `root_ref_id` puts a verified one back to preliminary; a passed
  reading adds no sentence to `notes`, so commit the report: it is what names the rows read; a report
  named in `--reason` that faults the row refuses the mark, whatever another says); an exemption that does not name the page render it was read from, when several are held; a numerical or range row with no locator —
  `--source-section` suffices below tier 4, the locator hierarchy (`--loc-division` … `--loc-subclause`) is
  required from tier 4 — unless `[UNVERIFIED-QUANT]` is in `--notes` (R3); `--verbatim-exempt` when a decodable body is held for the source (a fetched `text/*` page, a derived text, or a PDF
  with a text layer) and no page render is persisted (`scripts/research/page_image.py`; the refusal names the files and the
  verb), and `observe-term --verbatim-exempt` is refused on the same ground; a `--claimed-unit` holding `;` or `,`, a comparator symbol, a number standing alone,
  `min`/`max` beside other words, or a parenthesis other than a one-capital suffix such as `dB(A)` (a number goes in
  `--claimed-value`, a condition in its own row with `--relation condition_on` filed `--from` the claim that holds only under it and `--to` the condition, applicability in `--setting`); a
  `--claimed-unit` that is not a row of `base_units` (T-030; the refusal lists the units held; a scale it lacks is added
  by a schema migration with its quantity kind and factor, and until then the figure waits on a gap; `amend-extraction
  --field claimed_unit` holds the same rule); a qualitative `--claimed-value` (not a quantity claim type) of a source not
  recorded English that does not occur in `--claim-text` (never English into `claimed_value`, CLAUDE.md's second
  thing: write the passage's own words and request the translation of the claim text; a source with no recorded
  language is refused the same way until `amend-source --field lang_detected` records it); a quantity figure the engine
  cannot place on a scale (`8.33%`, `1/12`, `12:1`, `1 in 12`, a decimal comma, a non-ASCII digit, a bare number under
  `rise:run ratio`, `a:b` under another unit; the refusal names the fix); a value-supplying numerical row with no
  `--comparator`, also by `amend-extraction --field figure_role`; a `derived` figure that disagrees with its own base +
  delta (`add-extraction`, `relate-extraction`, `amend-extraction`). A stored figure whose value or unit the writer would now
  refuse is reformatted in place with `amend-extraction --field claimed_value` (same numbers) and then `--field claimed_unit` (a
  unit already in the cell, or a unit of `base_units` that spells it out: `ratio` to `rise:run ratio`, OD-41 (a)), and an empty setting filled with `--field setting` (OR-3); a different figure is a second row. A figure that is wrong (misread, corrected by the source, filed against the wrong parameter) is withdrawn with `retire-extraction --extraction-id N --reason ... --session session_<name>`, never deleted: the row stays, frozen, and the readers swept for it drop it (the engine's gathers, `v_live_lens_links`, `v_scan_ledger` and the views migration 158 names, `cell-status`, the coverage and root views, the audits, `connections`' targets and the translation queue); `v_determination_provenance`, `v_derived_figure_check` and `v_translations_current` still show it. It is refused while a live determination links the figure (`retire-specification` first) or a live figure holds any edge to it (retire that one first), and every writer that takes a figure id refuses a retired one (amend, lens link, follow-up, edge, repoint, derive, connection target, translation request, record and review). The
  exemption is accepted on a persisted page render, or on a source holding nothing decodable; the marker it writes
  names the renders, so the adversarial pass can check the locator against them; a
  byte-identical second row (a divergent reading is a contest, D-0168, and is written).
- **A figure the source only reports is a `finding`, never its `claim`** (GAP-864). Ask of each figure: does the source ask for it
  itself, or say what another work gives? "The standard requires 1200 mm", a table column headed with another body's name, a
  study's result quoted in a review: reported. Write `--figure-role finding`, `--echo-of` the work as the source names it,
  `--root-ref-id` too when that work is held here, and `--root-type committee_assertion` when the work is a standard, code or rule
  (the engine then lets the row supply neither value nor direction), otherwise the study's own root type, or `untraced`, as for
  another guide's or a maker's figure. Look for the source's own figure in its conclusions or recommendations: it is a second
  row, a `claim`. A source that puts a norm's figure forward as its own guidance or criterion, in a catalogue it draws up
  itself for instance, asks for it: a `claim` too, whose `--root-ref-id` (or `--echo-of`, when the norm is not held) names the
  norm. Give it `--root-type committee_assertion`: the engine then shows the figure at the norm's mark where that is
  weaker than the source's, unless a study is recorded as confirming it (`relate-extraction … confirms`); a norm not held
  here counts as the lowest mark until it is admitted (owner 2026-12-26, OD-180).
- `relate-extraction` for comparators (`--cross-source <reason>` makes a condition drawn from another document an
  explicit synthesis act; the quote verifies the from-source only), `derive-extraction` for computed figures (the comparator and the unit are its inputs'; a derived figure has no quote or locator of its own: its words and its place are its inputs', reached through its `derived_from` edges),
  `raise-follow-up` for doubtful rows — its `--reason` vocabulary is `extraction_follow_ups.reason` (`raise-follow-up
  --help` prints it, and says what each means: `absence-needs-tested-value` is only for a `claim_type='absent'` extraction whose tested value is still to find by backward citation mining; a doubt it cannot name is a GAP until the owner extends it).
- **Held figures (Opus-class or above, `CLAUDE.md` §6).** For each figure the answer's note names as held, either judge
  it the same case, or record the condition that makes it a special case (`relate-extraction --relation condition_on`),
  or leave it held.
  - **Judge only where the two figures are about the same element, setting and measurement, for every group they are
    recorded for.** `--judged-reason` says which they share, in three words or more.
  - **First look for a recorded finding of worse results at the more accommodating value** (owner 2026-11-14; OD-58: a
    research publication or clinical guideline states a disabled person has more difficulty at it). Where there is one,
    record no judgment. The engine makes no such test: the session does.
  - `relate-extraction --from <held figure> --relation same_case_as --to-extraction <a figure stating the answer>`, with
    `--quote` from the held figure's own source. The writer refuses another unit, a figure that asks less than the one
    it is judged to, a parameter with no direction, a pair one of which conditions the other, and an edge to a figure
    that states a live answer: `retire-specification`, add the edge, determine again.
  - A judgment found wrong is withdrawn, never deleted: `relate-extraction --withdraw <relation_id>
    --withdrawn-reason "..."`, refused while the judged figure supplies a live answer.
- `add-population-match` grades **identity only** (R13; children, general population, no participants are PROXY); ICF
  and access-need attribution live on the extraction's lens links (`v_live_lens_links`, one row per code). A second grade for the same source and
  population is a contest, written with a NOTE, never refused (CLAUDE.md §4).
- Failure, harm and inadequacy (R7) about a **parameter's value** are first-class rows: a `figure_role='finding'`
  extraction with the verbatim claim and `--harm-finding` (a typed flag; only a finding can carry it), **plus an
  `insufficient` edge in the same call** (`--relation insufficient`, with its quote, to the figure the source says is
  not enough, e.g. a code value, by `--to-extraction` or `--to-label` + `--to-kind`); the writer refuses the flag
  without the edge. Harm **not tied to a parameter** (a room-type or whole-route failure) has no judgment row, because
  judgment rows are keyed on a parameter: it is `log-search`'s or `add-candidate`'s `harm_finding` at research, plus
  a GAP naming it so it is not lost.
- Output must be usable without re-reading the source: render and determination read the typed row and its locator.
- Checks: `scripts/audit/judgment_handoff_shape.py`, `scripts/audit/extraction_relations_integrity.py`,
  `scripts/audit/adjudication_integrity.py`, and `scripts/audit/verified_scan_integrity.py`, which examines every live
  extraction and prints three classes, each with its remedy: VERIFIED-WITHOUT-FULL-READING, SOURCE-NOT-VERIFIED and
  NO-COVERING-READING.

## 5. synthesis — read rows against each other
- For each parameter cluster ask which **other** parameters, populations or equipment change it (swept-path figures for
  different wheelchairs set different turning spaces, corridor widths, door approaches). File each dependency as a
  **typed edge between extractions** where one figure is computed from or conditioned on another, which may cross
  parameters (`derive-extraction`, `relate-extraction` with `condition_on` / `derived_from`; a `condition_on` edge runs `--from` the claim that holds only under the condition, `--to` the condition, and an edge arriving at a claim conditions nothing; the writer refuses the reverse of an existing pair, and an edge from a row that governs a live determination and has no such edge yet), and as a `connections` row
  (`connection-discovery`) for the narrative: its targets are typed flags (`--parameter`, `--target-slug`,
  `--identity`, `--extraction`, `--methodology`); four are foreign keys, `--methodology` is a name with no table. The
  id is computed (omit `--con-id`); the type sets the arity the writer holds (`CROSS-PARAMETER` and
  `COMPOUND-INTERACTION` two or more parameters, `CROSS-POPULATION` two or more identities, `METHODOLOGY` one
  `--methodology`), and a type the CHECK admits that the writer holds no arity for is refused by name; a duplicate type
  + target set is refused; a merged or retired parameter is refused; `--confidence` is `connections.confidence` (`add-connection
  --help` prints it) — a relationship with no direct evidence is a CR gap. `add-conflict --parameter-id` where populations pull opposite ways
  (`cross-population-conflict-mapper`; the pair is ordered by the writer). `connection-discovery` in
  category-crosstest mode (a prose mode, not a CLI) enumerates every pair in a cluster so none is skipped. An edge
  across two sources needs `--cross-source <reason>`. Each side of a conflict is a group in the three lenses
  (`--identity-a`, `--icf-a`, `--needs-a` and the same with `-b`, at least one per side; `ALL` is refused, and a side
  naming no group or the same group as the other is refused). No code reads `connections`, `connection_targets` or
  `conflicts` yet: their reader is the operator at the adversarial pass. The owner has answered that the determination
  works from syntheses (OD-147, `grep -n -F "Owner answers 2026-12-14 (fourth)" references/project-standards.md`); its
  reading, unratified, makes recorded conflicts and connections inputs to what the determination shows while the marker
  stays by the tier of the evidence, and its ACTION (3) names the engine reading them as a tooling change. That change
  is not built while both tables are empty (derive: `SELECT count(*) FROM conflicts`, and the same for `connections`):
  until it is, read them beside the determination at the adversarial pass and flag a cell they bear on.
- **A lead met while reading rows against each other** (a source or standard named in passing) is recorded, never
  held in the session record alone: `add-locator` for the lead itself (omit `--ref-id`), and `log-search --origin
  incidental` for a query run to chase it (a non-planned origin takes no `--target-tier`, `--target-evidence-type` or
  `--target-scope`). It re-enters research (§2); say why in the session record.
- **Independence.** Sources sharing a root are one source. `v_value_independence` and `external_root_registry` hold few
  rows; where empty, trace shared roots from the citations by hand. `supersession-audit` → `add-supersession-check`.
- CLAUDE.md §6 reserves best-practice synthesis to Opus-class models; no database object of that name exists, so apply
  the floor to all prose you author at this stage [ASSUMPTION: its intended scope]. Reasoning documents need an attestation.

## 6. specification — the most accommodating value found, not the most common
- The state is **computed**: `python3 scripts/assess/assess_cell.py --db $S/guidebook.db --emit-sql <file>
  --parameter-id N --slug <slug> --identity|--icf|--needs <code> --session <STEM> --stamp <ISO instant>
  [--report-json <file>]` per cell on the scratch DB (it takes `--db`, not `GUIDEBOOK_DB_PATH`; it writes the convergence
  row and the determination together; `--slug` names an existing topic, `SELECT slug FROM slugs`, and selects no
  evidence, and a slug that does not exist is refused). **A cell** is a parameter × the lens codes given (`specifications`' unique
  row identity); a figure reaches a cell only through the live lens links written on it (`v_live_lens_links`; an identity code counts through its `parent_code` chain: a parent's cell gathers its descendants' figures, once each, and a child's only its own, T-055): every
  lens the cell states must be among them and a lens it leaves NULL imposes nothing; a lens no figure of the parameter
  carries has no cell (the engine refuses and writes nothing; if the lens is relevant, raise the gap at judgment with
  `add-gap`). Do not hand-assign. Review its output against these tests; a failure is a gate or a
  GAP, never a hand edit. A re-run for the same cell is refused: `retire-specification` first. When the
  session that retired it runs the cell again before the retirement is saved to the database and nothing stored differs, the retired row stands again and no copy is written; a saved retirement stays.
  1. Name the **most accommodating** value found in practice, read by the parameter's direction. `contested` means no
     single value: show the spread with each population's direction. Frequency is never evidence; the steepest value a
     code allows is never highlighted. The engine takes the headline from the governing claims with no outgoing
     `condition_on` edge and lists the rest as branches (OR-2, 2026-10-29): it is empty ("piecewise only") when every
     governing claim is conditioned, so a gentler value that holds only under a condition is a branch and may be the
     gentlest value found yet not the headline. Whether that sits with "the gentlest value is the gentlest value" and
     "never by highlighting the steepest code value" (2026-10-30) is an open owner question (OI-55 (9)): read the
     headline and the branches together and flag a case where they pull apart, do not rule on it. A cell with no direction, whose figures would give a value under either direction, is
     `pending` with no marker and names `set-parameter-direction` in its gap (OD-144: no circle beside no number); a
     cell empty for another reason (every claim conditioned, OR-2; no numeric claim) keeps its state. A parameter whose direction names no source (derive it as in stage 1) is read by that direction as the project's own
     judgment while every figure held sets the limit on that side and no conflict is recorded on the parameter; the report says whether the direction is ours and
     whether it has lapsed, and the value's note carries it (OD-187).
     A figure that asks for more, from a source that does not fix the state, is not the headline: the value's note names
     it as held, and it takes the headline only through a `same_case_as` judgment (stage 4). A limit the answer states on
     its other side stays; a judged figure that limit cannot hold is named in the note.
  2. **Code is the weakest tier, not disqualified** (Option A, tier-system §8; ledger 2026-10-30, ratified). A
     determination resting on T4–T6 alone is `stated` at its tier's marker (`tier-system.md` §5: ◐ for T4, ○ for T5
     or T6), from one source up, with the code-derived flag and the convergence-not-evidence caveat, and is **never ●**
     (owner answer 2026-12-14 (seventh), OD-96: "Code-only answer is stated. Code is acceptable and can be used to
     ground specifications."; no count of sources or jurisdictions holds it back, OD-153 as the rulings guide applies
     it; a cell on grey sources alone is `pending` and its specification is not rendered: OD-97, answered 2026-12-15). Read the report, not one flag: `regulatory_stratum_only` is 1
     on a code-only basis, and `code_floor_only` on a T6-only one; once an anchoring-tier finding supplies the
     direction the engine writes a proxy determination (`rests_on_proxy_inference` 1, `tier_basis` ending
     `(proxy_inference)`), sets `regulatory_stratum_only` to 0 and stays `provisional` (owner 2026-09-16, ACTION 1),
     at the code's marker. Evidence that improves on it (academic
     research, clinical guidelines, advocacy and lived-experience work) replaces it and earns the stronger band. If
     the engine labels a code-only cell otherwise, that is an engine defect: tooling PR.
  3. **What the engine leaves out, and why** (each is a `specification_extraction_links` row with role `excluded` and
     its `exclusion_reason`, read through `v_determination_provenance`): a figure "not stated in this cell's lens"
     (no live lens link of it carries every code the cell states; an identity code counts through its parent chain, so a
     figure linked to a descendant reaches the parent's cell); a figure whose `extraction_status` is
     `contradicted`; a figure of a source not recorded English whose `claim_text` has no current `translated` or
     `reviewed` English translation of its present text (owner 2026-12-14: "everything needs to be translated in order
     to be usable"; machine translation counts); and a figure of a source with no recorded language. Translate, or
     record the language, and run the cell again. **Each thin figure** (one reaching the cell only by contextual lens
     links that name no connecting source, OD-140) gets its own OPEN gap keyed by parameter and lens, whatever the
     cell's state, and a re-run does not file it twice.
  4. The recorded rationale is the derivation (which sources, what they state, the rule version), not an endorsement.
- `raise-determination-gate` caps a cell at provisional; with `--verdict QUESTION` (no source, no tier) it records an objection to a published cell, which flags the cell and never caps it. One finding is one gate: raise the
  same words once per lens it concerns and the writer adds each lens to the open gate that holds them.
- Checks: `scripts/validate_evidence_state.py`, `scripts/audit/derivation_handshake_integrity.py`.

## 7. render — read from the database at render time; commit nothing generated
**Read first (merged PRs on the display of a specification item):** PR #205 (`workplan/2026-10-30-ramp-spec-pages/`:
`owner-rules/spec-page-requirements.md`, `reports/spec-page-design-requirements-2026-10-29.md` R1–R32 (R11 and R16's colour clauses are superseded; R17–R32 are the
ramp pilot's), `reference-pages/README.md` for the rendered v3 pages, the WCAG audit and defects reports); PRs #207 and #208 (`RENDER-DECISIONS-AND-PIPELINE.md` D1–D20 and the ledger entries "Owner
rulings 2026-10-30", "Owner statement 2026-10-30 — radical transparency" and "Owner statements 2026-12-02 and 2026-12-04", `references/project-standards.md`);
PR #210 (`RENDER-CONTRACT-parameters-3-and-12.md`: elements E0–E16, rules C1–C11, invariants I1–I6). **No specification
renderer exists** (derive: `ls scripts/generate/`); `scripts/generate/owner_browser_build.py` builds the owner's
review page, not a specification page, and the page build (T-5 of `workplan/2026-10-23-pipeline-resolution-workplan.md`)
is not built. Until it lands, this stage is walking the contract by hand against the database and writing the
findings to the session record. The contract is a DRAFT; its section 8 positions are proposals. Apply, as ruled:
- **Stage order and what a page computes (owner 2026-12-04: "Do not compute until specification stage.").** Run `scripts/assess/assess_cell.py` only
  after judgment and synthesis for the cell. The page shows each determination as specification computed it and lists readings; it
  computes no minimum, mode, median, maximum or other summary of code figures (OD-63; T-124).
- **No committed file and no static generator.** The renderer selects, groups, counts and formats; it never composes a
  value (C2). Write previews outside the repository (the harness scratch directory), never to `scratchpad/<STEM>/`,
  which rule 6 commits; publish only if asked.
- **Voice (C9):** say what a source states, where, and in what state; no "should" or "must" of the guidebook's own.
  Quote the source's sentence verbatim with attribution, with its English rendering from `translations` beside it; the
  render table (OW-1) does not exist yet.
- **Lenses:** a reader-lens and the disability-lenses (identity, ICF, access need); controls come before the information.
- **Master comparison table:** one row per in-scope jurisdiction (the jurisdictions of `v_research_scope`),
  alphabetical, standard and edition under the row, detail one click away, every claim row
  listed with tier, evidence type, population-match grade, locator and `extraction_status`. **No row without a
  value**; the gap is stated under Gaps. A cell with no determination prints its gap. What the data cannot yet supply
  (jurisdictions with no extraction, tier 4+ sources with no `standard_number`, sources with no population match,
  untranslated quotes) is research, filed as GAPs, not patched in the renderer.
- **State:** "covered" means read, extracted and verified (`extraction_status` as stored, and
  `scripts/audit/verified_scan_integrity.py` prints, by class, VERIFIED-WITHOUT-FULL-READING (verified rows no full
  reading covers), SOURCE-NOT-VERIFIED and NO-COVERING-READING); provisional is a stage;
  print "read, none yet verified" while that is true. Markers in words beside the symbol (C3a); Co-1 labelled Co-1,
  co-primary with T1; superseded sources shown as superseded (C10); a Co-1 statement derived from the data, never typed.
- **Citations:** APA, alphabetical by first author's last name, full author lists, DOI links, each with its "cited on"
  list, from `evidence_sources` and `evidence_source_authors` (`bibliography-compiler`). A field with no writer
  (stage 3) prints "not recorded". Provenance footer: schema version and database sha256.
- **Accessibility:** WCAG 2.2 AA is a precondition and wins over aesthetics; never self-certify, state only the tests run.
- **Sources of rows:** `v_best_practice` (the live `stated`/`provisional` determinations; it shows a code-only one at its tier's
  marker since migration 117, per OR-7, and as `stated` since OD-96) and `v_determination_provenance`. A `pending` cell is live (`retired_at IS NULL`) but
  not in `v_best_practice`. The trace from a determination to its sources is `v_determination_provenance`, filtered on
  `role` (the values of `specification_extraction_links.role`: governing, conditioning and excluded, with
  `exclusion_reason`). `v_best_practice.governing_refs` is frozen history: it is set on rows written before its writer was
  retired (derive: `SELECT specification_id FROM specifications WHERE governing_refs IS NOT NULL`), and the column stays
  because committed data migrations insert it (derive: `grep -l governing_refs scripts/migrations/data_*`). The sources
  a determination rests on are its `specification_source_links` rows with role `governing`, read through
  the governing_refs function of `scripts/dbcore.py`; read those, and the view per row with its role, never the column. A view with 0 rows proves
  nothing; when no live specification exists the page can show only evidence and Gaps (contract section 7).
- **No check examines rendered output** (`register-invariants` has `check: null`): walk contract invariants I1–I6 by hand.

## 8. adversarial audit — a separate critic, then repair
`/adversarial` (the `antagonist` agent; never self-review). The critic's closing `json adversarial-findings` block,
the rule that its transcript is committed before the pass is recorded, and what "covered" means (a row per lens, at
least one `SURVIVED` row naming a committed artefact) are defined in `.claude/agents/antagonist.md` and
`.claude/commands/adversarial.md`: read both. Derive the lens set —
`python3 -c "import sys, sqlite3; sys.path.insert(0, 'scripts'); import dbcore; c = sqlite3.connect('file:data/guidebook.db?mode=ro', uri=True); print(sorted(dbcore.check_values(c, 'adversarial_findings', 'lens')))"`
— and assign each to a question, omitting none:
- **Accuracy:** stored bibliographic fields against the payload bytes, figures against locators, existence. L1, L2, S2.
- **Logic:** shared roots, tier, population fit, contrary evidence, frequency or code standing in for evidence,
  posture. L3–L7, L8 (was a zero-yield search well-formed), S1, S3.
- **Sequence:** every pointer resolves to an earlier stage's row; no extraction on an unadmitted or unverified source;
  no determination without direction and extractions; no stage verified after its consumer ran. `S4-sequence`.
`close-adversarial-pass --pass-id N` refuses a pass with a lens missing, with no SURVIVED row, or with a SURVIVED row
whose artefact resolves to no existing file (lead the artefact with one repo-relative path to a committed file). It does
not know which pass the owner holds open (pass 1 by the 2026-09-27 ruling, pass 2 by the plan approved 2026-10-01): you
are the gate. Then `/batch-done`. **`from-evidence` still faces its blocking gates:**
R17 (a logged search per admission), R1 (a Co-1/Co-2 search or source, or a reasoned `CO1-NOT-APPLICABLE` in a search's
`findings_note`) and R2 (`citation_mining` rows for admitted T1–T3 anchors). `scripts/audit/research_batch_dod.py
--session <STEM>` scopes R2 and R17 to this session's admissions; for a source admitted by an earlier session they
examine nothing here, so run `--all` (measured against the ratcheting baseline) to see them. Mine the anchors; R10
fetches leave WebFetch ledger lines that `search_log_completeness` reads.

## Resume and exceptions
Resume from live state, not memory: `/orient`; deferred acts, with their age (`select * from v_deferred_acts order by deferred_at`: searches, mining passes, readings, and observations whose latest adjudication is `DEFERRED`); unadjudicated observations (`observed_terms` with no
`term_adjudications` row); `scripts/audit/scan_debt.py`; open follow-ups (`extraction_follow_ups` with `resolved_at`
NULL); parameters with extractions and no live specification (`specifications` with `retired_at IS NULL`; "best
practice" is the `v_best_practice` subset); terms adjudicated `NAMES-NEW` that are neither a parameter nor declined
(`term_adjudications` left-joined to `base_parameters` and to `parameter_declinations` where `revoked_at IS NULL`: a
revoked declination no longer declines the term). The scratch DB is disposable
and the canonical sha256 does not move until the migration applies, so a mid-batch failure costs only the unemitted
rows. A blocked source: Wayback, else admit UNVERIFIED with its `--processing-blocked-reason` (§3). A zero-yield search is
a completed unit of work. Finish: `scripts/preflight.sh` once, `run_checks.py --selftest` after any rename, commit
scratchpad and transcripts (rule 6), open the PR last and unsubscribe_pr_activity at once (rule 9); research rows
and tooling ship in separate PRs (rule 10).

**When a writer refuses** (Layer 2 protocol; the capture is Layer 1, the `/batch-done` rule Layer 0): acknowledge (correct the call and write the row, if the refusal was right), or refuse-and-park (keep the refused argv, file a gap naming what is held back and go on: the batch is not held up), then replay (the parked content is written through the sanctioned writer in a later research PR, after the tooling PR that closes the gap has merged, rule 10). A row a writer refused for breaking a rule is corrected at the call and never written by hand (OD-129); the content waits in the refusal record. For a cell no verb reaches, see research-run step 6. Every refusal a writer makes under the running `--session` is kept, its sentence and its argv, in `scratchpad/<session>/refusals.jsonl` of the checkout the writer ran from (a writer run from a worktree records into that worktree's scratchpad, under that worktree's `scratchpad/CURRENT`): a refusal, a usage error (an unknown vocabulary term is one: park it) and a crash. `emit_batch_sql.py`, `migrate_db.py`, `page_image.py`, `full_text.py` and `retrieval_log.py` keep what they write to stderr when they fail there too. `python3 scripts/audit/refusal_register.py list` shows what the batch met (it exits 2, NOT RUN, when `scratchpad/CURRENT` names no existing `session_YYYY-MM-DD-...` folder) and `dispose` records what became of each by its id: retried (the corrected call succeeded), parked (with the gap's id, which `list` checks again each time: a closed gap puts the refusal back) or waived (with a reason of at least ten characters).

**The issue register** (owner, 2026-12-23; migration 180). At the start of a run, `python3 scripts/db.py issues --open
--match <tool>` lists the known problems of a tool, those met in the most
sessions first, with those closed and met again since, and `issues --gap-id G` shows how it was
got round before. During the run, a problem no writer refused goes to `issues.jsonl` (a blocked retrieval does so by itself) and each cell changed by hand to
`spot-repairs.jsonl`, in the session folder. At the end, `db.py load-issues --folder scratchpad/<session>` files both,
with the refusals, under one row per problem; the count is computed. A label recorded wrongly (an alias type, a clause
label, a search's slug, language or absence class, an edition or ISBN, the note on a candidate, reading, lens link, population match or connection, a phrase's locator, a harm flag missed on a candidate, the note on a year, a topic link, a
citation mining or a gap, the reason for a direction, a figure's setting, notes or clause place)
needs no hand fix: `db.py correct-cell`; nor does a figure's section or page, its root, `echo_of` or measurement paradigm:
`db.py amend-extraction` (`--clear` empties a wrong root or `echo_of`).
