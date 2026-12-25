# Critic of research run 13

Read-only pass over run 13 (commit 23f11e1) and the run 12 repairs. Nothing was written by me, but the session's command hook appended my Bash calls to the tracked `/home/user/guidebook/scratchpad/session_2026-12-24-research-run-13-topics-de/commands.jsonl`.

DB opened `mode=ro`. Texts read: `/home/user/guidebook/retrieval-log/session_2026-11-06-pipeline-batch-2/e664fb2f8174f4f8-full-text.txt` (sections 3.3.3–3.3.16, 4.3.2–4.3.9, figure tables), both German texts whole, the Singapore text (`/home/user/guidebook/retrieval-log/session_2026-10-30-ramp-spec-pages-rebuild/846c3044c1745df7-full-text.txt`) and Appendix A of the EU regulation (`/home/user/guidebook/retrieval-log/session_2026-12-24-research-run-12-eu-de/a4b8d4839e003479-full-text.txt`).

## Findings, worst first

**1. HIGH — "verified only after a second reader had checked them" is not what the artefacts show (S4).**
- **The marking step reads no reviewer output.** `/home/user/guidebook/scratchpad/session_2026-12-24-research-run-13-topics-de/work/verify.py` selects every live row with a parameter and status `preliminary` and sets it `verified` with the fixed reason "Checked against the source text by a second instance that had not written it." It would have marked a row no reader saw, or one a reader faulted.
- **Two rows are verified with the reader's fault still standing.**
  - Extraction 4132 (reach height, claim `<= 1220 mm`, 4.3.6, PDF p. 104–105): stored quote ends mid-sentence at "…percentile of manual wheelchair,". The reader (`review_part_2_out.json`, old id 4123) said it lacks "the sentence that makes it the report's own claim" ("Thus, there is no need to change that dimension", text line 5436). The `claim` role rests on words not in the row; `source_section` still says p. 104 only.
  - Extraction 4162 (Transfer Height, 495 to 549 mm, PDF p. 89–90): quote ends before its verb ("is likely to be more accommodating"); reader fault in `review_part_1_out.json` (old id 4146) not applied.
  - Extraction 4135: the `where` fault (PDF p. 74 to 75) not applied.
- **The review record cannot be audited by id.** Parts 1–3 carry ids from a numbering before `replay.sh` rebuilt the run: for 118 of their 128 items the quote at that id in the DB is a different row. Example: part 3 id 4193 is the German reverberation sentence; DB 4193 is a scooter row of REF-00468. By id, extractions 4212, 4229, 4230 and 4231 appear in no review input; they match only by content.
- **The docstring describes work this folder does not hold.** `verify.py` speaks of "parts 1 to 5 … parts 6 and 7 … fix3.py"; there are four parts and no `fix3.py`.
- Show it: compare `faults[].correct` in `work/review_part_*_out.json` with `claim_text` of 4132 and 4162.

**2. MEDIUM — REF-01194 at tier 1, `clinical`/`high_control`, `grey_flag 0`: the precedent cited is unlike in the one attribute at issue (L4).**
- The source note says "Filed as controlled primary research (tier 1), as REF-01049 and REF-01061 of the same design are." Those are journal articles (JSLHR 2012; Royal Society Open Science 2022). REF-01194 is a three-page "erste Pilotstudie" in unreviewed proceedings.
- The repository's own conference-paper precedent runs the other way: REF-01135 is held non-grey because "It is marked 'reviewed paper', so it is not grey under OD-172".
- `/home/user/guidebook/governance/glossary.md` line 585 says which stored fact makes a basis grey at another tier "is not ruled". So the grade is a doctrinal choice made silently; its values will render without the warning triangle. This is a question for the owner, not for the batch.
- The between-group figure is age-confounded (controls 26.7 years against 49.9 to 64.6). The source note records this, but connection CON-0060 ("they began about 4.5 dB worse than hearing people") and the setting of 4215 carry the 4.5 dB with no age caveat.

