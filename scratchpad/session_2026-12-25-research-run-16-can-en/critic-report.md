Adversarial pass on research run 16 (HEAD 92218a50, branch claude/research-run-20261225-0353). Read-only; nothing written in the repository. Temporary scripts are in /tmp/critic16. I ran out of the ten minutes before reaching terms, aliases, lens links, clauses, gaps and candidate notes; they are named as not examined at the end.

## Findings, worst first

### 1. MEDIUM — A lead's year is stored though the payload does not print it (REF-01217)
- **Row:** `source_locators` REF-01217, "Inclusive Mobility (Department for Transport)", `pub_year` = '2021'.
- **Claim:** the year of the lead.
- **What breaks it:** the row's own note says "The year is that of its companion, not seen on the document." The two places REF-01070 names it carry no year: line 335 "Inclusive Mobility, published by the Department for Transport, provides broader guidance" and line 1781 "Department for Transport - Inclusive Mobility." By contrast line 1779 does print "(July 2020)" for LTN 1/20, so REF-01216's year is in the payload.
- **Command:** `grep -n -i "Inclusive Mobility" retrieval-log/session_2026-12-06-visual-aids-wayfinding/a4994db43e55fd3b-full-text.txt`
- This is a bibliographic field written from something other than the bytes, disclosed only in prose. No gate reads that note.

### 2. MEDIUM — Second-hand figures in REF-01215 are typed as primary measurements, marked verified, with no pointer to their root
- **Rows:** `source_value_extractions` 5278 (< 50 dB), 5279 (> 69 dB), 5280, 5281, 5263. All have `root_type` = 'measurement_primary' and `figure_role` = 'finding'; 5278 and 5279 are `extraction_status` = 'verified'.
- **What breaks it:**
  - Chidiac and Reda measured none of this. The source's words for 5278/5279: "A study investigated the effect of noise on children with autism has suggested maintaining the sound level below 50 dB in schools, with levels above 69 dB found to be correlated with aggressive behaviour [26,33,34]."
  - "has suggested" is a recommendation, not a measurement, yet the 50 dB is stored as a measured finding.
  - `root_ref_id` is NULL on 5277, 5278, 5279 and 5282. The root is named only as prose in `echo_of` ('Kanakri 2014; Kanakri and others 2017'), although this run minted the lead REF-01221 for Kanakri 2017 and REF-01220 for the parallel study behind 5263.
  - The same 50 dB from the same root sits in 5282 as `root_type` = 'untraced', so one root is typed two ways in one source.
  - The verification report could not have tested the root type: a reader holding only this paper cannot confirm a measurement in Kanakri.
- **Risk at judgment:** two parameter-14 rows (5278 finding, 5282 claim) from one unread root, one of them carrying a measurement's weight.
- **Not confirmed:** that references 26, 33 and 34 are the Kanakri works; I did not read the reference list entries.

### 3. MEDIUM — Run 15's repairs rest on a file that is not in the repository and could not be fetched again; one repair stores an inferred attribution
- **Do they hold?** In the database, yes: all six rows (4978, 4986, 4987, 4989, 5050, 5053) read as `qc-report.md` says and are 'preliminary'; 5029 is 'verified' and matches its Danish quote. Against the order itself, unproven by me.
- **The missing artefact:** the notes of 4978, 4986 and 5050 cite `retrieval-log/session_2026-12-25-research-run-15-topics-fr/8c42a4fd5aad3b9b.pdf, article 1, 7°`. The manifest logs it (433,984 bytes, cantal.gouv.fr) but the file is not on disk or in git; nor is `8d8f2cf163d606b4.pdf`.
- **My one retrieval attempt:** I expected the order's article 1, 7° to give a handrail height of 0.80 to 1 m and no wording on non-slip or overhanging nosings. The fetch failed with `curl: (92) HTTP/2 stream … ENHANCE_YOUR_CALM`, so the expectation is untested.
- **Row 5053 contradicts itself:** `setting` says "listed among the confederation's demands in the words 'are forbidden', with no rule named", while `echo_of` = 'Arrêté du 15 janvier 2007'. The note admits "the link is inferred from the shared word." By the last reader's own quote (`qc_last_out.json`), the order's ban is on « Les pentes comportant plusieurs ressauts successifs, dits « pas-d'âne » » — slopes with successive ledges. The row is filed under stairs. The typed cell asserts an attribution that the prose beside it calls an inference.
- **Still open:** the qc report's "the six rows must be read by another instance" was done only by `qc_last_out.json`; all six remain 'preliminary'.

