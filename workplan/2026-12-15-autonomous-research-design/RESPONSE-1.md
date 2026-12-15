# Response 1 to CRITIQUE-1.md

**Status: the Fable-class designer's answer to the Opus interrogation, round 1. Not the owner's words. It builds
nothing and edits nothing; the reconciler rewrites `DESIGN.md`.**

`Q(sql)` as in the design, read on 2026-12-15 from the working tree at `PRAGMA user_version` 176 while a data batch was
changing `data/guidebook.db`. Re-run every command (rule 7a). Counts of verdicts are derived from this file:
`grep -c '^\*\*Verdict: CONCEDE' RESPONSE-1.md` (and `DEFEND`, `AMEND`).

I re-checked each challenge's evidence before answering. The critique is right far more often than not. The design's
central weakness, which C1 to C4 expose from four sides, is that I treated "derived from the search log" as if it meant
"not typed by the run". The log is typed by the run.

---

## Answers

### C1. "Fired an attested form" is unchecked
**Verdict: CONCEDE**
Evidence holds: `scripts/db.py` `log_search`, the block under "The forms this search fired, resolved BEFORE the
execution row is written", refuses an unknown `form_id` and a language mismatch and nothing else.
**Corrected design.** `log_search` refuses a `--form-id` whose `alias`, folded as `retrieval_log.normalise_quote` folds
a quote, is not a substring of the folded `query_text`. No exemption is made. To the critic's question: an inflected,
truncated or other-script variant is not a firing of the held form. If a source attests the variant, it is its own
`term_aliases` row (a row is one occurrence, run-pipeline §1) and is fired as itself; if no source attests it, it is the
run's own wording and the search does not count. An exemption here would be the first of many ("the more exceptions we
have … the more we spiral", PS:8193).

### C2. Plan-before-run by manifest line order proves nothing
**Verdict: CONCEDE**
Evidence holds and is worse than stated: `retrieval_log.py` `fetch`, `derive` and `record_file` each take `stamp=` and
write `"retrieved_at": stamp or _now()`. The run writes both lines and can set both stamps. Answers to the three
questions: (1) nothing in my design stops the sequence in (a); (2) nothing justifies the second home, it was a rule-5
breach; (3) see below. `plan-search`, the manifest plan line and `plan_sha256` are withdrawn.

**On the critic's alternative (write the row before the search, fill results by "an existing amend path").** The
witness is right; the mechanism is not available as described, and costs more than it says:
- No amend path fills results. `amend_search`'s flags are `set_harm_finding`, `set_target_evidence_type`, `set_origin`,
  `set_mined_ref_id`, `set_origin_pass_id`, `add_result_artefacts`, `clear_target`, `set_absence_class`,
  `set_deferred_reason` (`grep -n 'def amend_search' -A6 scripts/db.py`). Counts and admission edges cannot be set.
- A row with results pending cannot be written: `log_search` refuses `results_found = 0` without a class or a deferral.
- If it could, every reader would count it as a search that ran: `_SEARCH_RAN` in `db.py` and the `v_coverage_*` views
  read `deferred_reason IS NULL AND COALESCE(absence_class,'genuine_absence') = 'genuine_absence'`. A pending state
  means a new column or CHECK value, a recreated set of views, a new amend flag set, and an exception to R8's
  "append-only".

