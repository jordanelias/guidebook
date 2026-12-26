Adversarial pass on research run 35 at HEAD 0b798f1, read-only. Eleven findings broke, none of them moving a shown value, mark or state; five owner-facing claims held. Part A first, then part B, worst first within each.

Paths: D = `/home/user/guidebook/scratchpad/session_2026-12-26-research-run-35-circulation-stairs-da/`, R = `/home/user/guidebook/retrieval-log/session_2026-12-26-research-run-35-circulation-stairs-da/`, R34 = `/home/user/guidebook/retrieval-log/session_2026-12-26-research-run-34-reading/`. My scripts are in `/tmp/critic35/` (`q.py`, `links.py`).

## Part A: run 34's repairs and run 32's bulk links

**A1. LOW. Gate 66 follows page 58 and is silent on a conflicting figure on page 19.**
- Artefact: `determination_gates` 66; `R34/c0c043b0b5fec5b5-full-text.txt`, PDF pages 19 and 58.
- Claim: "a Danish guide of 2012 asks for 2500 mm where two helpers turn a person in a wheelchair or commode chair."
- Break: page 58 says "Pladskrav for vending med kørestol/badebækkenstol og to hjælpere kræver 250 cm x 250 cm". The table on page 19 gives "Badebækkenstol – lodret eller tiltet / 2 / 225 x 225 cm". GAP-1342 lists three table-against-text differences and not this one.
- Everything else in gate 66 holds: 1750 mm is "Manuel kørestol – tiltet / Ved egen kraft / 175 x 175 cm" (page 19); the elevating commode chair is 250 x 250 (page 59).
- Command: `sed -n '700,730p;2108,2150p' R34/c0c043b0b5fec5b5-full-text.txt`.

**A2. LOW. `qc-report.md` contradicts the database on the five rows it says are waiting.**
- Artefact: `/home/user/guidebook/scratchpad/session_2026-12-26-research-run-34-reading/qc-report.md`, "Left open".
- Claim: "Five rows wait for another reader: 9433 and 9466 … 10007, 10369 and 10687."
- Break: all five are `extraction_status='verified'`. Migration `data_20261226224620` writes 9433 and 9466 back to verified, citing `work/r1_out.json`, which is five bare `"ok": true` entries. That is the shape finding 1273 and GAP-1354 complain of, used to close the adjudicator's own repairs.
- Command: `python3 /tmp/critic35/q.py "select extraction_id,extraction_status,notes from source_value_extractions where extraction_id in (9433,9466,10007,10369,10687)"`.

