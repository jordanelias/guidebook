# Adversarial pass, research run 21 (HEAD 6ec920d3), read-only

No web search was made. No test suite was run. Nothing was written to the repository; my scripts are in `/tmp/critic21/`. I ran over the ten minutes, and what I did not reach is listed at the end.

Paths below are relative to `/home/user/guidebook/`. D = `scratchpad/session_2026-12-26-research-run-21-reach-and-thresholds/`. RL = `retrieval-log/session_2026-12-26-research-run-21-reach-and-thresholds/`.

## Findings, worst first

### 1. Relation 865 (4177 `confirms` 4155): the test did not test the rule's figure or the rule's kind of door (MEDIUM)

- **Claim:** a study confirms the rule's 457 mm beside the latch of a recessed door, so parameter 30's answer keeps the full mark (OD-180 b).
- **Artefact:** `retrieval-log/session_2026-11-06-pipeline-batch-2/e664fb2f8174f4f8-full-text.txt`, lines 5688-5694, Table 2-3 at lines 880-920, and lines 4217-4220.
- **What the source says:** "The lack of differences between the findings for the passage task on the pull sides of Doors 1, 800 mm (31.5 in.) latch clearance, and Door 2, 406 mm (16 in.) latch clearance, demonstrate that an 457 mm (18 in.) clearance required in recessed doors is acceptable although we do not have data to demonstrate whether the 305 mm (12 in.) latch clearance on other doors is satisfactory."
- **Why it breaks:**
  - 457 mm was never tested. The pull-side latch clearances in Table 2-3 are 800, 406 and 508 mm. The second reader says so too: "457 mm itself was not tested" (`D/work/read_D_out.json`, row 4177).
  - The recessed door is Door 3 ("the recess in Door 3", line 5693). The comparison is between Doors 1 and 2, which the report does not call recessed.
  - Doors 1 and 2 also differ in clear opening (825 against 1040 mm).
  - It is a null result on one of six task components (passage). For the closing task the same report says the rating was "more likely to have been influenced by the latch side clearance than door size" (lines 4217-4219).
  - What the data show is that 406 mm was no worse than 800 mm. That is the authors' inference to the rule's figure, not a test of it.
- **What holds:** the `stated = named` cell is right, because the quote carries the label.
- **Doctrinal part:** whether an author-asserted inference from a null result at two other values counts as "a study confirms the figure" is OD-180's own question and is not settled by the row. The full mark hangs on this one edge.
- **Command:** `sed -n '5684,5694p;4212,4220p;880,920p' retrieval-log/session_2026-11-06-pipeline-batch-2/e664fb2f8174f4f8-full-text.txt`

### 2. Row 7410 (REF-01238): the origin cells say the paper measured what it credits to another work (MEDIUM)

- **Claim:** `root_type = measurement_primary`, `root_ref_id = REF-01238`, `echo_of` empty, for "the higher the speed and obstacle height, the higher the amplitude of vibrations".
- **Artefact:** `RL/40542c38b95ae13e-full-text.txt`, line 68: "As demonstrated in the previous study [7], the higher the speed and obstacle height, the higher the amplitude of vibrations." Reference [7] (line 221) is Pajon, Bazinet, Leblond et al., RESNA 2021, a work not held.
- **Why it breaks:** this paper analyses each plank height separately. The row's own corrected setting admits it "gives no figure that compares the heights". The reader's point (read_V) was answered by changing `setting` only; the three origin cells were left saying the finding is this paper's own measurement.
- **Consequence:** this is the only finding on threshold height (parameter 24) from this source, and it is marked verified.
- **Command:** `grep -n '\[7\]' RL/40542c38b95ae13e-full-text.txt`

### 3. REF-01237 byline: the university that conducted the study with the consultancy is not an author (MEDIUM)

- **Claim:** `evidence_source_authors` holds one row, corporate "Mott MacDonald".
- **Artefact:** `RL/924c178b7449b10f-full-text.txt`, lines 551-553 and 633-634: "The study was conducted by Mott MacDonald and Edinburgh Napier University's Transport Research Institute." Line 712: "All work was conducted to Edinburgh Napier University integrity, ethical and…"; line 828: personas "prepared by ENU".
- **Why it breaks:** the source's `grey_reason` itself says "a consultancy and a university", so the omission was known when the byline was written. `author_count_is_complete = 0` flags the list as incomplete but names nobody.
- **Command:** `grep -n -i "Napier\|ENU" RL/924c178b7449b10f-full-text.txt`

