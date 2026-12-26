# The critic's report on research run 20, as handed back

CRITIC REPORT, research run 20 (session_2026-12-26-research-run-20-gbr-en), attacked at HEAD e21b397d. Read-only; no web search was made, so no expectation was written. I had about ten minutes: the coverage limits are stated in the NULL lines and the NOT-ATTACKED rows, and they are large.

All DB commands below open `sqlite3.connect('file:data/guidebook.db?mode=ro', uri=True)`.

---

## Findings, worst first

### 1. HIGH. Six searches hold the literal word `None` as their prior expectation at HEAD; the repair is not in the commit
- Artefact: `search_executions` exec_id 616 to 621, column `prior_expectation`.
- Claim: each search carries the expectation written before it ran.
- Failure: all six cells hold the four-letter string `'None'`. A populated-cell gate passes it. These six are the only `'None'` rows in the table.
- The author found this after the commit: `/home/user/guidebook/scratchpad/session_2026-12-26-research-run-20-gbr-en/spot-repairs.jsonl` (written 05:42, untracked, `??` in `git status`) logs six UPDATEs. Neither the log nor the repaired cells are in HEAD. `data/guidebook.db` shows no diff against HEAD, so the canonical DB still holds `'None'`.
- What held: the priors are real and were typed before the searches. `commands.jsonl` carries `--prior-expectation 'Inclusion London, Disability Rights UK or Transport for All on Part M …'` at 05:19:57Z; the result list was retrieved at 05:20:03Z (`retrieval-log/session_2026-12-26-research-run-20-gbr-en/manifest.jsonl`). I checked the timing for search 616 only.
- Command: `select exec_id, prior_expectation from search_executions where exec_id between 616 and 621`; `git status --short scratchpad/session_2026-12-26-research-run-20-gbr-en/`.

### 2. HIGH. Parameter 70 (stair tread depth, TERM-206) is set `higher_is_better` on a source that caps the same quantity
- Artefact: `base_parameters` parameter_id 70, `accessibility_direction`, `direction_ref_id` REF-01018.
- Claim: a larger going is better, on 1.1.3.5 (g) and (l) and 1.3.4.3 (i).
- Source, 1.1.3.5 (l), PDF p. 43: "The going of each step should be between 300 mm and 450 mm." The run's own row 6706 records it as `300 to 450`, comparator `between`.
- Failure: the source that warrants the direction gives an upper limit. The rationale cell mentions the 450 mm and sets the direction anyway. The engine takes the most accommodating value by direction, so on this setting it prefers a going the directing source excludes. The vocabulary (`higher_is_better`, `lower_is_better`, `contested`) has no bounded value, and the row says nothing of that limit.
- The quoted sentences themselves are in the text ("A greater going allows…", "A larger going helps avoid accidents…"). The fault is the direction drawn from them.
- Command: `select accessibility_direction, direction_rationale from base_parameters where parameter_id=70`; `select claimed_value, comparator from source_value_extractions where extraction_id=6706`.

### 3. MEDIUM. The saved text of the source is committed with labels its own note calls wrong, and Diagram 19 has labels left out
- Artefact: `retrieval-log/session_2026-12-26-research-run-20-gbr-en/e6042db0542ad404-page-text.txt`, line 2648 (Diagram 19) and line 2565 (Diagram 16).
- Line 2648 reads "Vertical grab rail 800 mm to 1400 mm". The page picture (`pages/p102.png`, printed p. 95) shows 800 mm at the lower end of the rail; 1050 mm and 1400 mm belong to the clothes hooks.
- Line 2565 still reads "Shelf 800 -1000 mm". I did not view the Diagram 16 page; this rests on the source_scans note.
- The `source_scans` note admits both and says no row rests on them. That part holds: rows 6963 and 7328 are withdrawn, and live row 7269 carries 800 mm as "lower end of the upright rail".
- The failure is the artefact. This file is what quote verification runs against (the alias notes say "quote verified in … page-text.txt"). A later row quoting "800 mm to 1400 mm" verifies green against a figure the drawing does not show.
- Not admitted anywhere: on the same picture, plan (b) shows "600 mm" for the rail, "2 No. clothes hook set at 1050 mm and 1400 mm above floor level" and "Horizontal pull rail" on the door. Plan (c) shows "200 mm", "Horizontal pull rail" and the hooks again. The saved labels for (b) and (c) carry none of these.
- Command: `sed -n '2647,2650p'` on the text file, beside `/tmp/claude-0/s/270341089238/scratchpad/pages/p102.png`.

