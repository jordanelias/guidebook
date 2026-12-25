# Adversarial pass on research run 15 (HEAD 651aa3de, branch claude/research-run-20261225-0245)

Read-only throughout; nothing written to the repository, no agents started. I stopped at roughly the time allowed, so several areas are sampled or untouched and are named as such below.

## Findings, worst first

### 1. MEDIUM — REF-01206: rows credit the order of 15 January 2007 for demands the sheet does not tie to it; one is marked verified
- **Rows:** `source_value_extractions` 5050 (verified), 4978, and by the same reasoning every `echo_of = 'Arrêté du 15 janvier 2007'` row of sections IV and V (4982, 4983, 4984, 5052).
- **Claim:** setting "what the order of 15 January 2007 asks for", `echo_of` the order.
- **What the source says:** the 2021 sheet (`retrieval-log/session_2026-12-25-research-run-15-topics-fr/d5ac3df2a06fc2e9-full-text.txt`, page 1) lists two references, "Arrêté du 15 janvier 2007 – Article 1 – 7°" and "NF P98-351 (mise à jour 2021)", under the plural heading "Synthèse des textes". It never says which text a given line comes from.
- **Contrary evidence the run held:** the older edition (`f999f67544f81fa7.pdf`, same folder, cited in scan 229) says of nosings in the street: "Les nez de marches sont ici visuellement traités au niveau des premières et dernières marches uniquement contrairement aux établissements recevant du public qui doivent tous être visuellement contrastés et également non glissants." That reads against the order asking for non-slip nosings in the street.
- **Why the gate missed it:** the reader inputs (`work/read_F.json`, `again_*.json`) carry no `echo_of` field, only the setting prose.
- **Command:** `pdftotext -layout retrieval-log/session_2026-12-25-research-run-15-topics-fr/f999f67544f81fa7.pdf -`

### 2. MEDIUM — REF-01207 sits at tier 2 on an assumption, and the payload does not show the publisher is an organisation of disabled people
- **Row:** `evidence_sources` REF-01207, `tier = 2`, `evidence_type = 'standard_eb'`, notes "Tier 2 as the guidance of a disability organisation (OD-176)".
- **The ruling:** the owner's words on OD-176 are "Move all four to tier 2", about four named sources. The extension to "a like document met later" is the recorder's `[ASSUMPTION: ...]` line (`references/project-standards.md` near line 10572), limited to "a letter, policy statement or method of a disability organisation".
- **What the payload shows:** a 68-page design guide by an occupational therapist and an architect. The publisher, per page 66, is "Association pour le Bien des Aveugles et malvoyants, Centre de Compétences en Accessibilité", which runs a care home and a competence centre. The thanks go to "collaborateurs" (staff). Nothing in the file says it is an organisation of blind people.
- **Consequence:** `governance/tier-system.md` line 17 puts "DPO guidelines, professional-body standards" at T2; neither is shown here. Whether the assumption stretches this far is the owner's call; that the row states it as settled is the defect.
- **REF-01206** fits the assumption on its face (a confederation of associations of blind people stating recommendations); I did not break it.

### 3. MEDIUM — GAP-996 says the searches listed "nothing with measures by people who use wheelchairs"; the run's own rows say otherwise
- **Row:** `gaps` GAP-996.
- **Against it:** `search_executions` 563 `findings_note` names "one of Valenciennes (2024) on a powered hand rim on slopes and cross slopes tried by 13 users". Candidate 734 holds that thesis as "Not read ... it may say what a slope or cross slope costs in effort". Candidate 741 (Toronto Rehab) is noted as "some find 1:12 hard and use 1:16 or 1:20".
- **Consequence:** the gap asserts an absence over a candidate nobody read. GAP-997 is worded honestly ("Thin, not proven absent"); GAP-996 is not.

### 4. LOW to MEDIUM — extraction 4986 (handrail height 0.80 to 1 m, verified): the rule was stripped on a false premise, and scan 229 overstates the older edition
- **Change made:** the second reader's correction set `echo_of` from the order to NULL, reason "an older sheet is not named in it".
- **But:** the older edition is a committed artefact of this run. It lists "à positionner entre 0,80 m et 1 m de hauteur mesurée à la verticale des nez de marches" inside section V of what it calls a "Piqûre de rappel de l'arrêté du 15 janvier 2007". The 2021 edition moves the same line under "Préconisation CFPSAA".
- **Consequence:** the two editions disagree on whose figure this is, and the row records neither the disagreement nor the rule. The brief's own reading of OD-180 is that such a figure "stays its claim, with the rule named"; no rule is named.
- **Scan 229 note** says the older edition "has the same figures". The numbers match, but the handrail rule differs: older, "une main courante intermédiaire pour les escaliers de plus de 4,20 m"; 2021, "au moins une double main courante intermédiaire".
- I did not retrieve the order itself. My recollection that it carries the 0.80 to 1.00 m height is memory, not evidence.

