# FABLE-PLAN: finish remediation so research can start in earnest

Planner: Fable, 2026-12-06. Evidence for every item is in `FABLE-AUDIT.md` (same folder); section numbers below refer to it.
Figures are measurements of today; re-run the command (rule 7a).

## 0. Verdict

**Research is not blocked. Remediation is nearly finished, and what is left is small.**

- Two tooling pull requests (T1, T2) close the gaps the last research batch actually met. Nothing else needs building before research.
- Three research pull requests (R1 to R3) repair and complete what is already held. They are research, done through the write path, not remediation.
- From then on the work is searching the pairs that have never been searched: 22 of 46 in-scope pairs, 242 of 506 parameter × pair cells
  (`select count(*), sum(searches_ran_in_pair=0) from v_coverage_parameter_via_admission`).
- The 63 open tasks of `workplan/2026-11-12-bidirectional-pipeline/REMEDIATION-PLAN.md` become a backlog. A task is opened only when a research batch meets its gap
  (owner, 2026-11-28: "whatever doesn't work in a session just gets fixed by hand … then recorded as a tooling issue"). This needs the owner's yes (audit question 8).

The test applied to every item: what wrong thing reaches the research record (its provenance or thoroughness) if this is not done? Where the answer is "nothing, it is tidier", the item is in section 4.

## 1. Order of work