### 4. MEDIUM. Relation 848 copies a figure the run holds as a row, under the wrong kind
- Artefact: `extraction_relations` relation_id 848 (from 6884).
- Stored: `to_label='the turning space of 1800 mm x 1800 mm'`, `to_kind='own_sample'`, `stated='inferred'`, `to_extraction_id` NULL.
- Source, 1.4.3, PDF p. 85: "This space provision will be adequate for many wheelchairs, however some powered wheelchairs and scooters may require larger turning spaces."
- Failure, three parts:
  - Row 6883 (same clause, parameter 5, 1800 mm) is the referent, and the edge re-types it as prose instead of pointing (rule 5).
  - `own_sample` is defined in the table's DDL as "the source's own baseline measurement of its own subjects or stock". A guidance figure is not a sample.
  - `inferred` means the source names no referent. "This space provision" names the one stated in the sentence before.
- Relation 858 ("the standard seat height", `own_sample`, `named`) has the same kind fault: no sample, and the source names no height.
- Command: `select * from extraction_relations where relation_id in (848,858)`; `select extraction_id, claimed_value, source_section from source_value_extractions where extraction_id=6883`.

### 5. MEDIUM. 36 relations are typed `unnamed`/`unnamed` while their own label and quote name the thing
- Artefact: `extraction_relations` 827 to 847, 849 to 857, 859 to 864.
- Examples: 841 quote "revolving doors are not considered accessible"; 829 "bollards"; 849 "A changing places toilet is not suitable for Bariatric use"; 861 "drainage gratings".
- The DDL defines `stated='unnamed'` as the source gesturing at a referent "without naming which one". Here the source names it outright.
- All 36 are `insufficient`, which the DDL defines as "the referent's value is NOT ENOUGH". Most of these are hazards with no value at all (bollards, dished channels, glare).
- This follows a standing habit: 358 earlier rows have the same shape. That makes it a wider fault, not a clean one.
- Command: `select relation,to_kind,stated,count(*) from extraction_relations group by 1,2,3`.

### 6. MEDIUM. GAP-1081 gives a false reason for its own caution, and rests on addresses alone
- Artefact: `gaps` GAP-1081, description.
- Claim: "no organisation was searched for by its own name."
- Failure: search 617's query is "… UK disabled-led research Aspire Habinteg". Two organisations were searched by name; the result list held neither.
- Second failure: the six result lists are addresses only (616 is 3,601 bytes for 18 results). "No report by an organisation of disabled people … was listed" was judged from addresses. Candidate 823, `lewis-full-report-final.pdf` in the Leeds disability studies archive, is noted "the list gives no subject", so it cannot be counted as not such a report.
- Command: `select query_text from search_executions where exec_id=617`; read `retrieval-log/session_2026-12-26-research-run-20-gbr-en/d11a2923011a4ddf.json`.

### 7. LOW. Relation 831 hangs on a withdrawn row
- Artefact: `extraction_relations` 831, from extraction 6677 (withdrawn 05:36, "Written anew").
- The withdrawal reason says the relation itself was the fault, and the relation stands unwithdrawn.
- This is the shape run 19's finding 953 was rejected for. One of this run's own 38 relations is in that state; 59 relations in all hang on withdrawn rows.
- Command: `select r.relation_id from extraction_relations r join source_value_extractions e on e.extraction_id=r.from_extraction_id where e.retired_at is not null and r.created_by_session='session_2026-12-26-research-run-20-gbr-en'`.

### 8. LOW. Tier guesses on staged candidates
- Candidate 822, a motion of Unison's disabled members' conference, has `tier_guess=2`. Tier 2 is synthesis; a conference motion is not.
- Candidates 827 and 828, Royal College of Occupational Therapists documents, have `tier_guess=5`. The tier system names such bodies Co-2, which an integer cell cannot hold.
- All sixteen are unread and pending, so nothing rests on these yet.

### 9. LOW. An adjudicated term has no alias row
- 13 adjudications are NAMES-EXISTING; 12 aliases were written.
- Observation 1431, "tip- up seat" to TERM-254 (fold-down shower seat), has none. TERM-254 holds three aliases, none English, so "tip-up seat" does not find the term.

---

## Attacked and held