### 4. LOW — REF-01070 leaves citation mining unrecorded while three leads were mined from it
- **Rows:** `evidence_sources` REF-01070 has `citation_mining_status` = 'pending' and `data_capture_status` = 'pending'. `source_locators` REF-01216, 01217 and 01218 have `recovered_from` = 'REF-01070, …'. The session's `citation_mining` rows cover only REF-01214 and REF-01215.
- **What breaks it:** the leads exist without the mining record that should have produced them, and the status says the mining has not happened. Scan 230 says "Read whole, 82 pages".
- REF-01214 and REF-01215 also show `data_capture_status` = 'pending' after a full read. I did not check whether a later step is meant to move that cell.

### 5. LOW — Row 5152 stores a unit the source does not print, and the depth in the same sentence has no row
- **Source, section 5.5.4 (line 1441):** "should be provided to a depth of 2400mm, to indicate the start/end of the route. This arrangement should be set back 2400m from the flush dropped kerb".
- **Row 5152:** parameter 125 (setback), 2400 mm, 'verified', `value_as_written` NULL.
- **What holds:** the corrected value is right against drawing 27 (page image p0064: 1200 blister + 1200 gap, bars 2400 deep).
- **What breaks:** the "m" to "mm" correction lives only in the `setting` prose. The 2400 mm depth at this crossing has no parameter-121 row; only 5.4 (5148) and 5.5.6 (5154) carry that depth.

### 6. LOW — Figures the payloads state that no value cell carries (standing subject 4)
- **REF-01215:**
  - "55 dB LAeq in outdoor playgrounds" appears only inside the `setting` of 5277.
  - "48% to compliance with current standard requirements" appears only inside the prose value of 5263, parameter NULL.
  - "40 cubic feet per minute of ventilation air to each occupant (CFM/occupant) or MERV 13" is a qualitative value in 5276, typed 'finding', though the sentence is "the standard should examine the recommendations offered by autism-friendly guidelines", which is the authors' request.
  - The sample-size statement ("75% degree of confidence, e = 25%") has no row; the population note paraphrases it.
- **REF-01070:**
  - Figure 2's edge pitch of 33 mm, "approx. 25" top and "50 min" slab are in no value cell.
  - Bar widths and spacings (35/45, 20/50) and the lozenge's 150 by 83 mm sit only in `setting` cells of 408, 5118 and 5139. That is several facts in one cell, against the 2026-11-06 schema ruling.
  - 5139 files the lozenge height of 6 mm under parameter 20, whose defining quote is a truncated dome ("cúpula truncada").
- **REF-01214:** in the sampled built-environment pages (25–26, 29–30, 32–33) I found nothing uncarried. The financial burden of mobile data (p. 25) has no row and is arguably out of scope.

### 7. LOW — Row 5205 drops the participant attribution
- It is the only one of the 81 'participatory_finding' rows of REF-01215 whose `claim_text` lacks it. The source (lines 407–410) ends "…wheelchair users.”—Participant 3", broken across a line.

### 8. LOW — The brief's count of candidates
- The brief says 26 candidates. The session created 26 and updated one older row; 27 rows carry its stamp. It is only wrong if read as "rows touched".

## What I attacked and it held
- **Quotes and prose values, all 276 extraction rows:** every quoted passage of 15 characters or more is in the source text after whitespace normalisation. Every qualitative `claimed_value` is too, except retired row 411, which 5059 replaces. This check ran on 276 rows, not zero.
- **Drawing-only rows:** 5085–5087 (66.8 / 64 / 67 mm) match the table in p0018.png; 5157 (5±0.5) matches p0070.png. The guidance does contradict itself (text 5.5 mm, drawing 5 mm), as rows 408 and 5157 say.
- **REF-01214 co-production:** shown by the bytes.
  - Line 118: "its foresight to support Deaf-led and Deaf produced research".
  - Lines 257–258: "conducted by Deaf interviewers in their shared primary languages".
  - Lines 991–992: "A member of our team led all the LSQ focus groups while DWCC led all the ASL focus groups".
  - All eight contributor names match lines 111, 127 and 145–147; none is invented and none is dropped.
