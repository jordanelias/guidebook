# Critique 1 of DESIGN.md: interrogation for correctness and logic

**Status: Opus-class interrogation, round 1, under the owner's instruction "Opus to interrogate Fable plan, discuss with
Fable as to correctness/logic, reconcile and then rewrite accordingly." Not the owner's words. It builds nothing.**

`Q(sql)` as in the design: `sqlite3.connect('file:data/guidebook.db?mode=ro', uri=True).execute(sql)`, read on 2026-12-15
at `PRAGMA user_version` 176 (HEAD `963d3ee4`, working-tree `data/guidebook.db` modified by an open data batch). Re-run
every command; trust none of the results (rule 7a). Counts by severity are derived from this file:
`grep -c '^\*\*Severity: HIGH' CRITIQUE-1.md` (and MEDIUM, LOW).

Each challenge: the design's claim; the challenge; the evidence; severity (HIGH = wrong, or contradicts a ruling;
MEDIUM = a hole; LOW = a nit); what Fable must answer or what I would require. Worst first.

---

## Challenges

### C1. "Fired an attested form" is the searcher's own unchecked assertion, and the whole stopping rule rests on it

**Claim.** §5.2: a search counts only if it "Fired an attested form of the term, in the unit's language", read from
`search_execution_forms`; §1 table: "English-bias in term choice | §4 ... seed-only searches never count toward stopping".
**Challenge.** `log-search --form-id` checks only that the form exists and that its language equals the search's
language. It never checks that the form's words occur in `query_text`. A run can attach any attested form id of the
language to any query (a seed query, a handle-only query, a query about another term) and that search becomes
"counted" for the unit. V ("every attested form ... fired"), the counted test, the query-family triple (which contains
the form-id set) and G2's `genuine_absence` refusal all read this one self-typed edge. The design's answer to English
bias and to query-shape failure therefore reduces to the searcher's word.
**Evidence.** `scripts/db.py`, `log_search`, the block after the comment "The forms this search fired, resolved BEFORE
the execution row is written": refuses an unknown `form_id` and a language mismatch, nothing else.
`Q("select count(*) from search_execution_forms")` → 0, so no existing row tests the edge either.
**Severity: HIGH**
**Require.** `log_search` refuses a `--form-id` whose alias, normalised as `retrieval_log.normalise_quote` normalises a
quote, is not a substring of the normalised `query_text`. That is one refusal in an existing writer, and every derived
test in §5 then reads a fact instead of a claim. Fable to say whether any form may legitimately be "fired" without its
words in the query (a stemmed or truncated form, a script variant) and, if so, how that is recorded rather than asserted.

### C2. Plan-before-run "proven by manifest line order" proves nothing: the run writes both lines, and can set the stamp