- **Direction of parameter 8 (LRV contrast).** Text line 3270: "The larger the difference between the LRV of each surface the greater the visual contrast is and the easier it is for someone with a low visual contrast sensitivity to perceive the difference." Checked against the saved text, not the page picture.
- **GAP-1079, lift buttons.** Clause 1.3.4.2 (l) says "not more than 1100 mm above the landing"; Diagram 13 on `pages/p080.png` shows 900 mm and 1200 mm for landing call buttons. The gap is true. The BS 6400 / BS 6440 footnotes also hold on text lines 931, 1123, 3569, 3686. Its other claims were not checked.
- **GAP-1082.** The transitional text (lines 181 to 184) says the 2010 document "ceases to have effect from that date"; REF-01015 has `superseded_by_ref_id` NULL. True as written.
- **Quotes against the saved text.** Every live REF-01018 row's `claim_text` is in the text after whitespace folding, on its cited page or the next, bar the eight older Table 2 rows (126, 127, 132 to 134, 229 to 231). Those carry the old saved text's wording; the new text has a `|` in the header line. The figures agree.
- **Numbers in quotes.** Every digit of every numerical `claimed_value` is in its quote; the three misses are thousands commas (6780, 6781, 7363).
- **Diagrams 8 and 13 by eye.** Labels in the saved text match `pages/p052.png` and `pages/p080.png`.
- **Search lists.** `results_found` equals the count of distinct addresses in each saved list (18, 10, 10, 15, 18, 17); every query is in its artefact; all sixteen candidate locators are in the list of the search they name.
- **Alias types.** The twelve are defensible against the term definitions. I looked for better homes: TERM-364 (wheelchair spaces) against alias 3570, and TERM-180 / TERM-440 against alias 3569. Neither is plainly better, since 3570 is a floor measure and 3569 names the rail itself.
- **Settings of the nine older rows.** The 1:20 preference and the 2 m / 5 m / 10 m conditions match clause 1.1.3.4 and the note to Table 2 ("it is acceptable to interpolate"). "Inside or outside" rests on 1.3.4.4, which I did not open.
- **Rows changed after the second reading.** The four parameter rows corrected after it (6791, 6992, 7104, 7290) are left `preliminary`, not marked verified. Only those four were checked.

## Run 19's repairs

- **`data_20261226045931` holds, on what I checked.**
  - All nine hand fixes in run 19's `spot-repairs.jsonl` read back from the live DB exactly as logged (0 of 9 differ).
  - Finding 943: row 6007's setting now carries the exception (not holiday homes with one home, nor detached one-storey homes up to 30 m2).
  - Finding 949: REF-01235's `grey_reason` and all three `study_population` cells now say the writer gives no name.
  - Not checked: the 90 new lens links, the 65 extraction updates beyond the samples, the four new translations against the Norwegian, and the currency note on REF-01233 against its payload.
- **`data_20261226045933` holds mechanically.** It closes pass 45 and sets twelve dispositions; every SUSTAINED finding of pass 45 has one, and 950 stays withheld for the owner.
  - One reservation: finding 953 was REJECTED on the ground that relations on withdrawn rows are not shown. Finding 7 above shows the state recurring in the very next run.
- **`qc-report.md` of run 19 was not read.**

## NULL lines

