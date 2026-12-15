# Jurisdiction code convention (OD-162): delegated adjudication

**Status.** A Fable-class delegated adjudication under the owner's delegation of 2026-11-12 and his answer of 2026-12-15 (fifth), narrowed by his instruction of 2026-12-15 (sixth). **It is not the owner's words.** Independent check (condition (d)): **pending**. Nothing is renamed on this file; the ledger's action stands ("Do not rename a code before it is ratified by the owner's vetting"). Written 2026-12-15 against schema `PRAGMA user_version` 176; every figure below is a result of the command beside it and is to be re-run, not trusted.

## 1. The owner's words this decides under

In order, all 2026-12-15 (`grep -n 'South Korea should be KOR\|whatever best convention\|just use ISO 3166' references/project-standards.md`):

1. "South Korea should be KOR"
2. "I think every country should be 2 or 3 letters, whatever best convention is. UK is good, CAN is good, USA is good, CN is good, you know?"
3. "just use ISO 3166"

The third names the standard. By rule 0 it supersedes, on contact, the earlier ruled convention "UK, never GB" (`governance/jurisdiction-philosophy.md` §3.3; ledger 2026-09-18, `grep -n 'UK, never GB' references/project-standards.md`) and the owner's own example "UK is good" where they differ from the standard. ISO 3166-1 has two letter forms. What remains to decide is the form, the placement of the four non-country codes, and the cost.

