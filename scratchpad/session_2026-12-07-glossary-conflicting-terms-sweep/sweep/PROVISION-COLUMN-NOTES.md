# A provision's statement as an extraction row: decisions and the reader sweep

Tooling only (CLAUDE.md rule 10); no research rows. Governing: "Owner statement 2026-12-09 — a provision's content is
evidence; add a column if need be" and the sixth, ninth and eleventh "Owner statement 2026-12-07" entries
(`references/project-standards.md`). The column, its name and both CHECKs are reading 2's [ASSUMPTION], unratified.

## Decisions

1. **Order of the §8 ladder.** Nothing: refused, the owner asked for the home. A convention (provision guidance under
   a parameter, or in `observed_terms` only): refused by the sixth entry's ACTION (2) and the 2026-12-09 entry's
   ACTION (1). Reuse: `source_value_extractions` already carries locator, quote, status, lens links and translation
   pairing, so a provision row reuses all of it and adds one column. No new table, verb or check.
2. **Migration 170** (`scripts/migrations/170_extraction_provision_term.sql`; next number and target version derived
   from `ls scripts/migrations | sort -V` and `PRAGMA user_version`, 169). Rebuild by migration 168's recipe,
   generated from the live DDL, never retyped (the generator was a scratch script; the SQL is the record).
   `parameter_id` nullable; `provision_term_id TEXT REFERENCES terms(term_id)` appended last; table CHECKs: exactly one
   of the two, and a provision row's `claim_type` in qualitative, framework, absent.
3. **One trigger substitution.** `trg_sve_retired_row_frozen` gets `provision_term_id` last in its column list, so a
   retired provision row's subject is frozen like a figure's `parameter_id`. Indexes, the other three triggers and all
   ten dependent views are recreated verbatim from `sqlite_master`. Inbound FKs keep naming the table by the rename.
4. **No index on the new column.** Nothing queries by it at a volume that needs one.
5. **AFTER_DATA: 20261207035237.** The last committed data migration that writes the table follows the last existing
   cutoff, so the marker makes a rebuild run 170 on the rows the canonical database held. Without it the later INSERTs
   would still replay (each names its columns and a parameter_id); the marker is for fidelity, not necessity.
6. **Views, one by one** (each read from its stored SQL; the header of 170 carries the same list):
   `v_scan_ledger`, `v_reading_owed`, `v_deferred_acts` drop a provision row, rightly (the ledger is source x active
   parameter); `v_value_independence` and `v_coverage_parameter_via_admission` drop it, rightly (per-parameter values
   and reach); `v_unregistered_roots` drops it, left so (no code reader; its 'unregistered' arm is held by the FK);
   `v_root_id_conflicts` and `v_live_lens_links` keep it, rightly; `v_derived_figure_check` keeps it harmlessly (a
   derived row is numerical, so never a provision row); `v_determination_provenance` keeps it only if linked, and the
   one link writer (assess_cell.py) gathers by `x.parameter_id = ?`, so it never is.
7. **Writer** (`db.py add-extraction`, `insert_extraction`): `--provision-term-id` as the alternative to
   `--parameter-id`; refuses both, neither, a term `terms` lacks, and a claim_type in `dbcore.QUANTITY_CLAIM_TYPES`
   (reused, not retyped). Every other refusal kept. The reading rule for a provision row: any recorded reading of its
   source covers it (`_covering_scan` with parameter_id None), a full-scope one for `verified`; there is no ledger pair
   to match. Copy check and sibling note match on the subject actually given.
8. **Not added:** refusing a provision term that is also a registered parameter's term. No owner text forbids a term
   being both; recorded here for the owner, not built.
9. **`amend-extraction`:** `provision_term_id` joins `parameter_id` in `_NOT_AMENDABLE_SVE` as part of the row's key
   (a statement about another provision is another row). Without this the derived amendable set would have opened it.
10. **`dbcore.NOT_SHOWN`, `governance/stage-map.yaml`:** no entry. NOT_SHOWN lists text held for matching only
    (`source_clauses.clause_text`); the term pointer is shown. The stage map is per table; migrations 153 and 158 added
    columns to this table with no stage-map edit. `governance/context-map.yaml` regenerated (schema 170, the new FK).