| # | Item | Closes (defect in the research record) | Layer | Files touched | Owner-gated | Tooling-only PR before data? | Verify |
|---|---|---|---|---|---|---|---|
| **O1** | Owner: add the three `mcp__claude-code-remote__…` names to `permissions.deny` | None in the record. Stops PR wake-ups (rule 9). | 0 | `.claude/settings.json` | **Owner only** | n/a | `python3 -c "import json;print(json.load(open('.claude/settings.json'))['permissions']['deny'])"` |
| **O2** | Owner: answer audit questions 1 to 4, 8 and 10 | Q1 to Q3 unblock the first determination. Q4 unblocks T1(d). Q8 adopts this plan. Q10 lets #258 merge. | doctrine | ledger entry in `references/project-standards.md` | **Owner only** | n/a | the ledger tail carries the answers |
| **M1** | Merge PR #258 as it stands, under the stated rule 10 waiver. Push nothing more to it. | Cleanup already done; leaves `main` as the base for everything below. | 0 to 3 (mixed, waived) | none new | Owner merges | It is the last mixed PR. Its two data migrations are committed and immutable (rule 3), so splitting is not an honest option. | `git diff --quiet origin/main -- data/guidebook.db` on a fresh branch; `python3 scripts/run_checks.py --selftest` |
| **T1** | **Writer gaps the last batch met.** Five small changes to existing verbs, no new table, no new check: (a) `amend-extraction` accepts the locator columns and a `claim_text` correction that the logged payload contains (GAP-087, GAP-393 item 4); (b) `correct-source` reads a field from a non-JSON payload when the proposed text occurs in the logged bytes (GAP-393 item 1); (c) `amend-source` may set `verification_method` and `verification_closure_reason` (GAP-383); (d) `add-extraction` stops refusing a figure with no lens (GAP-388 part 1; delete the refusal, the schema no longer holds the rule); (e) `set-parameter-direction` may correct `direction_rationale` and fill a NULL `direction_ref_id` (GAP-389). | (a) Extraction 240's locator and the truncated quotations of 241, 250 and 254 stay wrong at rest. (b) REF-01041's title and the author lists of REF-01037 and REF-01038 stay wrong: non-negotiable 1. (c) Four sources cannot be recorded VERIFIED after re-retrieval. (d) Figures are turned away, or given a placeholder group (216 of 243 lens links are `carried`). (e) The only hand `UPDATE`s of the last batch (H15, H17). | 2 | `scripts/db.py`; `scripts/tests/test_db_amend_writers.py`; `scripts/tests/test_run_pipeline_refusals.py`; one line in `skills/run-pipeline_SKILL.md` §4 for (d) | (d) needs Q4. The rest: no. | **Yes. Tooling only; merged before R1.** | Each as a dry run on a scratch copy: `GUIDEBOOK_DB_PATH=$S/g.db python3 scripts/db.py amend-extraction --extraction-id 240 --field loc_clause … --dry-run` succeeds; `add-extraction` with no lens flag succeeds; the two test files pass; `python3 scripts/audit/derived_not_curated_audit.py` PASS |
| **T2** | **Four gate edits, each a deletion or a one-line change.** (a) `doctrine_recheck`: `level: advisory` (it cannot fail). (b) `research_batch_dod.py`: delete R12's keyword test, or keep R12 as a REPORTED line. (c) `research_protocol_audit.py`: delete CHECK 8, which reads a column with no writer and duplicates R17. (d) Sentences: CLAUDE.md rule 2 (drop `references/connection-reasoning/`), CLAUDE.md §3 base row (section 5 of the audit), CLAUDE.md §7 hidden list (add `references/audits/`), `run-pipeline` (`--stamp 'YYYY-MM-DD HH:MM'`; the session record is optional; name `add-case-study` and `add-economics-entry`). | (a) to (c): a gate that is green or red whatever the record holds teaches the reader to ignore gates; the Stop hook prints NON-COMPLIANT at every stop today. (d): a session following the skill meets a refusal, or looks for a path that is gone. | 0 | `governance/check-registry.yaml`; `scripts/audit/research_batch_dod.py`; `scripts/audit/research_protocol_audit.py`; `governance/research-contract-baseline.json` if a baseline count moves; `CLAUDE.md`; `skills/run-pipeline_SKILL.md` | No (code and process). Q7 only if the check is deleted rather than demoted. | **Yes. Tooling only.** May be one PR with T1 if the diff stays small; `skills/run-pipeline_SKILL.md` is the one shared file. | `python3 scripts/run_checks.py --selftest`; `python3 scripts/audit/research_batch_dod.py --all` exits 0; `python3 scripts/generate/research_contract_hook.py --check` |
| **R1** | **Repair what is known wrong**, through the verbs T1 gives: REF-01041 title; REF-01037 and REF-01038 authors; extraction 240 locator; `claim_text` of 241, 250, 254; re-retrieve REF-00993 (Co-1) so a manifest line names it; `link-admission` for REF-00987 and REF-01010; verification of REF-01013, REF-01014, REF-01016, REF-01026; the 11 figures with English in `claimed_value` (retire and re-file with the original in the cell and a translation row). | Non-negotiables 1 and 2; R17; a Co-1 source with no logged retrieval. | 3 | data migration only (`scripts/migrations/data_*`, `data/guidebook.db`, `retrieval-log/`, scratchpad) | No | Research PR, after T1 merges. | `python3 scripts/research/retrieval_log.py --verify-authors --all-sessions` reports 0 with a name or title absent; `research_batch_dod.py --all`: R17 baseline 2 → 0; the query of audit 3.4 row 2 returns 0. Then set `author_fidelity`'s absent-from-bytes class to blocking (a level change). |
| **R2** | **File what was read and not filed:** the figures of GAP-394 (about 90, REF-01037 to REF-01042) and the parameter 3 and 4 figures of REF-01043 article 4.30; review the unreviewed translations. | Thoroughness: figures seen by a recorded reading and absent from the record. | 3 | data migration only | No | Research PR | `select status,count(*) from v_scan_ledger where ref_id between 'REF-01037' and 'REF-01043' group by 1`; GAP-394 closed with `close-gap` |
| **R3** | **Full readings of the sources a first determination would rest on** (parameter 3: the tasks T-104 and T-105 name them), so `verified` means read. | `verified_scan_integrity`: 144 pairs across 237 figures rest on no full reading. | 3 | data migration only | No | Research PR | `python3 scripts/audit/verified_scan_integrity.py` count falls; `python3 scripts/audit/scan_debt.py` |
| **R4…** | **Research in earnest:** search the never-searched pairs, parameter by parameter, logging the parameter on each search (`log-search --parameter`), with priors committed to `priors.md` before each query. | Thoroughness: 22 pairs never searched. Walkability: a search that names its parameter is walkable from base by key (today 31 of 227 are). | 3 | data migrations | No | Research PRs, serial | `db.py cell-status`, `v_coverage_parameter_via_admission` |
| **S1** | **First live determination** (parameter 3 × MOB), after Q1 to Q3 and R3. | The backward walk from a determination is untested on live rows; DR-2026-08-19 §4's acceptance ("one answered question, published") is unmet. | 3 (engine output) | data migration | Q1 to Q3 | Research PR. If the engine needs a change to apply the answers, that change is a tooling PR first. | `select count(*) from v_determination_provenance` > 0; `validate_evidence_state` examines a live row |

Overlaps to watch: `scripts/db.py` (T1 only); `skills/run-pipeline_SKILL.md` (T1 and T2); `data/guidebook.db` (R1 to S1, serial: each batch is copied from the current `main`).

## 2. Definition of ready to research (8 testable conditions)

1. PR #258 is merged and a fresh branch from `main` passes `python3 scripts/run_checks.py --selftest`.
2. `scripts/preflight.sh` on that branch shows no blocking failure, and `doctrine_recheck` is not listed as blocking in `python3 scripts/run_checks.py --list`.
3. `/session-open` has set `scratchpad/CURRENT` to a folder that exists: `test -d "scratchpad/$(cat scratchpad/CURRENT)"`.
4. The dry path runs on a scratch copy: `db.py coverage --slug <slug>` returns JSON, and `db.py log-search … --dry-run` with a prior and a non-zero result count is accepted.
5. A known-wrong cell can be corrected by a verb: `db.py amend-extraction --field loc_clause … --dry-run` and `db.py correct-source --ref-id REF-01041 --field pub_title … --dry-run` are accepted (T1 a, b).
6. A figure with no lens is accepted: `db.py add-extraction … --dry-run` with no `--identity`, `--icf` or `--needs` is accepted (T1 d).
7. The Stop hook tells the truth: `python3 scripts/audit/research_batch_dod.py --all` exits 0 (T2 b).
8. `permissions.deny` holds the three `mcp__claude-code-remote__…` names (O1).

