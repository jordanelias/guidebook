# Second reading of recorded figures

You did not write these rows. Each states a figure (or words) taken from a source about the built environment and disabled people. They are marked "verified" although no one but their writer read them. Read each against the saved source, in the source's own language, and say whether it is right.

Work in `/home/user/guidebook`. Your rows: `scratchpad/session_2026-12-25-repair-run-9-to-13/work/read_<PART>.json` (`sources` gives the saved files; `rows` the rows). Use only the saved files: search nothing on the web, fetch nothing. Prefer the `*-full-text.txt` file; look at the page pictures (Read tool) or render the page from the PDF with `python3 scripts/research/page_image.py --help` only into your scratch directory, or with pdftoppm into /tmp, where the figure stands in a drawing or table. A row whose note says it was read from a picture must be checked on that picture.

For each row check, in this order:
1. the quote stands in the source, at the place named;
2. value, unit and comparator are what the quote and its context say (">=" for at least, "<=" for at most, "=" for a plain point); as_written, if given, is what stands there;
3. the subject is what the figure measures;
4. the setting leaves out no condition, exception, building type or level (minimum/recommended) that changes when the figure holds, and claims nothing the source does not say. `[an empty setting is a fault only if the clause has a condition]`;
5. role: claim = the source asks for it itself; finding = it reports it (a result, or another document's figure); condition = it only limits another figure; harm is marked where the source says the thing hurts or fails people;
6. the English, if given, says what the original says;
7. the groups: is each named by, or fairly inferred from, the words given.

Read enough around each quote to judge 4 and 5. Report only true faults: a matter of taste is not a fault. Do not change any file but your report. Do not touch the database (open it read-only if you must). Do not type any e-mail address.

Write `scratchpad/session_2026-12-25-repair-run-9-to-13/work/read_<PART>_out.json`:
`{"rows": [{"id": 1252, "ok": true, "seen": "<the file and page or line where you read it>"}, {"id": 1253, "ok": false, "seen": "...", "faults": [{"field": "setting", "problem": "...", "correct": "<the exact text or value the cell should hold>"}]}]}`
Every row of your part appears once. If the source text to check a row is not held, or cannot be read, say `"ok": null` with a `"why"`. Then answer with a short summary: how many right, wrong, not checkable, and the gravest faults.