### 4. REF-01237 `pub_year = 2023` with `pub_year_note` empty; the payload and the run's own saved index disagree (MEDIUM)

- The cover and page footers say "November 2023".
- The revision record (lines 60-73) says Revision 01 "Draft for review" 14/11/2023 and Revision 02 "Final Issue" 19/12/2024. The document in hand is the final issue.
- OpenAlex, as saved by this run (`RL/fc996578ffb8e6f5.json`), gives `publication_year` 2025 for "Inclusive Kerbs Study Phase 3".
- Three dates and no note. 2023 is the draft's date.
- The same report says "Mott MacDonald Restricted" and "should not be shown to other parties without consent" (lines 30-45). That is not recorded anywhere I found.

### 5. Lead REF-00037 retired as a duplicate of REF-01239; it is a different work with a wrong DOI cell (MEDIUM)

- **Claim (brief B):** two old leads were retired "because they carried the DOI of REF-01239".
- **Artefact:** `source_locators` row REF-00037: title "Inclusive Housing Design Guide. RIBA/Habinteg/CAE. DOI:10.4324/9781003564164", authors "Runnalls, J. & Walker, M.", year 2024, tier claimed Co-2, used in two BPCs. Its `doi` cell holds 10.1371/journal.pone.0269657.
- **Why it breaks:** the row's own title carries its true DOI. The retirement removed a lead for another work to get `add-source` past its refusal (GAP-1102). The wrong DOI is still in the cell, and the row cannot say why it was retired (GAP-1117 admits this).
- **Wider pattern:** the legacy DOI column is misaligned across several rows. 10.4324/9781003564164 sits on REF-00054, REF-00063 and REF-00148, whose titles are about reverberation, hydrotherapy and dementia. A DOI match on these rows is therefore not evidence of identity.
- **Not lost entirely:** the guide still has live leads at REF-00265 and REF-00420.
- REF-VERIFIED-003 has no title or author, so its retirement cannot be judged either way.
- **Command:** `select ref_id,status,doi,title from source_locators where doi like '%9781003564164%' or title like '%Inclusive Housing Design%'`

### 6. GAP-1098 says more than the saved lists show (LOW)

- **Claim:** "No work by an organisation of disabled people on reach and controls, and none by a professional body of occupational therapists, was listed… The same holds for thresholds and level entrances (searches 627 and 630)."
- **Against it:**
  - The notes of searches 625 and 630 both record "a document on home assessment on the site of the Canadian association of occupational therapists", and 630 records the American guideline page. A professional body's work was listed, twice, and the Canadian document is not staged as a candidate.
  - The list of 627 (`RL/f58cf5713b9b4e33.json`) holds a Scope report (`big-hack-super…`), `lewis-full-report-final.pdf` in the Leeds disability studies archive, and "Access in Southampton final report". The note says "Nothing was read". Who wrote the last two is not shown by the list, so "none by an organisation of disabled people" is not shown either.
- The gap's close ("thin, not proven absent") is right; the sentence before it is not.

### 7. Search 628's note carries a date the saved list does not hold (LOW)

- **Claim:** "the Cochrane review of 2023 on environmental interventions against falls".
- **Check:** `grep -c 2023 RL/e7234317725a9949.json` returns 0. The list gives a PubMed title and a bare `cochrane.org/CD013258` address; neither the year nor the link between the two is in it.
- Research-run step 3 says a note states only what the saved list or a fetched page shows.
- The dates I checked in the notes of 622 (2017, 2022), 629 (11Dec07) and 631 (2016, 2022) do stand in their lists.

### 8. All 74 "insufficient" relations of this run carry `to_kind = unnamed`, `stated = unnamed` (LOW, recurring)

- In 55 of them the `to_label` stands letter for letter in the quote. Examples: 866 "standard kerbs", 930 "the regulations" with quote "these regulations remain unsatisfactory".
- Research-run step 5 says `named` "when the label of what it falls short of stands in the quote".
- Run 20's critic raised the same point (finding 971) and run 20's QC rejected it: "the table has no kind for a thing that the source names without a figure". It was entered in issues.
- The schema does allow `to_kind` NULL with `stated = named`; runs 17 and 20 wrote that shape.
- A judged cell with one value in 74 of 74 rows tells the reader nothing. I report it as standing, not as new.