Conditions 1 to 4 are true today apart from the merge. Research may start on them alone; 5 to 8 stop a batch from leaving known-wrong cells or writing by hand.

## 3. Rule 10 from here

- #258 is the last mixed PR. The waiver is stated in its body and the owner accepts it by merging.
- T1 and T2 are tooling only and merge first. R1 onward carry rows only.
- A writer gap met during R1 onward is filed with `add-gap`, the content is parked in `refusals.jsonl`, and the batch goes on. A hand fix is allowed only as the owner's 2026-11-28 statement describes it, and is logged in the batch's `overrides-refusals-denials.md`.

## 4. DEFER and DO NOT DO

What the prior plans propose that the frame does not justify now. Each is "tidy" unless a research batch shows otherwise.

**Defer (open only when a batch meets the gap):**

| Proposal | Source | Why deferred |
|---|---|---|
| Render from the database, the four cell figures, element-level determinations (T-037, T-124, T-060) | REMEDIATION-PLAN | Render has no data to render until S1. Owner: the machinery fills the database. |
| Typed circumstance, amendment record, domain vocabulary, unit and kind warrants, displayed-name rule, tangent conversion, term merge and consolidation (T-091, T-092, T-139, T-135, T-136, T-137, T-142, T-143, T-129, T-130, T-131) | REMEDIATION-PLAN | Schema and vocabulary refinements. The record is legible without them. |
| New views (T-036, T-057, T-033), stage-name renames (T-118), state-graph binding (T-140), drift detectors (T-132, T-133) | REMEDIATION-PLAN | New machinery with no reader in the research path. |
| Mobility decomposition, ALL retirement, identity retirements (T-102, T-115, T-114, T-116, T-058) | REMEDIATION-PLAN | Population taxonomy: owner doctrine. Does not stop recording. |
| Doctrine amendments (T-120; unified plan PR-6), `retired_vocabulary` (310), `skill_vocabulary_audit` (49) | both | Owner-merged prose. No effect on rows. |
| Moving memos and tool data out of `governance/` (unified plan PR-4) | UNIFIED-PLAN | Tidy. |
| Dropping frozen dual-home columns (`governing_refs`, `admitted_ref_ids`, `terms_used`, `connections_produced`, `source_ref`) and stopping the convergence JSON writer | audit 2, 3.1 | Consistent at rest. Fix the convergence writer the next time `assess_cell.py` is opened for another reason. |
| Dropping `access_duration`, `access_stakes`, `life_stage_modifiers`, `rooms`, `weighting_profile`, `decisions`, `reasoning_doc_citations`; `slugs.bpc_path` and `sl_path` | audit 5 | Unread, harmless. A schema migration costs more than leaving them. |
| Deleting `workplan/pipeline-state-graph/` and the comparison in `validate_schema_cross_check` | audit 6 | Tidy. Do with any later cull. |
| Repointing the stage map's views, the contract's `judgment` anchor | audit 4 | Prose. |

**Do not do:**

- **No new check for walkability.** Every keyed hop is already proven by `PRAGMA foreign_key_check` inside a blocking test. The unkeyed hops are closed better by a writer (T1) than by another audit.
- **No new table for domain-to-group mapping yet.** GAP-388 part 2 is doctrine the owner or an adjudication supplies; T1(d) removes the refusal without it.
- **No verb for "prior before results" (GAP-384).** The prior committed to `priors.md` before the query carries a git timestamp, which is a better witness than a second database row. Keep the convention.
- **No session-record requirement, no pointer files.** Settled 2026-12-05.
- **No further cleanup pushes to #258.**
- **No re-run of the 63-task plan as a precondition for research.**

## 5. Owner questions this plan depends on

Listed in full, with options, in `FABLE-AUDIT.md` section 8. In brief:

1. OD-92: marker when stating sources differ. Recommended: the strongest verified, non-grey one.
2. OD-99: a retrieved but UNVERIFIED source's value carries ⚠; "could not be retrieved" means no logged retrieval. Recommended: yes to both.
3. OD-100: an unretrievable source with no route does not govern. Recommended: yes.
4. GAP-388: accept a figure with no lens now. Recommended: yes.
5. Accept CORRECTED source rows without a separate review. Recommended: yes.
6. Retire `session-consolidator`. Recommended: yes.
7. Delete `doctrine_recheck` with its skill and document. Recommended: demote now, delete yes.
8. Adopt this plan as the order of work; the 63 tasks become a backlog. Recommended: yes.
9. Is the owner browser still used? Supply three glosses, or it is deleted.
10. Merge #258 under the rule 10 waiver. Recommended: yes.
11. Pilot reading 6 (is choosing one reading per cell "computing"?). Recommended: defer until a renderer exists.
