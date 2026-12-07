# Brief: merge the sweep and draft the glossary

Session `session_2026-12-07-glossary-conflicting-terms-sweep` (a tooling session). Repository /home/user/guidebook.
Inputs: `scratchpad/session_2026-12-07-glossary-conflicting-terms-sweep/sweep/` holds nine slice reports (`s1-operational`, `s2a-doctrine`, `s2b-pipeline-ops`, `s3a-standards-1`, `s3b-standards-2`, `s3c-standards-3`, `s4a-architecture`, `s4b-decisions`, `s5-code`), `seed-db-mechanical.md` and `PROTOCOL.md`. Read every report in full. Several hundred token blocks overlap across slices.

## Authority, highest first (CLAUDE.md rule 0: a live owner statement supersedes every prior record it touches)
1. The nine entries headed "Owner statement 2026-12-07" (and "(second)" to "(ninth)") at the end of `references/project-standards.md`. Read all nine. The owner's worked example governs item, category, specifications (as the umbrella), lens (reader roles), approach, parameter (quantitative only), provision (qualitative or spatial) the code scheme and session (a Claude chat session, seventh entry) and cell (a table cell, eighth entry; the parameter-by-lens unit now has no ruled name) and tier (a level in a hierarchy, by default the evidence ladder, ninth entry). The marked [OPEN] and [ASSUMPTION] items stay open: do not answer one.
2. A later owner ruling over an earlier one (ledger entries carry dates).
3. The live schema, for what a table, column or enum value is (read the database read-only through Python; `CHECK` lists are the vocabularies).
4. `CLAUDE.md`.
5. Everything else. A governance file, skill, architecture document or decision record that uses a word in an older sense is a *stale carrier*, not an authority.

## Deliverables
A. `scratchpad/session_2026-12-07-glossary-conflicting-terms-sweep/sweep/MERGED-REGISTER.md`: every token reported by any slice, merged by token (join variants and plurals; keep the slice ids and `file:line` of every sense), with the conflict type, the sense that governs and why (cite the authority), and the stale carriers. This is the evidence; completeness beats concision. Put a one-line header with the number of distinct tokens, and give the command that regenerates the count, not a typed figure (CLAUDE.md rule 7a).
B. `governance/glossary.md`: the definitive glossary. Entry per token with a governing sense, in this shape:

```
### <term>
- **Means:** one or two sentences, in the owner's usage where the owner has spoken.
- **Authority:** the ledger entry (heading), decision id, schema object or `CLAUDE.md` section that fixes it.
- **Not:** each other live or retired sense, as `sense — where it lives — say <X> instead`.
- **Status:** RULED | DERIVED (the schema fixes it) | OWNER DECISION NEEDED
```

Order the file: (1) the owner's example words first (page, item, category, specifications, lens, approach, parameter, provision, code); (2) pipeline and data-model words (stage, layer, cell, specification and determination, claim, extraction, term, alias, form, lens columns, identity, population, element, row); (3) evidence words (tier, marker, Co-1, Co-2, T2, anchor, convergent, verified, covered, floor, code as a tier); (4) keys and enum values whose meaning differs by table (status, kind, role, outcome, verdict, pending, deferred, reviewed, superseded, source, base, coverage); (5) id spaces (T-, D-, OD-, OR-, OW-, R-, C-, E-codes and the rest); (6) retired tokens: one line each pointing at `governance/retired-vocabulary.yaml`, never restated; (7) a closing section "Owner decisions needed": each token where two live senses stand and no ruling picks one, with the competing senses, the carriers, and a recommendation (a recommendation, not a ruling).

