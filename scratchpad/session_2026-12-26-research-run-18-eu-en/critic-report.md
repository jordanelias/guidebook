Adversarial pass on commit 463a1c8b (research run 18, EU in English). Read-only; no web search was made, so no expectation is recorded. No full suite was run. Twelve findings sustained, one withheld for the owner; ranked worst first.

## Sustained findings

**1. HIGH: relation 774 points the harm edge at the wrong thing (S1).**
- Row: `extraction_relations.relation_id=774`, from extraction 5884 (REF-01069, PDF p. 28), `relation='insufficient'`, `to_kind='standard'`, `stated='named'`, `to_label='Mindestreflexionsgrad von 0,5'`.
- Source words: "Die Chromstahlplatte erscheint zu dunkel als Hintergrund für die schwarze Beschriftung", "auch weil der Mindestreflexionsgrad von 0,5 der helleren Fläche nicht erfüllt ist".
- The source says the keypad fails the minimum. It does not say the minimum is not enough.
- `.claude/skills/run-pipeline/SKILL.md` §4 defines the edge as pointing "to the figure the source says is not enough". As stored, the German association of blind people is recorded as finding the DIN minimum reflectance of 0.5 inadequate.
- This is the same shape run 17 hand-repaired at relation 699 ("the CIBSE recommendations are the yardstick, not what is found wanting").
- `stated='named'` is also unsupported: the quote names no standard.
- Show it: `select * from extraction_relations where relation_id=774`.

**2. MEDIUM: rows 5926 and 5927 cite a page render the commit does not contain (L1).**
- Both are VERBATIM-EXEMPT and name `retrieval-log/session_2026-12-26-research-run-18-eu-en/64a581c9dca20132.p0015.png` as the only evidence for their figures.
- `git status --short` shows that file, `64a581c9dca20132.p0016.png` and `daf97867f02c67a7.p0022.png` as `??`. A clone of 463a1c8b cannot check either row.
- The second reader's verdict on them (again_2, again_3) rests on a file that exists only in this container.
- The figures themselves are right: I read the local file and it shows K ≥ 0,4 and K ≥ 0,7.

**3. MEDIUM: the table on PDF p. 16 of REF-01069 has a column no row and no gap holds (L2, standing subject 4).**
- The "Faktor" column reads: ρhF ≥ 6 × ρdF and YhF ≥ 6 × YdF for K ≥ 0,7; ρhF ≥ 2,5 × ρdF and YhF ≥ 2,5 × YdF for K ≥ 0,4.
- No live extraction of REF-01069 has `claim_text` or `setting` matching `2,5`, `6 x`, `Faktor` or `factor`, and no gap mentions it.
- GAP-1041, written in this run, says contrast "is recorded on two scales that no reader can compare". The table states the same demands as a ratio of reflectances, which is the bridge that gap says is missing.
- Scan 238's note excludes "how contrast is measured and reckoned … except where it changes what is asked of a building"; this column restates what is asked.
- The table's row "Warnen an Treppen / Markierung von Treppenstufen → K ≥ 0,4" is also carried by no table-derived row; 5926 starts at "Informieren".

**4. MEDIUM: one situation is encoded four ways, and DIN 32975 figures stand as the brochure's own claims (L3).**
- OD-180 was answered (b): a figure taken from a rule carries the rule's grade.
- REF-01230, reported from EN 17210: `figure_role='finding'`, `root_ref_id` NULL, `echo_of='EN 17210:2021'`.
- REF-01069, DIN 18040-1 (5817, 5847, 5855, 5856): `finding`, `root_ref_id='REF-01040'`.
- REF-01069, DIN 32975 (5809, 5810, 5811, 5812, 5837, 5854, 5926, 5927): `figure_role='claim'`, `root_ref_id='REF-01069'`, `echo_of='DIN 32975'`.
- Row 5840: `finding`, but `root_ref_id='REF-01069'`.
- Source words for 5811: "Für Schwarz-Weiß-Darstellungen ist **nach DIN 32975** K ≥ 0,8 anzustreben". For 5809: "Die DIN 32975 … fordert … Die hellere der beiden kontrastgebenden Flächen muss einen Reflexionsgrad von mindestens 0,5 haben". The table's own heading is "Weitere Anforderungen nach Norm".
- A reader of `root_ref_id` will count the standard's figures as the tier-2 organisation's own.

