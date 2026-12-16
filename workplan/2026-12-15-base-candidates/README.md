# Candidate vocabulary for `base`, with translations

Purpose: a proposal list of accessible-design elements, parameters, methods and spaces (names only, no values, no prior-version codes), and an in-language equivalent of each concept for every in-scope language. Nothing here is written to `data/guidebook.db`; turning it into `terms` / `base_parameters` rows is a later, separate (tooling-then-data) step.

Deliverables: `base-candidates.md` (read this first; section 6 holds the owner's open points) and `base-candidate-translations.md` / `.tsv`.

Inputs: prior-version guidebook text under `versions/` and `_archived/` (read-only). Folding rules the recorder applied are the `*_folds.tsv` files and `additions.tsv`.

Re-run, in order: `extract_item_specs.py` → (readers' outputs in the session scratchpad) → `merge_readings.py` → `build_candidates.py` → `make_translation_inputs.py` → (translator outputs `tout-XX.txt`) → `merge_translations.py` (set `SRC_CACHE` to a directory outside the repo; it re-fetches the cited sources and keeps a translation line as sourced only if its form is found in the source).

Reliability: a `sourced` translation line is one whose form was found, by 6-character word-stem match, in the cited in-language page or PDF; everything else is `model_seed` and tagged `[UNVERIFIED-TERMS]`. Machine translation is accepted for now (owner, 2026-12-14); no reader is shown anything not reviewed (OD-30).
