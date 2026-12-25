Adversarial pass on research run 14 (HEAD 6f4af22e, branch claude/research-run-20261225-0138), read-only. Nothing CRITICAL or HIGH was found; five MEDIUM/LOW data findings and one LOW code finding are sustained. Time ran out before parts of the brief were reached — these are listed under "Not attacked" and are not clean by silence.

My temporary scripts are in `/tmp/critic14/` (a.py to h.py). The database was opened `mode=ro` throughout.

## Findings, worst first

**1. MEDIUM — figures the sources state are held only in words, under declinations whose stated reason the figure contradicts.**
Each row below is `claim_type='qualitative'`, has no `parameter_id`, and stays `preliminary` because `verify.py` only marks rows with a parameter. No gap names any of them: GAP-974 covers REF-01032 only and lists other measures.

| Extraction | Source words | Term and live declination reason |
|---|---|---|
| 4683 (REF-01203, PDF p. 18) | "decreased from the current 6 to 4 characters per second" | TERM-519 "horizontal scrolling speed", minted this run and declined at 02:01 as "it is not one quantity". It is one quantity with two figures. |
| 4630 (REF-01204, p. 43) | "Un degré de brillance de 50 ou moins est acceptable." | TERM-139, declined 2026-12-23: "The sources state no gloss or reflectance figure for it." False since this run and not revoked. |
| 4627 (REF-01204, p. 35) | "à condition que le contraste reste supérieur à 0,6" | TERM-378, "not one quantity". |
| 4620 (REF-01204, p. 17) | "une transmission de la lumière de 50 % minimum" | TERM-460, "not one quantity". |
| 4675 (REF-01203, p. 9) | "up to 350 kg with occupants included" | TERM-481, "not one quantity". |
| 4275 (REF-01032, 1.6.4 2)) | "a uma velocidade de 0,4 m/s" | TERM-342, "The source gives no figure for it". The figure is a speed, not seconds; it is in no figure row and no gap. |
| 4622 (REF-01204, p. 19) | "environ tous les 100 m maximum" | TERM-028, no parameter and no declination. |

Command: `python3 /tmp/critic14/c.py` (the NOPARAM-FIG lines), then `python3 /tmp/critic14/e.py`.

**2. MEDIUM — CON-0063 misstates the platform width.**
- **Row:** "a platform of 160 cm or 180".
- **Source (REF-01203, full text lines 598-604):** "the minimum width of the platform to be the width of the danger area plus the width of two opposing freeways of 80 cm (160 cm) ... should be changed so the minimum width is two opposing freeways of 90 cm (180 cm) + danger area".
- **Failure:** neither the rule nor the forum sets a platform of 160 or 180 cm; the danger area is dropped from both sides.
- The other three pairs in the row hold against the payload: sill 2,5 or 1,5 cm; ramp 120 or 160 cm; gap 75 x 50 or 0, with 50 x 25 tolerance.

**3. LOW — CONF-0008 records as a conflict what the source states as one measure serving both groups.**
- **Source (footnote 13):** "This allows neurodivergent people no to be overwhelmed by PA but also allows hard of hearing people to hear the PA".
- **Failure:** the source names no opposition between the groups; the opposition is the recorder's inference. The row's own `resolution` cell carries the source's actual content.
- Side A carries `needs_code_a='A-NOSOUND'` for people the source says are to hear the announcement. I did not read the needs vocabulary's definition of that code.

**4. LOW — REF-01205 `recovered_from` cites a footnote that cites nothing.**
- **Row:** "footnotes 4 to 10, 14 to 16, 18, 21 to 23".
- **Source:** footnote 5 reads "Not all blind and partially sighted users can read braille or raised characters..." and does not name TR 17621.
- Command: `grep -n -E '^[0-9]{1,2} [A-Z]' retrieval-log/session_2026-12-25-research-run-14-eu-fr/aa4dea460ed8893b-full-text.txt`

**5. LOW — search 560's note miscounts its own result list.**
- `findings_note` begins "Eighteen results"; `results_found` is 19 and `retrieval-log/session_2026-12-25-research-run-14-eu-fr/77a6e7a4443ede80.json` holds 19 entries.
- The other sixteen notes match their lists.

**6. LOW — the REF-01032 population `mismatch_note` (five rows) overstates the orders as "heard".**
- **Row:** "it names the orders of engineers and architects and the municipalities as heard".
- **Source (full text lines 245-250):** "Foram promovidas as diligências necessárias à audição da Ordem dos Engenheiros e da Ordem dos Arquitectos. Foram ouvidos os órgãos de governo próprio das Regiões Autónomas e a Associação Nacional de Municípios Portugueses."
- **Failure:** steps were taken to hear the orders; those stated as heard are the autonomous regions (which the note omits) and the municipalities' association.
- "No organisation of disabled people" among those heard holds.