**5. MEDIUM: the eight credited contributors of REF-01229 are a hand-picked subset with no recorded criterion (L2).**
- The payload lists about thirty supervisory-group members on PDF p. 1–2.
- Stored: six from organisations the author judged to be disabled people's organisations (Frederiksen, Könkkölä, Kurppa, Radai, Noble, Ewart), plus the coordinator (van Zuylen) and the illustrator (Okkerse).
- Omitted with no rule stated: Selwyn Goldsmith; Sarah Langton-Lockton (Centre for Accessible Environments); Joe Manser (Schweizerische Fachstelle für behindertengerechtes Bauen); Gerry Kinsella (National Rehabilitation Board); Clas Thorén (Nordic Committee on Disability); and about seventeen others.
- No column holds an affiliation, so the selection cannot be re-derived from the rows.
- The MOB grade's `mismatch_note` ("Members came from disabled people's organisations in Denmark, Finland, Hungary and the United Kingdom") rests on that unrecorded judgment.
- Maarten Wijk is credited "Editing:" in the payload, and the web edition's own citation reads "Wijk, Maarten (ed.)"; he is stored as `role='author'`.

**6. MEDIUM: TERM-549 "evacuation lift" defines two things as one (L7).**
- Definition: "A lift that may be used to leave a building in an emergency, **or a place of refuge** in which people who cannot take the stairs wait for help."
- Source words: "Evacuation lifts **and** refuges included in a design".
- A refuge is where a person is left to wait; a lift is how they leave. A row filed under this term cannot say which the building has.
- The alias `refuges` already exists as SYNONYM of TERM-197 "refuge island", so the word now reaches two terms.

**7. LOW: three adjudications say NAMES-EXISTING while their own rationale says the form does not name the term (L2).**
- 1390: "Serifenschriften" → TERM-225 plain letterform; rationale "Names the letters to be avoided, not the plain ones".
- 1391: "Unterlaufen" → TERM-547 underside of stairs; rationale "The act of walking under a stair, not the space below it".
- 1388: "Leitsystem" → TERM-010 tactile walking surface indicator, while the held alias `Leitsystem` is SYNONYM of TERM-028 wayfinding.
- No alias was written for any of the three, which contained the damage.

**8. LOW: 146 live rows of this run are still `extraction_status='preliminary'` although a second reader passed each.**
- Count: REF-01069 69, REF-01229 64, REF-01230 all 13. Recompute: `select ref_id,extraction_status,count(*) from source_value_extractions where created_by_session='session_2026-12-26-research-run-18-eu-en' and retired_at is null group by 1,2`.
- They include the figures 3500 N and 2500 N (5793, 5794), 0.5 m/s (5887), 1050/1950 (5745) and 600/1450 (5746).
- Anything that reads the status will treat read rows as unread.

**9. LOW: text-layer damage stored as source words.**
- Row 5910, observation 1368 and `evidence_source_authors` 562 are affected.
- 5910 and 1368 hold "taktilvisuelles", which is not a word. The PDF breaks "taktil-/visuelles" at a line end; reader D flagged exactly this on the retired row 5864, and the replacement took the other wrong form.
- Contributor 562 is stored "Wyclitfe" Noble. Both payloads print that; the same document's colophon gives "Mr C. W. Noble". The stored first name is a scan error presented as a name.

**10. LOW: REF-01069 was not retrieved in this session.**
- The manifest line for diearchitekten.org shows bytes 0 and no status (curl exit 35).
- Scan 238's "Read whole, 31 pages, on 2026-12-26" is a reading of the copy committed on 2026-12-06 (sha 82e55144…, which matches the scan's `file_sha256`).
- The reading is real; the retrieval date is not this run's.

## Withheld for the owner

**REF-01230 at tier 2 (`standard_eb`).** It is one web page of the federation of hard-of-hearing people reporting what EN 17210 asks. It names no study, and its own grade note says "nobody is said to have been asked". OD-178 holds an organisation's guidance at tier 2. OD-181(c) puts a statement that names no study at tier 5, but is worded for professional bodies. Which test governs a disabled people's organisation's page that only reports a standard is a doctrinal question.

## Examined and held