**Smaller, and I think correct.** `log-search` already has `--dry-run`
(`python3 scripts/db.py log-search --help | grep -c -- --dry-run`). The run calls `log-search --dry-run` with the query,
target, forms and prior **before** searching. The PostToolUse hook writes that Bash call to `commands.jsonl` with the
hook's own `ts` and the full `command` text (`.claude/hooks/record-command.py`, the `rec={"ts":now_ts(), … "command":c`
block). The search call's own ledger line follows. After the search the run calls `log-search` for real. One added FAIL
in `scripts/audit/search_log_completeness.py` (already registered, already matching ledger queries to `query_text`): a
search ledger line with no earlier Bash ledger line that contains `log-search`, `--dry-run`, the query and the row's
prior. Both lines are the harness's. No verb, no column, no manifest line, no pending state.
**What it costs.** The match is text through shell quoting, so the audit must fold as it already does, and a prior
with awkward quoting can fail a true plan (loud, not silent). A Bash ledger line proves a command was issued, not that
it succeeded (the hook's own comment); issue is enough to date a prior.
**Connector searches (question 3).** Until C12's change lands they have no harness line, so in a pilot a search that
is to count runs through `WebSearch`, or through an index's API fetched by `retrieval_log.fetch` in a Bash call, which
the harness does witness and whose bytes are saved with a sha256. A connector search is still logged and its finds
still count as new; it does not count toward stopping.

### C3. Every input is typed by the party being judged
**Verdict: CONCEDE**
"The routine types nothing" is false and is withdrawn. `Q("select count(*) from search_executions where
results_screened = results_found")` → 269 of 345; the equality shows nothing, and the "fully screened" test is dropped.
What each condition reads, who types it, and what it is tied to after this round:

| Condition | Reads | Typed by | Tied to |
|---|---|---|---|
| V, and "counted" | `search_execution_forms` | the run | `query_text` by C1's refusal |
| S | `target_evidence_type` | the run | nothing mechanical; adversarial subject |
| R, an empty | `results_found = 0`, `absence_class` | the run | the harness ledger line's `response_sha256` for a web search, or the saved payload for a fetched API query; a counted empty must have one |
| R, nothing new | candidates staged, `disposition` | the run | `provenance_artefact_audit` (RC1) checks a staged candidate against the bytes; nothing checks an unstaged result |
| P | `disposition` | the run | adversarial subject: every `OUT-OF-SCOPE`, `REHOME` and `MISCELLANEOUS` in a unit's final run |
| the plan | prior, query | the run | the harness ledger (C2) |

**Added condition A (two hands, T13).** A unit is `saturated` only if at least one of the *N* no-new searches of its
final run has `origin = 'adversarial-pass'` with an `origin_pass_id`, that is, a counter-search by a different instance
that also found nothing new. It reads two existing columns. It answers the incentive the critic names: the party that
wants the unit closed cannot close it alone. The residue (S, unstaged results) is named as trust, not hidden.

### C4. "Proven index" and "distinct engines" are vacuous
**Verdict: CONCEDE**
Evidence holds: `Q("select count(distinct engine) from search_executions")` → 25; `web` holds a live admission in 13
languages (`Q("select count(distinct upper(se.language)) from search_executions se join search_admissions sa
using(exec_id) where sa.retired_at is null and se.engine = 'web'")`). The proven-index test and *E* are dropped. A
query family becomes (`target_evidence_type`, the set of `form_id`), without `engine`. Wrong-index protection moves to
C1's refusal, C3's artefact tie and condition A.
A CHECK on `engine` is the right end state but is not a pilot item: 25 live values must first be mapped to a
vocabulary, which is a judged data repair, and a typed-but-spelled engine is still the run's word. Filed as a gap.

### C5. `required_strata` drops half of T2
**Verdict: CONCEDE**
`governance/tier-system.md` §1, row T2: "`sr_meta`, `standard_eb`, occasionally `co2`". I narrowed R1 exactly as the
contract's own `resolution:` warns against.
**Corrected design.** No typed subset at all: the required strata are the values of the column's own CHECK
(`dbcore.schema_choices("search_executions", "target_evidence_type")`), so nothing is curated and no judge is needed for
membership (rule 8). A stratum not searched for a unit is a deferred search with its reason. The order is R1's: `co1`,
`sr_meta`, `standard_eb`, `co2` first, the rest after; that order is one list under R1 in
`governance/research-contract.yaml`, judged by R1.

### C6. A parameter can be "exhausted" with no search for any named group
**Verdict: AMEND**
The critic is right that D-0184 concerns the determination's key and that R4 ("Cross slug x EVERY lens", phase
while-searching) binds searching; I over-read D-0184. `Q("select count(*) from search_executions where
coalesce(identity_code, icf_code, needs_code) is not null")` → 5, so the lens columns are almost unused. I accept the
critic's shape: no multiplier on units; a derived condition read where the thin rule is applied. A group's absence for
a parameter is claimable only when each in-scope language holds a counted search of the parameter's term carrying that
group's lens code (family roll-up as `dbcore.lens_families` does).
**The amendment.** That condition is self-typed in the way C1 was: a lens code on a search is the run's assertion that
the query addressed the group, and there is no form to test against the query, because identity and access-need names
by language have no home (`base_taxonomy_identity.display_name` is one English cell). Until they have one, the
condition is an adversarial subject, and the design must say so rather than present it as derived.