**7. LOW — REF-01203 has `scope='national'` on an EU-wide paper with `jurisdiction='EU'`.**
- The column's CHECK offers `international`.
- I did not run `derive_tier` under the other scope, so whether tier 2 moves is untested. The tier itself is warranted by the recorded assumption under OD-176 (`references/project-standards.md` line 10572).

**8. LOW (code, bb79b11) — the verified gate binds to a file name and an id, not to the row's content.**
- `_read_as_right` passes when any `scratchpad/...json` named in `--reason` holds `{"id": N, "ok": true}`.
- `_unread` sends a row back to `preliminary` only if it is already `verified`.
- **Failure case:** a row read as right while preliminary, then changed in a read cell, can be marked verified on the earlier report with nothing going red.
- Not exploited in this run (see the first SURVIVED item). The gate also cannot show that the report came from an instance that did not write the row.

**9. LOW (previous repairs) — two of the five spot-repaired values add words the stored quote does not hold.**
- All five entries of `spot-repairs.jsonl` are in the database exactly as logged (`claimed_value == after`).
- Row 33: after-value "the prescriber must assess whether the client or carer can propel the wheelchair over the recommended gradient"; the quote is "Assess the client's/carer's ability to propel the wheelchair over this gradient as some clients may require a less steep gradient." "The prescriber must" and "recommended" are not in it.
- Row 69: after-value closes a fault by dropping the unquoted half.
- Rows 37 and 40 are reorderings of the source's words.

## Survived

- **Verified marking.** All 245 live rows this session marked `verified` are `ok: true` in the last report that read them. For every one, the value, unit, comparator, role, setting and quote stored now equal what that reader was shown (0 differences). No row whose last report found fault is verified: those 24 are retired or corrected and left `preliminary`. Rows 4693 and 4694, written at 02:04 after the last reader, are unread and `preliminary`. Command: `python3 /tmp/critic14/f.py`.
- **Quotes.** 437 of 437 live `claim_text` values touched by this run occur in their source's logged full text (whitespace and hyphenation normalised). Every number in every numerical or range `claimed_value` occurs in its quote; row 4558 stores 1500 to 1600 for the source's "1.500 mm and 1.600 mm". Commands: `/tmp/critic14/b.py`, `/tmp/critic14/c.py`.
- **Bibliography of REF-01203 and REF-01204.** Title, corporate author, the contributor Daniel Casas, January 2026, 42 pages, ERA/GUI/02-2013/INT, version 1.1 of 18 May 2015 and 44 pages all stand in the payloads. No invented person.
- **Terms.** All 91 Portuguese, French and English forms, and all 90 observations with their context quotes, occur in the payload of the source they are attributed to.
- **CON-0061 and parameter 112's direction.** Both hold word for word against 2.5.1-2.5.2 and 4.8.1-4.8.2 of the decree.
- **GAP-933 amendment, GAP-979 and the citation-mining note.** 8 %, 160 cm between rails, 4 to 5 mm, 24 footnotes and the Swiss 50 x 30 mm all hold.
- **Searches.** 17 of 17 have a committed result list whose entry count equals `results_found`. Candidate 715's list (search 547) holds the EDF PDF address; candidate 716's (search 553) holds the ERA guide address.
- **Translations.** No Portuguese or French row lacks one, and no verified row has an unreviewed one.
- **Repair migration.** 198 extraction updates; all 20 `extraction_status` changes go to `preliminary`, none to `verified`.

## Not attacked