- [NULL: bibliographic fields of REF-01018 — title page not re-read; no author, title or year cell was written by this run (source row last updated 2026-12-15)]
- [NULL: `extraction_lens_links`, 2,349 rows — not examined]
- [NULL: `source_clauses`, 159 rows — not examined]
- [NULL: second readers' reports `*_out.json` — not read; `reader-faults.md` read, its claims not traced]
- [NULL: OCR of lettered lists against page pictures — not sampled; three pictures viewed, all diagrams (p052, p080, p102)]
- [NULL: what the source says that no row or gap holds — not sampled, beyond the Diagram 19 labels in finding 3]
- [NULL: GAP-1078 and GAP-1080 — read, not checked against the source]

```json adversarial-findings
[
  {"lens": "L8-query-shape", "subject_table": "search_executions", "subject_key": "616-621",
   "claim_attacked": "each of the six searches carries the expectation written before it ran",
   "method": "read prior_expectation of the six rows at HEAD and compared with the uncommitted spot-repairs.jsonl and the timestamps in commands.jsonl and the manifest",
   "artefact": "retrieval-log/session_2026-12-26-research-run-20-gbr-en/manifest.jsonl", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L7-recognition", "subject_table": "base_parameters", "subject_key": "70",
   "claim_attacked": "a larger stair going is better for disabled people without limit, on the words of REF-01018",
   "method": "read the direction and its rationale against clause 1.1.3.5 (l) and the run's own row 6706, which caps the going at 450 mm",
   "artefact": "retrieval-log/session_2026-12-26-research-run-20-gbr-en/e6042db0542ad404-page-text.txt lines 1195-1198", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L2-fidelity", "subject_table": "source_scans", "subject_key": "REF-01018",
   "claim_attacked": "the saved text of the source is faithful to the PDF, the labels of the drawings included",
   "method": "compared the saved labels of Diagram 19 with the page picture p102; the 800 to 1400 mm rail is wrong and stays in the committed text, and labels of plans b and c are left out",
   "artefact": "retrieval-log/session_2026-12-26-research-run-20-gbr-en/e6042db0542ad404-page-text.txt lines 2647-2650", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L3-independence", "subject_table": "extraction_relations", "subject_key": "848",
   "claim_attacked": "relation 848 names its referent in the right kind and does not restate a figure the run holds as a row",
   "method": "read to_label, to_kind and stated against the table's own definitions and against row 6883 of the same clause; relation 858 has the same kind fault",
   "artefact": "scripts/migrations/data_20261226054120_2026-12-26-research-run-20-gbr-en.sql", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "extraction_relations", "subject_key": "827-847, 849-857, 859-864",
   "claim_attacked": "the stated and to_kind of the 36 relations typed unnamed say how the source names the referent",
   "method": "read each quote and label against the definition of unnamed in the table's DDL; the source names the thing in each, and most have no value that could be insufficient",
   "artefact": "scripts/migrations/data_20261226054120_2026-12-26-research-run-20-gbr-en.sql", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L6-contrary", "subject_table": "gaps", "subject_key": "GAP-1081",
   "claim_attacked": "no report by an organisation of disabled people was listed, and no organisation was searched for by its own name",
   "method": "read the queries of searches 616 and 617 and the two saved result lists; 617 names Aspire and Habinteg, and the lists are addresses only, one of unknown subject",
   "artefact": "retrieval-log/session_2026-12-26-research-run-20-gbr-en/d11a2923011a4ddf.json and f70b13adb136bf92.json", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S3-containment", "subject_table": "extraction_relations", "subject_key": "831",
   "claim_attacked": "a row withdrawn for a wrong relation took the relation with it",
   "method": "joined this run's relations to withdrawn extractions; relation 831 stands on row 6677, withdrawn because the relation was wrong",
   "artefact": "scripts/migrations/data_20261226054120_2026-12-26-research-run-20-gbr-en.sql", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L4-tier", "subject_table": "search_candidates", "subject_key": "822",
   "claim_attacked": "the tier guesses of the sixteen staged candidates fit what each is",
   "method": "read tier_guess against title and note; a union conference motion is guessed tier 2 (synthesis), and two documents of the occupational therapists' college tier 5",
   "artefact": "retrieval-log/session_2026-12-26-research-run-20-gbr-en/d11a2923011a4ddf.json", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L1-existence", "subject_table": "term_aliases", "subject_key": "TERM-254",
   "claim_attacked": "every surface form adjudicated as naming an existing term has an alias row",
   "method": "counted 13 NAMES-EXISTING adjudications against 12 aliases; observation 1431 (tip-up seat) has none and TERM-254 holds no English alias",
   "artefact": "scripts/migrations/data_20261226054120_2026-12-26-research-run-20-gbr-en.sql", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "REF-01018, live rows of this run",
   "claim_attacked": "every claim_text is the source's own words on the cited page and every numerical value stands in its quote",
   "method": "matched each live quote against the saved text by page after folding whitespace, and each digit of each numerical value against its quote; only the eight older Table 2 rows differ, by a header mark, and three values by a thousands comma",
   "artefact": "retrieval-log/session_2026-12-26-research-run-20-gbr-en/e6042db0542ad404-page-text.txt", "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "gaps", "subject_key": "GAP-1079",
   "claim_attacked": "the Irish guidance gives 1100 mm for landing call buttons in its text and 1200 mm in Diagram 13, and writes BS 6400 for BS 6440 in four footnotes",
   "method": "read clause 1.3.4.2 (l) and the footnotes in the saved text and Diagram 13 on the page picture p080",
   "artefact": "retrieval-log/session_2026-12-26-research-run-20-gbr-en/e6042db0542ad404-page-text.txt lines 2061-2062, 2105, 931, 1123, 3569, 3686", "verdict": "SURVIVED"},
  {"lens": "L7-recognition", "subject_table": "base_parameters", "subject_key": "8",
   "claim_attacked": "a larger difference in light reflectance is better for people with low contrast sensitivity, on the words of REF-01018",
   "method": "read section 1.6.2 in the saved text against the direction and its rationale",
   "artefact": "retrieval-log/session_2026-12-26-research-run-20-gbr-en/e6042db0542ad404-page-text.txt lines 3269-3272", "verdict": "SURVIVED"},
  {"lens": "L1-existence", "subject_table": "search_candidates", "subject_key": "819-834",
   "claim_attacked": "each staged candidate's locator stands in the saved result list of the search it names, and results_found is the length of that list",
   "method": "searched each locator in its search's artefact and counted distinct addresses per list against results_found",
   "artefact": "retrieval-log/session_2026-12-26-research-run-20-gbr-en/d11a2923011a4ddf.json and the other five lists", "verdict": "SURVIVED"},
  {"lens": "S3-containment", "subject_table": "terms", "subject_key": "run 19 spot repairs, 9 cells",
   "claim_attacked": "run 19's hand repairs stand in the database as logged, and its second migration disposes every sustained finding of pass 45",
   "method": "read back each of the nine logged cells and listed the dispositions of findings 943 to 966",
   "artefact": "scratchpad/session_2026-12-26-research-run-19-reading/spot-repairs.jsonl", "verdict": "SURVIVED"},
  {"lens": "S4-sequence", "subject_table": "source_value_extractions", "subject_key": "6791, 6992, 7104, 7290",
   "claim_attacked": "a row changed after it was read is not held as verified unless read again as it stands",
   "method": "listed this run's live parameter rows by status; the four corrected after the second round are left preliminary. Only these four were checked; the verified rows' change history was not traced.",
   "artefact": "scripts/migrations/data_20261226054120_2026-12-26-research-run-20-gbr-en.sql", "verdict": "SURVIVED"},
  {"lens": "L5-population", "subject_table": "extraction_lens_links", "subject_key": null,
   "claim_attacked": "each of the 2349 group links of this run rests on words that concern the group",
   "method": "Not reached in the time given; no lens link of this run was opened.",
   "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "S1-harm-reached-row", "subject_table": "source_value_extractions", "subject_key": null,
   "claim_attacked": "every statement of failure or harm in the source carries the harm mark on its row",
   "method": "Not reached; I saw that rows 6884 and 7263 carry harm_finding 1 but did not sample the source for unmarked statements.",
   "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "evidence_population_match", "subject_key": null,
   "claim_attacked": "each mismatch note is true against the payload",
   "method": "Does not apply to this diff: the run wrote no evidence_population_match row, and the grades of older sources are out of scope by the brief.",
   "artefact": null, "verdict": "NOT-ATTACKED"}
]
```

Files relevant to this report:
- /home/user/guidebook/scratchpad/session_2026-12-26-research-run-20-gbr-en/work/critic_brief.md
- /home/user/guidebook/scratchpad/session_2026-12-26-research-run-20-gbr-en/spot-repairs.jsonl (untracked)
- /home/user/guidebook/retrieval-log/session_2026-12-26-research-run-20-gbr-en/e6042db0542ad404-page-text.txt
- /home/user/guidebook/scripts/migrations/data_20261226054120_2026-12-26-research-run-20-gbr-en.sql
- /home/user/guidebook/scripts/migrations/data_20261226045931_2026-12-26-research-run-19-reading.sql
- /home/user/guidebook/scripts/migrations/data_20261226045933_2026-12-26-research-run-19-reading.sql
- /home/user/guidebook/scratchpad/session_2026-12-26-research-run-19-reading/spot-repairs.jsonl
- /tmp/claude-0/s/270341089238/scratchpad/pages/p052.png, /tmp/claude-0/s/270341089238/scratchpad/pages/p080.png, /tmp/claude-0/s/270341089238/scratchpad/pages/p102.png
- /tmp/critic20/q.py (my only temporary script)
