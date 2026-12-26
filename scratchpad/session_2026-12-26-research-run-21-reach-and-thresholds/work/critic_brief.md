# What the critic of research run 21 is to attack

Attack the committed state at HEAD of the current branch. Read `.claude/commands/research-run.md` (sections 3 to 7b) and `.claude/skills/run-pipeline/SKILL.md` sections 3 to 5 for what the rows are held to. The database is `data/guidebook.db`, opened read-only. D = `scratchpad/session_2026-12-26-research-run-21-reach-and-thresholds/`.

**A. The data steps** (`data_20261226064343_2026-12-26-research-run-21-reach-and-thresholds`), ordered by Part 4 and the last section of `workplan/2026-12-26-answers-into-tools/PLAN.md`:
- D1: parameter 3 (ramp slope) has its direction from REF-00987, Advisory 405.2 (extraction 18). Does the sentence state it?
- D2: extractions 218, 1108, 1109, 1115 and 4155 now carry `root_type` committee_assertion (218 and 4155 with `root_ref_id` REF-00987). Is the work each names a rule? And the new relation: row 4177, a study's test of doors with 406 and 800 mm beside the latch, `confirms` row 4155, the rule's 457 mm. The answer for parameter 30 keeps the full mark because of that edge. Is it warranted (OD-180: "unless a study confirms the figure")?
- D3: 914 statements on provisions marked verified by `D/work/d3.py` from the second readers' reports of runs 17 to 20, for each only a report that found the row right as it stands. Sample them: is the report's packet the row? Is there a report that faults the row as it stands? Three were left (`D/work/d3_left.json`).

**B. This run's research rows** (`created_by_session` = 'session_2026-12-26-research-run-21-reach-and-thresholds'), in the later migration(s) of that name:
- REF-01237, Inclusive Kerbs Study Phase 3 (text: `retrieval-log/session_2026-12-26-research-run-21-reach-and-thresholds/924c178b7449b10f-full-text.txt`; the PDF is on this disk beside it, not committed); REF-01239, a systematic review (`53c34bd4144e29ed-full-text.txt`); REF-01238, a conference paper (`40542c38b95ae13e-full-text.txt`). Their grades, byline, year, who was studied.
- **Start your sample with the cells no second reader was asked about:** the types of the new aliases with their adjudications, the `stated` and `to_kind` of the relations, the topic links, the added evidence of CONF-0003, the new gaps, the notes on searches 622 to 635 against the saved result lists, the candidates.
- The second readers' reports `D/work/read_*_out.json` and `again_*_out.json`; faults not applied: `D/reader-faults.md`. A row changed after it was read must have been read again as it stands.
- What the sources say that no row and no gap holds, sampled.
- Two old leads, REF-00037 and REF-VERIFIED-003 (table source_locators), were set RETIRED because they carried the DOI of REF-01239.
- Hand fixes: `D/spot-repairs.jsonl`, if it exists.

**C. Written since the last research run's first migration and read by no critic:** run 20's repairs, `data_20261226055600`, `data_20261226055602` and `data_20261226060747` (all of 2026-12-26-research-run-20-gbr-en), with `scratchpad/session_2026-12-26-research-run-20-gbr-en/spot-repairs.jsonl` and `qc-report.md`. Say plainly whether each holds.

Out of scope: economics; the grades of REF-01140, 01147, 01155, 01156, 01162, 01172, 01173, 01185, 01194; the code changes of pull request 339.

If you search the web, write what you expect to find before each search, in your report. Put any temporary script in your own new directory under /tmp. Never type an e-mail address, nor any part of one, nor search for one. Do not run full test suites. Rank findings worst first, give each the row or line and the words of the source that show it, and end with the `json adversarial-findings` block with every lens covered and at least one SURVIVED row naming a committed file. You have about ten minutes.