### 5. LOW — REF-01207 bibliographic fields: facts in the payload are missing from their own cells
- `isbn` is NULL. The payload prints "ISBN 978-2-8399-3064-2" twice (pages 66 and 68); the run typed it into `notes` instead.
- `pub_subtitle` is NULL. The cover (page 1) reads "Optimiser l'environnement visuel / Aide à la conception d'un environnement visuel".
- `pub_title` "Voir+ optimiser l'environnement visuel" is the running head (page 6 onward), not the cover text. I did not look at the cover image to see whether "Voir+" is a logo there.
- Authors hold: the cover has "Marie-Paule Christiaen-Colmez & Felix Bohn", the impressum "Marie-Paule Christiaen et Felix Bohn". Year 2020 holds ("Achevé d'imprimer en octobre 2020"). Publisher holds.

### 6. LOW — REF-01206 author rows and source-level statuses
- `evidence_source_authors` 532 (corporate "CFPSAA", author) and 535 (JAMMES, contributor) both carry `position = 1`.
- `is_corporate_primary = 0` although the only author is corporate. The same is true of REF-01072.
- All three sources still read `data_capture_status = 'pending'` after scans 227 to 229 record them read whole. REF-01072's `updated_by_session` is still the 2026-12-07 session.
- I did not check any of this against the corpus convention; treat as unproven, not as broken.
- Holds: the name is in the payload ("THIERRY JAMMES / COMMISSION ACCESSIBILITÉ"); the year holds ("mise à jour : juin 2021"); the title holds.

### 7. LOW — REF-01072: one demand recorded twice under two new parameters
- Rows 4753/4754 (parameter 145, "width of unbroken even paving", section 3.2.4, page 31) and 4755/4756 (parameter 146, "free space beside a tactile guide strip", section 2.3.6, page 18) each hold 80 and 50 cm.
- Both passages state the same thing: page 18, "fri bredde på mindst 80 cm ... og 50 cm ... med jævn belægning og fri for inventar"; page 31, "jævn belægning på mindst 80 cm på den ene side og 50 cm på den anden side af ledelinjen".
- Four verified rows for one demand of one source, split across two parameters minted in this run.

### 8. LOW — misfiled or loosely filed rows
- **4836/4837** (REF-01072, width of a ramp between a parking area and another area, 1.5 m and at least 1.0 m) are under parameter 4, "corridor width", defined as "Clear width of accessible circulation route". No ramp-width parameter exists and no gap says so.
- **4989** (REF-01206, "il faut proscrire ceux à claire-voie ou transparents") is under provision "closed stair risers"; transparent stairs are a second thing.
- **4987** (ban on flexible rails) has a setting that speaks of contrast: "contrast is called an advantage, not a duty".
- **5053** ("Les pas d'âne quant à eux sont interdits") is recorded as the confederation's own claim. The indicative "sont interdits" differs from the "doivent être proscrites" beside it and may report a rule.

### 9. LOW — REF-01206: figures the sheet states that no row carries as a value
- 4,20 m (the stair width above which a double intermediate handrail is needed) and "3 marches" (the threshold for handrails and warning strip) exist only inside setting prose.
- The table cell "Pas de main courante" (surroundings of public buildings, fewer than 3 steps, order of 8 December 2014) has no row.

### 10. LOW — search 568 `findings_note` names the admitted guide "Voir++"
The source and candidate 732 say "Voir+".

## What survived