**3. MEDIUM — two harm markings say more than the source (S1, L2).**
- **Relation 545** (extraction 4212 → "DIN 18041 (2016): at most 900 ms for teaching in a hall of 3520 m³", `insufficient`).
  - The paper tested 350 and 500 ms against free field (100 % absorption), never 900 ms.
  - It found the effect in all groups including hearing listeners, and nowhere says the DIN limit is too lax. Its only sentence on DIN is that both conditions were below it (PDF p. 1).
  - The edge is marked `inferred`, but the inference is the session's.
  - GAP-954 then states "350 ms still disturbed" as a finding about implant users. The text gives a number only for free field to 500 ms (2–3 dB) and says CI groups worsened no more than controls.
- **Extractions 4245 and 4247** (REF-01195, PDF p. 4, `harm_finding 1`, role `finding`, relations 546/547). The source sentence opens "Unvorstellbar:" — a rhetorical scenario introducing the two-senses principle. The stored quote cuts that word; the row reads as a reported event from a tier-2 source.

**4. MEDIUM — run 12 repairs: merged parameters are not "one quantity", and the names were not widened with the definitions (L2, subject 2).**
- Migration `/home/user/guidebook/scripts/migrations/data_20261224224735_2026-12-24-research-run-12-eu-de.sql` lines 26–35 and 85–88 merged 137→125, 138→121, 139→56, 140→87 and widened four definitions. It left `canonical_en` as it was.
- **Parameter 87** is still named "toilet support rail height above the floor". It now holds:
  - 3699 `<= 800 mm` (lower end of an upright urinal rail) and 3700 `>= 1400 mm` (its upper end);
  - 3746, a shower rail at 700 to 800 mm;
  - 2483, a children's rail at 455 to 685 mm;
  - toilet rails at 680 to 915 mm.
  A page or engine keyed on parameter × lens meets `>= 1400` and `<= 800` under one name. "The height above the floor of a support rail" is not one quantity when it is sometimes an end point.
- **The other three names are also narrower than their definitions:** 56 "clear distance between toilet grab rails" (holds urinals); 121 "depth of a tactile strip at a crossing or lift" (holds 3827, before a sign); 125 "distance of a tactile field from a door, lift or machine" (holds 3496 and 3594, from a road edge).
- **3702:** the Code says "500 mm to 650 mm spacing between the two grab bars" (5.5.2(e), text line 3858). It is filed under a term defined as *clear* distance; the Code does not say clear.

**5. MEDIUM — extractions 4213/4214 (REF-01194): the comparator can mislead a reader who sees the row alone (L2).**
- 4213 is `reverberation time <= 1.2 s`, role `finding`, from a tier-1 source. It is DIN 18041's ceiling for lectures, which the paper only reports.
- The stricter teaching figure (900 ms) is in words only (4214), so the single numeric ceiling this source contributes is the laxer one.
- Neither setting says the study found speech understanding already disturbed at 350–500 ms; that is in 4212 only. `echo_of` is set; whether a reader of the row sees it is not shown.

**6. LOW — extraction 4215 (signal-to-noise ratio, `between -3 to 0 dB`).**
- The source says "zwischen etwa -3 und 0 dB SNR"; "etwa" is dropped and `value_as_written` is empty.
- The quantity is a 50 % speech reception threshold, filed as a range of the design parameter. Only the setting keeps it from reading as an SNR at which implant users were served.
- "Der Unterschied betrug etwa 4,5 dB" (p < 0.001) has no row of its own; it lives in two settings and a connection.

**7. LOW — extraction 4086 (turning circle, approx 4200 mm, Winnipeg).** The setting says "largest need among 41 people". The report's table for those 41 (figure 3-13, PDF p. 66) gives a maximum of 3622 mm. The contradiction is recorded in `notes` only, where 4135, 4174 and 216 carry theirs in the setting.

**8. LOW — population grades (L5, S2).**
- REF-01194 `sample_size 55` for target DEAF counts 17 hearing controls; the disabled sample is 38.
- Its mismatch note says "all hearing and speaking; nobody who signs". The paper says nothing about participants' language.
- REF-01195 mismatch note says "does not say who wrote it" beside two stored contributors; the imprint (PDF p. 5) names who revised it.

