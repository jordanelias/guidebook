# Three reviews of the research-tooling build (2026-12-15)

# Code review (code-review skill, high) of git diff origin/main...HEAD
1. IMPORTANT scripts/db.py ~1143: the G2 form-in-query check is a substring test on normalise_quote output, which drops spaces and punctuation: 'ramp' matches 'trampoline wheelchair'; an alias that folds to '' matches every query. Fix: match on token boundaries; refuse an empty-folding alias.
2. IMPORTANT scripts/db.py ~1462: a deferred search with no --form-id belongs to no unit (members query requires a form row), so a blocked search never keeps a unit from saturating and is never offered a re-run. Fix: attach deferrals to units without requiring a form, or refuse/flag a deferred search with no form.
3. IMPORTANT scripts/db.py ~1418: `counted` intersects the search's forms with the term's attested forms in the language from ANY jurisdiction, while V needs forms attested for this jurisdiction or for none. Fix: use the same `under` jurisdiction filter.
4. NIT scripts/db.py ~1557: `offered[:limit] if limit` : --limit 0 means unlimited, negative slices from the end. Refuse limit < 1.
5. NIT migration 177: research_priority_ref has no reader; set-research-priority cannot clear to NULL. (Orchestrator: the ref stays (OD-155 'record the reason'); add a way to clear or document it.)
6. NIT: v_coverage_jurisdiction still computes `saturated` from the retired column. Fix: recreate the view without it (a deletion; a schema migration after 177).
7. NIT scripts/audit/search_log_completeness.py ~174: the plan witness accepts any earlier Bash line containing the words (an echo, a refused dry-run). Fix: require --session too, or say in the verdict that it is advisory evidence.


# Efficiency review (code-efficiency-review skill)

**Efficiency review of `git diff origin/main...HEAD`: report only, nothing written**

I loaded the skill whole and read CLAUDE.md and python.md. This was a partial run: there is no Efficiency-Reviewed trailer, I ran no scratch-DB controls and changed no file. Every H1 below is a control I name, not one I ran.

Diff measure (`git diff --shortstat origin/main...HEAD -- scripts schemas .github skills ':!scripts/migrations'`): 9 files, +934/−87. Tests are 510 of the added lines. Against its +329 in db.py, the diff deletes only cell_status's `searched` set and `--saturation-signal`, so it is a net addition, as a new design is expected to be.

Stages reached: base, research, then the closing pass. No later stage is touched.

**Findings before repair** (MINIMAL / CENTRALISED / DERIVED / MODULAR / CLEAR):
- base: 2 / 0 / 0 / 0 / 0
- research: 1 / 7 / 2 / 1 / 2
- closing: 2 / 2 / 0 / 0 / 0

**base**
- **B1, M4: `set_research_priority` against `set_pair_scope`** (db.py ~10572 and ~10595). The two bodies are step for step the same: `_owner_approval`, read the row, refuse if absent, `check_declared`, refuse if unchanged, UPDATE value plus ref, return a dict.
  - Repair (reuse, since a second use exists): one private helper taking table, key columns, value column, ref column and the not-held hint. Both verbs become thin wrappers. About −8 lines.
  - Acceptance: H1 is shown by T025-04b, RD5-02 and RD5-03 (refusal texts kept by passing them as parameters). H2 passes, because the column names are already literals at the callers. Accept only if the six-parameter helper still reads clearly (CLEAR outranks MINIMAL).
- **B2, M1: `research_priority_ref` has no reader.** Already found. Deleting it would solve that, but it conflicts with OD-155 ("Record the reason"), so it stays a residual.

**research**
- **R1, M2: `unit_state` retypes `_SEARCH_RAN`'s absence vocabulary in inverse form.** `absence_class not in ("query_shape_failure","wrong_index")` at db.py ~1434 sits beside `_SEARCH_RAN`'s `COALESCE(...,'genuine_absence')='genuine_absence'`. A new CHECK value would split the two.
  - Repair (reuse): select `{_SEARCH_RAN} AS ran` in the members query and drop the tuple.
  - H1: the two are equivalent on today's CHECK; control is test_saturation U03 and U05 plus unchanged `state_counts`. H2 passes. One list fewer.