- **Verification order.** No row among the 365 was changed after it was marked verified. Every verified row cites a report in which its id has `"ok": true`, and the setting, quote, role and subject the reader was shown equal the stored row. Artefacts: `scratchpad/session_2026-12-25-research-run-15-topics-fr/work/read_*_out.json` and `again_*_out.json`. Value, unit and comparator were not compared field by field.
- **Unrecorded figures in REF-01072 and REF-01207.** A scan of both full texts for every number with a unit that appears in no row turned up nothing material that a gap does not already name. The Danish hits (27 cm rib length, 30 mm drainage gap, 9 m curve radius, 45-degree kink) are in GAP-422 as amended and GAP-992. The scan covers a fixed list of units; drawings and unitless counts were not checked.
- **GAP-994's premise.** `base_units` has no lux and no per-mille row, so the lux figures held in words (4911, 4913, 4914, 4970) are a filed gap, not a hidden omission.
- **REF-01072 population note.** "Two members ... from the umbrella organisation of Danish disabled people's organisations and one from an organisation of older people" matches page 4: Christensen and Bak (Danske Handicaporganisationer), Saabye (Ældre Sagen).
- **REF-01207 notes.** Forty years' experience, an architect, occupational therapy as the shared first profession, staff not residents among those thanked, and light levels taken from SLG 104 all match pages 2, 5, 8 and 30.
- **Parameter 148's direction.** The quote "Handicappladserne placeres så tæt på rejsemålet som muligt, om muligt max. 30 m" is on page 52 as stored.
- **Search artefacts.** All nine files named in `search_execution_artefacts` exist in the working tree. I did not confirm with `git ls-files` that they are tracked.
- **Run 14's repairs hold.** All five cells in `scratchpad/session_2026-12-25-research-run-14-eu-fr/spot-repairs.jsonl` read back from the database exactly as logged: three declination reasons (TERM-139, TERM-342, TERM-519), the lead origin of REF-01205, and the value of extraction 33. Extraction 33 was set back to preliminary in the same statement. CON-0064's corrected arithmetic is right: 1.50 × 1.20 = 1.80 m² against a 1.50 m circle of 1.77 m². No run-14 row was changed after verification (458 rows checked). Migrations `021907` and `022637` write only what their summaries say.

## Not attacked

- The remaining settings and quotes of REF-01072's 243 rows and REF-01207's 94 rows against the page text; I sampled by figure, not row by row. The six page images were not opened.
- The 370 translations, 71 observed terms and aliases, 1526 lens links, the two extraction relations, the 171 clauses and the eleven source-slug links.
- CONF-0003's four cited extractions (4767, 4768, 4770, 4739) and any `harm_finding` cell.
- The saved search result lists against the notes of the nine searches; no search was re-run.
- Candidates 452 and 453's rewritten notes against their documents.
- Run 14: rows 37, 40 and 69, the five rewritten population notes and the eight extraction updates against their sources.
- No check or suite was run, so I make no claim about any gate's subject count.