### C7. Missing vocabulary blocks searching for almost every unit
**Verdict: AMEND**
Conceded: my step 3 row understated the state. `Q("select count(*) from base_parameters p join v_research_scope v where
p.status = 'active' and exists (select 1 from v_attested_term_forms f where f.term_id = p.term_id and f.language =
v.language)")` → 111 of 966. Conceded: the list must offer a seed search **and** the vocabulary task for such a unit, in
R1's order, and a seed search is on-list ("There are no blockers.", OM-12:654; E4). Missing vocabulary then blocks only
the claim that a unit is done, never the searching.
Defended: `terms.canonical_en` is not a form. Run-pipeline §1: "`terms.canonical_en` is our English descriptive label,
never a form"; E1. The critic's catalogue case is empty today (`Q("select count(*) from terms where catalogue is not
null")` → 0). An English label's words may be searched with, as a flagged aid like a seed ("you obviously can have
English words for these rows", PS:5204): finds count, empties do not.

### C8. The cap as a prose prefix in `deferred_reason`, and the loop
**Verdict: CONCEDE**
All four parts hold. **Corrected design.** No row is written. `stopped_at_cap` is derived from the unit's count of
counted searches against the cap. The cap is itself derived so it can never sit below what V and S need:
(attested forms required + strata + *N*) × `cap_factor`, with `cap_factor` the one configured number. The next run
skips a capped unit; it returns only when a derived event reopens it (a new attested form, a new open gap) or when
`cap_factor` is raised by a recorded decision. The hand-off lists capped units from the view.

### C9. Priority group above breadth starves Japanese, Korean and Chinese
**Verdict: CONCEDE**
`Q("select language, jurisdiction from v_research_scope where language in ('JA','KO','ZH')")` → JP, KR, CN, SG, TW, UN.
My order rebuilt the harm my own §1 names, and presented a delegated ordering as if the owner's groups implied it; the
ledger's reading 3 under "Owner answer 2026-12-15 (third)" says order is not addressed. **Corrected:** breadth is above
the group; the group breaks ties only; a jurisdiction in no group (TW) sorts after the groups by an explicit rule; the
whole ordering is recorded as a delegated decision with its reason (OD-79).

### C10. The test, the fixture and the replay cannot go red against the thing that runs
**Verdict: CONCEDE**
There was a second defect under (a) that the critic did not state: a view cannot read `research-contract.yaml`, so a
`state` column in the view could never have used the configured *N*. **Corrected:** the view holds facts only; one pure
function computes the state from the view's rows and the configuration, called by `worklist` and `cell-status`; the test
builds fixture rows in a scratch database and runs that same function over the view. The 13-row fixture and the replay
are dropped; the pilot's first units are the only calibration, and the design says so.

### C11. A counted empty must be typed `genuine_absence`
**Verdict: AMEND**
Conceded: I blurred two things and sized the adversarial subject at every such row. **Corrected:** the column value
means, for one search, "well formed, right index, nothing returned"; "no literature" is a derived conclusion about a
parameter at exhaustion (§3.4) and lives in no cell. OD-138 (1)'s sentence and R14's hook are prose to be read at the
search level. The adversarial subject is the final run of each unit that reached `saturated`, and condition A replaces
reading by re-searching.
Defended: the CHECK value is not renamed. A rename is a schema migration plus a sweep for a word no page shows.

### C12. Rank 4 is not "one pattern"
**Verdict: CONCEDE**
`web_record` returns `None` for any tool outside `WEB_TOOLS = ("WebSearch","WebFetch")`, and the audit reads
`WebSearch` lines only. The true change touches the hook, the audit and their tests. Until it lands, see C2: connector
searches do not count toward stopping.

