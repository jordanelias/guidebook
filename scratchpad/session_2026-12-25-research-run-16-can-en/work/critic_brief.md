# What the critic of research run 16 is to attack

Attack the committed state at HEAD of the branch claude/research-run-20261225-0353. Read `.claude/commands/research-run.md` (sections 3 to 7b) and `.claude/skills/run-pipeline/SKILL.md` sections 3 to 5 for what the rows are held to. The database is `data/guidebook.db`, opened read-only.

**This run's rows** (`created_by_session` or `updated_by_session` = 'session_2026-12-25-research-run-16-can-en'; the migration `scripts/migrations/data_20261225041903_2026-12-25-research-run-16-can-en.sql`):
- REF-01070, the British transport department's guidance on tactile paving (2021), held before and read whole now, tier 5. Text: `retrieval-log/session_2026-12-06-visual-aids-wayfinding/a4994db43e55fd3b-full-text.txt` (the PDF is beside it); page images `retrieval-log/session_2026-12-25-research-run-16-can-en/a4994db43e55fd3b.p00NN.png` (zero-based).
- REF-01214, Quiet Waves, report of the Canadian Association of the Deaf on barriers met by deaf and deafblind people, 2025, filed as Co-1: `retrieval-log/session_2026-12-25-research-run-16-can-en/d74c6f6adcc70d03-full-text.txt`. Is the co-production shown by the bytes, as `co1_provenance` says?
- REF-01215, Chidiac and Reda 2026, five people with developmental disabilities in ten public buildings, and what the authors ask of the Canadian standard, tier 3 (clinical, lower control): `retrieval-log/session_2026-12-25-research-run-16-can-en/12052d156f917bb9-full-text.txt`. Is "clinical" the right type? Are the authors' recommendations and the participants' words kept apart?
- Fifteen searches (notes against the saved result lists), 26 candidates, new terms and two new parameters (149, 150), connections CON-0069 to 0071, CONF-0003 (added to) and the new conflict on tactile paving, gaps, population grades, citation mining, leads, the marking of figures as verified (reports in `scratchpad/session_2026-12-25-research-run-16-can-en/work/read_*_out.json`, `again_*_out.json`: a figure changed after it was read must have been read again as it stands).
- What the sources say that no row holds, sampled in each.
- No hand fixes were made before this pass (`spot-repairs.jsonl` does not exist).

**The previous repairs, which nobody has read since they were made** (run 15): migrations `data_20261225032645`, `data_20261225032649`, `data_20261225032712`, `data_20261225032747` and `data_20261225032822` in `scripts/migrations/`, with `scratchpad/session_2026-12-25-research-run-15-topics-fr/qc-report.md` (that run made no hand fixes). Say plainly whether they hold.

Out of scope: economics; the grades of REF-01140, 01147, 01155, 01156, 01162, 01172, 01173, 01185, 01194; open owner questions OD-177 to OD-182 (under OD-180 a figure a source takes from a rule and asks for as its own stays its claim, with the rule named).

If you search the web, write what you expect to find before each search, in your report. Put any temporary script in your own new directory under /tmp, not in the shared scratch folder. Never type an e-mail address, nor any part of one, nor search for one. Do not run full test suites. Rank findings worst first, give each the row or line and the words of the source that show it, and end with the `json adversarial-findings` block with every lens covered and at least one SURVIVED row naming a committed file. You have about ten minutes.
