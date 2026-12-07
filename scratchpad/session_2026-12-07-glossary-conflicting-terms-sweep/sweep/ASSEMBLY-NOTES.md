# Assembly notes: governance/glossary.md

Session `session_2026-12-07-glossary-conflicting-terms-sweep`, 2026-12-07. Inputs: `GLOSSARY-SPEC.md`, the thirteen owner entries of 2026-12-07 (PS:9504 to PS:9692), `CLAUDE.md`, Part 2 and the owner-decision list of `merge-F1.md` to `merge-F4.md` (Part 1 consulted only to settle conflicts). Counts: re-run the commands in the glossary header; none is typed here.

## Structure
- Section 1 follows the owner's example order: page, item, category, specifications, reader-lens, disability-lens, parameter, provision, code, session, cell, tier. `session` and `cell` moved from F1's section 2, `tier` from F2's section 3.
- Sections 2 to 5 sorted case-insensitively. Placement by the governing sense: `locator`, `basis`, `cross-stage`, `ledger`, `attestation`, `admission`, `derived`, `crossing` moved from F3's section 4 to section 2; `evidence` from F2 to section 2; `provisional`, `stated`, `source` from F2 to section 4; `insufficient` to section 3.

## Duplicates merged (no sense dropped)
1. **pending** (F2, F3): one entry in section 4, `specifications.state` sense first, then `identity_need_icf` and the other columns.
2. **state** (F3, F4): one entry; F3's `identity_need_icf` sense kept beside F4's.
3. **locator** (F3, F4): same sense; cited by the verified heading and PS:5132.
4. **insufficient** (F3 DERIVED, F4 RULED): RULED, by the owner ruling of 2026-09-13 (authority 2), with the `extraction_relations.relation` value as its schema home.
5. **cross-stage** (F3, F4): different governing senses; both kept (see contradiction 2).
6. **basis** (F3 DERIVED, F4 RULED): RULED by `CLAUDE.md` §1 for the registry field; the column sense DERIVED.
7. **code**: F1 `code (item code)` + F3 `code (column)` + the "code as a tier" sense, which neither F1 nor F2 wrote (each pointed at the other). Written from `schemas/tier_derivation.py:65` (`code` computes to T6); a one-line pointer `code (as a tier)` sits in section 3 because the spec lists it there.
8. **category**: F1 + F3 `category (column)`.
9. **confidence**: F2 + F3 `confidence (column)`.
10. **parameter-by-disability-lens**: F1 `parameter-by-lens` + F2 `parameter-by-disability-lens states`.
11. **disability-lens**: F1 `approach` + F1 `lens columns` (+ the disability sense of F1 `lens`). `approach` keeps a short pointer entry because the owner named it.
12. **lens**: F1's entry split into reader-lens, disability-lens and a pointer entry `lens` that lists the adversarial and render senses as unnamed ([OPEN]).
13. **session**: F1 + F4 `session numbering and working-session counters`.
14. **marker**: F2 + F4 `band` (tier-system §8 calls the markers bands; F2 says "say marker"; kept as one entry with band ordinals in weighting left named).
- `audience` (F4) kept separate, rewritten as a pointer to reader-lens.