### 9. Row 4155: `measurement_paradigm = field_observation` on a figure now typed as the rule's (LOW)

- D2 set `root_type = committee_assertion`, `root_ref_id = REF-00987`, on the ground that "the figure is the rule's".
- The paradigm cell still says the 457 mm was observed in the field. It was not (finding 1).
- Row 218, repaired in the same step, carries `stated_unmeasured`.

### 10. Relation 901 hangs from a withdrawn row (LOW)

- Row 7434 was retired at 06:57 ("its relation named and quoted the potholes of the neighbouring row… Written anew").
- Relation 901 from 7434 is still in `extraction_relations`, with the wrong quote that caused the withdrawal.
- Same class as run 20's rejected finding 973 (no verb withdraws a relation). Any reader of the table that does not join on `retired_at` sees it.

### 11. D2 is partial inside one source (LOW, within the plan's stated scope)

- REF-01139 rows 1102, 1116, 1128, 1141, 1143, 1179, 1205 and 1382 carry the same "(C)" mark, the same `echo_of` and the same glossary ground, and remain `untraced`.
- 1116 is the push-side half of 1115's own sentence, on the same parameter 30.
- PLAN.md line 1266 scopes this run to five rows "first", so this is not a breach. But the same ground now yields two different origin types within one sheet.

## What held

- **D1.** The advisory sentence states the direction: "To accommodate the widest range of users, provide ramps with the least possible running slope…" (`retrieval-log/session_2026-10-30-rest-landing-parameter/a2f0dc7adef43a4a.html`). The same sentence names people "for whom distance presents a greater barrier than steps, e.g., people with heart disease or limited stamina", and the rationale records that. It asks for stairs beside the ramp, not for a steeper ramp, so it does not state the opposite.
- **D2, is each named work a rule.**
  - 218: the report says the 5 lbf "could be retained… This limit was based on the limitations of door closer technology" (line 5651).
  - 1108, 1109, 1115: the glossary reads "Exigences tirées du Code de construction du Québec, entré en vigueur le 7 novembre 2000" (`retrieval-log/session_2026-12-24-research-run-4-can-fr/ecf9d5598a07a766-full-text.txt`, line 139).
  - 4155: "clearance required in recessed doors". Its setting was changed after the first reading and read again (`read_D2_out.json`).
- **D3.** Recomputed independently over 47 report files of runs 17 to 20.
  - All 914 marked rows are live statements on provisions and are now verified.
  - Each has at least one report with `ok: true` whose packet equals the row in every read cell, quote and subject. For each, at least one such packet also has today's groups and English.
  - Each row's cited report path exists.
  - 31 rows were faulted on an equal packet by an earlier report. All 31 faults were about groups, and each has a later clean reading.
  - The one same-round case, 5905, is again_1 faulted then again_3 clean.
  - No report faults a marked row as it stands.
  - The three left rows (6760, 6917, 7368) are still preliminary.
  - The migration touched only `extraction_status`, `notes`, `updated_at` and `updated_by_session` on those rows.
- **Run 21 rows against their readings.** Every one of the 114 live rows of this run, and the five D2 rows, has a clean reading whose packet equals the row as it stands, including groups, English, paradigm, device and harm. One row (7441) has no group, which is permitted.
- **Bylines.** REF-01239's eight authors, order, DOI, volume 17, issue 6 and year match both the PMC XML text and the Crossref payload (`RL/8d879b4cd6f66fbc.json`). REF-01238's three authors and title match the page. No co-author was invented or deleted in these two.
- **Who was studied.**
  - REF-01237: recounted from Table 3-1 and participant 10 (lines 1153-1270): six with low or no sight, four with hearing loss, four wheelchair users, ages 18-29 to 75-85, "ten participants… of which five… joined the site visits" (line 2946).
  - REF-01239: "34 papers", "between 7 and 128 participants (Total: 756…)" (lines 61-62).
  - REF-01238: a dummy, graded PROXY.
  - Not checked: "ten of the studies people without a disability", and "three are described as users of a cane".