- [NULL: gate vacuity — no check output was cited in the brief as evidence, so no gate's subject was examined; I ran no suites, per the brief.]
- The 55 "missing" items the readers reported: I did not trace each to a row or gap.
- The 16 unreviewed translations, and the English wording of the 344 reviewed ones.
- The page images of REF-01032's drawings, and CON-0062 and CON-0064 against the payload.
- GAP-974's list, figure by figure.
- The 45 `setting` and 4 `harm_finding` updates in the repair migration against their sources, and `qc-report.md`. `harm_finding` is in `_NOT_AMENDABLE_SVE` ("no ruling opens it to amendment"); I did not establish which verb wrote those four.
- The tests bb79b11 changed, and the deleted audit's callers.
- Owner rulings in `sessions/` beyond OD-176.
- Tier 5 / `national_fw` for REF-01204.
- The consolidated-text claim in scan 223's note.

```json adversarial-findings
[
  {"lens": "L2-fidelity", "subject_table": "parameter_declinations", "subject_key": "TERM-519",
   "claim_attacked": "what the sources state as figures is carried by figure rows, and the declinations of TERM-519, TERM-139, TERM-378, TERM-460, TERM-481 and TERM-342 are true",
   "method": "listed live rows without a parameter whose value holds a number and read each term's live declination reason against the row's quote (extractions 4683, 4630, 4627, 4620, 4675, 4275, 4622); searched this session's gaps for any of them",
   "artefact": "retrieval-log/session_2026-12-25-research-run-14-eu-fr/c8c44e62c4b8b94a-full-text.txt and aa4dea460ed8893b-full-text.txt",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "connections", "subject_key": "CON-0063",
   "claim_attacked": "the rule and the forum differ on 'a platform of 160 cm or 180'",
   "method": "read the passage on point 4.2.1.12(3): both widths are two freeways added to the danger area, which the row drops",
   "artefact": "retrieval-log/session_2026-12-25-research-run-14-eu-fr/aa4dea460ed8893b-full-text.txt lines 598-604",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "session_2026-12-25-research-run-14-eu-fr",
   "claim_attacked": "every quote and every numeric value of the run's live extraction rows stands in the source",
   "method": "normalised substring test of 437 claim_text values against the three full texts, and a number-by-number test of claimed_value against claim_text",
   "artefact": "retrieval-log/session_2026-12-02-ramp-render-pilot/5b800bfbee2efde7-full-text.txt and the two full texts of this session",
   "verdict": "SURVIVED"},
  {"lens": "L1-existence", "subject_table": "search_execution_artefacts", "subject_key": "546-562",
   "claim_attacked": "each of the seventeen searches has a saved result list, and the two admissions were surfaced by the searches named",
   "method": "opened all 17 artefacts, counted entries against results_found, searched the lists of 547 and 553 for the admitted sources' addresses",
   "artefact": "retrieval-log/session_2026-12-25-research-run-14-eu-fr/c214f16d14530779.json and the other 16 lists",
   "verdict": "SURVIVED"},
  {"lens": "L1-existence", "subject_table": "evidence_source_authors", "subject_key": "REF-01203",
   "claim_attacked": "the authors, title, date, report number and page counts stored for REF-01203 and REF-01204 are true",
   "method": "read the title pages, acknowledgements and document credits in the logged full texts against evidence_sources and evidence_source_authors",
   "artefact": "retrieval-log/session_2026-12-25-research-run-14-eu-fr/aa4dea460ed8893b-full-text.txt lines 1-20, 95-102, 1266-1268; c8c44e62c4b8b94a-full-text.txt page 1-2",
   "verdict": "SURVIVED"},
  {"lens": "L3-independence", "subject_table": "source_value_extractions", "subject_key": "REF-01204",
   "claim_attacked": "the guide's reprints of the regulation are not counted as a second voice beside REF-01192",
   "method": "read the last readers' faults: rows 4615 and 4625, faulted for an empty echo_of on reprinted regulation text, are retired; I did not test the remaining live REF-01204 rows for reprinted text one by one",
   "artefact": "scratchpad/session_2026-12-25-research-run-14-eu-fr/work/read_F_out.json",
   "verdict": "SURVIVED"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01203",
   "claim_attacked": "REF-01203 is tier 2 with scope 'national'",
   "method": "read the owner's answer to OD-176 and the assumption recorded with it (tier holds); compared scope against jurisdiction EU and the column's CHECK, which offers 'international'; derive_tier not run under the other scope",
   "artefact": "references/project-standards.md line 10572",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L5-population", "subject_table": "evidence_population_match", "subject_key": "REF-01203",
   "claim_attacked": "all sixteen grades are PROXY because no source tested anybody",
   "method": "searched the EDF paper for any survey, trial or sample and read its acknowledgements and credits; none reported, and no co-production is claimed as evidence",
   "artefact": "retrieval-log/session_2026-12-25-research-run-14-eu-fr/aa4dea460ed8893b-full-text.txt",
   "verdict": "SURVIVED"},
  {"lens": "L6-contrary", "subject_table": "gaps", "subject_key": "GAP-976",
   "claim_attacked": "French-language work of European disabled people's organisations on buildings is thin",
   "method": "read the gap and the search notes: the gap says itself 'Judged from titles' and 'Thin, not proven absent'; I ran no second query shape for lack of time",
   "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "L7-recognition", "subject_table": "conflicts", "subject_key": "CONF-0008",
   "claim_attacked": "the forum's paper shows a conflict between deaf or hard of hearing people and neurodivergent people over loudness",
   "method": "read footnote 13: it states one measure that serves both groups and names no opposition; side A carries A-NOSOUND for people the source says are to hear the announcement",
   "artefact": "retrieval-log/session_2026-12-25-research-run-14-eu-fr/aa4dea460ed8893b-full-text.txt lines 589-591",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L8-query-shape", "subject_table": "search_executions", "subject_key": "560",
   "claim_attacked": "the note of search 560 describes its result list",
   "method": "counted the entries of the saved list: 19, as results_found says; the note says 'Eighteen results'. The query shapes of the zero-admission searches were not re-run",
   "artefact": "retrieval-log/session_2026-12-25-research-run-14-eu-fr/77a6e7a4443ede80.json",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "source_locators", "subject_key": "REF-01205",
   "claim_attacked": "footnotes 4 to 10 of REF-01203 name CEN/TR 17621",
   "method": "listed the footnotes: footnote 5 is a remark on braille and raised characters and names no document",
   "artefact": "retrieval-log/session_2026-12-25-research-run-14-eu-fr/aa4dea460ed8893b-full-text.txt lines 334-336",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S1-harm-reached-row", "subject_table": "source_value_extractions", "subject_key": "4680",
   "claim_attacked": "the faults the last readers found reached the rows",
   "method": "for the 24 rows whose last report is not ok, read status, setting and notes: 13 retired, the rest corrected in the faulted cell with the reader quoted in the note and left preliminary; the DEAF link of 4671 is retired",
   "artefact": "scratchpad/session_2026-12-25-research-run-14-eu-fr/work/again_2_out.json and again_1_out.json, read_A/B/E/F_out.json",
   "verdict": "SURVIVED"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "evidence_population_match", "subject_key": "session_2026-12-25-resea-REF-01032-MOB",
   "claim_attacked": "the decree names the orders of engineers and architects and the municipalities as heard",
   "method": "read the end of the preamble: steps were taken towards hearing the two orders; the autonomous regions and the municipalities' association are the ones stated as heard, and the note omits the regions",
   "artefact": "retrieval-log/session_2026-12-02-ramp-render-pilot/5b800bfbee2efde7-full-text.txt lines 245-250",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S3-containment", "subject_table": "source_value_extractions", "subject_key": "data_20261225005818",
   "claim_attacked": "the repair migration after runs 9 to 13 changed only what it says and marked nothing verified",
   "method": "parsed the migration: 198 updates of source_value_extractions (notes, setting, extraction_status, figure_role, harm_finding), all 20 status changes to preliminary; the 5 spot repairs equal the database. The 45 settings and 4 harm_finding cells were not read against their sources",
   "artefact": "scripts/migrations/data_20261225005818_2026-12-25-repair-run-9-to-13.sql",
   "verdict": "SURVIVED"},
  {"lens": "S3-containment", "subject_table": "source_value_extractions", "subject_key": "33",
   "claim_attacked": "the spot-repaired values say what their quotes say",
   "method": "compared each 'after' value with the stored claim_text: row 33 adds 'the prescriber must' and 'recommended', which the quote does not hold; row 69 drops the unquoted half; rows 37 and 40 reorder the source's words",
   "artefact": "scratchpad/session_2026-12-25-repair-run-9-to-13/spot-repairs.jsonl",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S4-sequence", "subject_table": "source_value_extractions", "subject_key": "session_2026-12-25-research-run-14-eu-fr",
   "claim_attacked": "a figure is verified only on a reader's report that read the row as it now stands",
   "method": "for all 245 verified rows compared the cells stored now with the cells in the input file of the last report that said ok: 0 differences; rows written after the last reader (4693, 4694) are preliminary",
   "artefact": "scratchpad/session_2026-12-25-research-run-14-eu-fr/work/read_A.json and the other seven reader inputs and outputs",
   "verdict": "SURVIVED"},
  {"lens": "S4-sequence", "subject_table": null, "subject_key": "bb79b11",
   "claim_attacked": "the rule of commit bb79b11 marks a figure verified only when it was read as it stands",
   "method": "read _read_as_right and _unread in scripts/db.py: the gate matches a report file and an id, and only an already verified row is sent back on a change, so a preliminary row changed after its ok can be verified on the old report; not exploited in this run",
   "artefact": "scripts/db.py (_read_as_right, _unread)",
   "verdict": "SUSTAINED", "severity": "LOW"}
]
```