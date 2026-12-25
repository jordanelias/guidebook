# Last reading of corrected and new figures, research run 15

You did not write these rows. Each states a figure (or words) taken from a source about the built environment and disabled people. Read each against the saved source, in its own language, and say whether it is right.

Work in `/home/user/guidebook`. Your rows: `scratchpad/session_2026-12-25-research-run-15-topics-fr/work/again_<PART>.json`. Sources (use only these; search and fetch nothing):
- REF-01072 (Danish handbook on accessible streets, 2017): `retrieval-log/session_2026-12-07-visual-aids-wayfinding-3/e27faca0837052a9-full-text.txt`; page images of pages 12, 35, 47, 50, 51, 56: `retrieval-log/session_2026-12-25-research-run-15-topics-fr/e27faca0837052a9.p00NN.png` (NN counts from zero: page 12 is p0011).
- REF-01207 (Voir+, Geneva guide on light and contrast, French, 2020): `retrieval-log/session_2026-12-25-research-run-15-topics-fr/126f98ea2f747f04-full-text.txt`.
- REF-01206 (sheet of the French confederation of blind people on stairs in the street, 2021): `retrieval-log/session_2026-12-25-research-run-15-topics-fr/d5ac3df2a06fc2e9-full-text.txt`.
Each text has a line `[PDF page N of M]` before each page.

For each row check, in this order:
1. the quote stands in the source, at the place named;
2. value, unit and comparator are what the quote and its context say (">=" at least, "<=" at most, "=" a plain point, "between" both ends; some older rows hold one end of a range each);
3. the subject is what the figure measures. A row whose words stand in a drawing only must be checked on the page image;
4. the setting leaves out no condition, exception, building type or level (minimum or recommended) that changes when the figure holds, and claims nothing the source does not say. Read the section's opening, its exceptions and the sections it points to. This was by far the commonest fault of earlier readings;
5. role: claim = the source asks for it itself; finding = it reports it (another body's rule, an observation); echo_of names a standard from which the source takes it. A figure a source takes from a rule and asks for as its own stays its claim, with the rule in echo_of;
6. the English says what the original says, no more, no less;
7. each group is named by, or fairly inferred from, the words given.

The Danish handbook as a whole is guidance ("bør" = should) for streets, paths and squares; it need not stand in every row that its figures are recommendations. Report only true faults: taste is not a fault. Change no file but your report. Do not touch the database. Do not type any e-mail address.

Write `scratchpad/session_2026-12-25-research-run-15-topics-fr/work/again_<PART>_out.json`:
`{"rows": [{"id": 4100, "ok": true}, {"id": 4101, "ok": false, "faults": [{"field": "setting", "problem": "...", "correct": "<the exact text or value the cell should hold>"}]}], "missing": [{"clause": "...", "page": 9, "quote": "...", "what": "..."}]}`
Every row of your part appears once. `field` is one of: quote, value, unit, comparator, subject, setting, where, role, echo_of, english, groups. If a row cannot be checked, `"ok": null` with a `"why"`. Under `missing` name only figures or duties of the pages of your rows that matter to disabled people and that no row of the file holds (left out on purpose: those named in the gaps of this run). Then answer in under 120 words: how many right, wrong, not checkable, the gravest faults.

These rows were corrected in another reader's words, or written after a reader named them missing. Judge each as it stands now. Leave `missing` empty.