### C13. Units for terms that are not parameters have no reader
**Verdict: AMEND**
Conceded for today: the view is restricted to terms of active parameters (`Q("select count(*) from base_parameters where
status = 'active'")` → 21).
The amendment: a provision is never a parameter (OD-56) and is in the book ("the grading for sources concerns HOW to
provide a hearing loop", OD-137). Restricting to parameters silently leaves provisions unresearched by the routine. The
view should be keyed on what a determination can be about, and the design must name that provisions wait on a reader.

### C14. "New" is corpus-wide and disposition-driven
**Verdict: AMEND**
Conceded: starvation and the NULL locator. **Corrected:** only a candidate staged `PENDING-VERIFICATION` or `ADMITTED`
resets a unit's run. `REHOME` and `MISCELLANEOUS` are, by R7's own definition, off-topic for the search that surfaced
them, so they reset nothing; that reuses a judgment R7 already requires and adds none. A candidate with no locator
(`Q("select count(*) from search_candidates where locator is null")` → 30) cannot be compared and counts as new, the
safe direction. Gaming by disposition remains possible and is the adversarial subject named in C3.

### C15. Forms are per language, units per language and jurisdiction
**Verdict: CONCEDE**
`v_attested_term_forms` carries `jurisdiction` (16 of its 17 rows hold one). **Corrected:** V ranges over the forms whose
`jurisdiction` is the unit's (or a sub-national code under it) or NULL. A form of the same language attested elsewhere
may be fired and such a search counts, but it is not required and reopens only its own jurisdiction's unit. Scripts
need no rule of their own: the jurisdiction on the form tells a TW form from a CN one, and C1's substring test compares
the characters as written.

### C16. The hand-off's renderings omit the reviewer
**Verdict: CONCEDE**
The rendering goes through `translations` (`request-translation`, `record-translation`, `review-translation`), pointed
at `term_aliases.alias`, and only a `reviewed` one is listed. My [UNVERIFIED] resolves by reading: `dbcore.read_cell`
accepts "any text cell of any table … provided the table has a single-column declared primary key", and
`term_aliases.form_id` is one. Read, not run.

### C17. OD-160 re-asked what the record settled
**Verdict: CONCEDE**
The groups were in git history and the guide's row 155 had already said the order is not a question for him. §3.3 is
to be rewritten from "Owner answer 2026-12-15 (third)". The numbering: the grep I was given returned 156 at the time;
the ledger's "Question numbers used in session" entry then recorded 157 to 159 as spent. The derivation line should go.

### C18. `saturation_signal`: leave the view
**Verdict: CONCEDE**
`git grep -n saturat -- scripts ':!scripts/migrations'` shows the writer flag only. Retire the flag; do not recreate
`v_coverage_jurisdiction`.

### C19. Rule 4 sweep misses the tests
**Verdict: CONCEDE**
`git grep -n v_coverage_priority -- scripts .claude skills` lists `test_db_amend_writers.py`,
`test_run_pipeline_refusals.py`, `test_search_log_completeness.py` and `skills/run-pipeline_SKILL.md`. Given the size
of that sweep, the reconciler should weigh keeping `v_coverage_priority` as it is and adding the new view beside it
until the tests are moved.

### C20. Small factual slips
**Verdict: CONCEDE**
(a) `Q("select count(*) from search_executions where terms_used is not null")` → 12: retired, not absent. (b) The
mismatch is on the file's face; whether the harness matches names case-insensitively is still untested, and the
question to the owner is "do you want a scheduled run", not "may an agent". (c) Overstated for web searches the ledger
witnesses.

---

## Still in disagreement, and what would settle each

1. **C2, the mechanism only.** Dry-run-then-log against the harness ledger, or a row written first with results
   pending. *Settle by:* running `search_log_completeness.py` on a scratch session in which a `log-search --dry-run`
   with a quoted non-ASCII query precedes a `WebSearch`; if the fold matches reliably, the dry-run route needs no schema.
2. **C4, the engine CHECK.** Now, or after the pilot. *Settle by:* can the 25 live `engine` values be mapped to a
   vocabulary without judging any row?
3. **C6, the lens condition.** I accept it but hold that it is typed, not derived. *Settle by:* are identity and
   access-need names, by language, to be held as `terms` and `term_aliases` rows so C1's test reaches them? That touches
   population-taxonomy structure, which OD-79 keeps outside the grant.
4. **C7, `canonical_en`.** Label, not form. *Settle by:* run-pipeline §1's sentence; a catalogue-minted term would
   reopen it, and none exists.
5. **C11, the column value's name.** Kept. *Settle by:* does any reader or page show the word?
6. **C13, provisions.** *Settle by:* which table a provision's determination is keyed on today.

## New defects I found in my own design on re-reading

- **Jurisdiction-less searches fit no unit.** `Q("select count(*) from search_executions where jurisdiction is null")`
  → 112. A search of a bibliographic index is not jurisdictional, yet my unit demands a jurisdiction, so the searches
  most likely to find Co-1, T2 and T1 work would never count. The design must say whether such a search counts for
  every in-scope row of its language or for none. I lean to every row of the language, for the search's own stratum
  only, with the hand-off saying so; it is undecided.
- **The view could not have computed its own `state`** (see C10): the configuration is in YAML.
- **`cap_per_unit` = 12 was below the minimum the corrected S needs** once every CHECK stratum is required (C5, C8).
- **"First edge wins" makes a unit saturate on re-finds.** A row whose searches only re-find works first admitted
  elsewhere reaches `saturated` with no find of its own. That is correct for stopping and must never be read as "no
  literature in this row"; §3.4 needs the sentence.
- **Condition A is new and unpriced.** One counter-search per unit is a large adversarial load at 966 units.
