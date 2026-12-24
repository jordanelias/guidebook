ADVERSARIAL PASS at HEAD 6be3397c: research run 6 (Norway) and the repairs of run 5. Read-only.

Every figure below was recomputed against `data/guidebook.db` (opened `mode=ro`), the committed retrieval artefacts, and the uncommitted PDFs in the working tree. One of those PDFs I matched to its manifest line by sha256.

Disclosure: I wrote no file in the repository. However, the harness hook `.claude/hooks/record-command.py` appended this pass's Bash commands to the tracked `scratchpad/session_2026-12-24-research-run-norway/commands.jsonl`, from line index 75 on, under the author session's id. `work/l.py` reads that file as its "ledger", so the author's log now holds the critic's commands.

Shorthand: `S6` = `session_2026-12-24-research-run-norway`; `S5` = `session_2026-12-24-research-run-5-topics-fr`; `RL6` = `retrieval-log/session_2026-12-24-research-run-norway`.

---

## SUBJECT 1: run 6 (Norway)

### 1. [HIGH, L3-independence] Four figures filed as the association's own repeat the national standard and the SINTEF sheet, and a document the run itself used says so

- **Artefact and rows:** `source_value_extractions` 1724 (0.85 m toilet projection), 1725 (0.48 to 0.50 m seat height), 1726 (0.8 m rail height), 1807 (0.6 m between rails, retired). Each has `root_type='committee_assertion'`, `root_ref_id='REF-01156'`, `echo_of` NULL. Parameter 87 (TERM-286) was minted from 1726.
- **Dependent rows:** relation 222 ("exceeds … the building rules"); CON-0028 ("REF-01156, which therefore asks for 0.85 m"); the slug note on `fold-down-grab-bar-specification`.
- **Claim:** these are Norges Handikapforbund's own measures.
- **Failure case:** the run retrieved `RL6/30e57a782f02843e.pdf` (the 2017 wheelchair user's hearing answer) and cited it to retire row 1807. On its page 6, in the attached tribunal ruling, it quotes two other documents:
  - NS 11001-1:2009: «setehøyden på vannklosettet skal være mellom 480 mm og 500 mm».
  - Byggforsk 879.201: «Armstøtter monteres med senteravstand på 0,6 m i en høyde over ferdig golv på 800 mm (± 20 mm). Støttene bør rekke fram til forkanten av klosettskålen, det vil si 850 mm … hengslet og kan slås opp mot veggen».
  - The letter's own page 1 says the standard, the Byggforsk sheet and this booklet give the same 80 cm and 60 cm.
- **The booklet says the same of itself**, and no row or observation carries either statement:
  - p. 3: «NHF sine krav bygger på teknisk forskrift og samsvarer i all hovedsak med Norsk standard» (0 extractions, 0 observations).
  - p. 8 lists «SINTEF Byggforsk Planleggingsblad 361.215 og 379.201».
- **Consequence:** a later convergence count would take booklet, NS 11001 and Byggforsk as separate voices for 0.8 / 0.85 / 0.48–0.50 / 0.6. This is the defect the run 5 QC repaired as finding 567, made again. It also bears on the OD-178 question as a fact, not as a tier argument.
- **Command:** `pdftotext -layout RL6/30e57a782f02843e.pdf - | sed -n 380,396p`; `sha256sum` of that file equals the manifest's `30e57a78…3374f`; `select extraction_id,root_type,root_ref_id,echo_of from source_value_extractions where extraction_id in (1724,1725,1726,1807)`.

### 2. [HIGH, S4-sequence / L2] The admission edge of REF-01156 names a search that cannot have surfaced it; no saved list holds the document

- **Artefact and rows:** `search_admissions` (462, REF-01156); `search_executions` 462 `findings_note` "This search led to the document"; candidate 505.
- **Failure case:**
  - `commands.jsonl` index 23, ts 11:52:45Z, already fetches `https://nhf.no/toalett-og-bad-detaljer-som-teller/`. Search 462 fired at 11:52:50Z (manifest line for `bcdff4b15df13a4a.json`).
  - No saved result list contains `nhf.no`: `grep -l 'nhf.no' RL6/*.json` returns nothing.
  - Candidate 505's `surfaced_quote` is a trekking-association URL, not the booklet.
  - Search 461's note says its list "Named a booklet of the association on toilets and bathrooms (Toalett og bad: detaljer som teller, nhf.no)". `4f35a6a899a79092.json` has 0 hits for "Toalett og bad", "detaljer som teller" and "toalett-og-bad".
  - The PDF URL was scraped from an nhf.no page fetched with plain `curl` to `/tmp/w` (indices 23, 32, 34), outside `retrieval_log`.
- **Consequence:** the discovery path of an admitted source rests on no artefact.
- **Command:** `python3 -c "import json;r=[json.loads(l) for l in open('scratchpad/session_2026-12-24-research-run-norway/commands.jsonl')];print(r[23]['ts'],r[23]['command'][-420:])"`.

### 3. [MEDIUM, L2] Search notes, candidates and gaps state content that the saved lists (title and URL only) do not show

The twelve artefacts hold `{"query","results":[{title,url}]}` and nothing else. Recomputed hits per artefact:

| Row | Claim | Artefact | Hits |
|---|---|---|---|
| GAP-827, candidate 522 | "new section 12-19 on turning space (1.5 m circle or 1.3 x 1.8 m)", "In November 2024 the building authority proposed…" | `2195c734a3bb0885.json` | `12-19` 0, `snuareal` 0, `1,3` 0; "Not read" |
| Search 469 note | "the 2014 letters … and the proposal of November 2024 itself" | `d18a6f23063c6414.json` | `2014` 0, `2024` 0 |
| Candidate 518 | "a map of twelve reviews … none of which asked what users want" | `658b7574efd74d48.json` | `tolv` 0; "Not read" |
| Candidate 526 | "residents … were mostly content" | `7977010e1ceaeb2f.json` | `fornøyd` 0, `tilfreds` 0; "Not read" |
| GAP-826, candidate 521, search 470 note | "design tools of Trondheim and Porsgrunn, edited by occupational therapists" | `c8c9737d71032ded.json`, `eacd0e4a70fd2809.json` | `Porsgrunn` 0 in both; candidate says "Not read" |
| Candidate 516 | "hearing systems not installed, not switched on or misused" | `5cf77f53d82cf188.json` | `slått på` 0; "Not read" |

- Run 5's finding 570 was this defect; its repair made the notes say "by the search tool's written summary". Run 6 writes "By the search page" again and saves no summary.
- **Command:** `python3 -c "import json;b=json.dumps(json.load(open('RL6/2195c734a3bb0885.json')));print(b.count('12-19'))"`, likewise per file.

### 4. [MEDIUM, S4-sequence] Documents were read from unlogged copies; the retrieval log lines post-date the rows that cite them

- `manifest.jsonl` logs the four lead PDFs at 12:05:22–24Z (`1b210df8…`, `fde8bb8c…`, `30e57a78…`, `02dbaad8…`).
- Rows written at 12:04 already cite their content:
  - 1807 `retirement_reason`: "a wheelchair user's letter of 2017 calls it a distance between centres".
  - `source_locators` REF-01157: "its first ten pages read".
  - Candidates 507, 508, 514.
  - `post.py`, written at index 64 (12:04:32Z), already carries those words.
- They had been fetched with `work/get.sh` (bare `curl` to `/tmp/w`) at 11:53:13 and 11:54:34.
- The contents I checked are true: the 64 pages and "November 2017" of REF-01157; 25 N, 150 cm and Gjøvik in the 2014 letter; 700.000, 40-70 mm and 0,4 in the blind association's note; "Senteravstand 60 cm" and 04.01.2017 in the 2017 letter. The defect is the order, and that the bytes read were not the bytes logged.
- `source_scans` 190 note says REF-01155 was read "against the association's own web page of the same date, which says the same". No such page is in the manifest; the only doveforbundet.no fetches besides the PDF are a site search and a `blog/wiki/$u/` URL through plain curl (indices 44, 45).

### 5. [MEDIUM, L2-fidelity] Rows filed under a parameter or provision term that names something else

- **1642**, «Det beste øret bør være plassert mot lydkilden», is under TERM-150 "seat position for lipreading" ("faces are lit and in view for lipreading"). The sentence is about hearing with the better ear.
- **1744, 1772, 1795**, a washbasin in a public toilet, are under TERM-190 "roll-under cooker, worktop and sink", defined as "Kitchen fittings…". Alias 2744 fixes «fri plass under vasken» to that term as NARROWER.
- **1750**, «Plass på begge sider til å åpne/lukke fra rullestol», is under parameter 30 "handle-side door clearance" ("on its handle side, from the handle to the nearest wall") with status `verified`. The sentence speaks of both sides of the door. TERM-168 movement space ("operates or passes a door") is the definition that covers it.
- **1791**, «Ustabil dusjkrakk» (a loose stool, named as the mistake), is under TERM-254 "fold-down shower seat" ("fixed to the wall … folds up").
- **1748**, «Utadslående dør», is under TERM-192, whose definition adds "can be unlocked from outside, so that a person who has fallen can be reached". The booklet says neither.
- **Command:** `select e.extraction_id,t.canonical_en,t.definition,e.claim_text from source_value_extractions e join terms t on t.term_id=e.provision_term_id where e.extraction_id in (1642,1744,1772,1795,1791,1748)`.

### 6. [MEDIUM, L2-fidelity] General words filed as SYNONYM of narrow terms; new definitions supply reasons the sources withhold

Six `term_aliases` rows with `alias_type='SYNONYM'`:

| form_id | Alias | Term |
|---|---|---|
| 2780 | «scene» | "raised stage for speakers" ("raised" is in no sentence of the guide) |
| 2773 | «bakgrunn» | "plain background for signing" |
| 2775 | «Stoler» | "chair with upright legs" |
| 2763 | «Dusjhode» | "adjustable shower head" |
| 2760 | «dusjsete» | "shower seat height" (a thing as synonym of its measure) |
| 2759 | «Armstøtter på begge sider, montert i bakvegg» | "toilet support rail height above the floor" (the phrase names no height) |

- The same session typed «Sittehøyde», «etterklangen», «Klappsete» and «Utadslående dør» as BROADER, so the distinction was available.
- This is run 5's finding 566 (19 forms retyped there).

Definitions that say more than the source:

- **TERM-299:** "do not stick out into the way". Row 1638's own `setting` says "the guide gives no reason".
- **TERM-297:** "drawn in front of glass or of a busy view".
- **TERM-316:** "so that a person seated sees out".
- **TERM-288:** "so that a person in a wheelchair can come up to it".
- **TERM-315:** canonical "ventilation" defined as shower-room ventilation only.

**Command:** `select form_id,alias,alias_type,term_id from term_aliases where form_id in (2780,2773,2775,2763,2760,2759)`.

### 7. [MEDIUM, L2-fidelity, standing subject 4] Figures and statements of the payloads with no row

**REF-01156:**
- «1/10» (p. 2, «skal 1/10 og minst ett av disse være universelt utformet») has no extraction, though every other number of that TEK passage has one.
- The TEK passage's qualitative requirements have none either: «Fargekontrast», «Håndstøtte på begge sider», «Røropplegg», «betjenes fra både sittende og stående», «kun ett toalett».
- So 1757 (contrast), 1727 (rails on both sides) and 1744 (space under the basin) stand as the association's alone, where page 2 gives the same as the regulation's.
- «Kunne vært bedre: Kontrast mellom utstyr og vegg. Sterkere kontrast mellom gulv og vegg. Speil helt ned til vask.» (p. 5) is the booklet's own criticism of its "good solution". No row.
- Also no row: «Ryggstøtte.» as the remedy, «Papir innen rekkevidde», «Bøylegrep på innsiden».
- **Drawings.** Scan 189 says the unrecorded drawing figures "repeat the text or are listed in a gap". On `RL6/00950201a9d5d0aa.p0003.png` I read three that do neither:
  - 0,85 beside the rail in the perspective, at rail level, apart from the floor-level 0,85. Parameter 57 "grab rail projection beyond the toilet" exists.
  - 0,9 m on both sides of the toilet, in the plan labelled «Universelt utformet». It is carried only as a TEK echo (1798).
  - 0,67 under the basin in the association's own drawing.
- GAP-828 files "0.9 to 1 m … for the bars". On `.p0005.png` that dimension line stands beside the mixer and hose, not a bar. This is my reading of the render.

**REF-01105** (no extraction for any of these; `claim_text like` returned none):
- The hilltop site and winter isolation (L3).
- Housing associations opposing requested changes («nothing ever seems to materialise»).
- Table 4's «Consideration should be taken into the location of lifetime homes at design stage».
- L4 praising switch and socket heights.

**REF-01155:**
- «Gode kontrastfarger» was observed (609) and adjudicated NOT-OURS with a reason. Examined, held.

### 8. [MEDIUM, S1-harm-reached-row] Harms stated by REF-01105 that reached no row

- L3 "socially isolated and confined indoors due to snowfalls" because of the home's hilltop location.
- Tenants' requested changes "sometimes opposed by HAs".
- "I kept walking into that wall" (L1).
- All three are in clause rows 1221, 1227 and 1228, and in no extraction.
- All 47 harm-marked rows that the run did write carry an edge: `select … harm_finding=1 and not exists(relation)` returns 0. That half held.

### 9. [MEDIUM, L2-fidelity] Three "exceeds" edges: one is false on one side, all retype a figure instead of pointing

- Relation 223 (from 1735): the booklet's shower zone "exceeds … 1,6 x 1,3 m". The booklet's is 1,5 x 1,8: its 1,5 is smaller than the rule's 1,6. Row 1734 (the 1.5) has no edge.
- Relations 221–223 carry the rule's figure in `to_label` prose with `to_extraction_id` NULL, while rows 1797, 1800, 1802 and 1803 hold those figures (rule 5).
- `stated='inferred'` is recorded honestly.

### 10. [MEDIUM, L5-population / L7-recognition] Lens links

**REF-01105.** All 221 links are `basis='heading'`, `basis_text='visual impairment'` (the article title), with identity BLIND on all 67 rows and no other identity.
- Rows whose stated reason is physical carry BLIND alone:
  - 1712: window handles, "I couldn't reach them".
  - 1673: shower room "that accommodated his wheelchair".
  - 1683, 1684: carers.
  - 1657: "for his visual and physical impairments".
  - 1691: "I am actually quite tall". Identity TALL exists in `base_taxonomy_identity`.
- `named_in_text` warrants were available in the quotes of 1657 and 1691.
- A reader with a mobility impairment would not find these rows; a blind reader would be told they speak for blindness.

**REF-01156.** The 26 `context` links on the TEK-echo rows 1797–1804 give as `basis_reason` "its details rest on the experience of members who use manual and powered wheelchairs". Those rows are the regulation's text, not the members' details.

**REF-01155.**
- 1638 (chair legs) is linked d460 and A-STABLE, while its `setting` says "the guide gives no reason".
- 1630 (less glass) is linked d350 and A-STIMULUS, while GAP-829 says the guide does not say why glass is to be reduced.

**Command:** `select extraction_id,group_concat(coalesce(identity_code,'')||coalesce(icf_code,'')||coalesce(needs_code,''),' ') from extraction_lens_links where extraction_id in (1657,1673,1683,1684,1691,1712,1638,1630) group by 1`.

### 11. [MEDIUM, L2-fidelity] Rows restating named works: empty `echo_of`, and two edges typed `own_sample`

- 1660 (Goodman 2008), 1668 (Hanson 2006), 1672 (Allen 2002), 1704 (Lewis and Torrington 2013), 1719 (Hanson 2002) have `root_type='untraced'` and `echo_of` NULL. The name stands only in `setting` prose.
- Relations 198 (from 1672) and 218 (from 1719) have `to_kind='own_sample'`.
- Run 5's QC corrected both shapes hours earlier: 39 hand-set `echo_of` cells and 8 `to_kind` cells moved to `prior_source` (findings 571, 577, 588).

### 12. [LOW, S3-containment] The two hand repairs are right but leave their own class behind

- Both logged values equal the live cells (1653, 1726), and both reasons are true against the payload.
- Left behind:
  - TERM-286's definition still reads "the folding rails beside a toilet", and its `quantity_kind_quote` is the same passage that "does not say they fold".
  - 1631 `setting`, "in front of glass walls and windows", is in no sentence of the guide.
  - 1764 `setting`, "room for changing babies", and its English "baby-changing room": the booklet says «stellerom» and, in the next sentence, «stellebenk for voksne personer».

### 13. [LOW, L2-fidelity] Bibliographic fields, REF-01156

- p. 8 prints «Tekst: Guri Henriksen». She is stored as `role='contributor'` at `position` 1, colliding with the corporate author's position 1.
- «Foto: Marit Hommedal» and «Design: Kirell Design» are omitted while the illustrator is kept.
- `isbn` is NULL though the page prints 978-82-7651-040-9. GAP-832 is filed for this.
- The series line «universell utforming og likestilling» is nowhere.
- No invented name was found in any of the three sources. The six authors of REF-01105, the year 2012, both page counts, and 2024 (PDF created 2024-01-23) match.

### 14. [LOW] Smaller misstatements

- Candidate 510: `locator_status='RESOLVED'`, with a note "the site answered with a web page and not the file".
- 1645: «En scene … må være tilgjengelig» is rendered "must be available". «tilgjengelig» is also "accessible", and the term minted from it says "raised". The translation does not show the ambiguity.
- 1673 `setting`: "blind in one eye". Table 2 gives L6 as registered Blind, with peripheral vision only in the other eye.
- CON-0027's first sentence, "A wider door is a heavier door", is the recorder's generalisation. The source ties the weight to fire doors and closers.

### NULL results, subject 1

- `[NULL: values, units and comparators of all 38 numerical/range rows of REF-01156 against the text and both renders — examined, nothing found beyond finding 9]`
- `[NULL: quotes and page numbers of all 178 rows against the three full-text files — examined, nothing found]`
- `[NULL: 113 translations, Norwegian beside English — examined; nothing beyond 1645 and 1764; the 3 unreviewed rows are superseded by reviewed ones]`
- `[NULL: prior before search, all 12 — each --dry-run line carrying the prior precedes its WebSearch by 5–8 s in commands.jsonl, including the late-logged 470 (11:53:48 before 11:53:55)]`
- `[NULL: results_found against saved lists, 12 of 12 equal]`
- `[NULL: population grades and mismatch notes of the three sources — true against Table 2 of REF-01105 and p. 2 of REF-01156]`

---

## SUBJECT 2: the repairs of run 5

### 15. [HIGH, L3-independence] Repair 567 is incomplete: four more figures of REF-01147 repeat the held rule and state guide, and the rule's own 30/60 cm is still the memento's

- **Claim, `qc-report.md`:** "22 rows now have the French rule as their root. The other rows stay the group's own", after a comparison "by script" with REF-01037, REF-01038 and REF-01030.
- The 22 hold: 20 rows on REF-01037 and 2 on REF-01038.
- **Failure cases** (all live with `root_ref_id='REF-01147'`, `echo_of` NULL):
  - **1588** (3.30 m garage width). REF-01037: «La largeur minimale des places adaptées est de 3,30 m».
  - **1589** (6.20 m garage length). REF-01030: «une profondeur de garage minimale de 6,20 m». The memento's p. 18 says its illustrations come from this guide.
  - **1594** (1.20 m bed to door). REF-01037: «un passage d'au moins 0,90 m sur les deux grands côtés du lit et un passage d'au moins 1,20 m sur le petit côté». Row 1501, the 90 cm of the same memento sentence, was rooted to REF-01037. The report's "Not reached" lists this 1.20 m as possibly repeating a rule "not held".
  - **1480** (80 cm round the car, «prévu communément»). REF-01030: «surlargeur de 0,80 m».
  - **1606, 1607** hold «la réglementation ne demande que 30 cm et 60 cm» as qualitative text of the memento. REF-01037 has «au moins 0,30 m de profondeur, 0,60 m de largeur». No numerical row carries the 30 or the 60.
- Parameters 82 and 83 (garage width, garage length) were minted from 1588 and 1589, with REF-01147 as their `quantity_kind_ref_id`.
- **Command:** `grep -o '.\{120\}3,30 m.\{60\}' retrieval-log/session_2026-12-02-ccr-ca753641-j4c63c/4c39f5a610b9b2dc-full-text.txt`; the same for `6,20` in `46aa46c118ba1973-full-text.txt` and `côtés du lit` in the first file.

### 16. [MEDIUM, L2-fidelity] The refiled connection contradicts the repair made beside it

- CON-0024: "REF-01147 asks for 2.20 m of length in a space about 1.20 m wide, and gives 90 cm as the least width of a corridor".
- Its targets 1591, 1592 and 1483 are the rows the same QC re-rooted to REF-01037 and REF-01038.
- The connection is the regulation's own geometry, credited to the group.

### 17. [LOW] The report's count of hand-changed cells is one short, and one comparator of the corrected class was left

- `qc-report.md`: "58 cells were changed by hand", beside "all 18 hand fixes of the run".
- `spot-repairs.jsonl` holds 77 lines, and migration `data_20261224095314` inserts 77 `gap_handfixes`: 18 + 59.
- The 59 are: 39 `echo_of`, 8 `to_kind`, 7 `setting`, 4 candidate notes, 1 scan note.
- Row 1591's "at least" was removed because "the source gives a length and no such word". Row 1590 keeps `>=` for «permettant un passage de 1 M 05», which has no such word either.
- Row 1620, written by the QC («peut aggraver les problèmes de santé mentale»), has `harm_finding=0`.

### Held under attack, subject 2

- 18 rows withdrawn: 14 of the run's own plus 901, 967, 1062 and 1377.
- 32 written (1598–1629).
- 184 live of 198.
- 76 of 77 logged `after` values equal the live cell. The 77th (alias 2700 `notes`) differs only by a later CORRECTED suffix.
- Every harm row in 1598–1629 has an edge.
- The 8 `to_kind` cells read `prior_source`.
- The fourth migration is 12 superseding translations and nothing else.
- The settings of 1472, 1482, 1591 and 1592 are right against the French.

---

```json adversarial-findings
[
  {"lens": "L3-independence", "subject_table": "source_value_extractions", "subject_key": "1726",
   "claim_attacked": "rows 1724, 1725, 1726 and 1807 are Norges Handikapforbund's own figures (root_ref_id REF-01156, echo_of NULL)",
   "method": "read the 2017 hearing letter the run itself cited to retire row 1807; it quotes NS 11001-1:2009 (480 to 500 mm) and Byggforsk 879.201 (0,6 m centres, 800 mm, 850 mm); the booklet's own p. 3 sentence on building on the regulation and the standard has no row",
   "artefact": "retrieval-log/session_2026-12-24-research-run-norway/manifest.jsonl line for 30e57a782f02843e.pdf (sha256 matched; PDF page 6)", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L3-independence", "subject_table": "source_value_extractions", "subject_key": "1588",
   "claim_attacked": "run 5 QC finding 567: after 22 rows were re-rooted, the other figures of REF-01147 are the group's own",
   "method": "searched the held texts of REF-01037 and REF-01030 for the figures left unrooted: 3,30 m, 6,20 m, 1,20 m beside a bed, 0,80 m, and 0,30/0,60 m for the recess are all there",
   "artefact": "retrieval-log/session_2026-12-02-ccr-ca753641-j4c63c/4c39f5a610b9b2dc-full-text.txt and 46aa46c118ba1973-full-text.txt", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "S4-sequence", "subject_table": "search_admissions", "subject_key": "462/REF-01156",
   "claim_attacked": "search 462 led to REF-01156",
   "method": "ordered the command log against the manifest: the booklet's page was fetched at 11:52:45Z, search 462 fired at 11:52:50Z; no saved list of the run contains nhf.no; search 461's note names the booklet and its list has no such title",
   "artefact": "scratchpad/session_2026-12-24-research-run-norway/commands.jsonl index 23, and retrieval-log/session_2026-12-24-research-run-norway/4f35a6a899a79092.json", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "S4-sequence", "subject_table": "search_executions", "subject_key": "459-470",
   "claim_attacked": "each of the twelve priors was written before its search ran",
   "method": "matched each --dry-run line carrying the prior to the WebSearch line of the same query; all twelve precede by 5 to 8 seconds, including the late-logged 470",
   "artefact": "scratchpad/session_2026-12-24-research-run-norway/commands.jsonl", "verdict": "SURVIVED"},
  {"lens": "S4-sequence", "subject_table": "source_value_extractions", "subject_key": "1807",
   "claim_attacked": "documents cited in rows written at 12:04 had been retrieved through the retrieval log",
   "method": "compared manifest retrieved_at (12:05:22 to 12:05:24) with the rows' created_at and post.py's write time; the reads were from curl copies in /tmp/w; the web page scan 190 names is in no manifest line",
   "artefact": "retrieval-log/session_2026-12-24-research-run-norway/manifest.jsonl", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "gaps", "subject_key": "GAP-827",
   "claim_attacked": "notes on searches, candidates and gaps say what the saved lists show",
   "method": "counted the claimed terms in each title-and-URL list: 12-19, snuareal, Porsgrunn, tolv, fornøyd, 2014, 2024, slått på all occur 0 times in the lists cited",
   "artefact": "retrieval-log/session_2026-12-24-research-run-norway/2195c734a3bb0885.json and five other lists", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "1642",
   "claim_attacked": "each row stands under the parameter or provision its sentence names",
   "method": "read term definitions beside quotes: 1642 under lipreading, 1744/1772/1795 under kitchen fittings, 1750 under handle-side clearance, 1791 a stool under fold-down seat, 1748 under a term that adds unlocking from outside",
   "artefact": "retrieval-log/session_2026-12-24-research-run-norway/70c7d9400c74757e-full-text.txt and 00950201a9d5d0aa-full-text.txt", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "term_aliases", "subject_key": "2780",
   "claim_attacked": "the Norwegian forms typed SYNONYM name the same concept as their terms",
   "method": "read each alias beside its term: scene, bakgrunn, Stoler, Dusjhode, dusjsete and a phrase naming no height are general words under narrow terms; five new definitions add reasons the sources do not give",
   "artefact": "retrieval-log/session_2026-12-24-research-run-norway/70c7d9400c74757e-full-text.txt", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "source_scans", "subject_key": "189",
   "claim_attacked": "standing subject 4: every figure and statement of the payloads has a row or a gap",
   "method": "searched extractions and observations for payload strings: 1/10, the regulation's qualitative items, 'Kunne vært bedre', the 'samsvarer' sentence have none; three drawing figures are neither in the text rows nor in GAP-828; for REF-01105 the hilltop, the refused changes and the location implication have none",
   "artefact": "retrieval-log/session_2026-12-24-research-run-norway/00950201a9d5d0aa.p0003.png and 00950201a9d5d0aa-full-text.txt", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "extraction_relations", "subject_key": "223",
   "claim_attacked": "the booklet's shower zone exceeds the regulation's",
   "method": "compared 1,5 x 1,8 with 1,6 x 1,3: one side is smaller; relations 198 and 218 type another work's sample as own_sample; five restating rows have echo_of NULL",
   "artefact": "retrieval-log/session_2026-12-24-research-run-norway/00950201a9d5d0aa-full-text.txt", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "connections", "subject_key": "CON-0024",
   "claim_attacked": "the connection refiled by the run 5 QC credits its figures rightly",
   "method": "read its targets 1591, 1592 and 1483: the same QC rooted all three in REF-01037 and REF-01038, while the text says REF-01147 asks for them",
   "artefact": "scratchpad/session_2026-12-24-research-run-5-topics-fr/qc-report.md", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "S6:178 rows",
   "claim_attacked": "values, units, comparators, quotes and pages of the run's rows match the three payloads",
   "method": "read all three texts whole and both renders beside every row of the session",
   "artefact": "retrieval-log/session_2026-12-16-research-run-3-lrv-contrast/857495d89c2c4c1a-full-text.txt and the two Norwegian full-text files", "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "evidence_source_authors", "subject_key": "REF-01156",
   "claim_attacked": "bibliographic fields of the two admitted sources match the payload",
   "method": "compared stored fields with page 8 of the booklet and the PDF metadata: no invented name; the text's author is stored as contributor at a colliding position, ISBN and two credits absent",
   "artefact": "retrieval-log/session_2026-12-24-research-run-norway/00950201a9d5d0aa-full-text.txt lines 425-444", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L1-existence", "subject_table": "search_execution_artefacts", "subject_key": "459-470",
   "claim_attacked": "the artefacts, locators and rows the run cites resolve",
   "method": "opened all twelve lists and counted results against results_found (12 of 12 equal); 26 of 27 candidate locators occur in the list they cite, the 27th being candidate 505 reported above",
   "artefact": "retrieval-log/session_2026-12-24-research-run-norway/manifest.jsonl", "verdict": "SURVIVED"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01155, REF-01156",
   "claim_attacked": "the facts stated about the two sources' tier filing (organisation guidance, national scope, no study) are true of the payloads",
   "method": "read the booklet's page 2 and the checklist's page 1 against tier 2 / standard_eb / the population notes; the tier itself was not relitigated, as instructed; finding 1 bears on OD-178 as a fact",
   "artefact": "retrieval-log/session_2026-12-24-research-run-norway/00950201a9d5d0aa-full-text.txt lines 19-28", "verdict": "SURVIVED"},
  {"lens": "L5-population", "subject_table": "extraction_lens_links", "subject_key": "REF-01105 rows 1657,1673,1683,1684,1691,1712",
   "claim_attacked": "every row of REF-01105 speaks for blind and low-vision people, warranted by the title",
   "method": "read the six rows whose stated reason is a physical impairment, a wheelchair, carers or height: each carries identity BLIND alone; the 26 context links on the regulation rows 1797-1804 are warranted by members' experience",
   "artefact": "retrieval-log/session_2026-12-16-research-run-3-lrv-contrast/857495d89c2c4c1a-full-text.txt", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L6-contrary", "subject_table": "gaps", "subject_key": "GAP-826, GAP-831",
   "claim_attacked": "the two 'nothing found' gaps claim a real absence",
   "method": "read both gap texts against the lists of searches 464, 465, 468 and 470: each says thin, not proven absent, and names how many searches; neither claims absence",
   "artefact": "retrieval-log/session_2026-12-24-research-run-norway/eacd0e4a70fd2809.json", "verdict": "SURVIVED"},
  {"lens": "L7-recognition", "subject_table": "extraction_lens_links", "subject_key": "1638, 1630",
   "claim_attacked": "the needs linked to the deaf association's rows are ones the guide states",
   "method": "compared links with the rows' own settings and GAP-829: 1638 is given A-STABLE and d460 where the setting says the guide gives no reason; 1630 is given a reason the gap says is not told; TERM-299's definition supplies the reason",
   "artefact": "retrieval-log/session_2026-12-24-research-run-norway/70c7d9400c74757e-full-text.txt", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L8-query-shape", "subject_table": null, "subject_key": null,
   "claim_attacked": "a zero-yield search of the run was a genuine absence",
   "method": "No search of the run returned zero results (results_found is 10 to 19 for all twelve), so there was no zero-yield search to classify.",
   "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "S1-harm-reached-row", "subject_table": "source_value_extractions", "subject_key": "REF-01105",
   "claim_attacked": "every harm the three sources state reached a marked row with an edge",
   "method": "searched rows for the hilltop isolation, the housing associations' refusals and the wall injury: in clause rows 1221, 1227, 1228 and in no extraction; run 5's new row 1620 states a harm with mark 0; all 47 marked rows of run 6 do carry an edge",
   "artefact": "retrieval-log/session_2026-12-16-research-run-3-lrv-contrast/857495d89c2c4c1a-full-text.txt lines 552-556 and 804-812", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "evidence_population_match", "subject_key": "REF-01105, REF-01155, REF-01156",
   "claim_attacked": "the three mismatch notes are true against the payloads",
   "method": "checked ages, registration and other conditions against Table 2 of REF-01105, and the two Norwegian notes against page 2 of the booklet and the whole checklist",
   "artefact": "retrieval-log/session_2026-12-16-research-run-3-lrv-contrast/857495d89c2c4c1a-full-text.txt lines 301-442", "verdict": "SURVIVED"},
  {"lens": "S3-containment", "subject_table": "gap_handfixes", "subject_key": "496, 497",
   "claim_attacked": "the two cells changed by hand in run 6 close the defect they name",
   "method": "both logged values equal the live cells and are true; the same class remains in TERM-286's definition (folding), in the settings of 1631 and 1764",
   "artefact": "scratchpad/session_2026-12-24-research-run-norway/spot-repairs.jsonl", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S3-containment", "subject_table": "gap_handfixes", "subject_key": "S5:77 rows",
   "claim_attacked": "run 5's logged repairs are what the database holds, and the report counts them truly",
   "method": "compared each of the 77 logged after-values with the live cell (76 equal, one differs by a later suffix); recomputed 18 withdrawn, 32 written, 184 live, 22 re-rooted, all as reported; the report's 58 hand-changed cells is 59 in the log and the migration, and row 1590 keeps a comparator of the class corrected in 1591",
   "artefact": "scratchpad/session_2026-12-24-research-run-5-topics-fr/spot-repairs.jsonl", "verdict": "SUSTAINED", "severity": "LOW"}
]
```

Files read:
- `/home/user/guidebook/scripts/migrations/data_20261224120609_2026-12-24-research-run-norway.sql`
- `/home/user/guidebook/scripts/migrations/data_20261224095314_2026-12-24-research-run-5-topics-fr.sql`
- `/home/user/guidebook/scripts/migrations/data_20261224100140_2026-12-24-research-run-5-topics-fr.sql`
- `/home/user/guidebook/scratchpad/session_2026-12-24-research-run-norway/` (`commands.jsonl`, `spot-repairs.jsonl`, `work/l.py`, `work/get.sh`)
- `/home/user/guidebook/scratchpad/session_2026-12-24-research-run-5-topics-fr/` (`qc-report.md`, `spot-repairs.jsonl`)
- `/home/user/guidebook/retrieval-log/session_2026-12-24-research-run-norway/` (all)
- `/home/user/guidebook/retrieval-log/session_2026-12-16-research-run-3-lrv-contrast/857495d89c2c4c1a-full-text.txt`
- `/home/user/guidebook/retrieval-log/session_2026-12-24-research-run-5-topics-fr/623448d55bcdd3e3-full-text.txt`
- `/home/user/guidebook/retrieval-log/session_2026-12-02-ccr-ca753641-j4c63c/` (`4c39f5a610b9b2dc-full-text.txt`, `29fd8521aad4171c-full-text.txt`, `46aa46c118ba1973-full-text.txt`)