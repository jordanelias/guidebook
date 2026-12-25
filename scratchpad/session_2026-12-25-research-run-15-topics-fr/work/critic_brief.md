# What the critic of research run 15 is to attack

Attack the committed state at HEAD of the branch claude/research-run-20261225-0245. Read `.claude/commands/research-run.md` (sections 3 to 7b) and `.claude/skills/run-pipeline/SKILL.md` sections 3 to 5 for what the rows are held to. The database is `data/guidebook.db`, opened read-only.

**This run's rows** (`created_by_session` or `updated_by_session` = 'session_2026-12-25-research-run-15-topics-fr'; the newest migration `scripts/migrations/data_*_2026-12-25-research-run-15-topics-fr.sql`):
- REF-01072, the Danish road directorate's handbook on accessible streets (2017), held before and read whole now, tier 5. Text: `retrieval-log/session_2026-12-07-visual-aids-wayfinding-3/e27faca0837052a9-full-text.txt`; page images `retrieval-log/session_2026-12-25-research-run-15-topics-fr/e27faca0837052a9.p00NN.png` (zero-based).
- REF-01207, Voir+, a Geneva guide to light, contrast and signs in homes for old people, French, 2020: `retrieval-log/session_2026-12-25-research-run-15-topics-fr/126f98ea2f747f04-full-text.txt`. Tier 2 by OD-176.
- REF-01206, sheet of the French confederation of blind people on stairs in the street, 2021: `retrieval-log/session_2026-12-25-research-run-15-topics-fr/d5ac3df2a06fc2e9-full-text.txt`. Tier 2 by OD-176.
- Nine searches (notes against the saved result lists), candidates (also the rewritten notes of 452 and 453), new terms and four new parameters, Danish and French forms, the direction of the parameter on the distance of a parking bay, connections, CONF-0003, gaps (GAP-422 amended), population grades, citation mining, leads, the marking of figures as verified (reports in `scratchpad/session_2026-12-25-research-run-15-topics-fr/work/read_*_out.json`, `again_*_out.json`: a figure changed after it was read must have been read again).
- What the sources say that no row holds, sampled in each.
- No hand fixes were made before this pass (`spot-repairs.jsonl` does not exist).

**The previous repairs, which nobody has read since they were made** (run 14): migrations `data_20261225021904`, `data_20261225021907` and `data_20261225022637` in `scripts/migrations/`, with `scratchpad/session_2026-12-25-research-run-14-eu-fr/spot-repairs.jsonl` and `qc-report.md` there. Say plainly whether they hold.

Out of scope: economics; the grades of REF-01140, 01147, 01155, 01156, 01162, 01172, 01173, 01185, 01194; open owner questions OD-177 to OD-182 (under OD-180 a figure a source takes from a rule and asks for as its own stays its claim, with the rule named).

Put any temporary script in your own new directory under /tmp, not in the shared scratch folder. Never type an e-mail address, nor any part of one. Do not run full test suites. Rank findings worst first, give each the row or line and the words of the source that show it, and end with the `json adversarial-findings` block with every lens covered and at least one SURVIVED row naming a committed file. You have about ten minutes.