```json adversarial-findings
[
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "5050",
   "claim_attacked": "the demand that nosings be non-slip and not overhang the riser is what the order of 15 January 2007 asks for (echo_of and setting), as are the other section IV and V rows of REF-01206",
   "method": "read the 2021 sheet whole and the older edition the run retrieved; the 2021 sheet cites two texts under 'Synthèse des textes' without saying which line comes from which, and the older edition contrasts street stairs with public buildings whose nosings must all be non-slip",
   "artefact": "retrieval-log/session_2026-12-25-research-run-15-topics-fr/f999f67544f81fa7.pdf, with d5ac3df2a06fc2e9-full-text.txt page 1",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01207",
   "claim_attacked": "REF-01207 is tier 2 by OD-176 as the guidance of a disability organisation",
   "method": "read the owner's OD-176 answer and the recorder's assumption line in references/project-standards.md, then the guide's thanks, preface, introduction and impressum; the payload shows two professionals writing for an association that runs a care home and a competence centre, and nothing shows it to be an organisation of disabled people",
   "artefact": "retrieval-log/session_2026-12-25-research-run-15-topics-fr/126f98ea2f747f04-full-text.txt, pages 2, 5, 8, 66",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L6-contrary", "subject_table": "gaps", "subject_key": "GAP-996",
   "claim_attacked": "five French searches listed nothing with measures by people who use wheelchairs",
   "method": "compared the gap text with the findings note of search 563 and with candidates 734 and 741 written by the same run; a thesis tried by 13 users on slopes and cross slopes is listed and unread",
   "artefact": "scripts/migrations/data_20261225031346_2026-12-25-research-run-15-topics-fr.sql",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "4986",
   "claim_attacked": "the handrail height of 0.80 to 1 m is the confederation's own demand with no rule to name, and the older edition has the same figures (scan 229)",
   "method": "read the older edition, which places the height inside its reminder of the order of 15 January 2007 and words the intermediate-handrail rule differently; the correction that cleared echo_of said no older sheet exists in the source",
   "artefact": "retrieval-log/session_2026-12-25-research-run-15-topics-fr/f999f67544f81fa7.pdf",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "evidence_sources", "subject_key": "REF-01207",
   "claim_attacked": "the bibliographic fields of REF-01207 are as the payload gives them",
   "method": "diffed stored fields against cover, running head and impressum; authors, year and publisher hold, but isbn is NULL while the ISBN is printed twice and typed into notes, pub_subtitle is NULL while the cover carries one, and pub_title is the running head",
   "artefact": "retrieval-log/session_2026-12-25-research-run-15-topics-fr/126f98ea2f747f04-full-text.txt, pages 1, 6, 66, 68",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "evidence_source_authors", "subject_key": "535",
   "claim_attacked": "the author rows and source-level statuses of REF-01206 are well formed",
   "method": "read the rows; two rows hold position 1, is_corporate_primary is 0 beside a sole corporate author, data_capture_status is pending after a whole read; not compared with the corpus convention",
   "artefact": "retrieval-log/session_2026-12-25-research-run-15-topics-fr/d5ac3df2a06fc2e9-full-text.txt, page 5",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "4836",
   "claim_attacked": "rows are filed under the parameter or provision their quote is about",
   "method": "read parameter definitions against quotes; ramp width (4836, 4837) is under corridor width with no gap, transparent stairs (4989) under closed risers, 4987's setting speaks of contrast, 5053 records 'sont interdits' as the confederation's own claim",
   "artefact": "retrieval-log/session_2026-12-07-visual-aids-wayfinding-3/e27faca0837052a9-full-text.txt, page 54, and d5ac3df2a06fc2e9-full-text.txt pages 3 and 5",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "4982",
   "claim_attacked": "REF-01206 was read whole and its figures are carried by rows",
   "method": "read all five pages against all 29 rows; 4,20 m and the 3-step thresholds stand only in setting prose and the table cell 'Pas de main courante' has no row",
   "artefact": "retrieval-log/session_2026-12-25-research-run-15-topics-fr/d5ac3df2a06fc2e9-full-text.txt, pages 2 and 4",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "search_executions", "subject_key": "568",
   "claim_attacked": "the findings note of search 568 names the guide it admitted",
   "method": "compared the note with the source title and candidate 732; the note says 'Voir++'",
   "artefact": "retrieval-log/session_2026-12-25-research-run-15-topics-fr/126f98ea2f747f04-full-text.txt",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "source_scans", "subject_key": "227",
   "claim_attacked": "REF-01072 and REF-01207 were read whole: no figure the payload states is absent from both the rows and the gaps",
   "method": "scanned both full texts for every number with a unit from a fixed list and matched each against row text, then against GAP-422, GAP-992 and GAP-994; the Danish misses (27 cm, 30 mm, 9 m, 45 degrees) are named in the gaps; drawings and unitless counts not covered",
   "artefact": "retrieval-log/session_2026-12-07-visual-aids-wayfinding-3/e27faca0837052a9-full-text.txt, and 126f98ea2f747f04-full-text.txt of this run",
   "verdict": "SURVIVED"},
  {"lens": "L3-independence", "subject_table": "source_value_extractions", "subject_key": "4753",
   "claim_attacked": "rows 4753/4754 (parameter 145) and 4755/4756 (parameter 146) record different demands of REF-01072",
   "method": "read both passages; pages 18 and 31 each ask for 80 and 50 cm of even, free paving beside the guide line, so one demand of one source stands as four verified rows under two parameters",
   "artefact": "retrieval-log/session_2026-12-07-visual-aids-wayfinding-3/e27faca0837052a9-full-text.txt, pages 18 and 31",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L1-existence", "subject_table": "search_execution_artefacts", "subject_key": "563",
   "claim_attacked": "each of the nine searches points at a saved result list that exists",
   "method": "resolved every artefact path of searches 563 to 571 on disk at HEAD; all nine exist; tracking by git was not confirmed",
   "artefact": "retrieval-log/session_2026-12-25-research-run-15-topics-fr/a252e6e225fb52f4.json, and the other eight",
   "verdict": "SURVIVED"},
  {"lens": "L5-population", "subject_table": "evidence_population_match", "subject_key": "session_2026-12-25-resea-REF-01207-BLIND",
   "claim_attacked": "REF-01207 tested nobody and speaks of old people in homes, so PROXY",
   "method": "read thanks, preface and introduction; no survey or trial is reported and the subject is old residents of care homes who see badly; the DEAF, MOB and DEM grades of the same source were not examined",
   "artefact": "retrieval-log/session_2026-12-25-research-run-15-topics-fr/126f98ea2f747f04-full-text.txt, pages 2, 5, 8, 9",
   "verdict": "SURVIVED"},
  {"lens": "L7-recognition", "subject_table": null, "subject_key": null,
   "claim_attacked": "blind and partially sighted people would recognise the rows of REF-01206 and REF-01207 as faithful to what their organisations ask",
   "method": "Not reached as its own question: the time allowed went on fidelity, tier and sequence, and the lens links and group notes were not read.",
   "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "L8-query-shape", "subject_table": "search_executions", "subject_key": "566",
   "claim_attacked": "search 566, which named the Swiss centre and returned nothing Swiss, shows absence and not a query-shape failure",
   "method": "Not reached: no search was re-run under a second shape and the saved result list was not opened; the row carries no absence_class and no gap claims Swiss absence.",
   "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "S1-harm-reached-row", "subject_table": "conflicts", "subject_key": "CONF-0003",
   "claim_attacked": "the Danish compromise on kerbs at crossings reached CONF-0003 through extractions 4767, 4768, 4770 and 4739",
   "method": "Not reached: the added text was read but the four extractions it cites and the harm_finding cells of this run were not opened.",
   "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "evidence_population_match", "subject_key": "session_2026-12-25-resea-REF-01072-BLIND",
   "claim_attacked": "two members of the handbook's group came from the umbrella organisation of Danish disabled people's organisations and one from an organisation of older people",
   "method": "read the list of the 2017 group on page 4: Christensen and Bak for Danske Handicaporganisationer, Saabye for Ældre Sagen",
   "artefact": "retrieval-log/session_2026-12-07-visual-aids-wayfinding-3/e27faca0837052a9-full-text.txt, page 4",
   "verdict": "SURVIVED"},
  {"lens": "S3-containment", "subject_table": "gap_handfixes", "subject_key": null,
   "claim_attacked": "run 14's five hand repairs hold and its two later migrations wrote only what their summaries say",
   "method": "read each logged cell back from the database and compared with the logged 'after'; all five equal; counted statements by table in migrations 021904, 021907 and 022637; recomputed CON-0064's areas; rows 37, 40, 69 and the rewritten population notes not read against sources",
   "artefact": "scratchpad/session_2026-12-25-research-run-14-eu-fr/spot-repairs.jsonl, with scripts/migrations/data_20261225021904_2026-12-25-research-run-14-eu-fr.sql",
   "verdict": "SURVIVED"},
  {"lens": "S4-sequence", "subject_table": "source_value_extractions", "subject_key": null,
   "claim_attacked": "a figure changed after it was read was read again before it was marked verified",
   "method": "for all 365 rows of the three sources, checked that no correction follows the last verified mark, that each verified row's cited report holds its id with ok true, and that the setting, quote, role and subject shown to that reader equal the stored row; value, unit and comparator not compared; the same order check over run 14's 458 rows found none",
   "artefact": "scratchpad/session_2026-12-25-research-run-15-topics-fr/work/again_1_out.json, and the other eight reader reports",
   "verdict": "SURVIVED"}
]
```

Files relied on:
- /home/user/guidebook/scratchpad/session_2026-12-25-research-run-15-topics-fr/work/critic_brief.md
- /home/user/guidebook/retrieval-log/session_2026-12-25-research-run-15-topics-fr/d5ac3df2a06fc2e9-full-text.txt
- /home/user/guidebook/retrieval-log/session_2026-12-25-research-run-15-topics-fr/f999f67544f81fa7.pdf
- /home/user/guidebook/retrieval-log/session_2026-12-25-research-run-15-topics-fr/126f98ea2f747f04-full-text.txt
- /home/user/guidebook/retrieval-log/session_2026-12-07-visual-aids-wayfinding-3/e27faca0837052a9-full-text.txt
- /home/user/guidebook/scratchpad/session_2026-12-25-research-run-14-eu-fr/spot-repairs.jsonl
- /home/user/guidebook/scripts/migrations/data_20261225031346_2026-12-25-research-run-15-topics-fr.sql
- /home/user/guidebook/references/project-standards.md (OD-176, near lines 10551 to 10574)