Reserved to the owner and not touched here: which jurisdictions are held, their scope, and their names (`name_en`; Taiwan's and Korea's names are his rulings and do not follow ISO's short names).

## 2. What is held (derived)

```
python3 - <<'PY'
import sqlite3; con = sqlite3.connect('file:data/guidebook.db?mode=ro', uri=True)
print(con.execute("select kind,count(*) from base_jurisdictions group by 1").fetchall())
print(con.execute("select jurisdiction_code from base_jurisdictions where kind='country' and length(jurisdiction_code)<>2").fetchall())
kind = dict(con.execute("select jurisdiction_code,kind from base_jurisdictions"))
for (t,) in con.execute("select name from sqlite_master where type='table'"):
    for c in con.execute(f'pragma table_info("{t}")'):
        if c[1] in ('jurisdiction','jurisdiction_code','parent_code'):
            rows = con.execute(f'select "{c[1]}",count(*) from "{t}" where "{c[1]}" is not null group by 1').fetchall()
            print(t, c[1], {k: sum(n for v,n in rows if kind.get(v)==k) for k in ('country','meta')},
                  {x: sum(n for v,n in rows if v==x) for x in ('UK','KR')})
PY
```

- **Codes.** 54 rows: 50 `country`, 4 `meta` (`EU`, `UN`, `INT`, `ISO`), 0 `sub-national`. Every country code is two letters. 49 are the ISO 3166-1 alpha-2 code; one, `UK`, is not (ISO assigns `GB`; `UK` is only reserved in ISO's list). None is alpha-3. [This sentence about ISO is from the adjudicator's knowledge, not a fetched payload; the tooling PR verifies all 50 against the fetched list, §6.]
- **No foreign key points at the key.** `PRAGMA foreign_key_list` finds one referrer, `base_jurisdictions.parent_code` (0 rows). The other columns are plain `TEXT`, held to the vocabulary by the writer (`dbcore.check_jurisdiction`) and by the check `jurisdiction_db_vocabulary`. A rename is therefore an explicit `UPDATE` per column; nothing cascades and nothing in SQLite refuses an orphan.
- **Columns holding a code** (table.column: country cells / meta cells; `UK` / `KR`):
  `base_jurisdictions.jurisdiction_code` 50/4; 1/1 · `lang_jur_map.jurisdiction` 61/18; 1/1 (part of the primary key) · `research_code_leads.jurisdiction` 90/12; 17/0 (in a UNIQUE) · `evidence_sources.jurisdiction` 78/5; 5/3 · `source_value_extractions.jurisdiction` 408/4; 39/20 · `search_executions.jurisdiction` 210/23; 11/15 · `term_aliases.jurisdiction` 268/0; 11/27 · `gaps.jurisdiction` 21/0; 1/1 · `economics_entries.jurisdiction` 1/0; 1/0 · `source_locators.jurisdiction` 30/26; 5/0 (a free-text column: 434 further cells hold prose, GAP-008) · `reasoning_doc_citations.jurisdiction` 0 rows.
  **Totals: 1,217 country cells, 92 meta cells; `UK` 92 cells, `KR` 68 cells.**
- **Frozen rows.** `trg_sve_retired_row_frozen` aborts an `UPDATE OF jurisdiction` on a retired extraction. 24 retired rows hold a country code (1 `UK`, 1 `KR`): `select count(*) from source_value_extractions where retired_at is not null and jurisdiction is not null`, filtered by kind.
- **Views that read the key or a code column** (`select name from sqlite_master where type='view' and sql like '%jurisdiction%'`): `v_research_scope`, `v_source_admission`, `v_attested_term_forms`, `v_term_names`, `v_gap_subject`, `v_item_provenance`, and the five coverage views (`v_coverage_parameter_via_admission`, `_priority`, `_lens`, `_jurisdiction`, `_branch`), which join `base_jurisdictions` on the code. None holds a literal code. Indexes: `ix_econ_juris`, `ix_rcl_jurisdiction`, `ix_se_cell`, `ux_term_aliases_occurrence`.
- **The table's own CHECK** carries `jurisdiction_code NOT LIKE 'GB%'`. It refuses `GB` **and `GBR`**: either ISO form needs `base_jurisdictions` rebuilt. It also requires a sub-national code to be `<parent_code>-<subdivision>`.
- **Code.** `schemas/enums.py` no longer holds a `JurisdictionCode` (only a docstring line says "24 canonical", stale); the vocabulary is the table, read by `dbcore.declared_jurisdictions()`. Hard-coded `GB` refusals: `scripts/db.py` (`add-jurisdiction`, `grep -n "startswith(\"GB\")" scripts/db.py`), `scripts/dbcore.py` selftest ("refuses GB and names UK"), `scripts/validate_jurisdiction.py` (two places), `scripts/audit/jurisdiction_db_vocabulary.py` (parses the rejected spelling from the philosophy document), `scripts/tests/test_db_integrity.py` (`_JUR_CANON = {"GB": "UK"}`), `scripts/tests/test_db_amend_writers.py`. `scripts/tests/test_assess_cell_pilot.py` uses `GB` as fixture data only. No verb renames a code (`add-jurisdiction`, `name-jurisdiction`, `add-lang-jur-pair`, `set-pair-scope` are the writers).
- **Registry.** `jurisdiction_db_vocabulary` and `validate_jurisdiction`, both `basis: base/base-jurisdiction-vocabulary` (`grep -n -A8 'id: jurisdiction_db_vocabulary' governance/check-registry.yaml`).
- **Committed data migrations.** `grep -l -i jurisdiction scripts/migrations/data_* | wc -l` gives 112 of 216; 3 files INSERT into `base_jurisdictions`; `grep -l "'UK'" scripts/migrations/* | wc -l` 21, `'KR'` 15. They are immutable and replay the old codes forever.
- **Prose and skills** (files with the bare word, `grep -rlw`): `UK` in `references/` 237, `workplan/` 53, `scripts/` 53, `skills/` 6, `governance/` 5; `KR` 128, 26, 24, 2, 0. Skills citing literal codes: `multilingual-research`, `jurisdiction-tracker`, `gap-driven-mining`, `supersession-audit`, `functional-deficit-researcher`, `adversarial-research`. `governance/research-contract.yaml` names columns, not codes. Retrieval-log manifests hold no `"jurisdiction"` field (`grep -rl '"jurisdiction"' retrieval-log | wc -l` is 0). Most of the `references/` and `workplan/` hits are frozen records, which are not rewritten under any option.
- **Two collisions the two-letter form carries today.** `lang_jur_map` holds language and jurisdiction as upper-case two-letter codes side by side, and some strings mean different things in each column (`AR` is Arabic as a language and Argentina as a jurisdiction; `DE`, `ES`, `FR`, `IT`, `FI` are both). `gaps.category`'s CHECK holds `'CR','EC','EG','MX'`, each also a held country code.

## 3. The options

**(A) Keep the codes, change `KR` to `KOR` only.** 68 cells, one base row. Superseded by the third statement: the set stays non-ISO (`UK`) and mixed, and no rule would say why Korea alone has three letters. A reader cannot derive a code; each must be remembered. Rejected.

**(D) Stable key plus an alias or display column in `base`.** Smallest change by §8's order (one column, 50 cells, no rename, fully reversible), and rule 5 is not broken (a second code is a different fact). Rejected for three reasons. It does not do what the owner said: the codes in the tables he reads and greps would still be `KR` and `UK`. It makes two codes per country, which is worse for legibility than either one. And nothing reads it: the rendered page shows `name_en`, so the column would be an unread field (§8).

**(C) ISO 3166-1 alpha-2.** One code changes: `UK` becomes `GB`. 92 cells in 10 columns, 1 frozen row. `KR`, `US`, `CA`, `CN` stay.
- Serves the owner's words: "ISO 3166" yes; "CN is good" yes; but **"South Korea should be KOR" no, "CAN is good" no, "USA is good" no**, and "UK is good" no.
- Integrity: continuity with every committed migration and frozen record for 49 of 50 codes; ISO 3166-2 sub-national codes (`CA-ON`) fit the existing prefix CHECK unchanged. Keeps both collisions of §2.
- Cost: the same machinery as (B) (table rebuild for the CHECK, the frozen-row trigger, the `GB` refusals reversed in six files, the philosophy document), over a thirteenth of the cells.

**(B) ISO 3166-1 alpha-3.** All 50 country codes change (`USA`, `GBR`, `CAN`, `KOR`, `CHN`, …). 1,217 cells in 10 columns, 24 frozen rows, 79 `lang_jur_map` primary keys, 102 `research_code_leads` unique keys.
- Serves the owner's words: "ISO 3166" yes; "KOR" yes; "2 or 3 letters" yes; "CAN is good", "USA is good" yes; "UK is good" and "CN is good" no (`GBR`, `CHN`).
- Integrity: a jurisdiction code can no longer be read as a language code or a gap category (both collisions end); three letters are closer to the English name for a reader who reads only English (criterion 2). Against it: every frozen record, search log and the 112 data migrations speak the old codes, so a reader of history needs the mapping, which must be held in one findable place (the migration); a future sub-national code becomes `CAN-ON`, a hybrid that is not an ISO 3166-2 code.
- Risk: the rename is larger, but the same kind as (C); see §5.

**Reversibility, both (B) and (C).** The mapping is one-to-one, so an inverse migration restores every cell. What is not reversible is the record: sessions written between the two would cite codes of a retired dialect.

## 4. The non-country codes

`EU`, `UN`, `INT`, `ISO` stay as they are under either form. The owner's sentence is about "every country"; these rows are `kind = 'meta'`, and `kind` is the one home of the fact that a code is not a country's. Renaming them buys nothing and costs 92 cells. Under (B) the country rule is "exactly three letters", so `EU` and `UN` are visibly not countries; `INT` and `ISO` are three letters and must be confirmed absent from the fetched alpha-3 list in the tooling PR (the adjudicator believes neither is assigned, from knowledge, not a payload). Under (C) the same confirmation is owed for `EU` and `UN` against the alpha-2 list.

Sub-national codes: none is held, so nothing migrates. [ASSUMPTION: under (B) a sub-national code keeps the table's rule, `<parent_code>-<ISO 3166-2 subdivision part>`, e.g. `CAN-ON`; unratified, and raised again when the first one is admitted.]

## 5. Resolution

**Recommended: (B), ISO 3166-1 alpha-3 for every `kind = 'country'` row; meta codes unchanged. Held, not executed, until the owner vets it (§7).**

Criterion that decided it. Not cost: (C) is far cheaper. What decides is condition (e) of the delegation and rule 0: a delegate does not override a live owner statement, and does not decide what he meant. Alpha-3 is the only form that satisfies all three of his statements at once. Alpha-2 would set aside "South Korea should be KOR", the statement that opened the question, together with two of his four examples; alpha-3 sets aside only examples that "just use ISO 3166" already put in doubt (`UK` falls under either form). On his criteria in order: (1) both forms are the standard, alpha-3 removes two live ambiguities, alpha-2 keeps continuity with history, roughly even; (2) alpha-3 is the more legible to an English reader; (3) neutral.

What would change it. The owner saying he prefers the smaller change and that `KR` may stay; or the tooling PR finding that the rename cannot replay.

**Why the owner still has to see it.** The price of honouring "KOR" as a standard and not as an exception is 1,217 cells against 92. That trade is one country's stated code against a thirteen-fold rename, and it is his.

## 6. Plan, if (B) is ratified (rule 10: tooling, then data)

**PR 1, tooling only.**
1. Fetch the ISO 3166-1 list through `retrieval_log.fetch()` (the UN M49 page already logged in `retrieval-log/session_2026-12-14-lang-jur-map-codes/` carries an ISO alpha-3 column; confirm it holds all 50, including `TW`, which the same record says M49 omits, or fetch a second source). The mapping is read from the payload, never typed from memory (CLAUDE.md §5(c)).
2. One schema migration, carrying `-- AFTER_DATA: <timestamp of the newest committed data migration>`. Without that line `build_plan()` runs it before the data migrations that INSERT two-letter codes, and the rebuild fails. It: drops and recreates the views that read `base_jurisdictions` and `trg_sve_retired_row_frozen`; rebuilds `base_jurisdictions` with the mapping applied and a CHECK of `kind <> 'country' OR jurisdiction_code GLOB '[A-Z][A-Z][A-Z]'` in place of the `GB` clause; and UPDATEs every column named `jurisdiction` (set derived from `sqlite_master`, as `jurisdiction_db_vocabulary.py` derives it) where the value is a held country code, leaving prose cells of `source_locators` alone. A key rename is structural and belongs with the CHECK it must satisfy in one transaction; migration 132 (the language fold) is the precedent. The mapping table inside this migration is the one home of old-to-new for readers of history.
3. Delete the `GB` refusals and their tests (`db.py`, `dbcore.py` selftest, `validate_jurisdiction.py`, `test_db_integrity.py`, `test_db_amend_writers.py`); `add-jurisdiction` relies on the CHECK. Rewrite `governance/jurisdiction-philosophy.md` §3.3 and its validation row (which `jurisdiction_db_vocabulary.py` parses), the stale `enums.py` docstring line, the `economics_entries` comment, and the six skills' literal codes. Record the supersession of "UK, never GB" in the ledger (rule 0). Net code is expected to shrink.
4. Sweep prose callers in `governance/`, `skills/`, `.claude/`, `architecture/` with `grep -rw` (rule 4, rule 7a); frozen records stay.

**PR 2, data.** Nothing, if step 2 carries the rename. Research batches after PR 1 write alpha-3 through the existing verbs.

**Tests that can go red, and should be made to.** `migrate_db.py --rebuild /tmp/rebuilt.db` (replay ordering; the decisive one); `migration_reproducibility_deep` (row-level, advisory, run it deliberately since the blocking check compares counts only and cannot see an UPDATE); `jurisdiction_db_vocabulary` (an un-renamed cell is outside the vocabulary, including a frozen row the trigger protected); `schema_reference_audit`; `run_checks.py --selftest`; `dbcore` selftest; `test_search_log_completeness.py`, `test_run_pipeline_refusals.py`, `test_db_amend_writers.py` (fixtures with two-letter codes); the coverage views compared before and after by row count per pair (a 0-row view proves nothing, rule 4). In-flight work: the uncommitted data migrations of `session_2026-12-15-data-repairs-after-premise-check` must be committed before the `AFTER_DATA` timestamp is chosen.

If (C) is chosen instead, the same plan applies with a one-row mapping and a two-letter CHECK.

## 7. What the owner must rule on

**OD-163.** Next free number by `grep -rhoE 'OD-[0-9]+' references/project-standards.md workplan governance | sed 's/OD-//' | sort -n | tail -1`, plus one.

"Just use ISO 3166" leaves two forms. Which one?

- **Three letters (recommended).** South Korea is `KOR`, as you said; also `USA`, `CAN`. The United Kingdom becomes `GBR` and China `CHN`. Every one of the 50 country codes changes, in about 1,200 cells; older records keep the two-letter codes and are read through one mapping.
- **Two letters.** Only the United Kingdom changes, to `GB`. South Korea stays `KR`, and the USA and Canada stay `US` and `CA`. About 90 cells change.

In both, `EU`, `UN`, `INT` and `ISO` stay as they are, because they are not countries.
