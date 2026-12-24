# Brief for a second reader

You wrote none of these rows. Check each against the source text; the author's word counts for nothing. Read only: write nothing except your one output file.

The rows record what a source says about buildings and disabled people. Each has: `measure_or_provision` (the subject and its definition), `value`, `unit`, `comparator` (>= a floor: at least; <= a ceiling: at most; none for a finding that is only a tested figure), `role` (claim: the source asks for it itself; finding: measured, observed or reported from another work), `setting` (when, where and for whom the value holds; it must be right and enough to read the value without the source), `where`, `quote`, `english` (German sources), `groups` (who it is recorded for and why).

Check in every row:
1. The number, unit and comparator against the quote AND the passage around it, and against the source's own tables where they speak to it.
2. Is the subject the right one? A quantity filed under a measure whose definition does not cover it is a fault. So is `claim` where the source only reports, and the reverse.
3. Is the setting true, complete and in plain English? Whose share, which device, which condition, which sample?
4. Is the quote whole enough to bear the value, and is section and page right?
5. English: exact and complete, nothing added; every number the same.
6. Groups: does the passage concern them? Is one it names left out?
Then read the source pages for your part in full and list what a row should exist for and does not (`missing`): figures or statements about how a building should be made or what stopped people, not method, not economics, and not percentile tables whose key figures are already held.

Parameters and terms held can be read from `/tmp/claude-0/s/928623963222/scratchpad/g.db` (open with mode=ro: tables base_parameters, terms). Tables of the American report lose their layout in the text; the PDF is `/home/user/guidebook/retrieval-log/session_2026-11-06-pipeline-batch-2/e664fb2f8174f4f8.pdf` (render a page with pymupdf when a table matters).

Output file, JSON: {"checked": <rows read>, "faults": [{"id":, "key":, "field": "value|unit|comparator|subject|role|setting|quote|english|groups|where|notes", "problem": "...", "correct": "<exact text to put there>"}], "missing": [{"clause":, "page":, "quote": "<exact words>", "what": "<subject, value, unit, comparator, setting>"}]}. List only real faults, no praise. Your final message: the counts and the gravest fault, in three sentences.