- **R2, M3: `_NEW_DISPOSITIONS` lists what resets the run, and the comment above it types the complement.** It fails toward less searching when the CHECK grows.
  - Repair (change the convention): name the off-topic three (OUT-OF-SCOPE, REHOME, MISCELLANEOUS) and use `NOT IN`, which errs toward more searching, as the NULL-locator rule already does.
  - H1 holds: the CHECK has six values, 3+3; control is U07. H2 passes.
- **R3, M2: `saturation.required_strata` restates R1's `strata_order` four.**
  - Repair (convention): hold only the extras (clinical, code) and take the union in `research_config`.
  - H1 holds: the set is identical. H2 passes. Reduction is marginal, so it is a relocation, not a cut.
- **R4, M2/M4: `_found_new` folds locators with SQL `lower(trim())` plus a `'https://doi.org/'` literal.** `_fold_locator_id` and `dbcore.norm_doi` already fold these. Reusing them changes which locators match, so H1 fails. Residual, routed as a correctness question.
- **R5, M2: `_second_hand` defines "another hand" as a reviewer model not among the authors.** `record-adversarial-pass` (`same_model`) and `adversarial_pass_audit` read any overlap instead, and that audit calls it OQ-1, the owner's. Residual. A candidate owner question for the caller to route; not posed from inside the pass.
- **R6, M2: whether a deferral still stands now has two answers.** `unit_state` derives `standing` with a discharge rule, while `v_deferred_acts`' search branch lists every deferral forever, and its comment ("Not derivable today") is now stale prose. Residual: the fix is a view migration, which is an addition.
- **R7, L4.** The lookup that failed: in the members SQL, what fills `under % (("se.jurisdiction",)*3)`, and which bind fills its `?`? I had to expand it by hand.
  - Repair: one `{c}` placeholder via `.format(c=...)`.
  - H1: identical SQL; control is test_saturation in full. It is also the third copy of the parent_code roll-up, after cell_status `pj` and the `v_coverage_*` views. Do not merge those.
- **R8, M2: the seeds query types `attestation NOT IN ('instrument','other_source')`, which is `v_attested_term_forms`' own predicate.** Reusing the view admits attested NARROWER/BROADER forms as seeds, so H1 fails. Residual.
- **R9, M2: `cell_status` filters pairs with `!= "scoped-out"`, the predicate `v_research_scope` holds.**
  - Repair (reuse): key `states` on `v_research_scope` rows.
  - H1 holds; control is W01 and G02. H2 passes.
- **R10, M4: search_log_completeness runs three containment loops on one predicate** (`unlogged`, `bare`, `unplanned`). This is /simplify-level; residual.
- **R11, L4/prose: the worklist order is written three times:** the `worklist` docstring, the `worklist_key` docstring and the skill. Repair: the `worklist` docstring points at `worklist_key`. H1 is trivial.
- **M3 residual:** the cap formula's `+1` is typed in code. It is a delegated design choice (OD-151).
- **M5 residual:** `cell_status` calls `research_config()` inside the function instead of taking the config as a parameter. python.md bars restructuring code the pass does not change.
- **Clean on test:**
  - Each config key is read: `run_length`, `min_families`, `required_strata` and `cap_factor` by `unit_state`, `strata_order` by `worklist`.
  - Strata are validated against the CHECK. `groups` comes from `schema_choices`.
  - `_absence_needs_attested_form` is shared by both verbs.
  - `_COUNTED_ORIGINS` stays as is: an inclusion list errs toward more searching.
- **Second home of the coverage fact?** None found. `v_coverage_priority` answers "slug touched" and `unit_state` answers "unit done": different predicates, not a copy. Residual: "owed" now means different things in `coverage --slug` and in `cell-status`, which is a design question.
- **Single home of the fold?** `normalise_quote` is not the single home: the audit's `fold`, dbcore `normalise_quote_text`, `_fold_locator_id` and db.py ~14899 are also folds. The diff reuses `normalise_quote` correctly for G2.

