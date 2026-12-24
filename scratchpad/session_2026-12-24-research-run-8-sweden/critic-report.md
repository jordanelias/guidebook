ADVERSARIAL PASS — research run 8 (Sweden) at f06a94b1, and the run-7 repairs. Read-only; nothing in the repository was written by me. (The harness hook appended my shell calls to `scratchpad/session_2026-12-24-research-run-8-sweden/commands.jsonl` because `scratchpad/CURRENT` names that folder; lines after 14:53 UTC are mine, not the run's.)

Method notes: the database was read as `file:data/guidebook.db?mode=ro` and as a copy in my own scratch folder; the engine (`scripts/assess/assess_cell.py`) was run only on throw-away copies there. Five diagram pages the run holds no render of were rendered by me from the committed PDF into `/tmp/claude-0/s/141624334702/scratchpad/rend/` and looked at.

---------------------------------------------------------------
FINDINGS, WORST FIRST
---------------------------------------------------------------

**1. HIGH — a second-hand figure is credited to whoever repeats it, at the repeater's tier (L4-tier, L7-recognition). SUBJECT A.**
- Artefact: `source_value_extractions` rows 2210, 2211, 2212, 2220, 2233, 2234, 2235, 2236, 2237, 2248, 2249, 2250 (REF-01173, echo of SS 91 42 21) and 2180 (REF-01172, echo of the road authority's VGU).
- Claim: `root_type='untraced'` plus `echo_of` keeps these from being read as the federation's or the association's own.
- Failure: all thirteen have `figure_role='claim'`. The engine gathers on `figure_role IN ('claim','derived')` and reads neither `root_type` nor `echo_of` (`grep -n "untraced\|echo" scripts/assess/assess_cell.py` prints nothing). Parameter 92 x MOB has exactly one row, 2220 (the standard's 0.8 m), and the engine returns `governing_refs ['REF-01173']`, tier 2.
- Worst cases, read against the text:
  - 2211 and 2212 (600 mm and 700 mm for a helper beside a bed) are the standard's. The federation says on p. 17 that 0.8 m "är det minimiutrymme som krävs" and on p. 19 that 600 mm is "för liten plats för en hjälpare" (its own rows 2213 and 2239). The tier-2 voice of disabled people is made to carry a figure it calls too small.
  - 2210 (1200 mm beside the bed): the federation demands "de 130 centimetrarna – minst" (row 2216).
  - 2180 (kerb 4 to 6 cm, the road authority's): the association's own demand is 6 to 8 cm (row 2177). Both now stand as REF-01172's tier-2 claims on the contested parameter 49.
- Nothing reaches a page today only because parameters 5, 48, 49, 55, 91 and 92 have no `accessibility_direction`. Setting one turns this live with nothing going red. GAP-860 says the figures "are not independent"; a gap does not stop the engine.
- The four proposals of SOU 2019:68 (2207, 2208, 2228, 2229) were given `figure_role='finding'` and so do not govern. The run knew the distinction and applied it to the inquiry only.
- Command: `cp data/guidebook.db $X/g.db; python3 scripts/assess/assess_cell.py --db $X/g.db --emit-sql $X/e.sql --parameter-id 92 --slug residential-kitchen-and-task-surfaces --identity MOB --session scratch --stamp '2026-12-24 16:00:00' --report-json $X/r.json` then read `governing_refs`.

**2. HIGH — the run-7 repair put three countries' building rules into the tier-2 band under REF-01161, and one Swedish norm now stands under two tier-2 sources (L3-independence). SUBJECT B.**
- Artefact: `scripts/migrations/data_20261224140752_2026-12-24-research-run-7-topics-no.sql`; rows 1968 and 1969 (new, finding 632), 1899; REF-01161 regraded tier 3 grey to tier 2 `standard_eb` (finding 627).
- Failure: on parameter 5 (turning circle) REF-01161's only value-supplying rows are 1899 (Finland 150 cm), 1968 (Denmark 130 cm) and 1969 (Sweden 130 cm). All are `claim`, `untraced`, each a regulation as the report lists it at second hand ("Danmark og Sverige har krav om minimum korridorbredde og snusirkel på 130 cm i boliger", PDF p. 70–71). Its own measured row 1892 is a `finding`. The engine lists REF-01161 as governing for parameter 5 x MOB. Regulation figures, tier 6 and "walled off from full-strength anchoring", enter at tier 2 through a Norwegian laboratory's discussion chapter.
- Double count: the Swedish 130 cm is now row 1969 (via REF-01161) and row 2237 (via REF-01173, "vänddiameter på 130 cm" of SS 91 42 21, to which the Swedish rule's advice refers), beside the federation's own 2214 and 2216. `v_value_independence` leaves untraced rows out of its count; `governing_refs` does not.
- The same sentence gives a least corridor width for Denmark and Sweden; only the turning circle was filed.
- Command: `select extraction_id,figure_role,root_type,jurisdiction,claimed_value from source_value_extractions where parameter_id=5 and ref_id='REF-01161' and retired_at is null`; engine as in finding 1 with `--parameter-id 5 --slug accessible-circulation-geometry`.

**3. MEDIUM — "read on the page render" for diagrams of which no render exists (L1-existence). SUBJECT A.**
- Artefact: `source_scans` 200 notes ("The diagrams were read on page renders: 2, 4, 7, 9, 10, 11, 16 to 26"); rows 2124 (Diagram 17), 2173 and 2174 (Diagram 24); GAP-084 `resolution_ref` (names Diagrams 16, 17, 24).
- Failure: the manifest and the folder hold eleven renders, zero-based 19, 22, 29, 35, 52, 53, 54, 56, 57, 59, 60. Diagram 7 is on index 24, Diagram 9 on 26, 16 on 43, 17 on 45, 24 on 58. None was rendered.
- Every one of the 23 VERBATIM-EXEMPT notes ends "(page renders held: …p0019.png; …p0022.png; …p0029.png)" whatever diagram it names, so the pointer does not resolve to the drawing read.
- I rendered 43, 45 and 58 and looked: the three values (1500 x 1500; 2400; 2500) are right. The figures are true; the evidence trail for them is not there.
- Command: `grep page.render retrieval-log/session_2026-12-24-research-run-8-sweden/manifest.jsonl | grep -o 'index [0-9]*'` against `grep -n '^Diagram' …/0e5d4dee25b341f4-full-text.txt` by page.

**4. MEDIUM — figures the payloads state that no row carries (L2-fidelity, standing subject 4). SUBJECT A.**
- REF-01173, the inquiry's §2, §3, §6, §8, §9 as quoted on pp. 15–19. Clause rows exist; extractions do not (`claim_text like '%1,1 meter%'` and the like return nothing):
  - movement space at the entrance door, at least 1.3 m in diameter;
  - corridors at least 1.1 m wide (parameter 4 is held);
  - 1.2 m at a right-angled turn;
  - 0.7 m at the foot of the bed;
  - 1.2 m passage in the kitchen;
  - the meal space of 0.8 x 1.4 m;
  - "vändradie om 1,3 meter" — a radius, where the standard gives a diameter of 130 cm.
- REF-01172:
  - "Omkring tre femtedelar … hade en nedfasad kant" has no row of its own; it sits in the `setting` of 2201, a harm row about 18 crossings.
  - The sign for crossings without signals (section 2.2: the demand, the finding that a majority had one, and the crossings with neither signal nor sign) has nothing; observation 704 was adjudicated NOT-OURS.
  - Stenungsund, where the pedestrian must switch the signal on, has nothing.
- REF-00992, read off the renders:
  - Diagram 4 gives the corduroy rib as 6 mm high, 20 mm wide, 30 mm gap. Parameter 19 (tactile rib height) exists; no row. GAP-863 says the unfiled figures have none "because no parameter holds the quantity", which is false for this one.
  - Diagram 20: mirror from 600 mm to 1600 mm min. Diagram 18: 140–160 mm. Diagram 17: "1500mm min." beside the bed and "700mm min." between beds.
  - GAP-084's resolution says the turning squares of Diagrams 16, 17, 18 and 22 to 25 are "filed under parameter 5". Rows exist for 11, 17 and 18 only (2081, 2124, 2154). The squares of 16, 23, 24 and 25 are on the pages (looked at) and have no row.
- Command: `select extraction_id,source_section from source_value_extractions where ref_id='REF-00992' and parameter_id=5 and retired_at is null`.

**5. MEDIUM — harm statements with no row, and harm flags that never left zero (S1-harm-reached-row). SUBJECT A.**
- REF-00992 "design considerations" paragraphs naming a harm to a named group that no row cites or quotes:
  - 1.23: wheelchair users "face the risk of rolling back down slopes";
  - 2.15: the footrest colliding with the return wall;
  - 2.22: people with visual impairment and glass doors;
  - 4.29: inadvertent selection of a control by visually impaired people and people with limited dexterity;
  - 4.6: not "segregated into special areas";
  - 5.3: "people whose lack of tactile sensitivity can cause them to be injured by touching hot surfaces" — present only as the `basis_text` of a link on row 2144.
- Check: `claim_text like` each phrase returns no row; 41 numbered paragraphs with a harm word are cited by no `source_section`.
- `search_executions.harm_finding` and `search_candidates.harm_finding` are 0 on all 11 searches and all 34 candidates. Searches 481 and 482 admitted sources with 38 harm rows between them. Candidate notes state harms: 563 (one in ten members aged 18–64 and one in five aged 65–85 never move in traffic alone; verified in the PDF), 567 (loops that do not work), 585.
- Command: `select harm_finding,count(*) from search_candidates where created_by_session='session_2026-12-24-research-run-8-sweden' group by 1`.

**6. MEDIUM — wrong root, role, provision, parameter or locator on named rows (L2-fidelity). SUBJECT A.**
- 2238 (toilet front edge about 70 cm from the wall): `committee_assertion`, the federation's. The paragraph opens "Enligt gällande bostadsstandard" and its neighbour 2237, from the same paragraph, is filed as the standard's. Likewise 2240 and 2241.
- 2246 ("Brukarna blir mer beroende av personal"): `untraced`, echo "the maker's study". Its own setting says "the federation's reading of the maker's drawings". The harm is the federation's criticism of that study, not the study's finding.
- 2185 and 2201 (Ronneby; Klarälvdalen 0 of 18): `committee_assertion`, though both are results of the survey like the rows around them (`participatory_finding`).
- 2204 ("Många personer med en synnedsättning upplever stor otrygghet när de vistas i trafikmiljö"): filed under the provision "street crossing with sound and light signals", which the sentence does not mention.
- 2159 and 2160 (rim of a washbasin, 720–740 and 780–800 mm): filed under parameter 29 "work surface height" ("top of a table, counter or work surface"). A basin rim would be weighed against desks and counters.
- 2193 and 2195, and observation 700: locator "Bilaga 2, PDF p. 8". Annex 2 is p. 15; p. 8 is section 2.4.
- 2058 (`<= 100 mm` protrusion): the clause says what projects by more than 100 mm gets a guard rail. It is a trigger, not a limit; only the setting says so.

**7. MEDIUM — `sessions/LATEST-RESEARCH` names a file that does not exist (L1-existence). SUBJECT A.**
- The commit moved the pointer to `session_2026-12-24-research-run-8-sweden.md`. `ls sessions | grep run-8` is empty, and no attestation for the run exists (`ls attestations | grep -i run-8` is empty).
- The run's open questions, including the grade of REF-01172, therefore have no record anywhere.

**8. MEDIUM — OD-179 is not in the ledger; finding 640 was closed as REPAIRED (L1-existence). SUBJECT B.**
- `git grep -c 'OD-179' -- references governance sessions decisions CLAUDE.md` prints only `sessions/session_2026-12-24-research-run-7-topics-no.md:2`.
- `references/project-standards.md` ends at OD-178. The register OD-172 to OD-178 lives there; a session reading its tail will issue OD-179 again. The brief I was given also assumes it is there.
- `sessions/` is hidden from the Grep tool; I searched with `git grep`.

**9. MEDIUM — reassuring findings left out (L6-contrary). SUBJECT A.**
- REF-01173's nine floor plans give favourable verdicts as well as unfavourable. Examples: "Parsängen är tillgänglig och användbar för person med rollator eller rullstol" (66 m2); "18M förvaring samt städskåpet tillgängligt"; "plats vid matbordet för 6 personer varav en person i rullstol"; the designers' choice of an 80 cm worktop "för anpassning till rullstolsburnas behov"; "Rätt planerat är ett vinkelkök en funktionell lösning".
- The rows carry the unfavourable ones (2222, 2224, 2225, 2227, 2230–2232, 2252) and none of these.
- Also absent: the critique of the turning-seat study's sample ("Ingen av brukarna är helt beroende av rullstol"; "det framför allt blivit något bättre för personalen").
- REF-01172: at least 50 of 80 signals loud enough and at least 49 with an arrow are given only as their complement (2183, 2184).

**10. LOW to MEDIUM — bibliographic fields not as the payload has them, or with no payload at all (L1-existence). SUBJECT A.**
- REF-01172 author 4 is stored "Pettersson". The title page byline reads "Jimmy Petterson"; only the e-mail local part on the same page has the double s. The loader typed it (`work/sources.py`); no note records the choice.
- REF-01173 is signed (p. 33) "Styrelsen, gm Lars Hagström, ordförande", with "Mai Almén, medlem i FÖR, Arkitekt, sakkunnig i tillgänglighet". Only the corporate author is stored; scan 199 says the page was "left out". The federation's members are disabled people and the letter says it was drawn up with member experts; the one named member is not credited.
- Candidates 571 ("25 August 2023"), 574 ("22 August 2023") and 577 ("28 March 2024") carry dates for documents that returned 404 or 403. The saved result files hold title and URL only (`{k for r in results for k in r}` is `{'title','url'}`).
- Candidate 584 is titled "Slutrapport BBT3 om trappsteg" from the file name. The retrieved PDF's cover reads "Tillgänglighetsproblem orsakade av trappsteg: En fallstudie i flerfamiljshus" (TVBP 3103).
- Candidate 563's title says 2018; its own note says the year is not printed on the pages seen.

**11. LOW to MEDIUM — search and candidate notes that the saved files cannot bear out (L2-fidelity). SUBJECT A.**
- Candidates 558, 561, 568, 575, 580, 584 and 585 rest on "the search tool's summary", which is in no saved artefact. This is run 7's finding 633, repeated one run later.
- Search 489's note names "BFS 2024:11"; the string is not in `5f9cf9a285c855f9.json`.
- Searches 483 and 485: on-topic results in English are neither staged nor mentioned. In `7b7e028ef3f87887.json`, items 4, 6, 7 (RNID "accessible indoor spaces"; "Hearing loss and the built environment"). In `b3651dab08b1cfbe.json`, items 8, 10, 11, 12, 15 (sensory needs of autistic people in housing; PMC12122908; "Ten questions concerning autism and auditory accessibility in buildings"). `results_screened` equals `results_found` on both.

**12. LOW — terms and parameters (L2-fidelity). SUBJECT A.**
- TERM-361 is named "mirror" and defined as the mirror of a lift car; the name will take any mirror (TERM-185 and TERM-224 are held).
- TERM-360 "door entry systems" overlaps TERM-261 "video intercom", itself defined as "a door entry system that…".
- Canonical names copied with plural and article from the page: "dimensions of the lift cars", "dimensions of the designated parking bays", "heat emitters", "wide angle viewers", "wheelchair spaces".
- Definitions that state their answer: TERM-338 ("standing always at the same place"), TERM-362 ("without feeling that it burns"), TERM-363 ("set at the eye level of people seated and standing").
- Parameters 91, 94, 95 and 96 each hold a width and a length as rows of one quantity (2235 and 2236; 2087 and 2088; 1992 and 1993), told apart only in `setting` prose. Bedroom length and width are two terms (TERM-258, TERM-283).

**13. LOW — a connection says more than its row (L2-fidelity).** CON-0036: "a door opened beyond 90 degrees gives more passage, but a seated person cannot pull it shut again". The source (row 2206) says "oerhört tungt och kräver både precision och styrka", and nowhere that a wider angle gives more passage.

**14. LOW — a lens link chosen by the reader (L5-population).** Row 2097 gives identity links MS and PAIN for "those easily fatigued". The clause names no condition, and two of many were picked. The need A-EFFORT and d455 are warranted by the words.

**15. LOW — a stale count in run 7's record (L2-fidelity). SUBJECT B.** `qc-report.md` line 52: "47 cells were changed by hand (49 lines in `spot-repairs.jsonl`)". `grep -c '' spot-repairs.jsonl` is 52, over 50 distinct cells, and the migration inserts 52 `gap_handfixes`. The session record's "47 … and three by the author" reconciles the cells; the report does not.

**WITHHELD FOR THE OWNER (doctrine, not fact):**
- **REF-01161 at tier 2 (L4-tier).** The repair moved a commissioned primary measurement study of a university college's laboratory from grey to tier 2 `standard_eb`, on the recorder's unratified reading under OD-175. The owner's words there are "institutes are basically formalized funded overseen advocacy groups". The row's own previous grey reason said the laboratory "is not a disability institute". The engine now reads a user trial as "G6:standard_eb@T2=synthesis-tier". It is not among the five sources I was told to leave. No OD was put.
- **REF-01172 at tier 2 (L4-tier).** A survey carried out by members of the blind association is filed `standard_eb`, with no `co1_provenance`, while its rows carry `root_type='participatory_finding'`. Whether a disabled people's organisation's own member-run survey is co-produced evidence is the question OD-178 asks of a guide. It was not put.

---------------------------------------------------------------
NULLS
---------------------------------------------------------------
- [NULL: verbatim quotes, all 309 live rows of this run on REF-00992, REF-01172 and REF-01173, and all 142 run-7 rows on REF-01161, REF-01162 and REF-01106, each `claim_text` and each qualitative `claimed_value` matched against the full texts with whitespace and hyphenation removed — examined, nothing found; the only misses are the 23 declared drawing rows]
- [NULL: the 23 VERBATIM-EXEMPT values against the page images (Diagrams 2, 4, 11, 17, 18, 19, 20, 23, 24, 25 looked at; 17 and 24 on my own renders) — examined, every value, unit and comparator matches the drawing]
- [NULL: the 22 amended older rows (168–181, 187–191, 228, 232, 233) against Table 2, 0.26, 1.11, 1.13, 1.26, 3.10, 3.14 — examined, nothing found; 19 old links retired, all stamped]
- [NULL: containment, every table of HEAD's database against the database at b1b7cb7e, row by row — examined, every changed row is stamped with this session except `connection_targets` (31 rows, the table has no session column) and `data_migrations`; `user_version` unchanged]
- [NULL: admission edges — REF-01173 is item 2 of search 481's saved list, REF-01172 item 4 of search 482's — examined, nothing found]
- [NULL: order of planning and firing, `commands.jsonl` — each of the eleven dry-run plans with its prior precedes its WebSearch by 5 to 9 seconds — examined, nothing found; the issue-register line about the shell function is accurate]
- [NULL: the 90 English renderings of the Swedish quotes, read against the Swedish — examined, nothing found]
- [NULL: population notes of REF-00992 (BS 8300, trials of 1997 and 2001, Reading), REF-01172 (23 groups, at least 24 municipalities, southern half) and the run-7 note on REF-01106 — examined, nothing found]
- [NULL: CONF-0003 — the earlier evidence text is kept whole and the addition matches p. 5 and p. 15 of REF-01172 — examined, nothing found]
- [NULL: run-7 spot repairs, all 52 lines against the live cells — 50 equal; the 2 that differ are cells repaired twice, the later line standing — examined, nothing found]
- [NULL: run-7 rows 1949–1967 and 1970–1979 against the Norwegian texts; the bibliographic fields of REF-01161 and REF-01162 against their title pages (authors, report number, ISBN) — examined, nothing found beyond finding 2]
- [NULL: candidate notes checked against retrieved PDFs — 555 (31 of 290; Erdtman), 556 (12 October 2026), 557 (lifts below four storeys, attics), 563, 568 (HRF asks for sound class A) — examined, true]
- [NULL: connections CON-0035, 0037, 0038, 0039 against their rows — examined, nothing found]
- [NULL: economics — not examined, by the owner's order]

Files that matter:
- /home/user/guidebook/scripts/migrations/data_20261224145252_2026-12-24-research-run-8-sweden.sql
- /home/user/guidebook/scripts/migrations/data_20261224140752_2026-12-24-research-run-7-topics-no.sql
- /home/user/guidebook/retrieval-log/session_2026-12-24-research-run-8-sweden/9dbbb4b9a6c78141-full-text.txt
- /home/user/guidebook/retrieval-log/session_2026-12-24-research-run-8-sweden/c02bbacd03f4ae45-full-text.txt
- /home/user/guidebook/retrieval-log/session_2026-12-24-research-run-8-sweden/manifest.jsonl
- /home/user/guidebook/retrieval-log/session_2026-10-30-rest-landing-parameter/0e5d4dee25b341f4-full-text.txt
- /home/user/guidebook/retrieval-log/session_2026-12-24-research-run-7-topics-no/a3da4a3d308e380c-full-text.txt
- /home/user/guidebook/scripts/assess/assess_cell.py
- /home/user/guidebook/sessions/LATEST-RESEARCH
- /home/user/guidebook/scratchpad/session_2026-12-24-research-run-7-topics-no/qc-report.md
- /tmp/claude-0/s/141624334702/scratchpad/rend/p0043.png, /tmp/claude-0/s/141624334702/scratchpad/rend/p0045.png, /tmp/claude-0/s/141624334702/scratchpad/rend/p0058.png (my renders of the pages the run holds none of)

```json adversarial-findings
[
  {"lens": "L4-tier", "subject_table": "source_value_extractions", "subject_key": "2220",
   "claim_attacked": "a figure REF-01173 repeats from the housing standard SS 91 42 21 is not weighed as the federation's own tier 2 figure",
   "method": "ran assess_cell.py on a scratch copy for parameter 92 x MOB, whose only row is 2220 (claim, untraced, echo of the standard): governing_refs is REF-01173; the engine reads neither root_type nor echo_of. Same shape on rows 2210, 2211, 2212, 2233-2237, 2248-2250 and on 2180 of REF-01172",
   "artefact": "scripts/assess/assess_cell.py", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L7-recognition", "subject_table": "source_value_extractions", "subject_key": "2211",
   "claim_attacked": "the federation of disabled people would recognise the 600 mm and 700 mm helper space, and the 1200 mm beside the bed, as figures it puts forward",
   "method": "read pp. 16-19 of the full text: the federation calls 0.8 m the least a helper needs, calls 600 mm too little for a helper, and demands at least 130 cm beside the bed; rows 2210-2212 are value-supplying claims under its ref_id",
   "artefact": "retrieval-log/session_2026-12-24-research-run-8-sweden/9dbbb4b9a6c78141-full-text.txt pp. 16-19", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L3-independence", "subject_table": "source_value_extractions", "subject_key": "1969",
   "claim_attacked": "the Swedish 130 cm turning circle stands once, and the rows the run-7 repair added for Denmark and Sweden do not make REF-01161 a tier 2 voice for regulation figures",
   "method": "listed REF-01161's rows on parameter 5: its only claims are 1899, 1968, 1969, all untraced regulation echoes; the engine names REF-01161 governing for parameter 5 x MOB; the same Swedish norm is row 2237 under REF-01173",
   "artefact": "scripts/migrations/data_20261224140752_2026-12-24-research-run-7-topics-no.sql and retrieval-log/session_2026-12-24-research-run-7-topics-no/a3da4a3d308e380c-full-text.txt PDF pp. 70-71", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L1-existence", "subject_table": "source_scans", "subject_key": "200",
   "claim_attacked": "Diagrams 7, 9, 16, 17 and 24 of REF-00992 were read on page renders, and each VERBATIM-EXEMPT row points at the render it was read from",
   "method": "mapped each diagram to its PDF page from the full text and compared with the eleven renders in the manifest and folder: indices 24, 26, 43, 45, 58 were never rendered; all 23 exempt notes cite the same three files; rendered 43, 45, 58 myself and found the stored values of rows 2124, 2173, 2174 correct",
   "artefact": "retrieval-log/session_2026-12-24-research-run-8-sweden/manifest.jsonl", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "source_scans", "subject_key": "199",
   "claim_attacked": "every figure the three payloads state for a held concept has an extraction (standing subject 4, one sample per source)",
   "method": "searched claim_text, setting and claimed_value for figures read in the texts and on the renders: REF-01173's quoted proposal figures (1.3 m, corridor 1.1 m, 1.2 m, 0.7 m, radius 1.3 m) have clauses and no rows; REF-01172's three fifths with a bevelled edge and its sign section have none; REF-00992's Diagram 4 rib height 6 mm (parameter 19 exists) and the turning squares of Diagrams 16, 23, 24, 25 have none though GAP-084 says they were filed",
   "artefact": "retrieval-log/session_2026-12-24-research-run-8-sweden/9dbbb4b9a6c78141-full-text.txt and 0e5d4dee25b341f4.p0022.png", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "2238",
   "claim_attacked": "root, role, provision, parameter and locator of each row say what the source says",
   "method": "read each row against its paragraph: 2238, 2240, 2241 credited to the federation inside a paragraph headed by the standard; 2246 rooted in the maker's study though it is the federation's criticism; 2185 and 2201 survey results marked committee_assertion; 2204 under a provision its sentence does not name; 2159 and 2160 basin rim under work surface height; 2193 and 2195 located 'Bilaga 2, PDF p. 8'",
   "artefact": "retrieval-log/session_2026-12-24-research-run-8-sweden/c02bbacd03f4ae45-full-text.txt and 9dbbb4b9a6c78141-full-text.txt", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S1-harm-reached-row", "subject_table": "search_candidates", "subject_key": "563",
   "claim_attacked": "harms the sources and the search results state reached a flagged row",
   "method": "listed REF-00992 paragraphs with a harm word that no source_section cites (1.23, 2.15, 2.22, 4.29, 4.6, 5.3) and searched the rows for their words; counted harm_finding on the run's 11 searches and 34 candidates: all 0, though notes of 563, 567 and 585 state harms and searches 481 and 482 admitted sources with 38 harm rows",
   "artefact": "retrieval-log/session_2026-10-30-rest-landing-parameter/0e5d4dee25b341f4-full-text.txt", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L1-existence", "subject_table": null, "subject_key": "sessions/LATEST-RESEARCH",
   "claim_attacked": "the session record that LATEST-RESEARCH names exists",
   "method": "read the pointer and listed sessions/ and attestations/: no file for run 8 in either",
   "artefact": "sessions/LATEST-RESEARCH", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L1-existence", "subject_table": "adversarial_findings", "subject_key": "640",
   "claim_attacked": "OD-179 is registered, as finding 640's disposition REPAIRED says",
   "method": "git grep for OD-179 across references, governance, sessions, decisions and CLAUDE.md: only the run-7 session record; the ledger's series ends at OD-178",
   "artefact": "references/project-standards.md tail from line 10393", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L6-contrary", "subject_table": "source_value_extractions", "subject_key": "2252",
   "claim_attacked": "REF-01173's and REF-01172's rows carry the favourable findings as well as the unfavourable",
   "method": "read the nine floor-plan reviews on pp. 24-32 and section 2.1 of the survey: favourable verdicts on beds, storage, tables and the 80 cm worktop, and the counts of signals found sufficient, have no rows; only their unfavourable counterparts do",
   "artefact": "retrieval-log/session_2026-12-24-research-run-8-sweden/9dbbb4b9a6c78141-full-text.txt pp. 24-32", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L1-existence", "subject_table": "evidence_source_authors", "subject_key": "499",
   "claim_attacked": "stored bibliographic fields are as the fetched payloads have them",
   "method": "read the title page and p. 33: author 4 stored Pettersson where the byline prints Petterson; REF-01173's named signatories not stored; candidates 571, 574, 577 carry dates for documents never retrieved and absent from the title-and-URL result files; candidate 584's title is not the retrieved cover's",
   "artefact": "retrieval-log/session_2026-12-24-research-run-8-sweden/c02bbacd03f4ae45-full-text.txt p. 1", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "search_candidates", "subject_key": "568",
   "claim_attacked": "search and candidate notes are true to the saved result files",
   "method": "printed all eleven result files against the notes: seven candidate notes rest on a search summary saved nowhere; search 489's 'BFS 2024:11' is not in its file; searches 483 and 485 leave on-topic English results unstaged and unmentioned",
   "artefact": "retrieval-log/session_2026-12-24-research-run-8-sweden/b3651dab08b1cfbe.json and 7b7e028ef3f87887.json", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "terms", "subject_key": "TERM-361",
   "claim_attacked": "the thirty new terms are real, distinct from held ones and say what the thing is and no more",
   "method": "listed the new terms beside held terms sharing a word: 'mirror' is generic over a lift-car definition; 'door entry systems' overlaps TERM-261; three definitions state their answer; parameters 91, 94, 95, 96 join width and length",
   "artefact": "scripts/migrations/data_20261224145252_2026-12-24-research-run-8-sweden.sql", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "connections", "subject_key": "CON-0036",
   "claim_attacked": "each connection is true to its figures",
   "method": "read the five descriptions against their rows: CON-0036 says a seated person cannot pull the door shut and that a wider angle gives more passage, where row 2206 says extremely heavy and nothing of passage; the other four hold",
   "artefact": "retrieval-log/session_2026-12-24-research-run-8-sweden/9dbbb4b9a6c78141-full-text.txt p. 15", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L5-population", "subject_table": "extraction_lens_links", "subject_key": "2097",
   "claim_attacked": "each disability link names a group the clause serves",
   "method": "read the basis_text and basis_reason of the inferred links: MS and PAIN identities are attached to 'those easily fatigued', which names no condition",
   "artefact": "retrieval-log/session_2026-10-30-rest-landing-parameter/0e5d4dee25b341f4-full-text.txt para 3.38", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": null, "subject_key": "qc-report.md",
   "claim_attacked": "run 7's quality-control report counts its hand fixes correctly",
   "method": "counted spot-repairs.jsonl: 52 lines over 50 cells, against the report's 49 lines and 47 cells; the migration inserts 52 gap_handfixes",
   "artefact": "scratchpad/session_2026-12-24-research-run-7-topics-no/qc-report.md line 52", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01161",
   "claim_attacked": "a commissioned primary measurement study of a university college's laboratory is tier 2 standard_eb under OD-175",
   "method": "read the row's correction history and the ledger: the regrade rests on the recorder's unratified reading; the owner's words define an institute as a formalised advocacy group; the row's own earlier reason said the laboratory is not a disability institute; no question was put",
   "artefact": "references/project-standards.md, 'Owner answer 2026-12-24 (fifth)'", "verdict": "WITHHELD-FOR-OWNER"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01172",
   "claim_attacked": "a survey carried out by members of the blind association is tier 2 standard_eb and not co-produced evidence",
   "method": "compared the source row (no co1_provenance) with its rows' root_type participatory_finding and with the open OD-178, which asks the same of a guide; the run put no question and has no session record",
   "artefact": "references/project-standards.md, 'Registration 2026-12-24 - OD-178'", "verdict": "WITHHELD-FOR-OWNER"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "REF-00992, REF-01172, REF-01173",
   "claim_attacked": "every quote and value of the run's rows is in the payload as stored",
   "method": "matched claim_text and qualitative claimed_value of all 309 live rows against the three full texts; looked at the page images for the 23 drawing rows; did the same for 142 run-7 rows",
   "artefact": "retrieval-log/session_2026-12-24-research-run-8-sweden/9dbbb4b9a6c78141-full-text.txt and the other two full texts and eleven renders", "verdict": "SURVIVED"},
  {"lens": "L1-existence", "subject_table": "search_admissions", "subject_key": "481, 482",
   "claim_attacked": "each admitted source was listed by the search its admission edge names",
   "method": "found REF-01173's URL as item 2 of search 481's saved list and REF-01172's as item 4 of search 482's",
   "artefact": "retrieval-log/session_2026-12-24-research-run-8-sweden/ea405c0d76a5e3a9.json and 91731f8aa246ccf4.json", "verdict": "SURVIVED"},
  {"lens": "L5-population", "subject_table": "extraction_lens_links", "subject_key": "2033",
   "claim_attacked": "the link of the 600 mm second handrail to people of short stature is the document's and not the reader's",
   "method": "read para 1.36, which gives the second handrail 'for use by children and people of short stature'; also checked BLIND, DEAF, ID and LMB links of rows 2140, 2143, 2166 against their clauses",
   "artefact": "retrieval-log/session_2026-10-30-rest-landing-parameter/0e5d4dee25b341f4-full-text.txt para 1.36", "verdict": "SURVIVED"},
  {"lens": "L8-query-shape", "subject_table": "gaps", "subject_key": "GAP-859, GAP-862",
   "claim_attacked": "the zero yields for occupational therapists' and neurodivergent people's organisations are recorded as thin and not as absence",
   "method": "read the result files of searches 485, 487, 488 and the two gaps: both gaps say 'Thin, not proven absent' and the long many-name queries bear that reading out",
   "artefact": "retrieval-log/session_2026-12-24-research-run-8-sweden/b3651dab08b1cfbe.json and a8e14f885b7a4b05.json", "verdict": "SURVIVED"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "evidence_population_match", "subject_key": "session_2026-12-24-resea-REF-01172-BLIND",
   "claim_attacked": "the five new population notes and run 7's note on REF-01106 are true to the payloads",
   "method": "read each note against the text: 23 groups, at least 24 municipalities, southern half, no count of surveyors (REF-01172); BS 8300 and the trials of 1997 and 2001, Reading (REF-00992); consultation with member experts (REF-01173)",
   "artefact": "retrieval-log/session_2026-12-24-research-run-8-sweden/c02bbacd03f4ae45-full-text.txt pp. 4-6", "verdict": "SURVIVED"},
  {"lens": "S3-containment", "subject_table": null, "subject_key": null,
   "claim_attacked": "the run changed nothing outside its own rows",
   "method": "extracted the database at b1b7cb7e and compared every table row by row with HEAD: every added or changed row carries this session's stamp, save connection_targets (no session column) and data_migrations; CONF-0003 keeps its earlier evidence whole",
   "artefact": "scripts/migrations/data_20261224145252_2026-12-24-research-run-8-sweden.sql", "verdict": "SURVIVED"},
  {"lens": "S4-sequence", "subject_table": "search_executions", "subject_key": "481-491",
   "claim_attacked": "each search was planned with its prior before it was fired, although ten read as unplanned",
   "method": "read the command ledger: each dry-run log-search with its prior precedes its WebSearch entry by 5 to 9 seconds, for all eleven",
   "artefact": "scratchpad/session_2026-12-24-research-run-8-sweden/commands.jsonl, 14:31:59 to 14:34:22", "verdict": "SURVIVED"},
  {"lens": "S1-harm-reached-row", "subject_table": "source_value_extractions", "subject_key": "1949-1967",
   "claim_attacked": "run 7's repair of finding 629 put the ramp and door harms of REF-01161 into rows that say what the report says",
   "method": "read rows 1949 to 1967 against PDF pp. 30-34, 42, 58 and 68 of the Norwegian text, including the 1+4+2+14 count at 1:10 and the table of widths at which risk was felt",
   "artefact": "retrieval-log/session_2026-12-24-research-run-7-topics-no/a3da4a3d308e380c-full-text.txt", "verdict": "SURVIVED"}
]
```