- **REF-01229 at tier 5** (`national_fw`): `governance/tier-system.md` T5 is unenforced beyond-code guidance; the document is an expert concept commissioned by the European Commission and binds nobody. Not T4 (no standards body issued it), and not Co-1 (no co-production is stated). Holds.
- **REF-01033 reason**: the stored text is true against the manifest. It says the publisher returned 403, OpenAlex lists no open copy, and the Internet Archive was not asked. The payloads agree: OpenAlex `oa_status: closed`, Semantic Scholar `openAccessPdf.url` empty, Europe PMC `hasPDF: N`. The code `no-full-text` rests on a search that CLAUDE.md §7 (R10) calls not terminal; the row admits that.
- **Drawings of REF-01229**: I read p0013, p0014, p0015, p0016, p0017, p0020 and p0021 against the rows. Every figure sampled matches, including 900/1200/1500/1800 widths, 1:12⁵ (8%) and 1:20 (5%), ≥ 1400 × ≥ 1100, F ≥ 2500 N, E ≥ 3500 N, K = 700/900, G ≤ 0.5 m/s, and 250/400/750 at 10/20/50 m. p0018 and p0019 were not read.
- **Stored quotes**: 40 relation quotes, 26 observation quotes and 61 clause texts are all found in the saved texts. The 83 extraction cells that are not are the drawing-derived legend-plus-figure compositions.
- **German translations**: about 50 of the 103 pairs read. `[NULL: figures, modal verbs and negations in those pairs — examined, nothing found]`. One translation (of 103) is still unreviewed.
- **Second readings**: all six rows a reader failed are retired; every live row appears in a reader report; the replacements 5887, 5903, 5910, 5911 and 5927 were read again as they stand.
- **Population grades**: all ten are PROXY with "No study population". Each `mismatch_note` checked is in the payload ("learning difficulties", "stout", "short people", "those with orientation problems").
- **Searches**: `results_found` equals the URL count in each of the twelve saved lists. GAP-1038's "seven searches" and GAP-1040's "two searches" recount correctly. The "nothing found" notes were not re-searched.
- **Leads REF-01231 and REF-01232**: "Eva Schmidt … und Fritz Buser", "Juni 2014 (Vorabzug)" and "Dietmar Böhringer: Barrierefreie Gestal…" are in the payload.
- **Run 17's repairs**: hold. All 21 logged cells read back as logged. Migrations `013126` and `013154` were inspected by statement counts per table, not row by row.
- **Directions-from-sources repairs**: hold. Three distinct cells over four lines; parameter 9 went `contested` and back to `higher_is_better`, and its rationale now quotes REF-00468 and REF-01105 for the reversal. Parameters 6 and 68 point at the reference whose quote states the direction. Migrations `024909` and `024941` were inspected the same way.

Files: `/home/user/guidebook/scripts/migrations/data_20261226033502_2026-12-26-research-run-18-eu-en.sql`, `/home/user/guidebook/retrieval-log/session_2026-12-26-research-run-18-eu-en/`, `/home/user/guidebook/scratchpad/session_2026-12-26-research-run-18-eu-en/work/`. My scratch queries are in `/tmp/critic18/`.