11. **Glossary.** `provision`, `extraction`, `claim` say what the 2026-12-09 entry says; section 7 item 5 (where a
    provision's content lives) removed and the items after it renumbered, every Status pointer moved with them (checked
    by comparing each entry's pointed-at item names before and after); item 10 ("claim") no longer points at item 5 and
    keeps its own question. The header lists the 2026-12-09 entry. No [OPEN] of the ledger answered.

## Readers examined (CLAUDE.md rule 4)

Found with `git grep` over `scripts/ skills/ .claude/ governance/check-registry.yaml workplan/pipeline-state-graph/`
for the table and its ten dependent views. FIXED marks a change.

| Reader | What it does with parameter_id NULL | Verdict |
|---|---|---|
| `scripts/db.py` insert_extraction (add-extraction) | required parameter_id | FIXED (decision 7) |
| `scripts/db.py` _covering_scan, _require_full_scan_for_verified | NULL matched no reading; message said "parameter None" | FIXED |
| `scripts/db.py` amend_extraction, _NOT_AMENDABLE_SVE | new column would have been amendable | FIXED (decision 9) |
| `scripts/db.py` parameter report (~1353, ~1379), set-parameter-direction, retire-parameter count, add-gap | filter `parameter_id = ?` | correct, unchanged |
| `scripts/db.py` relate/repoint/derive-extraction, raise-follow-up, add-lens-link, retire-extraction, translations owed | no parameter read, or numeric checks refuse a qualitative input | correct, unchanged |
| `scripts/assess/assess_cell.py` gather_*, count_extractions, determine, confirmers, link writer | every query `x.parameter_id = ?` | correct: a determination reads its parameter's figures only |
| `scripts/audit/verified_scan_integrity.py` | inner join on base_parameters dropped the row while printing "every live extraction" | FIXED: LEFT JOIN, any reading covers a provision row |
| `scripts/audit/extraction_follow_up_audit.py` | would print "parameter None" | FIXED: prints `provision TERM-…` |
| `scripts/audit/scan_debt.py` | reads v_scan_ledger | correct, unchanged |
| `scripts/audit/research_batch_dod.py` | fixture INSERT and ledger reads | unchanged; see open point 2 |
| `scripts/audit/code_value_identity_audit.py`, `adjudication_integrity.py`, `extraction_relations_integrity.py`, `judgment_handoff_shape.py` (pins ref_id only), `graph/topology.py`, `skill_vocabulary_audit.py` | no parameter read | unchanged |
| `scripts/dbcore.py` | columns only | unchanged; see open point 1 |
| `scripts/tests/test_db_amend_writers.py` T078-41 | read the frozen trigger from migration 160's text, so a new column fails it by design | FIXED: reads the live trigger |
| other `scripts/tests/*` naming the table | fixtures give parameter_id; filters `= ?` | unchanged |
| `workplan/pipeline-state-graph/build_graph.py` P-AB | "parameter_id is NOT NULL" would read FAIL | FIXED: PASS on NOT NULL or the exactly-one CHECK (no registered check runs it; STATE-GRAPH.md and graph.json, its outputs, not regenerated) |
| `skills/adversarial-research_SKILL.md` | selected parameter_id only; a provision row read as "no subject" | FIXED: selects provision_term_id too |
| `.claude/commands/batch-done.md` | counts by `x.parameter_id = ?`; section (2) counts claim rows with lens links | unchanged: a provision row's lens filing is information there |
| `skills/connection-discovery`, `cross-population-conflict-mapper`, `run-pipeline`, `citation-miner` | prose | unchanged |
| `governance/check-registry.yaml` | names checks, no parameter_id SQL | unchanged |

## Open points (not changed; outside the write scope or not a NULL defect)

1. `scripts/dbcore.py` comment on `QUANTITY_CLAIM_TYPES` says no CHECK says which claim types are quantities; migration
   170's second CHECK now states the complement for provision rows. A prose caller to correct.
2. `research_batch_dod.py` R16 asks every adjudicated term to be a parameter or declined; a provision term would be
   pushed to decline-parameter. A question for the owner (sixth entry: a provision is never declined for lacking a
   quantity), not a NULL crash.
3. `v_unregistered_roots` does not see provision rows (decision 6).
