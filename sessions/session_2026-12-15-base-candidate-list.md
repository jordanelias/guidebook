# Candidate vocabulary for `base`, with in-language equivalents

**Session id:** `session_2026-12-15-base-candidate-list`
**Branch:** `claude/eager-galileo-n30mdz`. **Session kind:** research preparation; proposal only. No database row, migration, script, schema or check change.
**Pointers:** `sessions/LATEST` moves to this session; `sessions/LATEST-RESEARCH` does not.

## 1. What the owner asked

"Carefully curate a comprehensive list of accessible design items/specifications/techniques that could be used to populate base. Unshallow to retrieve from guidebook v9/10 for starting point"; then "find translations or equivalents for all concepts for all languages involved in p1/2/3"; then "carefully double check your work"; then "commit all, merge and close session".

## 2. What was written

All under `workplan/2026-12-15-base-candidates/` (README there says how to re-run).
- `base-candidates.md`: elements, parameters, methods, spaces, provisions and model-seeded additions, with source locators; section 6 holds OD-165, OD-166 and OD-167, each with the default taken.
- `base-candidate-translations.md` and `.tsv`: equivalents per concept and language. A line is "sourced" only if its form was found, by word-stem match, in the cited in-language source on re-check.
- Fold tables, scripts and the readers' and translators' working files (session scratchpad).

## 3. Not done, and limits

- Nothing was ingested into `terms` or `base_parameters` (rule 10: tooling and data apart).
- Provisions are not translated. About a third of them still state a count, an exclusion or a preferred answer; they are marked and the file calls them leads, not vocabulary.
- The re-check shows a form occurs in the cited document, not that it names the concept; it is close to vacuous for forms of three characters or fewer.
- EU and ISO forms are unsourced (sites unreachable). `usage_type` is a placeholder on unverified lines. Several translators assumed their jurisdiction assignments.
- No antagonist pass was run. Python rules file (`.claude/rules/python.md`) was not read in this session. [UNVERIFIED: whether the scripts conform to it]
- OD-165 to OD-167 follow the highest number found (OD-164); a parallel session could collide.