**A3. LOW. Movement-space rows of REF-01269 hold one side of each area as a figure and the other only as prose.**
- Artefact: rows 10803, 10804, 10810, 10811, 10796, 10818 (parameter 48).
- Claim (run 34's gap draft, occurrence 3424): areas are "held through their two sides".
- Break: page 63 says "500 x 425 cm" and page 66 "650 x 500 cm". Each has one row for the long side, with "by 425 cm" or "by 500 cm" in `setting`. The bathroom rows (parameter 91: 10826/10827, 10828/10829) do carry both sides.
- No figure on sampled pages 63, 66 and 81 is wrong or missing outright; page 81's 400 x 350 is carried through 10796's setting.

**[NULL: other repairs of `data_20261226224620`, examined, nothing found.]**
- Credits 723 to 726 against the page-2 colophon of REF-01269; 711 and 727 against `320c52fd418334c7.html` lines 175, 179 and 226.
- Alias retypes 4011, 4013, 4038; links 37294 to 37296; relation 1478.
- The three population grades of REF-01268 and GAP-1316 were read in the migration only, not against the payload.

**[NULL: run 32's bulk links for parameter 34, recomputed, nothing structural found.]**
- Answers 341, 342, 345, 349, 350, 353, 354 and the live 403, 407, 408; 349 read in full.
- Every figure held for the quantity when the answer was made is linked exactly once (51 of 51 for 349).
- Every governing row has a live lens link in the answer's cell; every "not stated in this cell's lens" exclusion has none.
- `specification_source_links` equals the sources of the governing rows.
- Row 10317 is excluded in every cell (REF-01039 outside the governing set) and governs nothing.
- Not checked: whether `value_note` discloses that row 8862 ("Er mogen geen dwarshellingen aanwezig zijn", ramps only) governs the MOB and d450 cells without a numeric bound.
- Row 10317 itself (GAP-1346) and the Italian decree were not re-read.

## Part B: this run's rows

**B1. MEDIUM. Context links give a reason the section's own sentence does not support.**
- Artefact: `extraction_lens_links` of this session with `basis_reason` starting "The section says that its advice is above all for these people"; `R/e1ebf8c5bfa8b8fc-full-text.txt`.
- Method: I pulled each section's opening sentence ("Anbefalinger i dette afsnit omhandler særligt behov hos …") and compared it with the group in `basis_text`.
- Where the sentence does not name the linked group:
  - 10960 (5.3.6) is linked to "personer, der bruger hjælpemidler på hjul"; the section names "synshandicappede, døve og hørehæmmede og personer med kognitiv funktionsnedsættelse".
  - 11007 and 11008 (5.4.5) are linked to "personer med fysisk funktionsnedsættelse uden behov for hjælpemidler"; the section names only "synshandicappede".
  - 11070 (5.9.2) is linked to "personer med kognitiv funktionsnedsættelse"; the section names wheeled aids and "synshandicappede".
  - 11190 (5.16) is linked to "synshandicappede"; the section names wheeled aids, cognitive impairment and "astma eller allergi".
- Section 5.5 (seven rows, including 11013 to 11016) says "synshandicappede med en synsrest". The stored `basis_text` is "synshandicappede", so the residual-sight qualifier is dropped on rows about visual contrast linked to BLIND, b210 and A-NOSIGHT.
- Chapter 4 rows (22 of them, 10912 to 10933, 11312, 11313) carry the same reason, though chapter 4 has no such sentence; it describes the groups. Those links are sound, their stated reason is not.
- I did not decode the cross table of 5.19 (pages 87 to 91), which may mark these groups; the stored reason cites "the section", not the table.
- None of these rows sits on a quantity with a live answer.

**B2. MEDIUM. Five of the new aliases are typed SYNONYM when they name a part, something wider, or a clause.** This is the fault run 34's adjudicator repaired on 4011, 4013 and 4038.
- 4043 "cykelstier ved busstoppesteder" for TERM-615 (the crossing of such a track): names the tracks, not the crossing.
- 4065 "hævet flader" for TERM-532 (crossing raised to the footway): any raised surface.
- 4080 "lydfyr" for TERM-336 (street crossing with sound and light signals): the sound device, a part.
- 4088 "orienteres om udformningen af nye og ombyggede anlæg" for TERM-619: a clause, not a name.
- 4089 "fodgængerfelterne minimum 3,5 meter brede" for TERM-620 (quantity 162): a clause that carries the handbook's figure as an alternative name for the quantity.
- Command: `select form_id,alias,alias_type,term_id from term_aliases where form_id in (4043,4065,4080,4088,4089)`.

**B3. MEDIUM. REF-01271 leaves out a named maker, and the four Danish sources share makers with no record of it.**
- Artefact: `evidence_source_authors` 729, 730, 746; `R/83ba686fdfdc7e28-full-text.txt`, PDF page 5.
- Break: the colophon reads "TEGNINGER Søren Ginnerup / OMSLAGSFOTO Søren Ginnerup". He is not credited. Finding 1278 was repaired by adding picture makers to REF-01269. The ISBN (978-87-93585-27-0) is not stored either.
- Independence:
  - Ginnerup is a member of the group that wrote REF-01270, a contributor to REF-01266, and the illustrator of REF-01271.
  - Jørgen Bak is in REF-01266 and REF-01270.
  - Erna Christensen is in REF-01268 and REF-01270.
  - REF-01271's English summary recommends that the handbook "Færdselsarealer for alle" "should be followed".
- I found no cell recording the overlap; I did not search every table. Candidate 990 (same survey, "not to be counted a second time") is correctly noted.

**B4. MEDIUM. The organisations whose seats are the point of REF-01270's credit are in no typed cell.**
- Artefact: `evidence_source_authors` 728, 731 to 745; `R/e1ebf8c5bfa8b8fc-full-text.txt`, PDF page 2.
- Claim: "fifteen named makers credited, two of whom sat for disabled people's organisations".
- Break: the fifteen personal names match page 2 exactly. The page says "Danske Handicaporganisationer (DH)/Dansk Handicap Forbund (DHF) ved Erna Christensen", "Danske Handicaporganisationer (DH)/Dansk Blindesamfund (DBS) ved Jørgen Bak" and "Ældresagen ved Marlene Rishøj Cordes". No corporate row exists and the table has no affiliation column. REF-01270 has no `evidence_population_match` row. The fact survives only in the note of candidate 985.
- Command: `select * from evidence_source_authors where ref_id='REF-01270' and is_corporate=1` returns only Vejdirektoratet.

**B5. MEDIUM. REF-01072 is superseded whole by a book that says it replaces only part of it.**
- Artefact: `evidence_sources.superseded_by_ref_id` on REF-01072; page 2 of REF-01270.
- Source: "erstatter afsnit 1, 2, 3, 6 og 7 … Afsnit 4, 5, 8 og 9 … er flyttet til en ny håndbog om 'Tilgængelighedsrevision'" (not held, GAP-1358).
- Break: REF-01072 has 230 unretired rows. 39 of them are from its sections 4 and 8 (for example '8.3, PDF p. 88', '8.2, PDF p. 84', '4.2.1, PDF p. 65'), and 14 of those carry a quantity (4757, 4758, 4807, 4813, 4814, 4869, 4870, 4878, 4879, 5013 to 5016, 5032).
- The supersession note and GAP-1358 say this truthfully; the typed pointer says more than the source does.
- Loss to answers today is nil: REF-01072 was tier 5, it has no non-excluded link to a live answer, and the 1:25 in the ramp `value_note` now cites 11103.
- Command: `select source_section,count(*) from source_value_extractions where ref_id='REF-01072' and retired_at is null and (source_section like '8%' or source_section like '4%') group by 1`.

**B6. LOW. REF-00984 is marked `no-full-text` and leaves the follow-up list, though the session's own payloads say a free copy exists.**
- Artefact: `R/d011ae5d91b1e99e.json` (OpenAlex: `oa_status: green`, `any_repository_has_fulltext: true`, `publishedVersion`), `R/15d7ca88e3811705.json` (`isOpenAccess: true`), manifest lines 1, 2, 5, 6 (four 403 answers).
- The amendment's tail is true to these: "that site refused both its addresses too (403, a challenge page) … A person can open the free copy at https://research.vu.nl/…". I read only the tail.
- Break: the block is this environment's, not the source's, and the Internet Archive was not tried (`D/issues.jsonl` line 5). `data_capture_status` still reads 'captured' beside it.

**B7. LOW. Search notes say slightly more than the lists, and fetching began before the last five searches were saved.**
- Counts: `results_found` equals the list length for all 15.
- 733: "English papers on finding the way with a visual impairment". The saved list (`R/ac5afe91375cf406.json`) has bare host names as titles (frontiersin.org, arxiv.org, pmc), no snippets; the subject is not shown.
- 722: "Papers put before the Copenhagen council" for one kk.dk item.
- The "No page of …" claims for 722, 725, 727, 730 and 735 hold against the lists.
- Order (manifest lines 7 to 31): ten lists saved 23:06:36 to 23:06:46; seven documents fetched 23:07:26 to 23:07:29, including the PDF of REF-01271; the five visual-impairment lists (732 to 736) saved 23:07:47 to 23:07:49, with their `prior_expectation` written at 23:08. "All before anything was admitted" holds (admissions at 23:10).

**B8. LOW. REF-01271 locators are PDF pages, unlabelled.**
- Row 11280 says '6.2, p. 72'; the text is on "[PDF page 72 of 145]", printed page 69.
- The mining note says the literature is on "pages 74 to 76"; the colophon says "Side 70-72".
- REF-01072 rows say 'PDF p.'; these do not.

**B9. LOW. Relation 1562 quotes "kelshunt", a fragment from the middle of "cykelshunt".**

**B10. LOW. TERM-619's definition is the demand itself.** "Disabled people are told beforehand how a new or rebuilt street or building is laid out", where run 34's adjudicator held new provisions to "definitions state no answer".

## Held under attack

- **Quotes and figures.** All 323 live rows of REF-01270 and 97 of REF-01271 have `claim_text` verbatim in the logged text, on the stated page, with every numeral of `claimed_value` in the quote. Pages 72 and 74 of REF-01270: every figure the page states is carried by a row.
- **Gate 67 (ramp, d450).** True to pages 70 and 71: 1:25 "uden behov for hjælpemidler og personer, der bruger hjælpemidler på hjul"; 1:20 with "Hvilerepos … pr. 12 meter", "Håndlister og hjulværn i begge sider", "Supplerende trappe"; no test named.
- **The 1:25, 1:50 and 10 to 20 cm deciding nothing.**
  - 11103, 10946, 10947 and 10948 are excluded as tier 5.
  - 1:50 and 1:40 are less accommodating than the 1 percent shown.
  - 11280 is a `finding` whose figure is a parenthesis describing the element ("vandret bom 10-20 cm over terræn"), not a measured result.
- **Recomputation scope.** Quantities with a live answer and new rows are 3, 34, 66, 77, 78; quantity 8 is touched through REF-01072. For all 29 live answers, held figures equal linked figures, with none stale.
- **PROXY grades of REF-01271.** "59 O&M instruktører", "ca. 3000 borgere", "andenhånds vurderinger", "15 - 30 personer med synshandicap" are all in the text.
- **Session anchor.** `scratchpad/CURRENT` holds the bare stem that the rows carry.

## For the owner, not for me

- `governance/tier-system.md` line 16 lists "CRPD Art. 4.3 consultation outputs" under Co-1. REF-01270 is a state handbook whose writing group seated DH/DHF and DH/DBS, named on retrieved proof. It is filed tier 5, as REF-01072 was.
- REF-01271's first author, Annette Bredmose, is "praktisk blind" and built the questionnaire from her own experience ("Inddragelse af denne erfaring kan sidestilles med andre forskeres erfaringer"). The grade row says only "One of the two authors". It is filed tier 3, not Co-1, because the respondents were teachers.
- I found no ruling on either shape in `governance/owner-rulings-guide.md` or by `git grep` over `governance` and `references/project-standards.md`. I did not search `sessions/`, so I do not report a ruling absent.

## Not reached

- Harm marks of this run.
- The 471 translations.
- `term_adjudications` rationales (53).
- `observed_terms`.
- The six `parameter_declinations`.
- Second-reader files `*_out.json`.
- The table 6 swap in `reader-faults.md`.
- The rest of pages 24 to 92 of REF-01269 beyond 63, 66 and 81.
- The full text of the Italian decree.

```json adversarial-findings
[
  {"lens": "L2-fidelity", "subject_table": "extraction_lens_links", "subject_key": "extractions 10960, 11007, 11008, 11070, 11190; section 5.5 rows 11013-11016; chapter 4 rows 10912-10933",
   "claim_attacked": "each context link's reason 'The section says that its advice is above all for these people' is true of the section the row comes from",
   "method": "extracted every section's opening sentence from the logged full text and compared the group it names with the link's basis_text, row by row",
   "artefact": "retrieval-log/session_2026-12-26-research-run-35-circulation-stairs-da/e1ebf8c5bfa8b8fc-full-text.txt", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "term_aliases", "subject_key": "4043, 4065, 4080, 4088, 4089",
   "claim_attacked": "the new aliases typed SYNONYM name the same thing as their term",
   "method": "read each alias against its term's canonical name and definition and against the observation's quote; 4089 carries the figure 3,5 meter as a name of quantity 162",
   "artefact": "scripts/migrations/data_20261226233344_2026-12-26-research-run-35-circulation-stairs-da.sql", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "REF-01270 (323 live rows), REF-01271 (97 live rows)",
   "claim_attacked": "every live row's quote, page and figure are in the logged text, and pages 72 and 74 of REF-01270 state no figure that no row carries",
   "method": "whitespace-normalised substring test of every claim_text against the full text and its stated page, numerals of claimed_value against the quote, then two pages read figure by figure",
   "artefact": "retrieval-log/session_2026-12-26-research-run-35-circulation-stairs-da/e1ebf8c5bfa8b8fc-full-text.txt and 83ba686fdfdc7e28-full-text.txt", "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "determination_gates", "subject_key": "67",
   "claim_attacked": "the new question beside the ramp answer for people who walk is true to the Danish handbook of 2023",
   "method": "read section 5.13.1 on PDF pages 70 and 71 against each clause of the gate's sentence on the handbook",
   "artefact": "retrieval-log/session_2026-12-26-research-run-35-circulation-stairs-da/e1ebf8c5bfa8b8fc-full-text.txt pages 70-71", "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "determination_gates", "subject_key": "66",
   "claim_attacked": "the question beside the wheelchair answer on turning space is true to REF-01269",
   "method": "read pages 19, 58 and 59; the 2500 and 1750 mm hold, but page 19's table gives 225 x 225 cm for a commode chair with two helpers where page 58 gives 250, and neither the gate nor GAP-1342 says so",
   "artefact": "retrieval-log/session_2026-12-26-research-run-34-reading/c0c043b0b5fec5b5-full-text.txt", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L1-existence", "subject_table": "evidence_source_authors", "subject_key": "REF-01271",
   "claim_attacked": "the makers named by REF-01271 are credited",
   "method": "read the colophon on PDF page 5 against the author rows; the maker of the drawings and cover photograph, Søren Ginnerup, has no row, and the ISBN is not stored",
   "artefact": "retrieval-log/session_2026-12-26-research-run-35-circulation-stairs-da/83ba686fdfdc7e28-full-text.txt", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L1-existence", "subject_table": "evidence_source_authors", "subject_key": "REF-01270",
   "claim_attacked": "fifteen named makers are credited, two of whom sat for disabled people's organisations",
   "method": "compared the fifteen rows with page 2: the names match, but the organisations (DH/DHF, DH/DBS, Ældresagen) are in no typed cell and REF-01270 has no population row; only candidate 985's note says it",
   "artefact": "retrieval-log/session_2026-12-26-research-run-35-circulation-stairs-da/e1ebf8c5bfa8b8fc-full-text.txt", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L3-independence", "subject_table": "evidence_sources", "subject_key": "REF-01266, REF-01268, REF-01270, REF-01271",
   "claim_attacked": "the Danish sources of runs 33 to 35 are independent of one another",
   "method": "crossed the author rows and colophons: Ginnerup is in REF-01266 and REF-01270 and drew REF-01271, Bak is in REF-01266 and REF-01270, Christensen in REF-01268 and REF-01270, and REF-01271 recommends following the handbook; no cell found that records this",
   "artefact": "retrieval-log/session_2026-12-26-research-run-35-circulation-stairs-da/83ba686fdfdc7e28-full-text.txt", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L3-independence", "subject_table": "specification_extraction_links", "subject_key": "specifications 341, 342, 345, 349, 350, 353, 354, 403, 407, 408",
   "claim_attacked": "run 32's bulk links tie every figure then held for the slope to the side to each answer once, in a role its lens links warrant, with matching governing sources",
   "method": "recomputed held figures at each answer's creation time against its links, the live lens link of every governing and excluded row in the answer's cell, and the source links against the governing rows; answer 349 read in full",
   "artefact": "scripts/migrations/data_20261226205747_2026-12-26-research-run-32-circulation-and-stairs-it.sql", "verdict": "SURVIVED"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01270, REF-01271",
   "claim_attacked": "REF-01270 is tier 5 and not Co-1; REF-01271 is tier 3 and not Co-1",
   "method": "tier-system.md line 16 lists CRPD Art. 4.3 consultation outputs under Co-1 and the handbook's group seated DH/DHF and DH/DBS on retrieved proof; REF-01271's first author is practically blind and built the questionnaire from her own experience; whether either shape earns Co-1 is doctrine, and no ruling was found outside sessions/, which was not searched",
   "artefact": null, "verdict": "WITHHELD-FOR-OWNER"},
  {"lens": "L4-tier", "subject_table": "specification_extraction_links", "subject_key": "extractions 11103, 10946, 10947, 10948, 11280",
   "claim_attacked": "the handbook's 1:25 and 1:50 and the survey's 10 to 20 cm rightly decide no answer",
   "method": "read their exclusion reasons in the live answers of quantities 3, 34, 66 and 78 and the source passages: tier 5 for the handbook, 1:50 less accommodating than 1 percent, and the survey figure a parenthesis describing the element in a row typed finding",
   "artefact": "scratchpad/session_2026-12-26-research-run-35-circulation-stairs-da/work/answers_compared.txt", "verdict": "SURVIVED"},
  {"lens": "L5-population", "subject_table": "evidence_population_match", "subject_key": "REF-01271 (BLIND, DEAFBLIND, ID, MOB)",
   "claim_attacked": "all four grades of REF-01271 are PROXY because teachers, not blind people, were asked",
   "method": "checked the study_population and mismatch notes against the report: 59 instructors, about 3000 people taught, second-hand marks, 15 to 30 participants in the supporting studies",
   "artefact": "retrieval-log/session_2026-12-26-research-run-35-circulation-stairs-da/83ba686fdfdc7e28-full-text.txt", "verdict": "SURVIVED"},
  {"lens": "L6-contrary", "subject_table": "search_executions", "subject_key": "722, 725, 727, 730, 735",
   "claim_attacked": "no page of the associations asked for was in the lists",
   "method": "read the saved result lists of these five searches url by url for the named bodies' sites",
   "artefact": "retrieval-log/session_2026-12-26-research-run-35-circulation-stairs-da/7b8e6040ee05f6a7.json and the lists of 725, 727, 730, 735", "verdict": "SURVIVED"},
  {"lens": "L6-contrary", "subject_table": "search_executions", "subject_key": "733, 722",
   "claim_attacked": "the notes on the searches say only what the saved lists show",
   "method": "compared findings_note with the saved lists: 733 names the subject of hits whose saved titles are bare host names with no snippet, and 722 says papers for one council item",
   "artefact": "retrieval-log/session_2026-12-26-research-run-35-circulation-stairs-da/ac5afe91375cf406.json", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L7-recognition", "subject_table": "extraction_lens_links", "subject_key": "rows of REF-01270 section 5.5",
   "claim_attacked": "people with low vision would recognise how the handbook's advice on visual contrast is filed",
   "method": "the section says its advice is for visually impaired people with residual sight (synshandicappede med en synsrest); the stored basis_text is synshandicappede, without the qualifier, on links to BLIND, b210 and A-NOSIGHT",
   "artefact": "retrieval-log/session_2026-12-26-research-run-35-circulation-stairs-da/e1ebf8c5bfa8b8fc-full-text.txt page 46", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L8-query-shape", "subject_table": "search_executions", "subject_key": "722-736",
   "claim_attacked": "the searches that found no Danish review or trial show an absence and not a failure of query shape",
   "method": "Not attacked: each cell rests on one long keyword query in one engine, and the brief forbade fetching, so no second query shape could be run.",
   "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "S1-harm-reached-row", "subject_table": "source_value_extractions", "subject_key": "harm_finding rows of this session",
   "claim_attacked": "every harm mark of the run sits on a row whose sentence says what the mark claims",
   "method": "Not attacked: time went to the repairs of run 34, the links of run 32 and the cells no second reader was asked about; the 70 'insufficient' relations were only sampled for shape.",
   "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "evidence_sources", "subject_key": "REF-00984",
   "claim_attacked": "what the amendment marking REF-00984 no-full-text says is true",
   "method": "read the tail of the amendment against the logged OpenAlex and Semantic Scholar payloads and the four 403 lines of the manifest: a free repository copy exists and every address refused this session",
   "artefact": "retrieval-log/session_2026-12-26-research-run-35-circulation-stairs-da/d011ae5d91b1e99e.json", "verdict": "SURVIVED"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "evidence_sources", "subject_key": "REF-00984",
   "claim_attacked": "no-full-text is the right mark and the source may leave the follow-up list",
   "method": "both logged indexes report an open published copy and the Internet Archive was not tried; the block is the session's, and data_capture_status still reads captured beside it",
   "artefact": "retrieval-log/session_2026-12-26-research-run-35-circulation-stairs-da/15d7ca88e3811705.json", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S3-containment", "subject_table": "specifications", "subject_key": "the 29 live answers on quantities 3, 8, 34, 66, 77, 78",
   "claim_attacked": "the recomputation covered every answer the new rows and the supersession touch, and nothing else is stale",
   "method": "computed the quantities with live answers against those with new live rows, then held figures against linked figures for each live answer; none is stale and no live answer has a non-excluded link to REF-01072",
   "artefact": "scripts/migrations/data_20261226233344_2026-12-26-research-run-35-circulation-stairs-da.sql", "verdict": "SURVIVED"},
  {"lens": "S3-containment", "subject_table": "evidence_sources", "subject_key": "REF-01072",
   "claim_attacked": "setting the 2017 handbook aside with supersede-source loses only what GAP-1358 names",
   "method": "the 2023 edition says it replaces sections 1, 2, 3, 6 and 7 only; 39 unretired rows of REF-01072 come from its sections 4 and 8, 14 of them with a quantity, and now sit under a pointer to a book that does not replace them",
   "artefact": "retrieval-log/session_2026-12-26-research-run-35-circulation-stairs-da/e1ebf8c5bfa8b8fc-full-text.txt page 2", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S4-sequence", "subject_table": "search_executions", "subject_key": "722-736",
   "claim_attacked": "all fifteen searches were made before anything was admitted",
   "method": "ordered the manifest by retrieved_at against the admission rows: all fifteen lists are saved by 23:07:49 and the admissions are at 23:10",
   "artefact": "retrieval-log/session_2026-12-26-research-run-35-circulation-stairs-da/manifest.jsonl", "verdict": "SURVIVED"},
  {"lens": "S4-sequence", "subject_table": "search_executions", "subject_key": "732-736",
   "claim_attacked": "the prior expectations of the five visual-impairment searches were set before their subject was in hand",
   "method": "manifest lines 17 to 30: seven documents, the PDF of REF-01271 among them, were fetched at 23:07:26 to 23:07:29, before these five lists were saved at 23:07:47 to 23:07:49 and their expectations written at 23:08",
   "artefact": "retrieval-log/session_2026-12-26-research-run-35-circulation-stairs-da/manifest.jsonl", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S4-sequence", "subject_table": "source_value_extractions", "subject_key": "9433, 9466, 10007, 10369, 10687",
   "claim_attacked": "run 34's adjudication report states the standing of the five rows it repaired",
   "method": "the report says the five wait for another reader; the database has all five verified on a file of five bare ok answers committed with the same repair",
   "artefact": "scratchpad/session_2026-12-26-research-run-34-reading/qc-report.md", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "REF-01271 rows; relation 1562; TERM-619; REF-01269 rows 10803, 10804, 10810, 10811",
   "claim_attacked": "locators, quotes, definitions and area figures are recorded in an unambiguous shape",
   "method": "REF-01271 page locators are PDF pages three ahead of the printed ones and unlabelled; relation 1562 quotes the fragment 'kelshunt'; TERM-619's definition is the demand itself; movement-space areas hold their second side only as prose in setting",
   "artefact": "retrieval-log/session_2026-12-26-research-run-35-circulation-stairs-da/83ba686fdfdc7e28-full-text.txt", "verdict": "SUSTAINED", "severity": "LOW"}
]
```