**Claim.** §2.3: "The manifest is append-only, written by the tool and never by the model, stamped to the second ...
Line order in one file is an ordering ... The threat is rationalisation, not forgery: forging needs hand-written SQL,
which rule 3 forbids." G1: `log-search --plan` "refuses unless the plan line precedes every linked result artefact's
line"; [ASSUMPTION] the result list is saved by `retrieval_log.record_file` for a connector's response.
**Challenge.** (a) The "tool" is a Python function the model calls whenever it chooses. The result artefact for a
connector search is written by the model, after it has read the results, by calling `record_file`. Sequence: run the
connector search, read the results, call `plan-search` with a prior that fits them, then `record_file` the response.
The plan line precedes the artefact line; the refusal passes; the prior is a rationalisation. Line order proves the
order of two writes the run controls, not the order of plan and search. (b) `fetch`, `derive` and `record_file` all take
a caller-supplied `stamp=` that becomes `retrieved_at`, so even the timestamp is the caller's. (c) The manifest is a
JSONL file, not the database; rule 3 does not reach it, and rule 3 is itself amended to allow logged spot repairs.
(d) A witness the run does not write already exists and the design does not use it: the PostToolUse hook
`.claude/hooks/record-command.py` appends a line with the hook's own timestamp and a `response_sha256` for every
WebSearch and WebFetch call, and `scripts/audit/search_log_completeness.py` already matches those lines to
`search_executions.query_text`.
**Evidence.** `grep -n 'def fetch\|def derive\|def record_file\|stamp or _now' scripts/research/retrieval_log.py`;
`sed -n 175,215p .claude/hooks/record-command.py` (`web_record`); `search_log_completeness.py` docstring ("THE WITNESS IS
THE HARNESS, NOT THE AGENT").
**Severity: HIGH**
**Require.** The plan must precede a line the run does not write: the harness ledger line of the search call. Smaller
than the design and closer to §8's order: no `plan-search` verb, no manifest plan line, no `plan_sha256` column. Instead
`log-search` writes the row (query, target, prior, forms) **before** the search, with result columns pending, and an
existing amend path fills the results; `search_log_completeness` (already registered) fails a WebSearch ledger line
whose timestamp precedes its matched row's `created_at`. Fable to answer: (1) what stops the sequence in (a) under the
design as written; (2) why the plan and query should live in the manifest as well as in `search_executions` (two homes,
rule 5); (3) what the witness is for MCP connector searches, which leave no harness line (C12).

### C3. Every input to "new" and "counted" is typed by the party being judged; "the routine types nothing" is false

**Claim.** §1: "Declaring done to finish | §5: the state is computed; the routine types nothing." §5.3: "The class is
typed by the searcher, so the count must not rest on it alone."
**Challenge.** The state is computed from columns the routine types: `disposition` (an `OUT-OF-SCOPE` candidate is not
new), whether a candidate is staged at all (an unstaged result is not new), `results_found` and `results_screened`
("Fully screened" is `results_screened = results_found`, trivially true at 0 = 0, and the run types both),
`absence_class`, `engine` (C4) and the form ids (C1). A run that wants a unit closed does this: three narrow
queries on attested-form ids (C1), each returning nothing or typed as returning nothing, each classed `genuine_absence`
(permitted once a form id is attached), on two "engines" (C4), with distinct form-id sets (three families); then marks
pending candidates `OUT-OF-SCOPE`. V, S, R and P all hold. The incentive the rule creates points to narrow queries and
empties, the opposite of the owner's "Please increase your searching intensity." (2026-11-28, PS:9085). Nothing in §5
asks for evidence that a counted empty was empty (the harness `response_sha256` exists for web searches) or that an
unstaged result was screened.
**Evidence.** `Q("select count(*) from search_executions where results_screened = results_found")` → 269 of 345: the
equality is the usual state, not a sign of screening. R7's own `resolution:` in `governance/research-contract.yaml`
records batch 23 meeting a typed ratio "by recording rather than searching".
**Severity: HIGH**
**Require.** Fable to list, for each of V, S, R, P, the columns it reads and who types each; then either tie each typed
input to an artefact the run does not write (the harness ledger line and its response hash for the empty; the saved
result list for the screened count) or name the adversarial-pass subject that reads it, and drop "types nothing".

### C4. The "proven index" and "distinct engines" tests are vacuous on today's engine values

**Claim.** §5.2: "The index is proven for the language: some search on the same `engine` and `language` has a live
admission edge"; R: "at least *E* distinct engines"; §5.3: the proven-index test "derives wrong-index from the log".
**Challenge.** `engine` is free text with no CHECK (the design says so in §2.1 and keeps it). `web`, which is not an
index but whatever a general web search returns, already holds a live admission in every one of the 14 in-scope
languages, so it is "proven" everywhere and the guard excludes nothing on the dominant engine. *E* = 2 is met by
spelling (`web` and `websearch`) or by values that are not search indexes at all (`retrieval_log.fetch`, `manual`,
`pdf-bibliography`, `source_locators`). A query family (`engine`, `target_evidence_type`, form-id set) is varied by
permuting the form subset. Proven for a language is also not proven for a topic: one Swedish admission on any subject
proves `web` for Swedish building-code literature.
**Evidence.** `Q("select upper(se.language), se.engine, count(distinct sa.ref_id) from search_executions se join
search_admissions sa using(exec_id) where sa.retired_at is null group by 1,2")` → `web` present for DA DE EN ES FI FR IT
JA KO NL PT SV ZH (NO via `lovdata`); `Q("select engine, count(*) from search_executions group by 1")` → 25 distinct
values, `web` 223.
**Severity: HIGH**
**Require.** Fable to say what *E* and *F* measure once `engine` is free text, and either give `engine` a CHECK (its own
column comment already lists the vocabulary: `pubmed|crossref|scholar|biorxiv|medrxiv|consensus|web|registry|manual`)
with a derived flag for "is a search index", or drop *E* and the proven-index test rather than keep guards that pass
everything.

### C5. `required_strata` drops half of T2, the DPO stream R1 exists for

**Claim.** §5.2 table: `required_strata` = `co1, sr_meta, co2, clinical, code`, "R1's three, then research and the
regulatory stratum"; §3.1: "the list never offers a `clinical` search while a `co1`, `sr_meta` or `co2` search is
un-run".
**Challenge.** R1 is "Co-1 / T2 / Co-2 pass FIRST - no exceptions". T2 has two streams: (a) systematic reviews
(`sr_meta`) and (b) "named-organisation evidence-based standards (DPO guidelines, professional-body standards)",
target type `standard_eb`; and "an organisation's restatement of a norm is T2" (owner, 2026-12-07). Mapping T2 to
`sr_meta` alone lets the worklist order, and the stopping rule accept, a unit in which no search ever sought a
disabled people's organisation's guidance: the evidence the contract puts first. The list also omits `national_fw`
(T5) and `grey`, so "the regulatory stratum" is T6 only.
**Evidence.** `governance/tier-system.md` §1, row T2 ("`sr_meta`, `standard_eb`, occasionally `co2`") and row Co-1;
`search_executions.target_evidence_type` CHECK; `governance/research-contract.yaml` R1 `resolution:` (T2 restored
precisely because dropping it narrowed a three-part obligation).
**Severity: HIGH**
**Require.** `standard_eb` in R1's ordered part and in `required_strata`; Fable to justify each other value included or
left out against `tier-system.md` §1, and to state who judged the list (rule 8: a typed subset of a CHECK needs a named
judge and reason).

### C6. A parameter can be "exhausted" without one search for any named group, so the thin rule fires unsearched

**Claim.** §4.3: "A unit is not multiplied by identity, need and ICF ... Multiplying units by lens would repeat the
traversal D-0184 rejected." §3.4: a parameter is exhausted when every unit is `saturated`.
**Challenge.** D-0184 rejected a traversal for the determination's key, not for searching. The research contract
says, for searching, "Cross slug x EVERY lens: identity / access-need / ICF" (R4, phase while-searching). The owner's
thin rule for an unnamed group holds "if and only if there is no existing literature that can be found which connects
the unnamed group to the figure" (2026-12-14, PS:9896), and "All evidence recorded needs to be understood in context
of all people ... across all lenses" (PS:9895). Under the design a parameter's units can all saturate on searches that
name no group; the parameter is then "exhausted" and the thin mark applies to every group no search ever addressed.
That is "a pair not yet searched is not evidence of absence" re-opened one level down: a group not yet searched for.
**Evidence.** `governance/research-contract.yaml` R4 `hook:`; `governance/owner-rulings-guide.md` §2b row "When is a
value for an unnamed group thin?" and T9; nothing in §5.2's four conditions reads `identity_code`, `icf_code` or
`needs_code`.
**Severity: HIGH**
**Require.** Fable to answer: what search, under this design, establishes that literature connecting group G to
parameter P "cannot be found"? The smallest answer I can see is not a lens multiplier on units but a separate,
derived condition read only where the thin rule is applied: a group's absence for a parameter is claimable only after
at least one counted search naming that group's lens code (or its Co-1 organisations, route D) in each language. If
Fable disagrees, it must reconcile its reading with R4's text.

### C7. Missing vocabulary blocks searching for almost every unit, against "There are no blockers."

**Claim.** §3.2: `no_vocabulary` "Offers a vocabulary task, not a search ... A seed search may run and its finds count;
its empties do not". C2: "Only units the `worklist` offers. An off-list search is logged `--origin incidental`". §1:
the unattested languages are "IT, JA, KO, NL, NO, PT, SV, ZH".
**Challenge.** The eight-language figure understates the state badly. Attested forms exist for 14 of 106 terms, 17 forms
in all, and English has 9. So 120 of 4,876 term units and 111 of 966 parameter units have any attested form: the
worklist would offer a vocabulary task, not a search, for roughly nineteen units in twenty, English included, and a
search a run makes there is "off-list". That makes missing base vocabulary a blocker of research, which the owner ruled
it is not ("There are no blockers.", 2026-12-06, OM-12:654; guide §2d "Missing base terms block research?"), and with
5 of 102 code leads retrieved, route E (the design's "entry that does not depend on what earlier searches found") is
far from ready. The term's own `canonical_en` is not treated as a form at all, though the owner said "you obviously can
have English words for these rows" (2026-11-06, PS:5204).
**Evidence.** `Q("select count(*) from terms t join v_research_scope v where exists(select 1 from v_attested_term_forms
f where f.term_id=t.term_id and f.language=v.language)")` → 120 (of `106 × 46` = 4,876);
the same over active `base_parameters` → 111 of 966; `Q("select language, count(*) from v_attested_term_forms group by
1")` → DA 2, DE 1, EN 9, ES 2, FI 1, FR 2; `Q("select status, count(*) from research_code_leads group by 1")` →
REFERENCE-ONLY 97, RETRIEVED 5.
**Severity: HIGH**
**Require.** The worklist offers a seed search (E4: flagged search aids) **and** the vocabulary task for a
`no_vocabulary` unit, in R1's order, so research proceeds while vocabulary is attested; a seed search is on-list. Fable
to restate §1's step 3 row with the unit-level figure, and to say whether `canonical_en` of a catalogue-minted term
(CSA or ISO wording, `terms.catalogue`) is an attested English form.

### C8. The cap is stored as a prose prefix in `deferred_reason`, and then loops

**Claim.** §5.4: at the cap the routine writes `log-search --deferred-reason "cap reached: <which of V, S, R, P is
unmet>"` ... "The view derives `stopped_at_cap` from the count and that row." §3.2: `stopped_at_cap` "Skips for this
run"; "A deferred search stands | Offers its re-run first (OD-45)".
**Challenge.** (a) A view that recognises a state by the text "cap reached:" at the head of a free-text cell is "a
prefix that says what the rest of the cell means", which the owner's schema-shape ruling forbids (`CLAUDE.md` §4, owner
2026-11-06: "we do NOT want to have data joined in cells"); the unmet conditions are a list in that cell too. (b) R6
defines `deferred_reason` as "DELIBERATELY NOT SEARCHED"; a capped unit was searched up to twelve times. (c) By §3.2's
own last-but-one row, a standing deferral is offered first, so the capped unit heads the next run's list: the cap does
not bound anything across runs. (d) The cap of 12 can sit below what V alone needs once a language holds more attested
forms of one term than fit in the remaining searches; the unit then can never be `saturated`.
**Evidence.** `governance/research-contract.yaml` R6 `hook:`; `CLAUDE.md` §4 "Schema shape"; DESIGN §3.2 table rows 4
and 5.
**Severity: HIGH**
**Require.** Derive `stopped_at_cap` from the count of offered/counted searches against `cap_per_unit` alone, with no
stored row, or (if a record of stopping is needed for the hand-off) say which typed column holds it. Fable to state
what the next run does with a capped unit, and what bounds work across runs.

### C9. Priority group above breadth starves Japanese, Korean and Chinese until P1 and P2 are exhausted

**Claim.** §3.1 keys: "3. The owner's priority tier of the jurisdiction" before "4. Breadth before depth: fewest
`counted` first ... This is what removes the English lead without ranking any language."
**Challenge.** Sorting by group first means a P1 unit with five counted searches sorts before a P3 unit with none.
JA and KO occur only in P3 pairs (JP, KR), ZH-CN is P3 and ZH-TW is in no group (NULL, which SQLite sorts first in
ascending order, so TW would lead or trail by accident of the NULL rule). No Japanese or Korean search is offered until
every P1 and P2 unit is saturated or capped. That contradicts "English is not to be prioritized, ie a foreign language
can decide an answer before English exists" and the expectation that research "for every topic [is] performed in all
listed jurisdiction languages" (OM-12:1123, OM-12:1126), and it rebuilds the harm §1 step 1 names. It also over-reads
the ruling (guide P4): the owner's answer (third) settles which jurisdictions form the groups; the ledger's reading 3
says order within and between groups is not addressed, and OD-155 (guide §4) says "The in-scope set is the priority;
any finer order within it is an ordering decision within the grant".
**Evidence.** `Q("select language, jurisdiction from v_research_scope where language in ('JA','KO','ZH')")`;
`references/project-standards.md`, "Owner answer 2026-12-15 (third)", readings 1 to 3; guide §4 row 155.
**Severity: HIGH**
**Require.** Breadth (key 4) above the group (key 3), so the group only breaks ties among equally searched units; a
stated place for in-scope jurisdictions outside the three lists (UN, TW); the ordering recorded as a delegated decision
with its reason (OD-79), not presented as the owner's.

### C10. The test, the fixture and the replay cannot go red against the thing that runs

**Claim.** §5.5: `test_saturation.py` over a pure function `unit_state(...)`; "A standing fixture: the 13 rows ... must
not be `saturated` under the rule"; a replay of "rule R alone" over the 168 searches of the deep topic.
**Challenge.** (a) §3.1 puts `state` in the view `v_research_units`; the test exercises a Python function. Two homes of
one rule (rules 5 and 8); the test can be green while the view the worklist and `cell-status` read is wrong. (b) The
fixture cannot fail: none of those 13 searches recorded a form or a plan, so none is counted under §5.2, and no unit
can be `saturated` whatever the rule says. (c) The replay is undefined: a search belongs to a unit only through the
forms it fired, `search_execution_forms` is empty, and the slug "is not a unit" (§3.1). There is no unit to compute R
over, and "R alone" drops the counted tests, so it would measure a different rule.
**Evidence.** `Q("select count(*) from search_execution_forms")` → 0; DESIGN §3.1 ("The term comes from the form fired,
never from the slug").
**Severity: MEDIUM**
**Require.** One home for the state: either the view computes it and the test runs the view on a scratch database built
from fixture rows (as `scripts/tests/test_search_log_completeness.py` does for its views), or the verb computes it and
the view holds facts only. Drop the fixture, or restate it as a case that can fail. Fable to define the replay's unit
(perhaps slug × pair for history only) or drop it and say the pilot is the only calibration.

### C11. A counted empty must be typed `genuine_absence`, which the record reads as "no literature", before exhaustion

**Claim.** §5.2: a counted search's `absence_class` is "not `query_shape_failure`, not `wrong_index`"; G2: refuse
`genuine_absence` without an attested fired form; §5.5: "The adversarial pass reads ... every `genuine_absence`".
**Challenge.** `log-search` requires an `absence_class` on every empty, so a counted empty is necessarily
`genuine_absence`. OD-138 (1) says "only `genuine_absence` records that there is no literature", while R14 and the owner
(PS:9989) say an empty is evidence of absence "only once every listed language-jurisdiction pair is exhausted; until
then it is a call for more research". The design forces the absence label onto every counted empty long before
exhaustion, and makes the adversarial pass read every one (thousands, at scale).
**Evidence.** `db.py` `--absence-class` help ("REQUIRED when --results-found is 0"); the column's CHECK (three values);
`references/project-standards.md` OD-138 (1); research-contract R14 `hook:`.
**Severity: MEDIUM**
**Require.** Fable to define `genuine_absence` for one search (well-formed query, proven index, nothing returned) as
distinct from "no literature" for a parameter (a derived conclusion at exhaustion), say where each lives, and size the
adversarial pass's subject.

### C12. Rank 4 is not "one pattern": the hook drops every tool but WebSearch and WebFetch

**Claim.** §6.1 rank 4: "PostToolUse matcher widened to the search connectors (one pattern in `.claude/settings.json`)",
read by `search_log_completeness.py`.
**Challenge.** `record-command.py`'s `web_record` returns `None` for any tool not in `WEB_TOOLS = ("WebSearch",
"WebFetch")`, and the Bash branch then exits because an MCP call carries no `tool_input.command`. Widening the matcher
records nothing. The audit reads only `tool == "WebSearch"` lines and the `query` field; MCP search tools name their
input fields differently. The real change touches the hook, the audit and their tests.
**Evidence.** `sed -n 175,230p .claude/hooks/record-command.py`; `grep -n 'tool") == "WebSearch"' scripts/audit/search_log_completeness.py`.
**Severity: MEDIUM**
**Require.** Restate rank 4's cost and readers truthfully; since C2's plan witness depends on it, say what the run does
on a connector before it lands.

### C13. Units for terms that are not parameters have no reader (§8)

**Claim.** §3.1: one row per `terms` row × in-scope pair; key 2 ranks parameters first; §3.4: exhaustion is per
parameter.
**Challenge.** Nothing in the design reads the state of a non-parameter unit: the thin rule and "no literature" are
judged per parameter, and the worklist ranks such units last. 85 of 106 terms are not active parameters, about 3,900
units with no consumer, each with its own condition set. §8: "Nothing is added without naming what reads it."
**Evidence.** `Q("select count(distinct term_id) from base_parameters where status='active'")` → 21;
`Q("select count(*) from terms")` → 106.
**Severity: MEDIUM**
**Require.** Restrict the view to parameter terms until a reader for other terms exists, or name the reader.

### C14. "New" is corpus-wide and disposition-driven, so broad queries starve a unit and dispositions close it

**Claim.** §5.1 (2): a search found something new when "it staged a candidate, disposition other than `OUT-OF-SCOPE`,
whose `lower(trim(locator))` no earlier candidate or source holds".
**Challenge.** Starvation: a `MISCELLANEOUS` or `REHOME` candidate (R7 sends off-slug material there) about an unrelated
topic resets the unit's run, so a broad query in a language with much unrelated literature never lets the unit close.
Gaming: the same candidate typed `OUT-OF-SCOPE`, or not staged, closes it (C3). A NULL locator is allowed by the schema
and the rule does not say whether it is new. The "relevance to the unit" that the run length is meant to measure is not
in the definition.
**Evidence.** `search_candidates.disposition` CHECK; `locator TEXT` (nullable); research-contract R7 `also_hook:`.
**Severity: MEDIUM**
**Require.** Fable to say whether a candidate resets only the unit whose forms the search fired when the candidate is
relevant to that term, how relevance is recorded without a new typed judgment, and how a NULL locator is treated.

### C15. Forms are per language, units per language and jurisdiction; scripts and regional variants are unaddressed

**Claim.** §3.1: `attested_forms` from `v_attested_term_forms` "for the term and language"; V: "every attested form of
the term in the language has been fired".
**Challenge.** `v_attested_term_forms` carries `jurisdiction`, and `term_aliases.usage_type` has `regional_variant`.
Under V a form attested only in a Swiss or Canadian instrument must be fired in every French pair (seven) and each new
French form reopens all seven; Chinese spans CN, SG, TW and UN under one code `ZH` with two scripts, so a TW traditional
form is "unfired" in a CN unit and vice versa. That is the question the owner's instruction asks ("what is a term across
languages") and §4.3 does not answer it.
**Evidence.** `v_attested_term_forms` definition (`sqlite_master`); `Q("select language, count(*) from v_research_scope
group by 1")`.
**Severity: MEDIUM**
**Require.** Fable to say whether V ranges over the language's forms or the pair's, how scripts are told apart, and why
reopening every pair of a language on one regional form is right.

### C16. The hand-off's English renderings omit the reviewer the owner requires before he reads them

**Claim.** §4.3 "Who adjudicates": "each non-English form is shown beside an English rendering that names who rendered
it; the rendering is for his reading and is never vocabulary."
**Challenge.** `CLAUDE.md`'s second never-wrong item: an English rendering "that records who translated and who reviewed
it, and when"; OD-30: a reader is shown only a translation reviewed by an Opus-class instance other than its translator
(guide §2d, §4 row 149). The owner reading the pull request is that reader.
**Evidence.** `CLAUDE.md` Goal, item 2; guide §2d row "Machine translation?".
**Severity: MEDIUM**
**Require.** The rendering goes through `translations` with a reviewer, or Fable says why a hand-off rendering is exempt.
The design's own [UNVERIFIED] on whether `translations` takes a `term_aliases.alias` row must be resolved first
(`source_table` has no vocabulary CHECK; the writer may still refuse).

### C17. OD-160 re-asked what the guide settled, and the body was not corrected after the answer

**Claim.** §6.3: "Looked up first in `governance/owner-rulings-guide.md`; these two are what it leaves open"; §3.3: "No
column holds it. The only record is prose ... Until answered, key 3 is skipped".
**Challenge.** The guide's §4 row 155 already applied the record ("Not a question for him"; the in-scope set is the
priority; any finer order is within the grant), which is guide pattern P1. After the addendum the body still states the
superseded facts (only record is the HANDOFF line; key 3 skipped). The OD derivation command yields 156 and "so 157",
then the questions are numbered 160 and 161; OD-162 is now taken by another question.
**Evidence.** guide §4 row 155; DESIGN lines 181-187, 391-399; `grep -rhoE 'OD-16[0-9]' references/project-standards.md`.
**Severity: MEDIUM**
**Require.** The reconciled design rewrites §3.3 from the answer and the ledger finding, and drops the derivation line or
makes it agree with the numbers used.

### C18. `saturation_signal`: the retirement is safe, but say what reads it and do not recreate a view for nothing

**Claim.** §1 step 9: "typed, undefined, read by one view"; §6.1 rank 1 recreates `v_coverage_jurisdiction` without it.
**Challenge.** Correct as far as it goes: the writer is `db.py` `--saturation-signal`, and the one reader is
`v_coverage_jurisdiction.saturated` (migration 176), which nothing in `scripts/` reads. Retiring the flag loses nothing
the book uses. Recreating the view is a schema migration whose only effect is to drop an unread column; leaving it
(NULL forward, rule 5's order) is smaller. OD-151's "judged and recorded per search log" is met by a rule computed on
the search log; say so in one line.
**Evidence.** `git grep -n saturation_signal -- scripts ':!scripts/migrations'`; `git grep -n v_coverage_jurisdiction -- scripts .claude skills`.
**Severity: LOW**
**Require.** Retire the flag in the writer; leave the view unless something else changes it.

### C19. Rule 4 sweep for `v_coverage_priority` misses the tests

**Claim.** §3.1: callers are "`db.py coverage`, `cell_status`, run-pipeline §2, the views in `sqlite_master`".
**Challenge.** Three test files read it: `scripts/tests/test_db_amend_writers.py`, `test_run_pipeline_refusals.py`,
`test_search_log_completeness.py`. No view depends on it (only a comment in `v_research_scope`).
**Evidence.** `git grep -n v_coverage_priority -- scripts .claude skills`.
**Severity: LOW**
**Require.** Add them to the sweep.

### C20. Small factual slips

**Claim / challenge / evidence.** (a) §1 step 3 "No search records which vocabulary it fired": `terms_used` holds term
ids on 12 rows (and is refused for new rows; `db.py` `--terms-used` help), a joined cell the design should name as
retired, not absent. (b) §1 [UNVERIFIED] on the deny list: it is a real mismatch, not a hypothetical
(`.claude/settings.json` denies `mcp__Claude_Code_Remote__create_trigger`; the session's tools are
`mcp__claude-code-remote__*`), and OD-161's premise that `settings.json` forbids scheduling may therefore be false in
effect; rule 9 concerns watching pull requests, and the owner can start a scheduled task himself, so OD-161 should be
framed as "do you want one", not "may an agent". (c) §1 step 3: the 240 searches without a linked artefact include web
searches the harness ledger does witness; "cannot be told from one that did" overstates it for those.
**Severity: LOW**
**Require.** Correct the three sentences.

---

## What holds (not to be re-litigated)

- **S1.** Every §1 figure I re-ran reproduces on the working tree: `v_coverage_priority` scores (1, 112) (3, 1521) (5,
  3040); EN 179 and SV 24; 112 jurisdiction-less searches; 0 form rows; aliases model_seed 1163, unrecorded 1218,
  other_source 23; 240 searches without an artefact; absence classes NULL 337, query_shape_failure 8; 5 duplicate
  locators; 128 pending since 2026-08-19; skim 170; abstract 17; DEFERRED 52; 8 unadjudicated observations; 0
  `gap_mining`; 22 of 411 open gaps with a parameter; 13 saturated-with-admission; 0 `term_relations`; 97/5 code leads;
  966 parameter units; 168 deep-topic searches.
- **S2.** The 13 rows are what the design says: each search's admission is the first edge to that `ref_id`
  (`Q("select se.exec_id, sa.ref_id, (select min(exec_id) from search_admissions s2 where s2.ref_id=sa.ref_id) from
  search_executions se join search_admissions sa using(exec_id) where saturation_signal='saturated' and
  results_admitted>0")`), so each found a new work and declared saturation in the same row.
- **S3.** R1 as an order the worklist follows, with no refusal in `log-search`, is OD-150 applied correctly.
- **S4.** §4.1's rule (a form joins a term only when a text in its own language uses it; no direction translates) and
  routes B(1), B(3) and E are consistent with OR-17, R11's "No back-translation" and E4. An official language edition of
  an ISO, EU or UN instrument is the issuer's text, not ours.
- **S5.** Scoped-out pairs outside numerator and denominator, and `unsearched`/`no_vocabulary` never rolling up into
  "nothing found" (§3.4), match OD-04, OD-155 and PS:9989. One capped, deferred or vocabulary-less unit keeps a
  parameter "not exhausted": correct.
- **S6.** Keeping the `saturation_signal` column because committed data migrations insert it follows rule 5's drop
  order.
- **S7.** Tunables in configuration, not code ("pipeline must not have hard coded behaviours", PS:5322), and rule 10's
  tooling-first order in §6.1.
- **S8.** C7 (one research pull request at a time, for `ref_id` and migration-number collisions) and C8 (session start
  as any session) are right and cost no code.
- **S9.** G3's choice (no candidate identity table; a URL-form duplicate errs toward more searching, never false
  exhaustion) is the right direction of error.
- **S10.** Not building a lens multiplier on units, a slug-to-term table, a stored saturation state or an exclusion-reason
  vocabulary is right under §8; C6 asks for a condition at the point of the thin claim, not for any of these.
