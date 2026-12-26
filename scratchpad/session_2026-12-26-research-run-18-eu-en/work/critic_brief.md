# What the critic of research run 18 is to attack

Attack the committed state at HEAD of the branch claude/research-run-18-20261226. Read `.claude/commands/research-run.md` (sections 3 to 7b) and `.claude/skills/run-pipeline/SKILL.md` sections 3 to 5 for what the rows are held to. The database is `data/guidebook.db`, opened read-only.

**This run's rows** (`created_by_session` or `updated_by_session` = 'session_2026-12-26-research-run-18-eu-en'), in the migration of that name under `scripts/migrations/`. Texts are under `retrieval-log/session_2026-12-26-research-run-18-eu-en/`:
- REF-01229, the European Concept for Accessibility (1996), 24 pages, filed as a national or European framework that binds nobody (tier 5): `daf97867f02c67a7-full-text.txt`, the web edition `22f988e4d3dae78d-full-text.txt` with whole legends, and the drawings `daf97867f02c67a7.p0013.png` to `.p0021.png` (PDF pages 14 to 22, counted from zero), in which nearly all measures stand. Is the tier right?
- REF-01230, the page of the European Federation of Hard of Hearing People on EN 17210 (2024), tier 2: `47d0de40253e2e49-full-text.txt`. Statements it reports from the standard are findings with the standard named (OD-180).
- REF-01069, the brochure of the German association of blind and partially sighted people on contrast (2016), held before in part and now read whole, tier 2, in German: `64a581c9dca20132-full-text.txt`, the table of page 16 as `64a581c9dca20132.p0015.png`. Are the translations right?
- REF-01033: its full text could not be had; is the reason stored true?
- **Start your sample with the cells no second reader was asked about:** the types of the new aliases (term_aliases) with their adjudications, the `stated` and `to_kind` of the relations, the five new terms, the population grades, the names credited as contributors.
- Twelve web searches (notes against the saved result lists), the candidates staged and settled, the four connections, the gaps, citation mining, leads.
- The reports of the second readers in `scratchpad/session_2026-12-26-research-run-18-eu-en/work/read_*_out.json` and `again_*_out.json`; faults not applied: `scratchpad/session_2026-12-26-research-run-18-eu-en/reader-faults.md`. A figure changed after it was read must have been read again as it stands.
- What the sources say that no row and no gap holds, sampled in each.
- Hand fixes: none before this pass (`scratchpad/session_2026-12-26-research-run-18-eu-en/spot-repairs.jsonl` does not exist).

**What was written to main since the last research run's first migration, which no critic has read:**
- run 17's repairs: `data_20261226013126_2026-12-26-research-run-17-low-vision-and-failures` and `data_20261226013154_...`, with `scratchpad/session_2026-12-26-research-run-17-low-vision-and-failures/spot-repairs.jsonl` (21 cells) and `qc-report.md`;
- the session that set directions from sources: `data_20261226024909_2026-12-26-directions-from-sources` and `data_20261226024941_...` (its first migration, `data_20261226022242_...`, had its own critic, pass 43), with `scratchpad/session_2026-12-26-directions-from-sources/spot-repairs.jsonl` (4 cells).
Say plainly whether each holds.

Out of scope: economics; the grades of REF-01140, 01147, 01155, 01156, 01162, 01172, 01173, 01185, 01194. OD-177 to OD-191 are answered (`references/project-standards.md`, "Owner rulings 2026-12-26"); their application to older rows is not this run's work.

If you search the web, write what you expect to find before each search, in your report. Put any temporary script in your own new directory under /tmp. Never type an e-mail address, nor any part of one, nor search for one. Do not run full test suites. Rank findings worst first, give each the row or line and the words of the source that show it, and end with the `json adversarial-findings` block with every lens covered and at least one SURVIVED row naming a committed file. You have about ten minutes.