**closing**
- **C1, M2: the hook's `WEB_TOOLS` and the settings.json matcher name the same tools, and a parity test (H05) holds them together.** A matcher of `WebSearch|WebFetch|mcp__.*` would make `WEB_TOOLS` the only list of connectors: `web_record` returns None for any other tool, so H1 holds. The cost is a hook process on every MCP call. Residual for the owner's cost judgement.
- **C2, M4: test_saturation writes `term_aliases` (model_seed) by hand INSERT** where `db.add_alias(..., seed="model_seed")` exists. It also writes `search_execution_artefacts` by hand, bypassing `_link_result_artefacts`' refusals.
  - Repair (reuse) for the first.
  - Residual for the second, because the writer needs a persisted payload.
- **C3, M1 (low): RD1-06 only asserts that a removed flag is absent.** Kept, because it can go red.
- **Skill:** `run-pipeline_SKILL.md` restates `unit_state`'s counted rule word for word, a prose caller that will drift. Residual, because the agent needs it to act.
- **Registry:** `test_saturation` is classed and floored correctly.

**Already found, and solved by an efficiency repair**
- `v_coverage_jurisdiction` still computes `saturated`. Dropping that column in a view-rebuild migration (deletion, tooling PR) would solve it.
- The unread `research_priority_ref`: see B2, blocked by OD-155.
- The other correctness defects you listed are not touched by any efficiency repair.

**Not reached:** any H1 control run; the /simplify pass; a caller sweep by `repo-sweep` beyond the git grep I ran; `test_record_command_session`, `test_scan_contract` and `test_db_amend_writers` beyond their diffstat; `context-map.yaml`.

# Adversarial pass (antagonist)

VERDICT: the stopping rule can be gamed. On a scratch copy running the live contract configuration, an autonomous run reached `saturated` with 7 searches. It staged no candidate, saved no artefact, used one query string under six stratum labels, and supplied its "second hand" by citing an unrelated adversarial pass from 2026-09-27. The work list also starves: 942 of 966 units today are `no_vocabulary`. They never reach the cap and they stay at counted=0, so they always sort ahead of every unit that has had a search. A third problem: `set-research-priority` accepts any heading that begins "Owner". In my test it set the scoped-out TZ to P1. I fixed nothing and edited no tracked file. All writes went to copies under /tmp/claude-0/s/131274634337/scratchpad/.

Findings, worst first:

**1. CRITICAL: condition A (the "second hand's counter-search") can be met by citing any old pass.**
- **Where:** scripts/db.py, `unit_state` `_second_hand` (diff lines around 1449-1455) and `log_search` lines 978-990.
- **Claim:** a counter-search by a second hand, which DESIGN §5.2 A ties to T13's antagonist audit.
- **What breaks it:**
  - `log_search` checks only that `--origin-pass-id` exists.
  - `_second_hand` checks only that `reviewer_models` minus `author_models` is non-empty.
  - Nothing ties the pass to the session, the unit, the subject or the time.
  - All 17 live passes qualify (`select pass_id, reviewer_models, author_models from adversarial_passes`; every one has a reviewer that is not an author).
  - So the run can log its own search with `--origin adversarial-pass --origin-pass-id 1`.
  - That search also carries no target, so it forms its own query family and satisfies F≥2 for free.
- **Reproduce:** `python3 /tmp/claude-0/s/131274634337/scratchpad/fx/lazy.py`. It prints `L1 saturated 7 {V,S,J,R,A,P all True} candidates: 0 artefacts: 0`.

**2. HIGH: "found nothing new" is assumed whenever nothing is staged, and the artefact witness only applies to `results_found = 0`.**
- **Where:** `unit_state` `m["counted"]` (`results_found > 0 or <artefact>`) and `_found_new`.
- **What breaks it:**
  - A search logged with `--results-found 1` (or 50) and no candidate counts toward saturation as "no new", and needs no artefact.
  - The witness that DESIGN §5.2 requires for empties is bypassed by any non-zero count.
  - The repo's own U01 fixture (test_saturation.py, `search(... found=1)`) saturates this way.
  - The same fixture shows condition S is met by relabelling one query string under six `target_evidence_type` values.