- **REF-01214 percentages:** 95.5, 11.4, 5.7, 1.1 and 18.2 % each recompute to whole people out of 88 (84, 10, 5, 1, 16). "About ten" deafblind people is right.
- **REF-01215 as 'clinical', tier 3, lower_control:** `governance/tier-system.md` line 19 puts qualitative, lower-control primary research at T3 with `clinical` predominant. Not filing it as Co-1 is supported by the paper: "were doing so as paid consultants and not research participants", and no participant is an author.
- **Authors' requests kept apart from participants' words:** every row from tables 1 to 3 is 'participatory_finding' / 'finding'; section 5 and 6 recommendations are 'claim'. The exceptions are in findings 2 and 6.
- **Fifteen searches:** `results_found` equals the length of the saved list for all fifteen (574–588), and each artefact file exists and is non-empty. Both admissions point at the execution whose list holds them.
- **Connections and conflicts:** the figures in CON-0069, CON-0070 and CON-0071 match rows 5123–5141, 5075/5077 and 5160–5163; CON-0071 says its sum is computed. The CONF-0003 addition matches 5075–5077. CONF-0009's harm row 5059 exists and is live.

## Not examined
[NULL: `spot-repairs.jsonl` — absent, as the brief says]

- `terms`, `term_aliases`, `term_adjudications`, `observed_terms`, the 981 `extraction_lens_links`, the 139 `source_clauses`, the 8 gaps and the candidate notes.
- The `read_*_out.json` / `again_*_out.json` reports against a changed-after-read test. Only row 408's note order was read: corrected, then verified.
- The 1877-line migration against the database.
- Reference-list fidelity of leads REF-01218 to REF-01222.
- CONF-0009's `needs_code_b` = 'A-REACH' for wheelchair users on tactile paving; my lookup query failed and I did not retry.

