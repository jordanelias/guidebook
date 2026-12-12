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

## Repair after adversarial pass on 2868c4bb

Migration 170 is unchanged (committed and pushed). Each finding was reproduced on a scratch copy of the database
before it was repaired; the reproduction script and its before and after runs are in the writer's transcript.

- **F1 REPAIRED.** Reproduced: `add-extraction --provision-term-id TERM-089 --claim-type qualitative --claimed-value
  1525 --claimed-unit mm --comparator ">="` exited 0, and `amend-extraction --field comparator` on a provision row
  exited 0 (`--field claimed_unit` was already refused, by the reformat rule, not by a provision rule). Now
  `db._refuse_figure_on_provision` (reads the row's `claimed_unit` and `comparator` cells: a unit is a figure's scale,
  a comparator its direction) refuses either on a provision row in `insert_extraction` and in `amend_extraction`, with a
  refusal that says a figure is filed under its parameter. **The schema alone does not hold this:** migration 170's
  second CHECK reads `claim_type` only, so a plain UPDATE of `claimed_unit` or `comparator` on a provision row passes
  every constraint. No CHECK was added (the migration is committed).
- **F2 RECORDED; no test added.** The tests over the changed functions: `scripts/tests/test_run_pipeline_refusals.py`
  runs to completion and is red with the same four cases on untouched origin/main, at 2868c4bb and on this tree (V05,
  V06: the fixture rows they amend are retired; T01; E04); `scripts/tests/test_scan_contract.py` is red with six
  (T031-17, T031-18, G01, G02, C01b, C02) on origin/main and on this tree; `scripts/tests/test_db_amend_writers.py` was
  not used (the orchestrator's finding: it aborts on a merge-parameter refusal over `gaps`, on origin/main too). Every
  file that could hold a case is already red, so the new refusals (F1, F3, F9) have no test; their evidence is the
  reproduction above and below.
- **F3 REPAIRED.** Reproduced: a provision row on REF-00988, whose only readings are targeted at parameters, exited 0;
  `verified` on a provision row passed on REF-00987's catalogue reading. A whole-source reading is recorded as
  `source_scans.mode = 'catalogue'` ("read the whole source against the whole catalogue", run-pipeline section 3;
  the scan contract, `references/project-standards.md`). `_covering_scan` now covers a provision row by a catalogue
  reading only; `_require_full_scan_for_verified` refuses `verified` on a provision row outright, naming the reason
  (`record-scan` has no provision mode; a reading's coverage of a provision is a later change), so add-extraction and
  amend-extraction both refuse it. `scripts/audit/verified_scan_integrity.py` mirrors both: a provision row with no
  catalogue reading is NO-COVERING-READING, and a `verified` provision row is VERIFIED-WITHOUT-FULL-READING whatever
  its readings (checked on the before-repair copy: both fixture rows listed).
- **F4 REPAIRED.** (a) `skills/run-pipeline_SKILL.md` evidence section: a provision statement is `add-extraction
  --provision-term-id`, with a lens, qualitative, framework or absent, no unit or comparator, a number under its
  parameter, a catalogue reading, never `verified` yet. (b) `research_batch_dod.py` R16: a term a live extraction names
  by `provision_term_id` is disposed of (derived from the table), message updated; checked on a copy (R16 debt 8 -> 7
  after one provision row on an undisposed term; `--selftest` PASS). This closes open point 2 above. (c) `CLAUDE.md`
  stage table ("for each parameter or provision"); `assess_cell.py` B4c comment; `db.py` add-extraction help and the
  insert_extraction docstring; `governance/glossary.md` stamp now says the migration 170 entries were read against
  170 (left the 169 stamp; PS:1118, PS:1495 and PS:5097 re-checked against their quoted text on 2026-12-09, unmoved,
  since the ledger only grew at its end). STATE-GRAPH.md, graph.json and the dbcore.py comment left as open point 1 and
  the reader table say.
- **F5 DEFERRED to the owner.** Nothing built. `governance/glossary.md` section 7 item 58 (may a term be both a
  parameter-term and a provision-term; may a declined element be a provision-term; is a statement filed once), with
  the recorder's hyphenated recommendation; the **provision** entry's Status points at it. `agree_check.py`: every
  class 0.
- **F6 RECORDED.** Migration 170's `v_unregistered_roots` paragraph justifies dropping a provision row by the
  `unregistered` arm, which the root_id FK holds empty; every live row of the view is the `rootless` arm (derive: `select defect, count(*) from v_unregistered_roots group by 1`), which the
  paragraph does not discuss. A provision row with a non-registry root_type and no root would be dropped from that arm.
  A comment error in a committed migration: recorded here, not edited.
- **F7 RECORDED.** The provision claim-type rule is typed twice: the writer refuses a blacklist
  (`dbcore.QUANTITY_CLAIM_TYPES`) and migration 170's CHECK admits a whitelist (qualitative, framework, absent). They
  agree today only because the column's CHECK has five values. Deriving the writer's test from the CHECK would remove
  the second copy; not done (smallest change; the CHECK still holds the rule).
- **F9 REPAIRED.** Reproduced: `raise-follow-up --reason absence-needs-tested-value` on an absent provision row exited 0;
  `insert_extraction` with a provision term and no claim_type died on `NOT NULL constraint failed`. Now both are refused
  in words. The refusals that said "for this parameter" (absent with a value, a value missing, absent not a finding) say
  "provision" on a provision row. `siblings_for_this_parameter` renamed `siblings_for_this_subject`: no reader in
  `scripts/`, `skills/`, `.claude/` or `workplan/` (git grep), so nothing needed the old key.
- **F10 RECORDED.** The 2868c4bb commit message says "six readers made NULL-safe"; the reader table above has eight
  FIXED rows. The database blob grew with migration 170's rebuild and holds free pages (derive: `PRAGMA freelist_count`
  against `PRAGMA page_count`); no VACUUM is needed (the migration path, not the blob's page layout, is the record).
- **F8 REPAIRED.** Ledger entry "Recording 2026-12-09 — what the provision column supersedes" appended: migration 073's
  NOT NULL and the 2026-08-26 RULE's measured premise superseded only for a row about a provision; the judgment object
  for a figure stays the canonical parameter. No SUPERSEDES line, the supersession in prose, with CONDITION, ACTION and
  DATE.

After-repair reproduction (fresh copy of `data/guidebook.db`): F1 insert, F1 amend (unit, comparator), F3 targeted-only
source, F3 verified (insert and amend), F9 follow-up, F9 no claim_type: each refused. Accepted: a qualitative row on
REF-00987 (catalogue reading, full) naming TERM-006, no unit, `--needs A-REACH`, preliminary; and an absent finding on
the same source and term.