## Rules
- **No sense is invented.** A governing sense comes from authority 1 to 4. Where none exists, the status is OWNER DECISION NEEDED, and you give the competing senses and your recommendation. Quote nothing from memory: verify every cited entry heading, `file:line` and schema object with `git grep` or a read-only database query before you write it.
- **Point, do not copy (rule 5).** A definition held in the schema is DERIVED: say what the column or table is and point at the CHECK or table. A table or ladder held in `governance/tier-system.md` (tiers, markers) is pointed at, never reproduced. Do not list enum values. Do not type counts (rule 7a): give the command.
- **Nothing is edited elsewhere.** Do not edit a stale carrier, `CLAUDE.md`, a skill, the schema or a record. List stale carriers in deliverable A and in the glossary's "Not" lines. Only the two deliverables are written.
- **Scope of the glossary.** Every token with two or more live senses of medium or high risk, plus every token the owner named. Low-risk tokens stay in deliverable A only. Say in the glossary header what the cut was.
- **Header of `governance/glossary.md`:** `Status: DRAFT, not ratified.` Say which owner statements it rests on, state that where it and an older file disagree the glossary wins on the owner's example, and give the sweep's date, session and the regeneration commands. `CLAUDE.md` will point here; this file points back to `CLAUDE.md` for process and rules only.
- Canadian English. Exacting, no padding. Entries short: the glossary is read on every question about a word.
- Report: at most 220 words. State the number of distinct tokens merged, the number of glossary entries, the number of OWNER DECISION NEEDED entries, and the five hardest calls you made and why. Flag anything you could not verify as `[UNVERIFIED]`.

## Division of the merge (four families; you take one)
`token-index.tsv` in the same folder lists the 269 raw token headings and the slices that report each (variants join across slices: `lens` and `lenses`, `Tier` and `tier`, and so on; search every report for a token's variants). Read the whole of `PROTOCOL.md`, this file, the nine "Owner statement 2026-12-07" entries of `references/project-standards.md`, and `CLAUDE.md` first. Then take your family. A token not named below belongs to **F4**.
- **F1: the owner's own words and the data-model nouns.** item, category, specification(s), determination, parameter, provision, element, value, row, cell, practice, term, alias, form, slug, claim, extraction, population, identity, lens (every sense, including adversarial and render lenses), approach, code and `E-##`-style item codes, session, layer, stage, base, page, book, part, entity, surface, render.
- **F2: evidence and weighing words.** tier (every ladder), marker and the glyphs, Co-1, Co-2, T2, T3, anchor, best practice, floor, minimum, thin, grey, verified, covered, convergent, convergence, confidence, provisional, stated, pending-as-state, regulatory stratum, independent, root, ground, source, evidence, mode, scale, axis and axes, `ALL`, access need, functional demand.
- **F3: keys, columns, tables and enum values.** every token from `s5-code`, `seed-db-mechanical.md` and the key-collision blocks elsewhere: status, kind, role, outcome, verdict, category-as-column, confidence-as-column, code-as-column, pending, deferred, reviewed, superseded, scope, catalogue, coverage, jurisdiction code, `PCS`, backfill, `current_session`, and every token of the form `<table>.<column>` or a view or table name.
- **F4: everything else.** id spaces (`T-n`, `D-n`, `OD-n`, `OR-n`, `OW-n`, `R-n`, `C7`/`C07`, `L1`-`L8`, `S1`-`S4`, `E-##`), gap and GAP, batch, check, gate, level, enforcement level, mining, session counters, retired-live tokens, and every token no other family names.

## Your output (one file, `sweep/merge-<F1|F2|F3|F4>.md`), two parts
**Part 1, REGISTER.** One block per merged token: `### <token>`, then the type; each sense as `label | verbatim quote | file:line | slice id | live|retired|superseded`; the governing sense and the authority that fixes it; the stale carriers (file:line). Re-verify at least the governing sense and each stale carrier you cite with `git grep -n -F` before you write it; quote nothing from memory.
**Part 2, GLOSSARY ENTRIES.** The entries for `governance/glossary.md` in the shape above, in the order of the section of the glossary they belong to, ready to paste. Mark each OWNER DECISION NEEDED entry and put its competing senses, carriers and your recommendation in a closing `## Owner decisions needed` list for your family.
Overlapping tokens across families: write the entry in the family the list gives it to and leave a one-line pointer in the other family's register.
Your final message: at most 200 words (tokens merged, entries written, owner decisions needed, hardest calls, anything `[UNVERIFIED]`).
