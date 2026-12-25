# Last reading of corrected and new figures, research run 14

You did not write these rows. Each states a figure (or words) taken from a source about the built environment and disabled people. Read each against the saved source, in its own language, and say whether it is right.

Work in `/home/user/guidebook`. Your rows: `scratchpad/session_2026-12-25-research-run-14-eu-fr/work/again_<PART>.json`. Sources (use only these; search and fetch nothing):
- REF-01032 (Portuguese decree-law 163/2006): `retrieval-log/session_2026-12-02-ramp-render-pilot/5b800bfbee2efde7-full-text.txt`; page images of pages 11, 12, 13, 17, 18, 19: `retrieval-log/session_2026-12-25-research-run-14-eu-fr/5b800bfbee2efde7.p00NN.png` (NN counts from zero: page 11 is p0010).
- REF-01203 (European Disability Forum, English): `retrieval-log/session_2026-12-25-research-run-14-eu-fr/aa4dea460ed8893b-full-text.txt`.
- REF-01204 (railway agency's guide, French): `retrieval-log/session_2026-12-25-research-run-14-eu-fr/c8c44e62c4b8b94a-full-text.txt`.

For each row check, in this order:
1. the quote stands in the source, at the place named;
2. value, unit and comparator are what the quote and its context say (">=" at least, "<=" at most, "=" a plain point, "between" both ends);
3. the subject is what the figure measures. A row taken from a drawing must be checked on the page image: does the letter measure what the row says?
4. the setting leaves out no condition, exception, building type or level (minimum or recommended) that changes when the figure holds, and claims nothing the source does not say. Read the clause's opening, its exceptions and the clauses it points to. This was by far the commonest fault of earlier readings;
5. role: claim = the source asks for it itself; finding = it reports it; echo_of names a standard from which the source takes it;
6. the English says what the original says, no more, no less;
7. each group is named by, or fairly inferred from, the words given.

The decree as a whole applies to public space, public buildings and homes, and lets existing buildings off on conditions (articles 9 and 10); this is noted at the source and need not stand in every row. Report only true faults: taste is not a fault. Change no file but your report. Do not touch the database. Do not type any e-mail address.

Write `scratchpad/session_2026-12-25-research-run-14-eu-fr/work/again_<PART>_out.json`:
`{"rows": [{"id": 4100, "ok": true}, {"id": 4101, "ok": false, "faults": [{"field": "setting", "problem": "...", "correct": "<the exact text or value the cell should hold>"}]}], "missing": [{"clause": "...", "page": 9, "quote": "...", "what": "..."}]}`
Every row of your part appears once. `field` is one of: quote, value, unit, comparator, subject, setting, where, role, echo_of, english, groups. If a row cannot be checked, `"ok": null` with a `"why"`. Under `missing` name only figures or duties of your pages that matter to disabled people and that no row holds (rows on inside of trains are left out on purpose; so are those named in `scratchpad/session_2026-12-25-research-run-14-eu-fr/work/post.py`, gap g1). Then answer in under 120 words: how many right, wrong, not checkable, the gravest faults.

These rows were corrected in another reader's words, or written after that reader named them missing. Judge each as it stands now. `missing` may be left empty.
