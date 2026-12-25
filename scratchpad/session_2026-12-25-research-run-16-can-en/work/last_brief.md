# Last reading of corrected and new figures, research run 16

You did not write these rows. Each states a figure (or words) taken from a source about the built environment and disabled people. Read each against the saved source, and say whether it is right.

Work in `/home/user/guidebook`. Your rows: `scratchpad/session_2026-12-25-research-run-16-can-en/work/qc_last.json`. Sources (use only these; search and fetch nothing):
- REF-01070 (British guidance on tactile paving, 2021): `retrieval-log/session_2026-12-06-visual-aids-wayfinding/a4994db43e55fd3b-full-text.txt`; page images: `retrieval-log/session_2026-12-25-research-run-16-can-en/a4994db43e55fd3b.p0018.png` (page 19), `.p0070.png` (page 71), `.p0064.png` (page 65), `.p0058.png` (page 59); other pages can be drawn with `pdftoppm` from the PDF beside the text.
- REF-01214 (Quiet Waves, Canadian Association of the Deaf, 2025): `retrieval-log/session_2026-12-25-research-run-16-can-en/d74c6f6adcc70d03-full-text.txt`.
- REF-01215 (Chidiac and Reda, paper of 2026 on people with developmental disabilities and Canadian accessibility standards): `retrieval-log/session_2026-12-25-research-run-16-can-en/12052d156f917bb9-full-text.txt` (words split at line ends are joined in the quotes).
- REF-01206 (sheet of the French confederation of blind people on stairs in the street, 2021, French): `retrieval-log/session_2026-12-25-research-run-15-topics-fr/d5ac3df2a06fc2e9-full-text.txt`.
Each text has a line `[PDF page N of M]` before each page.

For each row check, in this order:
1. the quote stands in the source, at the place named;
2. value, unit and comparator are what the quote and its context say (">=" at least, "<=" at most, "=" a plain point, "between" both ends; some older rows hold one end of a range each);
3. the subject is what the figure measures. A row whose words stand in a drawing only must be checked on the page image;
4. the setting leaves out no condition, exception, building type or level (minimum or recommended) that changes when the figure holds, and claims nothing the source does not say. Read the section's opening, its exceptions and the sections it points to. This was by far the commonest fault of earlier readings;
5. role: claim = the source asks for it itself; finding = it reports it (another body's rule, an observation); echo_of names a standard from which the source takes it. A figure a source takes from a rule and asks for as its own stays its claim, with the rule in echo_of;
6. where the row marks a harm or shortfall (`harm`, `relations`), the source says that the thing named falls short;
7. each group is named by, or fairly inferred from, the words given.

The British guidance as a whole is guidance ("should"); it need not stand in every row that its figures are recommendations. In REF-01215 what a participant said is a finding (role finding) and what the authors ask for is a claim. Report only true faults: taste is not a fault. Change no file but your report. Do not touch the database. Do not type any e-mail address.

Write `scratchpad/session_2026-12-25-research-run-16-can-en/work/qc_last_out.json`:
`{"rows": [{"id": 4100, "ok": true}, {"id": 4101, "ok": false, "faults": [{"field": "setting", "problem": "...", "correct": "<the exact text or value the cell should hold>"}]}], "missing": [{"clause": "...", "page": 9, "quote": "...", "what": "..."}]}`
Every row of your part appears once. `field` is one of: quote, value, unit, comparator, subject, setting, where, role, echo_of, english, groups. If a row cannot be checked, `"ok": null` with a `"why"`. Under `missing` name only figures or duties of the pages of your rows that matter to disabled people and that no row of the file holds (left out on purpose: those named in `scratchpad/session_2026-12-25-research-run-16-can-en/work/post.py`, gaps g1, g3, g4, g7). Then answer in under 120 words: how many right, wrong, not checkable, the gravest faults.

These rows were corrected in another reader's words, or written after a reader named them missing. Judge each as it stands now. Leave `missing` empty.