## Contradictions resolved, by the spec's authority order
1. **lens**: F1 marked it OWNER DECISION NEEDED (first entry against tenth); the thirteenth entry (authority 1, latest) rules it. F1's owner decision 1 is removed from section 7; only the thirteenth entry's [OPEN] (adversarial and render senses) stays, as item 4.
2. **cross-stage**: F3 governs by the stage-map marker (OD-11), F4 by the view (`CLAUDE.md` §3) and calls the marker "say multi-stage table". OD-11 is a delegated resolution, not the owner's words; neither sense is stale and they name different objects, so both are live and prose must qualify ("cross-stage view", "cross-stage table"). F4's renaming of the marker value is dropped.
3. **tier / design scale**: F2 called design-mode "Tier 0/1/2" "retired by Item V". The ninth entry (later, authority 1) leaves whether D-0003 keeps the word [OPEN]. Rewritten: Item V made the Mode names canonical and reserved "Tier N"; whether the word survives is open; meanwhile qualify it. Same in `design scale`. Listed as section 7 item 7.
4. **profile**: F4 said "say population (F1)"; F1 retires "population" for the identity sense (owner 2026-08-28). Rewritten "say identity".
5. **mode**: F2 said the owner calls identity, access need and ICF "approaches"; the thirteenth entry replaces that with "disability-lens".
6. **F3 role, code (column), state, pending; F1 cell, specification and determination, lens columns, identity, population**: "lens", "parameter-by-lens", "approach" rewritten as reader-lens, disability-lens, parameter-by-disability-lens per the thirteenth entry.
7. **ledger**: F3 RULED on `CLAUDE.md` usage. The owner's answer to OD-134 says the owner holds no fixed meaning; kept RULED on `CLAUDE.md` §6 (authority 4) with OD-134 cited.
8. **claim_type**: F1's register says three tables; the live schema has two (`source_value_extractions`, `reasoning_doc_citations`). Two used.
9. **Hyphenation of recommendations**: F1 wrote `X-by-Y`, F4 plain `X-Y` ("language-jurisdiction"). Harmonised to `X-by-Y` for crossings on the owner's own model ("parameter-by-lens"), in `pair`, `owed`, `scope`, `covered` and section 7 items 9 and 27. A recommendation only; nothing ruled.
10. **L1–L8, S1–S4**: the thirteenth entry writes "S1 to S3"; the `adversarial_findings.lens` CHECK holds S1 to S4. Both stated; the entry is not corrected here.
11. **best practice**: "most accommodating value or approach" rewritten "value or method", since "approach" is now no current name.

## Verification
- Every ledger heading quoted was matched against `grep '^## ' references/project-standards.md`; every `PS:N` line and every `file:N` was re-read; every `table.column` was checked against the live schema (`mode=ro`); decision ids checked in `decisions`.
- Fixed: `decisions/DR-2026-07-12-evidence-cell-state.md` does not exist; the file is `…-evidence-cell-state-schema-reconciliation.md`. `schemas/fdr_specialist.py` was renamed (`architecture/schema-spec.md:730`) and the successor is not in the tree; cited as such. `scripts/decision_capture.py` is deleted; cited as "the deleted validator" (D-0105). `scan_debt.py` is `scripts/audit/scan_debt.py`. `base_building` is not in the live schema; said so.
- [UNVERIFIED] marks carried from the merges and cleared by re-reading: `scripts/dbcore.py:1456`, `.claude/skills/run-pipeline/SKILL.md:179`, `scripts/research/retrieval_log.py:2396`, `scripts/db.py:13512`, `:4824`, PS:1495, and F1's search-cell coordinates (the `search_executions.deferred_reason` comment says "this cell" and names none).
- Carriers the merges marked `(slice)` without a verified line were either re-read or cited by file or document without a line; no sense was dropped. Short decision-record names (DR-2026-05-09, DR-2026-05-13, DR-2026-05-24, DR-2026-07-13, DR-2026-07-20, DR-2026-07-25, DR-2026-09-26) were checked to exist as files, not re-read for the quoted phrase.
- Every figure in the glossary is a command; no count is typed.

## Section 7
Ledger opens first (items 1 to 7: item ordering, category letters, "live", the adversarial and render lens name, where provision content lives, the determination engine's [OPEN], design-mode tier). Presence-only provisions (closed by the sixth entry) not listed. Then F1 (items 8 to 12; F1's item 1 removed as ruled), F2 (13 to 19), F3 (20 to 23), F4 (24 to 35). Nothing deduplicated away except F1 item 1; F3 item 4 and F1's category note were one question and are item 23.