```json adversarial-findings
[
  {"lens": "L1-existence", "subject_table": "source_value_extractions", "subject_key": "4986",
   "claim_attacked": "the run-15 repairs to rows 4978, 4986 and 5050 rest on the order of 15 January 2007 held at retrieval-log/session_2026-12-25-research-run-15-topics-fr/8c42a4fd5aad3b9b.pdf, article 1, 7",
   "method": "looked for the cited file on disk and in git ls-files, read its manifest line, and tried one fresh retrieval of the logged URL, which failed with an HTTP/2 ENHANCE_YOUR_CALM reset",
   "artefact": "retrieval-log/session_2026-12-25-research-run-15-topics-fr/manifest.jsonl (the PDF it logs is not committed)", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "source_locators", "subject_key": "REF-01217",
   "claim_attacked": "pub_year 2021 for the lead Inclusive Mobility",
   "method": "grepped the full text of REF-01070 for every mention of the title; neither carries a year, and the row's own note says the year was not seen on the document",
   "artefact": "retrieval-log/session_2026-12-06-visual-aids-wayfinding/a4994db43e55fd3b-full-text.txt lines 335 and 1781", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "5152",
   "claim_attacked": "row 5152 holds the source's figure for the setback at an uncontrolled crossing, and section 5.5.4 is fully carried",
   "method": "read line 1441-1443 of the text and the page image of drawing 27; the source prints 2400m, the row stores mm with value_as_written NULL, and the 2400 mm depth of the same sentence has no parameter-121 row",
   "artefact": "retrieval-log/session_2026-12-25-research-run-16-can-en/a4994db43e55fd3b.p0064.png", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "5277",
   "claim_attacked": "every figure the three payloads state is carried by a value cell",
   "method": "sampled each source for figures with no row: 55 dB LAeq playgrounds, 48 %, 40 CFM per occupant and MERV 13 in REF-01215; 33 mm edge pitch and bar widths and spacings in REF-01070 stand only in setting or prose cells",
   "artefact": "retrieval-log/session_2026-12-25-research-run-16-can-en/12052d156f917bb9-full-text.txt lines 785-787, 892-893, 901", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "5205",
   "claim_attacked": "each participatory row of REF-01215 keeps the participant it quotes",
   "method": "compared root_type against the presence of the participant mark in claim_text over all REF-01215 rows; 5205 alone lacks it though the source ends the quote with Participant 3",
   "artefact": "retrieval-log/session_2026-12-25-research-run-16-can-en/12052d156f917bb9-full-text.txt lines 407-410", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "276 rows of the session",
   "claim_attacked": "the quotes and prose values of the run's extraction rows stand in the sources, and the drawing-only rows match the drawings",
   "method": "normalised whitespace and matched every quoted passage and qualitative value of all 276 rows against the three full texts; viewed page images p0018 and p0070 for rows 5085-5087 and 5157",
   "artefact": "retrieval-log/session_2026-12-25-research-run-16-can-en/a4994db43e55fd3b.p0018.png and p0070.png, with the three full-text files", "verdict": "SURVIVED"},
  {"lens": "L3-independence", "subject_table": "source_value_extractions", "subject_key": "5278",
   "claim_attacked": "the 50 dB level in REF-01215 is one piece of evidence, not two",
   "method": "compared rows 5278 and 5282: the same figure from the same unread root (Kanakri) sits under parameter 14 once as a measured finding and once as an untraced claim, with root_ref_id NULL on both so nothing ties them to one root",
   "artefact": "retrieval-log/session_2026-12-25-research-run-16-can-en/12052d156f917bb9-full-text.txt line 901", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L4-tier", "subject_table": "source_value_extractions", "subject_key": "5278",
   "claim_attacked": "rows 5278, 5279, 5280, 5281 and 5263 are primary measurements (root_type measurement_primary, figure_role finding)",
   "method": "read the passages: each reports another study at second hand, and 5278's own words are 'has suggested maintaining', a recommendation; the leads REF-01221 and REF-01220 minted for those studies are not pointed to",
   "artefact": "retrieval-log/session_2026-12-25-research-run-16-can-en/12052d156f917bb9-full-text.txt lines 785-787 and 901", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01215",
   "claim_attacked": "REF-01215 is tier 3, clinical, lower control, and is rightly not filed as Co-1; REF-01214 is rightly Co-1",
   "method": "read the tier ladder (T3: qualitative lower-control primary, clinical predominant; Co-1 only on retrieved proof of co-production) against the paper's review-board statement and method, and against the report's foreword, introduction and methodology",
   "artefact": "governance/tier-system.md lines 16 and 19, with the two full-text files", "verdict": "SURVIVED"},
  {"lens": "L5-population", "subject_table": "evidence_population_match", "subject_key": "session_2026-12-25-resea-REF-01215-ID",
   "claim_attacked": "the population grades of REF-01215 and REF-01214 are honest about who was studied",
   "method": "read the method paragraph (five participants, two engineering students, three with People First guides, no aids; 'statistically considered a poor representation') and the demographics appendix against the fourteen grades",
   "artefact": "retrieval-log/session_2026-12-25-research-run-16-can-en/12052d156f917bb9-full-text.txt lines 95-101 and 336-341", "verdict": "SURVIVED"},
  {"lens": "L6-contrary", "subject_table": "search_executions", "subject_key": "584",
   "claim_attacked": "the deafblind search found nothing worth staging",
   "method": "Not reached in the time allowed: I confirmed only that search 584 has ten saved results and no candidate, and did not read the ten results or re-run the search under another shape.",
   "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "L7-recognition", "subject_table": "evidence_sources", "subject_key": "REF-01214",
   "claim_attacked": "deaf and deafblind people would recognise the rows of Quiet Waves as faithful",
   "method": "Not attacked as such: I checked that the rows are verbatim and that the contributors are credited, but did not read the 981 lens links or the observed terms, which is where recognition would fail.",
   "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "L8-query-shape", "subject_table": "search_executions", "subject_key": "574-588",
   "claim_attacked": "the fifteen searches' counts are those of the saved result lists",
   "method": "recomputed results_found from each saved JSON list for all fifteen executions and checked each artefact exists and is non-empty; all fifteen agree. The shape of the zero-admission queries themselves was not re-run.",
   "artefact": "retrieval-log/session_2026-12-25-research-run-16-can-en/6a811dc1a58aad15.json and the other fourteen saved lists", "verdict": "SURVIVED"},
  {"lens": "S1-harm-reached-row", "subject_table": "conflicts", "subject_key": "CONF-0009",
   "claim_attacked": "the harm of tactile paving to wheelchair users and people with walking difficulties reached a conflict row, and the addition to CONF-0003 cites live rows",
   "method": "resolved extractions 5058, 5059, 5060, 5075, 5076-5077, 5091 and 5092 named in the two evidence cells; 5059 is live with harm_finding 1 and replaces retired row 411",
   "artefact": "scripts/migrations/data_20261225041903_2026-12-25-research-run-16-can-en.sql", "verdict": "SURVIVED"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "evidence_population_match", "subject_key": "session_2026-12-25-resea-REF-01214-DEAFBLIND",
   "claim_attacked": "the shares in the REF-01214 notes are of the 88 people interviewed, and 11.4 % is about ten people",
   "method": "recomputed each printed percentage as a whole number over 88 (84, 10, 5, 1, 16), which rules out a smaller base from the optional demographic survey",
   "artefact": "retrieval-log/session_2026-12-25-research-run-16-can-en/d74c6f6adcc70d03-full-text.txt lines 1105 and 1572-1598", "verdict": "SURVIVED"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "source_value_extractions", "subject_key": "5053",
   "claim_attacked": "row 5053's attribution to the order of 15 January 2007 is what the sheet says",
   "method": "read the repaired row beside the last reader's report: setting says 'with no rule named' while echo_of names the order, the note calls the link inferred from the shared word, and the order's quoted clause is about slopes with successive ledges, not stairs",
   "artefact": "scratchpad/session_2026-12-25-research-run-15-topics-fr/work/qc_last_out.json", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S3-containment", "subject_table": "source_value_extractions", "subject_key": "session rows",
   "claim_attacked": "the run's extraction writes stayed inside its three sources",
   "method": "grouped every extraction row stamped by the session by ref_id and by created-or-updated: 271 created over REF-01070, 01214 and 01215, and 5 older rows updated, all REF-01070. Other tables and the migration file itself were not diffed.",
   "artefact": "scripts/migrations/data_20261225041903_2026-12-25-research-run-16-can-en.sql", "verdict": "SURVIVED"},
  {"lens": "S4-sequence", "subject_table": "evidence_sources", "subject_key": "REF-01070",
   "claim_attacked": "leads were recorded after the mining that produced them",
   "method": "compared source_locators.recovered_from with citation_mining and the source's status cells: REF-01216 to 01218 are recovered from REF-01070, which has no citation_mining row from this session and citation_mining_status 'pending'",
   "artefact": "scripts/migrations/data_20261225041903_2026-12-25-research-run-16-can-en.sql", "verdict": "SUSTAINED", "severity": "LOW"}
]
```

Files that matter:
- /home/user/guidebook/scripts/migrations/data_20261225041903_2026-12-25-research-run-16-can-en.sql
- /home/user/guidebook/retrieval-log/session_2026-12-25-research-run-16-can-en/12052d156f917bb9-full-text.txt
- /home/user/guidebook/retrieval-log/session_2026-12-25-research-run-16-can-en/d74c6f6adcc70d03-full-text.txt
- /home/user/guidebook/retrieval-log/session_2026-12-06-visual-aids-wayfinding/a4994db43e55fd3b-full-text.txt
- /home/user/guidebook/retrieval-log/session_2026-12-25-research-run-16-can-en/a4994db43e55fd3b.p0064.png
- /home/user/guidebook/scratchpad/session_2026-12-25-research-run-15-topics-fr/qc-report.md
- /home/user/guidebook/scratchpad/session_2026-12-25-research-run-15-topics-fr/work/qc_last_out.json
- /home/user/guidebook/retrieval-log/session_2026-12-25-research-run-15-topics-fr/manifest.jsonl