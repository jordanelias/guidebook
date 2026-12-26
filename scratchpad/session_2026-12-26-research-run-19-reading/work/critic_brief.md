# What the critic of research run 19 is to attack

Attack the committed state at HEAD of the current branch. Read `.claude/commands/research-run.md` (sections 3 to 7b) and `.claude/skills/run-pipeline/SKILL.md` sections 3 to 5 for what the rows are held to. The database is `data/guidebook.db`, opened read-only.

**This run's rows** (`created_by_session` or `updated_by_session` = 'session_2026-12-26-research-run-19-reading'), in the migration of that name under `scripts/migrations/`. A reading run (OD-188): it read three leads found by earlier runs. Texts are under `retrieval-log/session_2026-12-26-research-run-19-reading/`:
- REF-01233, chapter 12 of the Norwegian building regulation TEK17 (tier 6), in Norwegian, all paragraphs but 12-6 (held as REF-01083) and two figures of 12-16 (held under REF-01012): `a11c4251ff6462b2-full-text.txt`, from the second heading "§ 12-1." on. Are the translations right? Paragraph 1-2 (scope and exceptions) stands on the same page.
- REF-01234, Schedule C of the Nova Scotia Building Code Regulations, section 3.8 (tier 6): `b1e5128111d782e6-full-text.txt`, from the last "Schedule C: Substituted Section 3.8 of NBC" to the next line of underscores.
- REF-01235, a submission of a wheelchair user on the rails beside a toilet (2017) with a page of pictures and a tribunal's decision attached, in Norwegian, 11 pages, filed as grey (tier 3) because the writer gives no name: `30e57a782f02843e-full-text.txt`. Is the grade right, and what do the writer's own words, the patient's, the hospital's and the tribunal's stand as?
- **Start your sample with the cells no second reader was asked about:** the types of the new aliases (term_aliases) with their adjudications, the `stated` and `to_kind` of the relations, the new terms (created_by_session), the population grades, the conflict on parameter 87, the closing of GAP-423 and GAP-827.
- Six web searches (notes against the saved result lists), the candidates staged and settled, the new gaps, three code leads marked retrieved.
- The reports of the second readers in `scratchpad/session_2026-12-26-research-run-19-reading/work/read_*_out.json` and `again_*_out.json` and `last_out.json`; faults not applied: `scratchpad/session_2026-12-26-research-run-19-reading/reader-faults.md`. A figure changed after it was read must have been read again as it stands.
- What the sources say that no row and no gap holds, sampled in each.
- Hand fixes: `scratchpad/session_2026-12-26-research-run-19-reading/spot-repairs.jsonl` (5 cells: the domain of four terms, one clause text).

**What was written to main since the last research run's first migration, which no critic has read:** run 18's repairs, `data_20261226035127`, `data_20261226035146`, `data_20261226035158` and `data_20261226035500`, all of 2026-12-26-research-run-18-eu-en, with `scratchpad/session_2026-12-26-research-run-18-eu-en/spot-repairs.jsonl` (4 cells) and `qc-report.md`. Say plainly whether each holds.

Out of scope: economics; the source REF-01018, which the queue names first and this run left (a document of about 180 pages); the grades of REF-01140, 01147, 01155, 01156, 01162, 01172, 01173, 01185, 01194.

If you search the web, write what you expect to find before each search, in your report. Put any temporary script in your own new directory under /tmp. Never type an e-mail address, nor any part of one, nor search for one. Do not run full test suites. Rank findings worst first, give each the row or line and the words of the source that show it, and end with the `json adversarial-findings` block with every lens covered and at least one SURVIVED row naming a committed file. You have about ten minutes.