**9. LOW — bibliographic fields of REF-01195.**
- `pub_title` is "Taub und trotzdem hören: Öffentliche Räume hörgerecht gestalten". "Taub und trotzdem hören" is the association's strapline, printed with its logo on every page; the cover title is the second half.
- Source notes, scan 222 and the citation-mining note write "ASR A3.7". The payload prints "ASR 3.7 Lärm Mai 2018" (PDF p. 4). That is a correction from memory.

**10. LOW — conflict CONF-0007.** "Nobody of small stature was tested" is asserted; the report does not say it. Line 5440 says only that a higher limit "may result in limitations for people of small stature". The rest of the evidence text holds.

**11. LOW — run 12 hand-set settings on the Singapore Code.**
- Rows 120–124 carry run bands ("more than 6000 and not more than 9000 mm") that Table 5 does not state; it gives gradient → maximum run only.
- Row 120's band admits ramps that Table 4 (via 4.6.2.1(a)) lets be steeper than 1:12.
- Row 149 adds "(shops, hospitals, stations, colleges and others)"; Table 3 says "All other uses".

**12. LOW — searches and gap wording (L8, L6).**
- All eleven German searches are one general web engine, long keyword strings of 8–12 words, 10–19 hits, judged by title.
- No German scholarly index was queried; OpenAlex was used only for a phrase search on REF-00468.
- GAP-953 says "thin, not proven absent". GAP-954 does not, and adds "is not known".

**13. LOW — L7.** Rows 4211–4216 (reverberation, SNR, implant users who listen) carry access need A-NOSOUND, defined as "Never carry meaning in sound alone". The vocabulary has no need for intelligible sound, and no gap was filed for it.

**14. LOW — public repository.** The committed texts `540d4520722a7012-full-text.txt` (line 4) and `e5979ec7edce6ec5-full-text.txt` (PDF p. 5), both in `/home/user/guidebook/retrieval-log/session_2026-12-24-research-run-13-topics-de/`, each carry an e-mail address; two `source_clauses` rows of these sources contain one too.

## Examined, nothing found

