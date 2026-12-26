# Critic's report: research run 25, with run 22's repairs (part A) first

Attacked at HEAD `b1a4e9e5`, database read-only. Coverage is uneven and I state it per part, because two critics before me also ran out of time.

- **Part A:** reached, read in part. `data_20261226091041` read whole. `data_20261226091017` (2480 lines) NOT read whole: I read its outline, then attacked its repaired rows as they stand in the database against the saved Finnish text.
- **Part B (run 24's repairs):** NOT reached. Nothing in this report vouches for `data_20261226103618`, `…103621`, `…103635`, `qc_apply.py` or `answers_compared_2.txt`.
- **Part C:** reached in part. Not opened: `read_*_out.json`, `again_1_out.json`, `reader-faults.md`, `recompute.py`, `answers_compared*.txt`, alias types, term adjudications, quantities 155 to 159, the context links (REF-00468, REF-01161), the note on GAP-1185.

No web search was made.

## Findings, worst first

### 1. REF-01248 sits at tier 5 on a premise the run itself says it did not check (HIGH, L4-tier)
- **Artefact:** `evidence_sources` REF-01248 (`tier` 5, `evidence_type` `national_fw`); `gaps` GAP-1216; `search_executions` 658; `search_candidates` 886.
- **Claim:** tier 5 holds because the guidelines bind only once adopted.
- **What breaks it:** the payload does support the conditional. `7891640d331a0196-full-text.txt` line 52: "When the guidelines are adopted, with or without additions and modifications, as accessibility standards in regulations issued by other federal agencies…". But whether the condition is met was never read:
  - GAP-1216: "Whether and for whom … bind was not checked … the search that found them lists pages by which one did. They are filed at tier 5 until an adoption is read."
  - Search 658's note: "pages by which a second federal body adopted them. Whether and for whom they are in force was not checked."
  - Candidate 886 carried `tier_guess` 6, and search 658 targeted `code`.
- **Why it matters:** `governance/tier-system.md` line 21 defines T5 as "not legally enforced". The run holds evidence of adoption and chose the lower tier without reading it. The tier is unproven, and the run's own artefacts point towards T6, where REF-00987 (2010 ADA Standards) sits.
- **From memory, not retrieved:** I recall adoptions by GSA and DOT in 2024. Treat that as a lead only.
- **Reach:** rows 7836, 7843 and 7933 are excluded from answers 64 and 67 with the reason "disqualified on tier, verification or supersession".
- **Command:** `select tier,evidence_type from evidence_sources where ref_id='REF-01248'`; `select description from gaps where gap_id='GAP-1216'`.

### 2. The hand-cleared flag on answers 57 and 64 repeats a repair two critics already broke, and its stated reason is false for those cells (MEDIUM, S3-containment)
- **Artefact:** `scratchpad/session_2026-12-26-research-run-25-reading/spot-repairs.jsonl`, rows for specifications 57, 59, 64, 66.
- **Claim:** "no source the answer rests on is unverified".
- **What breaks it:** answer 64 (ramp slope, MOB) carries `conditioning` links to figures of two UNVERIFIED sources, REF-01002 and REF-01019. Its five governing sources are all VERIFIED. For 66 (A-EFFORT) every unverified source is `excluded`, so the reason is true there.
- **Already ruled on by the author side, not by the owner:** findings 1050 (run 23) and 1063 (run 24) were SUSTAINED on this point and disposed REJECTED, with "Figures 44 and 83 are conditions … not the value". That is a doctrinal reading of what "rests on" means. No owner ruling is cited in either disposition, and I did not search `sessions/` for one.
- **Scale:** the same cell has now been cleared by hand in value session 1, run 22, run 24 and run 25 against GAP-1144.
- **Command:** join `specification_extraction_links` to `evidence_sources.verification_status` for `specification_id=64`.

### 3. Run 25's four hand-changed cells are in no database record (MEDIUM, S4-sequence)
- **Artefact:** `gap_handfixes`.
- **Claim:** four cells changed by hand are logged.
- **What breaks it:** `select count(*) from gap_handfixes where fixed_in_session like '%run-25%'` returns 0. The highest row is 908, from run 24. Runs 22 and 24 each wrote theirs (902 to 903, 905 to 908). The committed migration already holds the changed cells, so the only log is a scratchpad file.

### 4. REF-01249's year 2011 is stored as a bare fact (MEDIUM, L2-fidelity)
- **Artefact:** `evidence_sources` REF-01249: `pub_year` 2011, `pub_year_note` NULL.
- **What breaks it:** the chapter bears no date. Candidate 904 says so: "It bears no date; it was written before 2012, since it speaks of 2012 as to come." The payload reads "Beginning in early 2012, the Manual of Uniform Traffic Control Devices (MUTCD) will require…". That supports "before 2012", not 2011; the latest work it cites is 2008. The column built to carry the inference is empty.
- **Also on this row:** `metadata_quality` is `GREY` while `grey_flag` is 0.

### 5. REF-01249's tier 2 and `standard_eb` rest on a reading the owner never confirmed (WITHHELD-FOR-OWNER, L4-tier)
- **Artefact:** `evidence_sources` REF-01249 (`tier` 2, `evidence_type` `standard_eb`).
- **The question:** run 22's `qc-report.md`, "Still open", says the owner moved four named documents of disability organisations to tier 2 (OD-176), and that later documents of the same kind following them "is the recorder's reading and was never confirmed". This chapter is a further instance. Candidate 904 notes of its two authors that "neither is said to be blind".
- **Separate from the doctrine:** `standard_eb` is the type `tier-system.md` gives as predominant for T4 international standards. A handbook chapter by two mobility teachers is not one.

### 6. Five new terms are named with fragments of the source sentence (MEDIUM, L7-recognition)
- **Artefact:** `terms` TERM-578 to TERM-583.
- TERM-580 `canonical_en` is "farthest associated crosswalk line", but the definition is a distance from a push button.
- TERM-581 is "from the edge of the curb or pavement".
- TERM-583 is "loud enough to be heard", defined as a distance.
- TERM-578 and TERM-579 have definitions ending "by whether one is made for disabled people" and "by where there is one".
- No reader would look a quantity up under these names. TERM-583's domain was also amended within a minute of creation (`acoustics` to `acoustic`).

### 7. Run 22: two relations are marked `named` where the quote names no standard (LOW, L2-fidelity)
- **Artefact:** `extraction_relations` 951 and 956, set in `data_20261226091017`.
- 951: `to_label` "Some visual alarm requirements", `stated` `named`.
- 956: `to_label` "federal or provincial codes", `stated` `named`.
- Run 24 changed 958 and 959 from `named` to `inferred` because "the quote does not hold" the thing tied to (finding 1065). By that standard these two fail. Relation 947, the same shape, was set to `inferred`.

### 8. Run 22: the two new condition rows are typed inconsistently (LOW, L2-fidelity)
- **Artefact:** `source_value_extractions` 7625 and 7626.
- 7625 (the 1000 mm limit): `claim_type` `qualitative`, `claimed_value` "enintään 1 000 millimetriä", no `parameter_id`. A figure stored as words.
- 7626 (the 1500 mm threshold): `numerical`, `parameter_id` 4 (width of way), though its own setting says "not a width the decree asks for".
- 7626 has no row in `specification_extraction_links`, so it reaches no answer today. That is a 0-row object, unproven for the day parameter 4 is worked out.

### 9. Findings on earlier answers stay on retired rows (LOW, S3-containment)
- **Artefact:** `adversarial_findings` where `subject_table='specifications'`.
- Finding 1005 (HIGH) on key `9` and finding 1006 on `18` are both PROVISIONAL-DISPUTED: whether 900 mm and 5 percent are "the best one under the owner's answer of 2026-11-14". They point at retired rows; I did not open them to check whether key `9` is a specification id or the parameter id. Nothing ties them to live answers 61 to 67, though the shown values are the same ones disputed.
- This is the only loss I found. Source-link and figure-link counts carried over fully (see "What held").

## What held

- **Authors of REF-01249 are in the payload.** `f895053c75843247-full-text.txt` lines 61 and 64: "Janet M. Barlow, COMS", "Lukas Franck, COMS, GDMI". Stored as Barlow, Janet M. and Franck, Lukas. REF-01248's corporate author "U.S. Access Board" matches the retrieval host.
- **"No shown value, mark or state differs" holds in the database.** Every column of `specifications` (bar ids, timestamps, sessions, `convergence_id`, `derivation_sha`) is identical along each chain: 29→42→48→57→64, 30→…→65, 31→…→66, 32→…→67, 33→54→61, 34→55→62, 35→56→63. Whether 900 mm and 5 percent are *right* I did not attack; findings 1005 and 1006 still dispute it.
- **The second working-out in run 25 changed no figure link.** 57→64, 59→66 and 54→61 have identical link sets. 48→57 adds five (7836, 7843, 7933, 8068 excluded; 8069 conditioning) and 33→54 adds three (7988, 8001, 8011 excluded); none dropped.
- **Run 22's main repair holds against the Finnish text.** Row 7520's quote "Jos korkeusero on enintään 1 000 millimetriä, luiskan kaltevuus saa kuitenkin olla enintään kahdeksan prosenttia" is in `retrieval-log/session_2026-12-26-research-run-22-reading/a3ea3b94554704d2-full-text.txt`. Relations 957 to 961 hang 7520 on 7625, 250 and 7521 on 7520, 7538 and 7539 on 7626.
- **`data_20261226091041` holds.** Read whole: it closes pass 49, disposes findings 1024 to 1037, amends GAP-1146 and closes GAP-1151 to GAP-1162 with reasons. I did not test each closure reason.
- **The DEAFBLIND grade's note is true to the payload.** "Deaf" appears 0 times; "The arrow … vibrates for the entire time the visual Walk … is displayed" is there. PROXY with "a judgment made here" is honest.
- **R1, by search-kind count only.** Before 12:06 on 2026-12-26 each admission slug had planned searches for co1, co2, clinical, sr_meta, code, national_fw and standard_eb. I did not read what the rule puts first, so this is a count, not a ruling.

## Not examined

- `[NULL: part B, run 24's three migrations and their texts — not examined]`
- `[NULL: data_20261226091017 lines 42-64 (the 21 findings), 65-275, 309-364, 453-574, 589-2480 — not read line by line]`
- `[NULL: run 22's Canadian statements (REF-01240, REF-01241) against their saved texts — not examined]`
- `[NULL: run 25's 298 figure rows, 951 lens links, 79 translations, 397 clauses — not sampled beyond the eleven rows on parameters 3 and 9]`
- `[NULL: harm marks on run 25 rows — every row I saw had harm_finding 0; whether GAP-1215's dispute should have set one was not attacked]`

```json adversarial-findings
[
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01248",
   "claim_attacked": "REF-01248 belongs at tier 5 because the guidelines bind only once adopted",
   "method": "read line 52 of the saved text, GAP-1216, the note of search 658 and candidate 886's tier_guess; compared against the T5 and T6 definitions in governance/tier-system.md",
   "artefact": "retrieval-log/session_2026-12-26-research-run-25-reading/7891640d331a0196-full-text.txt line 52; GAP-1216 says adoption was listed by the search and not read",
   "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "S3-containment", "subject_table": "specifications", "subject_key": "64",
   "claim_attacked": "has_unverified_sources may be set to 0 by hand on 57 and 64 because no source the answer rests on is unverified",
   "method": "joined specification_extraction_links of 64 and 66 to evidence_sources.verification_status; 64 has conditioning figures from UNVERIFIED REF-01002 and REF-01019, 66 has none outside excluded",
   "artefact": "scratchpad/session_2026-12-26-research-run-25-reading/spot-repairs.jsonl; same point as findings 1050 and 1063, both disposed REJECTED",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S4-sequence", "subject_table": "gap_handfixes", "subject_key": null,
   "claim_attacked": "the four cells changed by hand in run 25 are logged",
   "method": "counted gap_handfixes rows with fixed_in_session of run 25 (0; highest row 908 is run 24's) against the four lines of spot-repairs.jsonl",
   "artefact": "scratchpad/session_2026-12-26-research-run-25-reading/spot-repairs.jsonl",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "evidence_sources", "subject_key": "REF-01249",
   "claim_attacked": "REF-01249 was published in 2011",
   "method": "searched the saved chapter for a date; it has none, speaks of early 2012 as to come and cites nothing later than 2008; pub_year_note is NULL",
   "artefact": "retrieval-log/session_2026-12-26-research-run-25-reading/f895053c75843247-full-text.txt",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01249",
   "claim_attacked": "a handbook chapter of a disability organisation, by two authors not said to be blind, is tier 2",
   "method": "read run 22's qc-report 'Still open', which says extending OD-176 beyond the four named documents is the recorder's unconfirmed reading; sessions/ was not searched for a later owner ruling",
   "artefact": "scratchpad/session_2026-12-26-research-run-22-reading/qc-report.md",
   "verdict": "WITHHELD-FOR-OWNER"},
  {"lens": "L7-recognition", "subject_table": "terms", "subject_key": "TERM-580",
   "claim_attacked": "the new terms TERM-576 to TERM-584 name their quantities as a reader would recognise them",
   "method": "read canonical_en beside definition for all nine; 580, 581 and 583 are sentence fragments naming a distance, 578 and 579 have definitions ending in a dangling clause",
   "artefact": "scripts/migrations/data_20261226122120_2026-12-26-research-run-25-reading.sql",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "extraction_relations", "subject_key": "951",
   "claim_attacked": "run 22's repair of relations 951 and 956 rightly marks them stated='named'",
   "method": "read label and quote of both; neither names a standard, and run 24 set 958 and 959 to inferred on the same ground",
   "artefact": "scripts/migrations/data_20261226091017_2026-12-26-research-run-22-reading.sql",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "7626",
   "claim_attacked": "run 22's two new condition rows record their thresholds in the right cells",
   "method": "compared 7625 (qualitative, figure in words, no parameter) with 7626 (numerical, parameter 4, though its setting says it is not a width asked for); 7626 has 0 specification links",
   "artefact": "scripts/migrations/data_20261226091017_2026-12-26-research-run-22-reading.sql",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S3-containment", "subject_table": "adversarial_findings", "subject_key": "1005",
   "claim_attacked": "nothing recorded on the old answers is lost",
   "method": "listed every table holding a specification id and every finding keyed to specifications; link counts carry over, but disputed findings 1005 and 1006 point at retired rows only",
   "artefact": "data/guidebook.db",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L1-existence", "subject_table": "evidence_source_authors", "subject_key": "REF-01249",
   "claim_attacked": "the stored authors of REF-01249 and REF-01248 are in the logged payload",
   "method": "grepped the saved chapter for both names; lines 61 and 64 carry them in full",
   "artefact": "retrieval-log/session_2026-12-26-research-run-25-reading/f895053c75843247-full-text.txt lines 61 and 64",
   "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "specifications", "subject_key": "61-67",
   "claim_attacked": "no shown value, mark or state differs between the old answers and 61 to 67",
   "method": "diffed every non-bookkeeping column of specifications along each supersession chain from 29-35 to 61-67; all identical; diffed figure-link sets 48/57/64, 50/59/66, 33/54/61",
   "artefact": "data/guidebook.db",
   "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "7520",
   "claim_attacked": "run 22's repair hangs the Finnish 8 percent on its 1000 mm condition as the decree says",
   "method": "found row 7520's quote in the saved decree text and read relations 957 to 961",
   "artefact": "retrieval-log/session_2026-12-26-research-run-22-reading/a3ea3b94554704d2-full-text.txt",
   "verdict": "SURVIVED"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "evidence_population_match", "subject_key": "session_2026-12-26-resea-REF-01249-DEAFBLIND",
   "claim_attacked": "the mismatch note is true: DeafBlind people are not named and the vibrating arrow is the recorder's judgment",
   "method": "counted 'deaf' in the saved chapter (0) and found the sentence on the vibrating arrow",
   "artefact": "retrieval-log/session_2026-12-26-research-run-25-reading/f895053c75843247-full-text.txt",
   "verdict": "SURVIVED"},
  {"lens": "L5-population", "subject_table": "evidence_population_match", "subject_key": "session_2026-12-26-resea-REF-01249-BLIND",
   "claim_attacked": "PARTIAL is the honest grade for blind people on a chapter where nobody is said to have been asked",
   "method": "Read the grade and its note only; the chapter's account of the disagreement among blind people was not read against the note, so the grade itself was not attacked.",
   "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "S4-sequence", "subject_table": "search_admissions", "subject_key": "REF-01249",
   "claim_attacked": "R1 was kept: each admission's topic had every kind of search the rule puts first before admission",
   "method": "Counted search kinds per admission slug before 12:06 and found all seven present, but did not read the rule's own list of what comes first, so this is a count and not a test of R1.",
   "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "L3-independence", "subject_table": null, "subject_key": null,
   "claim_attacked": "rows 22/23 and 8068/8069 of REF-00990, and the three 1:12 rows of REF-01248, are not one figure counted twice",
   "method": "Saw that the pairs share a quote stem and differ in setting; did not open the Japanese text to confirm they are separate clauses, for want of time.",
   "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "L6-contrary", "subject_table": "gaps", "subject_key": "GAP-1215",
   "claim_attacked": "no test of a spoken countdown is held",
   "method": "Not reached: no search of held sources was run for the countdown dispute.",
   "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "L8-query-shape", "subject_table": "search_executions", "subject_key": "663",
   "claim_attacked": "searches 663 and 664 are honestly described",
   "method": "Read both rows: each says its expectation was written after the page was opened and each is marked backfill; the saved contents page was not compared with the count of fifteen parts.",
   "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "S1-harm-reached-row", "subject_table": null, "subject_key": null,
   "claim_attacked": "harm findings of the run reached their rows",
   "method": "Not reached: every row seen carried harm_finding 0 and the run's figure rows were not sampled for a harm the sources state.",
   "artefact": null, "verdict": "NOT-ATTACKED"}
]
```

Files relevant to this report:
- /home/user/guidebook/scratchpad/session_2026-12-26-research-run-25-reading/work/critic_brief.md
- /home/user/guidebook/scratchpad/session_2026-12-26-research-run-25-reading/spot-repairs.jsonl
- /home/user/guidebook/scripts/migrations/data_20261226091017_2026-12-26-research-run-22-reading.sql
- /home/user/guidebook/scripts/migrations/data_20261226091041_2026-12-26-research-run-22-reading.sql
- /home/user/guidebook/scratchpad/session_2026-12-26-research-run-22-reading/qc-report.md
- /home/user/guidebook/retrieval-log/session_2026-12-26-research-run-25-reading/7891640d331a0196-full-text.txt
- /home/user/guidebook/retrieval-log/session_2026-12-26-research-run-25-reading/f895053c75843247-full-text.txt
- /home/user/guidebook/retrieval-log/session_2026-12-26-research-run-22-reading/a3ea3b94554704d2-full-text.txt
- /home/user/guidebook/governance/tier-system.md