```json adversarial-findings
[
  {"lens": "S1-harm-reached-row", "subject_table": "extraction_relations", "subject_key": "774",
   "claim_attacked": "relation 774 records that REF-01069 finds the minimum reflectance of 0.5 insufficient",
   "method": "read the quote and extraction 5884 against the saved text: the source says the keypad does not meet the minimum, not that the minimum is not enough; compared with run 17's repair of relation 699",
   "artefact": "retrieval-log/session_2026-12-26-research-run-18-eu-en/64a581c9dca20132-full-text.txt", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L1-existence", "subject_table": "source_value_extractions", "subject_key": "5926",
   "claim_attacked": "the page render that rows 5926 and 5927 cite as their only evidence is held in the commit",
   "method": "git status and git ls-files on the retrieval-log folder: 64a581c9dca20132.p0015.png is untracked at 463a1c8b",
   "artefact": "scripts/migrations/data_20261226033502_2026-12-26-research-run-18-eu-en.sql", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "source_scans", "subject_key": "238",
   "claim_attacked": "REF-01069 was read whole with the table of p. 16 and what it asks of a building is in rows or gaps",
   "method": "read the table render and searched live rows and gaps for its Faktor column (reflectance ratios 6 and 2.5) and its stair-marking row; none found, while GAP-1041 says the two scales cannot be compared",
   "artefact": "retrieval-log/session_2026-12-26-research-run-18-eu-en/64a581c9dca20132-full-text.txt", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L3-independence", "subject_table": "source_value_extractions", "subject_key": "5811",
   "claim_attacked": "figures the brochure takes from DIN 32975 are recorded as the standard's, per OD-180 (b)",
   "method": "grouped this run's rows by figure_role, root_ref_id and echo_of: four encodings of one situation; eight DIN 32975 rows are claims rooted in REF-01069 itself although the source says 'nach DIN 32975'",
   "artefact": "scripts/migrations/data_20261226033502_2026-12-26-research-run-18-eu-en.sql", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "evidence_source_authors", "subject_key": "REF-01229",
   "claim_attacked": "the names credited as contributors of REF-01229 are those the source credits",
   "method": "compared the eight stored contributors with the supervisory group on PDF p. 1-2: about thirty names, eight kept by an unrecorded judgment of which bodies are disabled people's organisations; the editor is stored as author",
   "artefact": "retrieval-log/session_2026-12-26-research-run-18-eu-en/daf97867f02c67a7-full-text.txt", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L7-recognition", "subject_table": "terms", "subject_key": "TERM-549",
   "claim_attacked": "TERM-549 'evacuation lift' is one concept",
   "method": "read the definition against the source sentence 'Evacuation lifts and refuges': the definition joins a lift and a place of waiting, and 'refuges' is already an alias of TERM-197",
   "artefact": "retrieval-log/session_2026-12-26-research-run-18-eu-en/22f988e4d3dae78d-full-text.txt", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "term_adjudications", "subject_key": "1390",
   "claim_attacked": "adjudications 1388, 1390 and 1391 are NAMES-EXISTING",
   "method": "read each rationale against its outcome: 1390 and 1391 say the form names something else, and 1388 sends 'Leitsystem' to TERM-010 while the held alias sends it to TERM-028",
   "artefact": "scripts/migrations/data_20261226033502_2026-12-26-research-run-18-eu-en.sql", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S4-sequence", "subject_table": "source_value_extractions", "subject_key": "5793",
   "claim_attacked": "rows a second reader passed are marked as read",
   "method": "counted extraction_status over this run's live rows: 146 are 'preliminary' though each has ok=true in a reader report, among them 5745, 5746, 5793, 5794 and 5887",
   "artefact": "scratchpad/session_2026-12-26-research-run-18-eu-en/work/read_B_out.json", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "5910",
   "claim_attacked": "row 5910, observation 1368 and contributor 562 hold the source's words",
   "method": "compared with the text layer: 'taktilvisuelles' is a line-break hyphen lost, and 'Wyclitfe' a scan error that the same document's colophon gives as 'C. W. Noble'",
   "artefact": "retrieval-log/session_2026-12-26-research-run-18-eu-en/64a581c9dca20132-full-text.txt", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L1-existence", "subject_table": "source_scans", "subject_key": "238",
   "claim_attacked": "REF-01069 was retrieved and read on 2026-12-26",
   "method": "read the manifest: this session's fetch returned 0 bytes (curl exit 35); the text read derives from the PDF committed on 2026-12-06, whose sha matches the scan",
   "artefact": "retrieval-log/session_2026-12-26-research-run-18-eu-en/manifest.jsonl", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01230",
   "claim_attacked": "REF-01230, a federation's page reporting a standard and naming no study, is tier 2",
   "method": "read OD-178 and OD-181 (c) in references/project-standards.md: the first holds an organisation's guidance at tier 2, the second puts a statement naming no study at tier 5 but is worded for professional bodies; which governs is for the owner",
   "artefact": "references/project-standards.md", "verdict": "WITHHELD-FOR-OWNER"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01229",
   "claim_attacked": "REF-01229 is tier 5, a framework that binds nobody",
   "method": "read governance/tier-system.md T4 and T5 against the document's statement and colophon: an expert concept commissioned by the European Commission, issued by no standards body, no co-production stated",
   "artefact": "governance/tier-system.md", "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "REF-01229",
   "claim_attacked": "the figures of REF-01229 read from its drawings are those the drawings show",
   "method": "read seven of the nine page renders (p0013 to p0017, p0020, p0021) against the rows, figure by figure; p0018 and p0019 were not read",
   "artefact": "retrieval-log/session_2026-12-26-research-run-18-eu-en/daf97867f02c67a7.p0013.png and the six others named", "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "translations", "subject_key": "REF-01069",
   "claim_attacked": "the English translations of REF-01069's German claim texts are right",
   "method": "read about 50 of the 103 German and English pairs for figures, modal verbs and negations",
   "artefact": "retrieval-log/session_2026-12-26-research-run-18-eu-en/64a581c9dca20132-full-text.txt", "verdict": "SURVIVED"},
  {"lens": "L5-population", "subject_table": "evidence_population_match", "subject_key": "REF-01229",
   "claim_attacked": "the ten population grades are honest about who was studied",
   "method": "read each grade: all PROXY with 'No study population', as the skill asks for sources without participants",
   "artefact": "retrieval-log/session_2026-12-26-research-run-18-eu-en/22f988e4d3dae78d-full-text.txt", "verdict": "SURVIVED"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "evidence_population_match", "subject_key": "REF-01229",
   "claim_attacked": "each mismatch_note of REF-01229 says what the payload says",
   "method": "searched the web edition for 'learning difficulties', 'stout', 'short people' and 'those with orientation problems': each is there as the note says",
   "artefact": "retrieval-log/session_2026-12-26-research-run-18-eu-en/22f988e4d3dae78d-full-text.txt", "verdict": "SURVIVED"},
  {"lens": "L6-contrary", "subject_table": "evidence_sources", "subject_key": "REF-01033",
   "claim_attacked": "the stored reason why REF-01033's full text could not be had is true",
   "method": "read the four manifest lines and their payloads: publisher 403, OpenAlex closed, Semantic Scholar no PDF, Europe PMC no PDF; the reason itself says the Internet Archive was not asked",
   "artefact": "retrieval-log/session_2026-12-26-research-run-18-eu-en/dd29de1d1a41b4da.json", "verdict": "SURVIVED"},
  {"lens": "L6-contrary", "subject_table": "gaps", "subject_key": "GAP-1038",
   "claim_attacked": "nothing on buildings by the European organisations of disabled people was listed",
   "method": "Not attacked by a second search: no web search was run in this pass, so whether a shorter or differently worded query finds their papers is untested; only the counts of searches in GAP-1038 and GAP-1040 were recomputed and hold.",
   "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "L8-query-shape", "subject_table": "search_executions", "subject_key": "598-609",
   "claim_attacked": "each search's results_found is the length of its saved result list",
   "method": "counted the URLs in each of the twelve saved lists and compared with results_found: equal in all twelve; the query shapes themselves were not tried another way",
   "artefact": "retrieval-log/session_2026-12-26-research-run-18-eu-en/ff9e99bcab5f672f.json and the other eleven", "verdict": "SURVIVED"},
  {"lens": "S4-sequence", "subject_table": "source_value_extractions", "subject_key": "5887",
   "claim_attacked": "a row changed after it was read was read again as it stands, and no live row went unread",
   "method": "parsed the seven reader reports: the six failed rows are retired, their replacements have ok=true in a later report, and every live row of the run appears in a report",
   "artefact": "scratchpad/session_2026-12-26-research-run-18-eu-en/work/again_1_out.json", "verdict": "SURVIVED"},
  {"lens": "S3-containment", "subject_table": "extraction_relations", "subject_key": "run-17 spot repairs",
   "claim_attacked": "run 17's 21 hand-repaired cells stand as logged",
   "method": "read every logged cell back from the database: 21 of 21 equal the logged 'after'; the two migrations were inspected by statement counts per table",
   "artefact": "scratchpad/session_2026-12-26-research-run-17-low-vision-and-failures/spot-repairs.jsonl", "verdict": "SURVIVED"},
  {"lens": "S3-containment", "subject_table": "base_parameters", "subject_key": "6, 9, 68",
   "claim_attacked": "the directions session's hand repairs stand as logged and are warranted",
   "method": "read the three cells back (equal to the last logged value) and read the rationale of parameters 6, 9 and 68 for the quote that states each direction",
   "artefact": "scratchpad/session_2026-12-26-directions-from-sources/spot-repairs.jsonl", "verdict": "SURVIVED"},
  {"lens": "L1-existence", "subject_table": "source_locators", "subject_key": "REF-01231",
   "claim_attacked": "the two new leads and the twelve search artefacts resolve",
   "method": "found both leads' authors and titles in the brochure's text; all twelve search artefacts are tracked files",
   "artefact": "retrieval-log/session_2026-12-26-research-run-18-eu-en/64a581c9dca20132-full-text.txt", "verdict": "SURVIVED"}
]
```