- **Searches 622 to 635.** `results_found` equals the number of results in each saved file, 14 of 14. None is logged as an absence.
- **Candidates.** 846 ("twenty-six locations") and 852 (title) stand in the payloads. I could not find "0, 3 and 6 degrees, 25 wheelchair users" by grep in the review text; the same words are in the settings of rows 7402 and 7403, which a second reader passed. Not confirmed by me.
- **Admission order.** Each of the three sources was admitted through its older candidate's own search (114 on exec 76, 658 on exec 516, 661 on exec 518), not through a search fired after it was found.
- **Aliases.** Nine types read against their terms' names. None is plainly wrong. "standard kerbs" as BROADER of "kerb or raised edge height" names the object, not a wider quantity; arguable. "crossfall" duplicates a form TERM-117 already holds (form 3022).
- **CONF-0003.** The added sentence cites rows 7369, 7371, 7382, 7383, 7404 and 7405, and says the study recommends no height. I did not open those six rows one by one.
- **Section C, run 20's repairs: each holds.**
  - `data_20261226055600`: all nine cells in `spot-repairs.jsonl` read back from the database equal to their "after" value. The six expectations stand in run 20's `commands.jsonl` at 05:19:57-58Z, before the six WebSearch calls at 05:20:03-05Z, by seconds. Row 7366 is withdrawn with its reason. Relations 848 and 858 are as the QC report says.
  - `data_20261226055602`: updates only `adversarial_findings` and `adversarial_passes`.
  - `data_20261226060747`: one gap and one occurrence.
  - Not rechecked: the 25 new and 24 retired group links of 055600, beyond what D3 implies for the rows since marked.
- **Hand fixes.** `D/spot-repairs.jsonl` does not exist. The second migration holds two bare `UPDATE source_locators SET status = 'RETIRED'` (lines 26-27), which went through `update-locator` per GAP-1103 and GAP-1117.

## Not reached

- `[NULL: D/reader-faults.md, the five "missing" statements not made rows — read the file, did not test each against the PDF text]`
- `[NULL: source_clauses (82), translations and their reviews, topic-link relevance notes beyond reading them, the nine SW gaps' texts — not examined]`
- `[NULL: figures the kerbs report states that no row holds — only the conference paper was sampled (finding 2); the kerbs report and the review were not sampled for missing figures]`

