# What was decided, for the critic (repair session after runs 4 to 8, 2026-12-24)

Tooling (commit 1): GAP-872 engine change `_no_rule_repeat` (scripts/assess/assess_cell.py), amend-extraction and correct-cell widened,
redundant --value-as-written dropped, 1m30 read as 1.30, exemption names its render, plan recognised through a shell function, context map deleted.

Data (commit 2): `work/repair_repeats.py` holds every judgement: FOUND (made findings), RULES_ALREADY (root type set), ADOPTED (stays a claim, norm named).

Rule applied: a figure a source reports from another work is a finding with echo_of; a figure it asks for itself is a claim, even if taken from a norm
(owner 2026-12-07, "T2"). Engine effect over all 605 single-lens cells: tooling alone changes 0 on the old rows... see below.

- main engine, old rows -> new engine, old rows: 0 cells differ (no row carried the rule root type yet)
- main engine, old rows -> main engine, new rows: 16 cells differ
- main engine, new rows -> new engine, new rows: 3 cells differ (parameter 5 A-SELFCARE and d530, parameter 89 d465: no longer "proxy")
- no live determination exists: all eight are retired

Left as they are, on purpose: the study catalogue of REF-01126 (its own criteria, column headed "Normkriterien"), REF-01147's figures taken from the
French rule as its own guidance, REF-01139's criteria marked (C), the federation's own list in REF-01156, REF-01021 (government page explaining the rule),
statements of Inclusion Handicap in REF-01134, a review's or report's findings about studies (still supply direction).