- **Reproduce:** same command as finding 1.

**3. HIGH: the work list starves (task b).**
- **Where:** `unit_state` (counted requires an attested form, so seed or label searches never increment `counted`, and `stopped_at_cap` needs `len(counted) >= cap`) and `worklist_key` key 2.
- **What breaks it:**
  - A `no_vocabulary` unit never caps and stays at counted=0 forever.
  - Under "fewest counted first", every such unit outranks every unit that has had one counted search.
  - Live today: `state_counts {'no_vocabulary': 942, 'unsearched': 24}`.
  - A run with budget K<942 never reaches a second search of any unit until vocabulary exists for all of them.
  - Units with no attestable form (for example ISO, UN or EU in a minor language) stay at the head permanently.
  - DESIGN §3.3 says "a tie-break cannot starve a unit that breadth already ranks"; here the breadth key itself is what starves.
- **Reproduce:** `cp data/guidebook.db $S/wl.db; GUIDEBOOK_DB_PATH=$S/wl.db python3 scripts/db.py worklist`, then read `state_counts` and `offered[*].counted`.

**4. HIGH: `set-research-priority` does not check that the cited entry names the code or the group.**
- **Where:** scripts/db.py `set_research_priority` (it calls only `_owner_approval`).
- **What breaks it:**
  - `add_jurisdiction` requires `dbcore.ledger_entry_names`; this verb does not.
  - DESIGN §3.3 claims "`_owner_approval` needs an owner entry naming each code", which is false for this verb.
  - Both of these were accepted and written on a scratch copy, citing "Owner answer 2026-12-15 (fifth) — every country code is two or three letters…", an entry about code length:
    - `--code TW --priority P1`
    - `--code TZ --priority P1` (TZ is the country the owner said he does not expect to see)
  - RD5 tests only the heading kind.
- **Reproduce:** `H=$(grep -m1 '^## Owner answer 2026-12-15 (fifth)' references/project-standards.md | sed 's/^## //'); GUIDEBOOK_DB_PATH=$S/srp.db python3 scripts/db.py set-research-priority --code TZ --priority P1 --approval-ref "$H" --session session_x`, which exits 0.

**5. MEDIUM: open gaps of any category drive both the list order and reopening, and a reopening lasts one search.**
- **Where:** `unit_state` gaps query (`_OPEN_GAP` is `status LIKE 'OPEN%'`, any category); `reopened = any(g.created_at >= counted[-1].created_at)`.
- **What breaks it:**
  - DESIGN key 1 says "open thin or pending gaps". The live head of the work list is TERM-001 in every language and jurisdiction because of:
    - GAP-268 (category SW: "set-parameter-kind refuses…; carried by T-138")
    - GAP-321 (category ST: a storage defect)
  - Eight parameters carry parameter-wide open gaps (`select parameter_id, count(*) from gaps where status like 'OPEN%' and language is null and jurisdiction is null group by 1`).
  - Reopening: fixture L4 saturates FR/FR for TERM-001, inserts an FR gap (state goes to `open`), then logs one unrelated jurisdiction-less `grey` search. The state goes back to `saturated` while the gap is still open.
  - Nothing in test_saturation tests a gap reopening.
- **Reproduce:** `python3 /tmp/claude-0/s/131274634337/scratchpad/fx/l34.py` prints `L4 after one unrelated search: saturated gap still open: True`.

**6. MEDIUM: the cap counts repetition, and the docstring's reopen claim is false.**
- **Where:** `unit_state` docstring ("a new required form reopens a saturated or capped unit by derivation") and the cap branch.
- **What breaks it:**
  - Thirty `co1` searches of one form reach `stopped_at_cap` (cap 22) without ever searching sr_meta, standard_eb, co2, clinical or code.
  - Attesting a new required form raises the cap to 24, but counted is 30, so the unit stays `stopped_at_cap` with `unfired [2422]`.
  - Counted can run past the cap because jurisdiction-less searches from other units' work keep landing in a capped unit.