- [NULL: extractions 193–197, 216–220 and their spot repairs — values, shares, Ns 339/354/368/15/16/19 against text lines 3154–3165, 5238–5317 and the tables under figures 3-3, 3-11, 3-13 — examined, nothing found]
- [NULL: German→English of all 39 extraction translations against the German — examined, nothing found; every number is the same]
- [NULL: authors, pages, year of REF-01194 and REF-01195 against payload and PDF metadata; no invented co-author; contributors of REF-01195 as the imprint gives them — examined, nothing found]
- [NULL: the readers' 51 "missing" items — each is a row or is named in GAP-951 — examined, nothing found]
- [NULL: twelve search artefacts hold the query and the stated hit counts; all 16 candidates' surfaced quotes are in their artefact — examined, nothing found]
- [NULL: run 12 hand fixes on REF-01192 (3917, 3947, 3954, 3987, 3958/4075) against Appendix A indices 1, 2, 5 and Table 4 note 1 — examined, nothing found]
- [NULL: pointers left at merged parameters 137–140 in any table — examined, nothing found]
- [NULL: 3746 "to the middle of the rail" (clause line 4285), 4046, 4049, 3594, 3827, 147–157 — examined, nothing found]

```json adversarial-findings
[
  {"lens": "S4-sequence", "subject_table": "source_value_extractions", "subject_key": "4132",
   "claim_attacked": "figures were marked verified only after a second reader had checked them",
   "method": "matched every reviewed item to the final row by quote and value, then compared each reader fault's correction with the stored cell; read verify.py's selection",
   "artefact": "scratchpad/session_2026-12-24-research-run-13-topics-de/work/review_part_2_out.json and review_part_1_out.json (4162), work/verify.py",
   "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01194",
   "claim_attacked": "tier 1, clinical, high control, not grey is right for an unreviewed pilot in proceedings, as REF-01049 and REF-01061 are",
   "method": "read the two precedents' source_type and journal, the note of REF-01135, tier-system.md section 1 and glossary 'grey'",
   "artefact": "retrieval-log/session_2026-12-24-research-run-13-topics-de/540d4520722a7012-full-text.txt",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S1-harm-reached-row", "subject_table": "extraction_relations", "subject_key": "545",
   "claim_attacked": "the findings marked as harm with relation insufficient are what the source says",
   "method": "read the paper for any test at 900 ms or any statement that DIN 18041 falls short; read the brochure sentence before the quotes of 4245 and 4247",
   "artefact": "retrieval-log/session_2026-12-24-research-run-13-topics-de/540d4520722a7012-full-text.txt and e5979ec7edce6ec5-full-text.txt PDF p. 4",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "base_parameters", "subject_key": "87",
   "claim_attacked": "run 12's merged parameters hold one quantity each and the widened definitions are right",
   "method": "listed live rows under parameters 87, 56, 121, 125 against term names and definitions; read Singapore clause 5.5.2",
   "artefact": "scripts/migrations/data_20261224224735_2026-12-24-research-run-12-eu-de.sql lines 26-35, 85-88",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "4213",
   "claim_attacked": "direction and comparators cannot mislead a reader who sees the row alone; every figure is in the right role under the right measure",
   "method": "read rows 4211-4220 against the paper; checked which DIN figure is numeric and what each setting says; sampled payload figures with no row (4.5 dB, etwa)",
   "artefact": "retrieval-log/session_2026-12-24-research-run-13-topics-de/540d4520722a7012-full-text.txt PDF p. 1-2",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "4086",
   "claim_attacked": "the setting says for whom the figure holds",
   "method": "compared the 4200 mm of the text with the table under figure 3-13 for the same 41 people",
   "artefact": "retrieval-log/session_2026-11-06-pipeline-batch-2/e664fb2f8174f4f8-full-text.txt lines 3160-3165 and PDF p. 66",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "193-197,216-220",
   "claim_attacked": "the ten old figures and their hand-changed settings are the report's own",
   "method": "recomputed each value, share and sample size from the text and the percentile tables",
   "artefact": "retrieval-log/session_2026-11-06-pipeline-batch-2/e664fb2f8174f4f8-full-text.txt lines 3154-3165, 5238-5317, 5646-5652, 5677-5683",
   "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "translations", "subject_key": "session_2026-12-24-research-run-13-topics-de",
   "claim_attacked": "the German is rightly translated",
   "method": "read all 39 reviewed English renderings beside the German claim_text, checking each number and modal verb",
   "artefact": "scripts/migrations/data_20261224233445_2026-12-24-research-run-13-topics-de.sql translations block",
   "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "3917,3947,3954,3958,3987",
   "claim_attacked": "run 12's hand fixes naming the standards and the note of Table 4 are right",
   "method": "read Appendix A indices 1, 2 and 5 and section 4.2.1.12 of the regulation text",
   "artefact": "retrieval-log/session_2026-12-24-research-run-12-eu-de/a4b8d4839e003479-full-text.txt lines 4484-4522",
   "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "120-124,149",
   "claim_attacked": "run 12's hand-set settings say what the Singapore clause says",
   "method": "read Tables 3, 4 and 5 and clauses 4.6.2.1 and 4.6.5.2",
   "artefact": "retrieval-log/session_2026-10-30-ramp-spec-pages-rebuild/846c3044c1745df7-full-text.txt lines 1870-1890, 2480-2495, 2662-2690",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L1-existence", "subject_table": "evidence_sources", "subject_key": "REF-01194,REF-01195",
   "claim_attacked": "the two new sources exist as stored and their authors, pages and year are the payload's",
   "method": "diffed stored author rows, title, pages and year against the logged text and the PDF metadata; checked scan hashes against the manifest",
   "artefact": "retrieval-log/session_2026-12-24-research-run-13-topics-de/manifest.jsonl and the two full-text files",
   "verdict": "SURVIVED"},
  {"lens": "L1-existence", "subject_table": "evidence_sources", "subject_key": "REF-01195",
   "claim_attacked": "title and the rules named in the notes are as the brochure prints them",
   "method": "read cover and PDF p. 4 footnotes against pub_title and the notes of source, scan 222 and citation mining",
   "artefact": "retrieval-log/session_2026-12-24-research-run-13-topics-de/e5979ec7edce6ec5-full-text.txt",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L3-independence", "subject_table": "source_value_extractions", "subject_key": "4213,4214,4132,4142,4155,218",
   "claim_attacked": "figures taken from a standard are not counted as the source's own independent evidence",
   "method": "checked root_type and echo_of on every row whose quote names DIN 18041 or the ADA-ABA guidelines",
   "artefact": "scripts/migrations/data_20261224233445_2026-12-24-research-run-13-topics-de.sql source_value_extractions block",
   "verdict": "SURVIVED"},
  {"lens": "L5-population", "subject_table": "evidence_population_match", "subject_key": "session_2026-12-24-resea-REF-01194-DEAF",
   "claim_attacked": "the groups and grades are warranted",
   "method": "compared sample_size and study_population with the paper's Material und Methoden",
   "artefact": "retrieval-log/session_2026-12-24-research-run-13-topics-de/540d4520722a7012-full-text.txt PDF p. 1",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "evidence_population_match", "subject_key": "session_2026-12-24-resea-REF-01194-DEAF, session_2026-12-24-resea-REF-01195-DEAF",
   "claim_attacked": "the mismatch notes are true of the payloads",
   "method": "searched both texts for any statement on signing or speech and read the brochure's imprint",
   "artefact": "retrieval-log/session_2026-12-24-research-run-13-topics-de/e5979ec7edce6ec5-full-text.txt PDF p. 5 and 540d4520722a7012-full-text.txt",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L6-contrary", "subject_table": "conflicts", "subject_key": "CONF-0007",
   "claim_attacked": "nobody of small stature was tested",
   "method": "grep of the whole report for stature, dwarf, little people",
   "artefact": "retrieval-log/session_2026-11-06-pipeline-batch-2/e664fb2f8174f4f8-full-text.txt line 5440",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L6-contrary", "subject_table": "gaps", "subject_key": "GAP-954",
   "claim_attacked": "the searches support the thin, not proven absent wording of the gaps",
   "method": "counted searches per topic, read their engines, query shapes and screening depth, read each gap's wording",
   "artefact": "retrieval-log/session_2026-12-24-research-run-13-topics-de/d5c725cd3c7cf703.json and the other ten search artefacts",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L8-query-shape", "subject_table": "search_executions", "subject_key": "534-544",
   "claim_attacked": "eleven German searches that listed no review, trial or professional guidance show a thin field",
   "method": "read query_text, engine and results_found of each; all are one web engine with 8 to 12 keywords, titles only, no German scholarly index",
   "artefact": "retrieval-log/session_2026-12-24-research-run-13-topics-de/dda87e43fa75ed51.json",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L7-recognition", "subject_table": "extraction_lens_links", "subject_key": "4211-4216",
   "claim_attacked": "the groups and needs attached are ones the people served would recognise",
   "method": "read the definitions of DEAF, b230 and A-NOSOUND against rows on reverberation and speech in noise for implant users",
   "artefact": "scripts/migrations/data_20261224233445_2026-12-24-research-run-13-topics-de.sql extraction_lens_links block",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S3-containment", "subject_table": "base_parameters", "subject_key": "137,138,139,140",
   "claim_attacked": "run 12's merges left nothing pointing at a merged parameter",
   "method": "searched every table with a parameter_id or merged_into column for the four ids",
   "artefact": "scripts/migrations/data_20261224224735_2026-12-24-research-run-12-eu-de.sql lines 85-88",
   "verdict": "SURVIVED"}
]
```