```json adversarial-findings
[
  {"lens": "L4-tier", "subject_table": "extraction_relations", "subject_key": "865",
   "claim_attacked": "row 4177, a study's test, confirms the rule's 457 mm of row 4155, so parameter 30 keeps the full mark under OD-180",
   "method": "read the report's sentence, its door table and its results on closing: 457 mm was not tested (800, 406, 508 mm were), the compared doors 1 and 2 are not the recessed door and differ in width, and the result is a null result on one of six tasks; the edge rests on the authors' inference, not on a test of the figure",
   "artefact": "retrieval-log/session_2026-11-06-pipeline-batch-2/e664fb2f8174f4f8-full-text.txt lines 5688-5694, 880-920, 4217-4220", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "7410",
   "claim_attacked": "the finding that vibration grows with speed and obstacle height is REF-01238's own measurement (root_type measurement_primary, root_ref_id REF-01238, echo_of empty)",
   "method": "read the sentence and reference 7 in the logged page text: the paper credits the statement to its previous study (Pajon and others 2021) and analyses each height separately; only the setting was corrected after the reader's fault",
   "artefact": "retrieval-log/session_2026-12-26-research-run-21-reach-and-thresholds/40542c38b95ae13e-full-text.txt lines 68 and 221", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "evidence_source_authors", "subject_key": "REF-01237",
   "claim_attacked": "the byline of REF-01237 is Mott MacDonald alone",
   "method": "diffed the stored author rows against the logged full text, which says twice that the study was conducted by Mott MacDonald and Edinburgh Napier University's Transport Research Institute",
   "artefact": "retrieval-log/session_2026-12-26-research-run-21-reach-and-thresholds/924c178b7449b10f-full-text.txt lines 551-553, 633-634", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "evidence_sources", "subject_key": "REF-01237",
   "claim_attacked": "REF-01237 was published in 2023, with no note on the year",
   "method": "read the revision record of the logged text (final issue 19/12/2024, draft 14/11/2023, cover November 2023) and the OpenAlex list this run saved (publication_year 2025); pub_year_note is empty",
   "artefact": "retrieval-log/session_2026-12-26-research-run-21-reach-and-thresholds/924c178b7449b10f-full-text.txt lines 60-73; and fc996578ffb8e6f5.json", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L1-existence", "subject_table": "source_locators", "subject_key": "REF-00037",
   "claim_attacked": "lead REF-00037 was a duplicate lead of REF-01239 and is rightly retired",
   "method": "read the retired row: its title, authors and year name the Inclusive Housing Design Guide with its own DOI in the title; only the doi cell held the PLOS ONE DOI, and the same legacy column is misaligned on REF-00054, REF-00063 and REF-00148",
   "artefact": "scripts/migrations/data_20261226070027_2026-12-26-research-run-21-reach-and-thresholds.sql lines 26-27", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L6-contrary", "subject_table": "gaps", "subject_key": "GAP-1098",
   "claim_attacked": "no work by an organisation of disabled people and none by a professional body of occupational therapists was listed by searches 622, 625, 627 and 630",
   "method": "compared the gap's sentence with the notes of searches 625 and 630 (a Canadian association document listed twice, the American guideline page) and with the saved list of 627 (a Scope report, a report in the Leeds disability studies archive, a Southampton access report, none read)",
   "artefact": "retrieval-log/session_2026-12-26-research-run-21-reach-and-thresholds/f58cf5713b9b4e33.json", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "search_executions", "subject_key": "628",
   "claim_attacked": "the note of search 628 says only what the saved result list shows",
   "method": "searched the saved list for the year the note gives to the Cochrane review: the string 2023 does not occur in the file",
   "artefact": "retrieval-log/session_2026-12-26-research-run-21-reach-and-thresholds/e7234317725a9949.json", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "extraction_relations", "subject_key": "866-939",
   "claim_attacked": "the stated cell of each falls-short relation was judged for its sentence",
   "method": "tested each of the 74 relations for its to_label standing letter for letter in its quote: 55 do, and all 74 carry stated unnamed and to_kind unnamed; the same point was raised on run 20 (finding 971) and rejected by its quality control",
   "artefact": "scripts/migrations/data_20261226070027_2026-12-26-research-run-21-reach-and-thresholds.sql", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "4155",
   "claim_attacked": "row 4155's cells agree with its new origin as the rule's figure",
   "method": "read the row after the origin repair: root_type committee_assertion with measurement_paradigm field_observation, though 457 mm was observed nowhere; row 218 of the same step carries stated_unmeasured",
   "artefact": "scripts/migrations/data_20261226064343_2026-12-26-research-run-21-reach-and-thresholds.sql", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S3-containment", "subject_table": "extraction_relations", "subject_key": "901",
   "claim_attacked": "the withdrawal of row 7434 took its faulty relation with it",
   "method": "joined this run's relations to their rows' retired_at: relation 901 still hangs from the withdrawn row 7434 with the quote that caused the withdrawal",
   "artefact": "scripts/migrations/data_20261226070027_2026-12-26-research-run-21-reach-and-thresholds.sql", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S3-containment", "subject_table": "source_value_extractions", "subject_key": "data_20261226064343",
   "claim_attacked": "the data steps D1 to D3 changed only what they name",
   "method": "parsed the migration: 919 statement rows updated, 914 of them the D3 set with only extraction_status, notes and the update stamps touched, the other five the D2 rows; other tables touched are base_parameters, one relation insert and one lens link replaced on row 18",
   "artefact": "scripts/migrations/data_20261226064343_2026-12-26-research-run-21-reach-and-thresholds.sql", "verdict": "SURVIVED"},
  {"lens": "S4-sequence", "subject_table": "source_value_extractions", "subject_key": "D3 set and run 21 rows",
   "claim_attacked": "every row marked verified was read as it stands by a report that found it right, and none is faulted as it stands",
   "method": "recomputed independently over 47 report files of runs 17 to 20 and the seven of run 21: every one of the 914 D3 rows and of the 119 run 21 and D2 rows has an ok report whose packet equals the row in read cells, quote, groups and English; the 31 D3 rows faulted on an equal packet each have a later clean reading; the three left rows are still preliminary; each source was admitted through its older candidate's own search",
   "artefact": "scratchpad/session_2026-12-26-research-run-21-reach-and-thresholds/work/d3_ids.json and the *_out.json reports beside it", "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "base_parameters", "subject_key": "3",
   "claim_attacked": "Advisory 405.2 of REF-00987 states the direction of ramp slope, and rows 218, 1108, 1109, 1115 and 4155 each name a rule",
   "method": "read the advisory sentence, the report's sentences on the 5 lbf limit and the recessed-door clearance, and the French glossary of the (C) mark in the logged payloads",
   "artefact": "retrieval-log/session_2026-10-30-rest-landing-parameter/a2f0dc7adef43a4a.html and retrieval-log/session_2026-12-24-research-run-4-can-fr/ecf9d5598a07a766-full-text.txt line 139", "verdict": "SURVIVED"},
  {"lens": "L5-population", "subject_table": "evidence_population_match", "subject_key": "REF-01237, REF-01238, REF-01239",
   "claim_attacked": "the five grades say who was studied",
   "method": "recounted Table 3-1 and participant 10 of the kerbs report (six low or no sight, four hearing, four wheelchair users, ten interviewed, five on site), checked 34 papers and 756 participants (7 to 128) in the review and the dummy in the conference paper; the count of studies with non-disabled people was not checked",
   "artefact": "retrieval-log/session_2026-12-26-research-run-21-reach-and-thresholds/924c178b7449b10f-full-text.txt lines 1153-1270, 2946", "verdict": "SURVIVED"},
  {"lens": "L7-recognition", "subject_table": "base_parameters", "subject_key": "3",
   "claim_attacked": "lower slope is better is a direction the people served would recognise, with no group served by the other side",
   "method": "read the whole advisory sentence for a group named against it: it names people with heart disease or limited stamina, for whom distance is the greater barrier, and asks for stairs beside the ramp, not a steeper ramp; the stored rationale records this",
   "artefact": "retrieval-log/session_2026-10-30-rest-landing-parameter/a2f0dc7adef43a4a.html", "verdict": "SURVIVED"},
  {"lens": "L8-query-shape", "subject_table": "search_executions", "subject_key": "622-635",
   "claim_attacked": "the fourteen searches are logged with their true result counts and none claims an absence its shape could not support",
   "method": "counted the results in each saved list against results_found (equal in all fourteen) and read absence_class (empty on all); the ten topic searches are one English wording each and are filed as thin, not absent",
   "artefact": "retrieval-log/session_2026-12-26-research-run-21-reach-and-thresholds/effabd76ec325199.json and the thirteen other saved lists", "verdict": "SURVIVED"},
  {"lens": "S1-harm-reached-row", "subject_table": "source_value_extractions", "subject_key": "run 21 harm rows",
   "claim_attacked": "each finding of something inadequate carries the harm mark and its relation",
   "method": "joined this run's insufficient relations to their rows: all 73 live rows carry harm_finding 1, and no harm row of the run lacks a relation; whether each harm finding also reached CONF-0003 or a gap was not traced row by row",
   "artefact": "scripts/migrations/data_20261226070027_2026-12-26-research-run-21-reach-and-thresholds.sql", "verdict": "SURVIVED"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "evidence_population_match", "subject_key": "session_2026-12-26-resea-REF-01237-DEAF",
   "claim_attacked": "the mismatch note that hearing raised no great trouble with kerbs is what the report says",
   "method": "searched the logged text: 'It was observed that hearing impaired users did not face substantial challenges' (line 3126); the note of REF-01238 on clinical meaning was located in the conclusion but not read to its end",
   "artefact": "retrieval-log/session_2026-12-26-research-run-21-reach-and-thresholds/924c178b7449b10f-full-text.txt line 3126", "verdict": "SURVIVED"},
  {"lens": "L3-independence", "subject_table": null, "subject_key": null,
   "claim_attacked": "no finding of the review REF-01239 is also counted through one of its primary studies held as a source",
   "method": "Not reached in full: I saw that the cross-slope study behind rows 7402 and 7403 is only a pending candidate (852) and that REF-00986 cites the review, but did not compare the review's 34 studies against the held sources.",
   "artefact": null, "verdict": "NOT-ATTACKED"}
]
```