- **Reproduce:** l34.py prints `L3 stopped_at_cap counted 30 cap 22` and then `... counted 30 cap 24 unfired [2422]`.

**7. MEDIUM: the plan FAIL only examines searches the hook saw, and `unit_state` ignores it.**
- **Where:** scripts/audit/search_log_completeness.py `unplanned()` (`if first is None: continue`).
- **What breaks it:**
  - A logged row with no matching ledger search line is never held to the plan rule.
  - That covers every curl or retrieval_log search: openalex 18, crossref 15, europepmc 3, crossref-deposit, retrieval_log.fetch 8, and others (`select engine, count(*) from search_executions group by 1`).
  - A ledger that holds only Bash lines yields NOTHING-IN-SCOPE.
  - `unplanned([{'tool':'Bash','command':'curl …europepmc…query=ramp%20gradient'}], [('ramp gradient wheelchair','europepmc',1)])` returns `[]`.
  - `unit_state` counts an unplanned search toward saturation in any case (DESIGN admits the function does not read the audit), so the FAIL changes no state.

**8. MEDIUM: stale prose callers (rule 7a) that the diff did not sweep.**
- .claude/commands/batch-done.md:33: "It witnesses WebSearch and WebFetch only: a search run through an MCP tool (Consensus, PubMed, Scholar Gateway) leaves no line". This is now false, in the one definition of "finished".
- .claude/README.md:103: "writes every Bash, WebSearch and WebFetch call".
- skills/multilingual-research_SKILL.md:584: "NO-DATA or THIN after one genuine attempt per jurisdiction: log and move on". This contradicts the new stopping rule and OD-151.
- record-command.py docstring lines 11, 15 and 167 still say WebSearch|WebFetch.
- **Reproduce:** `git grep -n "WebSearch and WebFetch" -- .claude`

**9. LOW: the connector matcher depends on the server's display name.**
- **Where:** .claude/settings.json:62 and record-command.py `WEB_TOOLS`.
- **What breaks it:** transcripts/harness_cfc0afe7/main.jsonl shows a research batch whose search tool was exposed as `mcp__0a32c46f-938d-4439-9099-dbf09bc052f1__search`. That name matches no matcher entry, so the search leaves no line and the audit sees nothing. For existing tools the Bash object and WebSearch/WebFetch are unchanged.

