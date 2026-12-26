# What the critic of research run 17 is to attack

Attack the committed state at HEAD of the branch claude/research-run-20261226-0051. Read `.claude/commands/research-run.md` (sections 3 to 7b) and `.claude/skills/run-pipeline/SKILL.md` sections 3 to 5 for what the rows are held to. The database is `data/guidebook.db`, opened read-only.

**This run's rows** (`created_by_session` or `updated_by_session` = 'session_2026-12-26-research-run-17-low-vision-and-failures'), in the migration of that name under `scripts/migrations/`:
- REF-01223, RNIB's handbook Building Sight (2023), 96 pages, tier 2: `retrieval-log/session_2026-12-26-research-run-17-low-vision-and-failures/e299effc1aad41d6-full-text.txt` (the PDF is beside it; images of pages 29 and 42 are `.p0028.png` and `.p0041.png`, counted from zero).
- REF-01224, Vision Australia's submission on the draft access standards (2009), 15 pages, tier 2: `retrieval-log/session_2026-12-26-research-run-17-low-vision-and-failures/0a3f639e8fa8b085-full-text.txt`.
- REF-01083, the Norwegian building regulation, paragraph 12-6 only, tier 6: `retrieval-log/session_2026-12-07-visual-aids-wayfinding-3/2837906ff0b1b8c1-full-text.txt` (after line 1000). Is no figure of another paragraph written under it? Are the translations right?
- **Start your sample with the cells no second reader was asked about:** the types of the new aliases (term_aliases) with their adjudications, the `stated` of the relations, the two new terms, the direction given to parameter 94, the population grades.
- Eight web searches (notes against the saved result lists), one lead list, the candidates staged and settled (is each settled for a true reason?), two connections, CONF-0002 (added to), the gaps, citation mining, leads.
- The reports of the second readers in `scratchpad/session_2026-12-26-research-run-17-low-vision-and-failures/work/read_*_out.json` and `again_*_out.json`; faults not applied: `scratchpad/session_2026-12-26-research-run-17-low-vision-and-failures/reader-faults.md`. A figure changed after it was read must have been read again as it stands.
- What the sources say that no row and no gap holds, sampled in each.
- Hand fixes: none before this pass (`scratchpad/session_2026-12-26-research-run-17-low-vision-and-failures/spot-repairs.jsonl` does not exist).

**The previous repairs, which nobody has read since they were made** (run 16): migrations `data_20261225043219` and `data_20261225043221` in `scripts/migrations/`, with `scratchpad/session_2026-12-25-research-run-16-can-en/qc-report.md` and the two cells of its `spot-repairs.jsonl`. Say plainly whether they hold.

Out of scope: economics; the grades of REF-01140, 01147, 01155, 01156, 01162, 01172, 01173, 01185, 01194; open owner questions OD-177 to OD-182 and OD-186 to OD-191 (under OD-180 a figure a source takes from a rule and asks for as its own stays its claim, with the rule named).

If you search the web, write what you expect to find before each search, in your report. Put any temporary script in your own new directory under /tmp. Never type an e-mail address, nor any part of one, nor search for one. Do not run full test suites. Rank findings worst first, give each the row or line and the words of the source that show it, and end with the `json adversarial-findings` block with every lens covered and at least one SURVIVED row naming a committed file. You have about ten minutes.