**10. LOW: G2a does not check which term the attested form belongs to.**
- **Where:** `_absence_needs_attested_form` (`SELECT 1 FROM v_attested_term_forms WHERE form_id IN (…)`).
- **What breaks it:** one attested form of any term, from any jurisdiction, alongside unattested forms of the term actually sought lets `genuine_absence` through. `unit_state` is protected (counted intersects with the term's attested forms), but R14's row-level class is not.

**11. LOW: policy constants are held in code, although the contract says "values here, never constants in code".**
- **Where:** `_NEW_DISPOSITIONS` and `_COUNTED_ORIGINS` (derived_not_curated_audit reports both as deliberate subsets, not as violations), plus three it does not see: the inline `("query_shape_failure","wrong_index")`, `'product_name'`, and the `+ 1` in the cap formula.
- **What breaks it:** a new `disposition` value added to the CHECK would silently count as not-new. That errs toward saturation, the opposite of the NULL-locator rule's bias.

**12. LOW: one jurisdiction-less search is counted once in every jurisdiction's unit.**
- **What breaks it:** in fixture L2, 14 searches saturate the FR-language units in BE, CA, CH, EU, FR, ISO and UN. DESIGN intends the sharing, but each of the 7 units counts the same search, and condition J is met by one more cheap `results_found=1` search per jurisdiction.

**Withheld for the owner:** TW is listed. The work list offers 21 TW units, ordered with UN in the "no group" tie-break. The owner's 2026-12-15 (seventh) statement reads "Tanzania is not in p1/2/3 so I don't expect to see it", and TW is not in P1 to P3 either. UN is in the owner's set ("include UN and ISO") but has no CHECK value, so the column cannot tell UN (in the set) from TW (outside it). Whether TW belongs in the list is the owner's question, not a factual one.

**What held:**
- Migration 177: on `--rebuild` to scratch, user_version is 177 and `sqlite_master` is byte-identical to canonical. Both copies hold 54 jurisdictions with 0 priorities set. `schema_choices` reads ['P1','P2','P3'] from the CHECK.
- `run_checks.py --selftest`: PASS, 67 cases.
- `research_contract_hook.py --check`: PASS, the SessionStart hook matches (82 lines).
- `context_map.py --check`: fresh.
- SessionStart[0] is unchanged; the Bash PostToolUse object is unchanged.
- Test results:

| Test | Result |
|---|---|
| test_saturation | 21/21 |
| test_run_pipeline_refusals | 629 PASS, 2 skipped |
| test_search_log_completeness | 38/38 |
| test_record_command_session | 25/25 |
| test_translations | 67 PASS |
| test_db_integrity | finished; 10 checks passed having examined nothing |
| test_db_amend_writers | crashes at line 3229 (T024-00, `META` is None) |

- Because of that crash, every case in test_db_amend_writers after line 3229 is unrun. The G2a amend-search path is covered only by RD1-05 in test_run_pipeline_refusals.
- No skill or verb outside the tests still passes `--saturation-signal` (`git grep` excluding migrations).

**What I could not check:**
- Whether the harness actually fires PostToolUse for the three connector names, live, or on other surfaces.
- The unrun part of test_db_amend_writers.
- How sensitive `cap_factor` and N/F are without pilot data.

Fixtures, all in the scratchpad: /tmp/claude-0/s/131274634337/scratchpad/fx/lazy.py and /tmp/claude-0/s/131274634337/scratchpad/fx/l34.py. Their DB copies are in `lazy-*` and `l34-*` folders beside them; the worklist and set-research-priority copies are /tmp/claude-0/s/131274634337/scratchpad/wl.db and /tmp/claude-0/s/131274634337/scratchpad/srp.db.

```json adversarial-findings
[
  {"lens": "L2-fidelity", "subject_table": "adversarial_passes", "subject_key": "1", "claim_attacked": "condition A requires a counter-search by a second hand (DESIGN 5.2 A)", "method": "fixture: a run logs its own search with --origin adversarial-pass --origin-pass-id 1 (an unrelated 2026-09-27 pass); unit_state reads saturated after 7 searches", "artefact": "scripts/db.py unit_state _second_hand; log_search lines 978-990", "verdict": "SUSTAINED", "severity": "CRITICAL"},
  {"lens": "L6-contrary", "subject_table": "search_executions", "subject_key": null, "claim_attacked": "a counted search found nothing new, and a counted empty is witnessed", "method": "fixture with results_found=1 and no staged candidate: counted as no-new and needs no artefact; saturated with 0 candidates and 0 artefacts", "artefact": "scripts/db.py unit_state counted and _found_new; scripts/tests/test_saturation.py U01", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L2-fidelity", "subject_table": null, "subject_key": null, "claim_attacked": "breadth before depth cannot starve a unit; a run stops", "method": "ran db.py worklist on a scratch copy: 942 of 966 units are no_vocabulary, never counted, never capped, and always ahead of any unit with one counted search", "artefact": "scripts/db.py worklist_key and unit_state cap branch", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L2-fidelity", "subject_table": "base_jurisdictions", "subject_key": "TZ", "claim_attacked": "set-research-priority needs an owner entry naming each code (DESIGN 3.3)", "method": "on a scratch copy set TZ and TW to P1 citing the 2026-12-15 (fifth) code-length entry; both were written", "artefact": "scripts/db.py set_research_priority", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "S1-harm-reached-row", "subject_table": "gaps", "subject_key": "GAP-268", "claim_attacked": "open thin or pending gaps lead the list, and a new gap reopens a saturated unit", "method": "the live list head is TERM-001 because of SW and ST tooling gaps; fixture L4: the gap reopens the unit, one unrelated search re-saturates it, the gap is still open", "artefact": "scripts/db.py unit_state gaps query and reopened", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": null, "subject_key": null, "claim_attacked": "a new required form reopens a capped unit (unit_state docstring)", "method": "fixture L3: 30 co1 searches cap at 22; a new form raises the cap to 24; the unit stays stopped_at_cap with one form unfired", "artefact": "scripts/db.py unit_state", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S4-sequence", "subject_table": "search_executions", "subject_key": null, "claim_attacked": "a prior is witnessed before the search (plan FAIL), and an unplanned search does not count", "method": "unplanned() on a curl-only ledger returns []; unit_state never reads the plan witness", "artefact": "scripts/audit/search_log_completeness.py unplanned", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S3-containment", "subject_table": null, "subject_key": null, "claim_attacked": "the prose describing the witness and the stopping behaviour was swept", "method": "git grep of .claude and skills for the old witness and exhaustion sentences", "artefact": ".claude/commands/batch-done.md line 33; .claude/README.md line 103; skills/multilingual-research_SKILL.md line 584", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L8-query-shape", "subject_table": "search_executions", "subject_key": null, "claim_attacked": "genuine_absence needs an attested form of the term the search sought", "method": "read _absence_needs_attested_form: any one attested form of any term passes", "artefact": "scripts/db.py _absence_needs_attested_form", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L3-independence", "subject_table": "search_executions", "subject_key": null, "claim_attacked": "each unit's saturation rests on its own searches", "method": "fixture L2: 14 searches, the jurisdiction-less ones counted in all 7 FR-language units, saturate all 7", "artefact": "scripts/db.py unit_state membership clause", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L4-tier", "subject_table": "search_executions", "subject_key": null, "claim_attacked": "condition S shows each required stratum was searched", "method": "fixture L1: one identical query string logged under the six required target_evidence_type values meets S", "artefact": "scripts/db.py unit_state cond S", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L1-existence", "subject_table": null, "subject_key": null, "claim_attacked": "migration 177 is reproducible and its CHECK is the vocabulary's one home", "method": "migrate_db.py --rebuild to scratch; compared sqlite_master and user_version with canonical; read schema_choices", "artefact": "scripts/migrations/177_jurisdiction_research_priority.sql", "verdict": "SURVIVED"},
  {"lens": "S3-containment", "subject_table": null, "subject_key": null, "claim_attacked": "the PostToolUse matcher edit leaves the Bash recorder, SessionStart[0] and research_contract_sync intact", "method": "read settings.json hooks; ran research_contract_hook.py --check and test_record_command_session", "artefact": ".claude/settings.json", "verdict": "SURVIVED"},
  {"lens": "L6-contrary", "subject_table": null, "subject_key": null, "claim_attacked": "the hook records every connector search", "method": "searched transcripts for connector tool names; found a UUID-named search server that the matcher does not name", "artefact": "transcripts/harness_cfc0afe7/main.jsonl", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": null, "subject_key": null, "claim_attacked": "the stopping rule's values live in the contract, never as constants in code", "method": "ran derived_not_curated_audit.py and read unit_state for inline literals", "artefact": "scripts/db.py _NEW_DISPOSITIONS, _COUNTED_ORIGINS, cap formula", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L7-recognition", "subject_table": "base_jurisdictions", "subject_key": "TW", "claim_attacked": "the work list shows only the owner's priority set", "method": "worklist offers 21 TW units; the owner's seventh statement of 2026-12-15 excludes countries outside P1 to P3, and the column cannot separate UN (in the set) from TW (outside it)", "artefact": "references/project-standards.md", "verdict": "WITHHELD-FOR-OWNER"},
  {"lens": "L5-population", "subject_table": null, "subject_key": null, "claim_attacked": "study population graded against served population", "method": "Not attacked: this tooling diff writes no population_match rows and changes no population grading path.", "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": null, "subject_key": null, "claim_attacked": "a recorded mismatch_note is true against its payload", "method": "Not attacked: the diff adds no mismatch_note and no payload comparison; there is nothing of this kind to test.", "artefact": null, "verdict": "NOT-ATTACKED"}
]
```