# Spot-repair log, session_2026-12-06-ccr-806a116d-ef0v1t (unreviewed increment)

Writer: Opus-class repair writer, 2026-12-07. Worked only on
`scratchpad/session_2026-12-06-ccr-806a116d-ef0v1t/guidebook8.db` (copied from `data/guidebook.db`,
sha256 cf944065535d1dbfa6952411ddd90e0f68880440914c82389e86da13190921f1 at copy). No SQL written by hand,
no migration emitted, nothing committed. Every db.py call carried
`GUIDEBOOK_DB_PATH=$PWD/scratchpad/session_2026-12-06-ccr-806a116d-ef0v1t/guidebook8.db` inline and
`--session session_2026-12-06-ccr-806a116d-ef0v1t`.

Payloads read this run (line numbers are lines of these files):
- RBQ = `retrieval-log/session_2026-12-06-ccr-806a116d-ef0v1t/4317a2db52ed0775-full-text.txt` (REF-01048)
- FR17 = `retrieval-log/session_2026-12-02-ccr-ca753641-j4c63c/4c39f5a610b9b2dc-full-text.txt` (REF-01037)
- FR14 = `.../29fd8521aad4171c-full-text.txt` (REF-01038)
- IT = `.../3ad61c8f3686ff66-full-text.txt` (REF-01039)
- DE = `.../761f03d4bf36ec49-full-text.txt` (REF-01040)
- DK = `.../3e2df7474d16d47d-full-text.txt` (REF-01041)
- CN = `.../a95fe8fde0b1997e-full-text.txt` (REF-01042)
- WAL = `retrieval-log/session_2026-12-06-ccr-806a116d-ef0v1t/5acfe43f1f4eff8c-full-text.txt` (REF-01046)
- ANV = `retrieval-log/session_2026-12-06-ccr-806a116d-ef0v1t/9b9c05035cf7188e-full-text.txt` (REF-01047)
- PROCAP = `retrieval-log/session_2026-12-06-ccr-806a116d-ef0v1t/820ea4914554f774.html` (tag-stripped lines)
- HEL = `retrieval-log/session_2026-12-06-ccr-806a116d-ef0v1t/ef10fd27b9275aa6.html` (tag-stripped lines)

Entry fields: ID, target, defect (with proof), before, command, result, after, TOOL-DEFECT, PREVENTABLE-BY.

## Coverage: examined and found sound

- [NULL: REF-01048 rows 309, 310, 311, 313, 315, 316] figure, unit, comparator and quote match RBQ 1384 (1:12),
  1495-1497 (1:20; subject "planchers ou allées" carried in setting), 1449-1451 (9 m), 1312-1315 (1100 mm),
  1184-1186 (1500 mm diameter), 1863-1865 (800 mm). Locators match the clause numbering. Lens links
  MOB/d465/A-REACH consistent with their reason.
- [NULL: REF-01048 row 312] 1500 x 1500 mm at RBQ 1408-1410, quote exact. The figure is a SQUARE landing filed
  under parameter 5 (turning circle); GAP-394 already holds "whether 150 x 150 cm squares are a turning circle
  (P5)" open, so this row pre-empts an open judgment (recorded on GAP-394 in SR-06, not repaired).
- [NULL: REF-01048 rows 317-319 figures] 38 N / 22 N / 22 N at RBQ (3.8.3.6 8) a-c), quotes exact; settings
  defective (SR-10). Lens links MOB/d445/A-EFFORT agree with "hand and arm use" reason.
- [NULL: REF-01048 observations 136-144] each context_quote occurs in RBQ at the stated clause; 140 lacks a page
  (p. 28); no verb amends an observation's locator and the omission misleads no reader. Not repaired.
- [NULL: REF-01037 rows 321-325, edges 76-77] 5 %, 8 %/2 m, 10 %/0.50 m at FR17 92-95; comparators <=;
  condition_on pairs 322->324 and 323->325 pair each gradient with its own length. The "4 % ... tous les 10 m"
  rule (FR17 96-97) is on pre-existing row 239 with the 4 % threshold, not misattributed.
- [NULL: REF-01038 rows 326-330 figures, edges 78-79] 6 %, 10 %/2 m, 12 %/0.50 m at FR14 96-99; pairs correct;
  the "5 % ... tous les 10 m" rule (FR14 101-102) is on row 240 with 5 %, not 4 %. Locator defect: SR-09.
- [NULL: REF-01039 row 332] 8.2.1 at IT 1141-1143; "di norma" carried in claim_text and setting; the
  8.1.11-conformity escape is in the setting. Lens reason calls it "a ramp's gradient" although 8.2.1 is a
  pedestrian path; codes still fit (path slope = moving with equipment). Not repaired.
- [NULL: REF-01039 row 331 figure] 8 % is 8.1.11 (IT 919, 931), the specification clause (4.1.11 at IT 361-367
  is the criterion that points to it): right clause. Setting defective (SR-10).
- [NULL: REF-01040 rows 333, 334] distinct clauses: DIN 18040-1 4.3.8.2 "maximal 6 %" (DE 737-739) and
  DIN 18040-2 4.3.7.2 "höchstens 6 %" (DE 1983-1985, page headed "DIN 18040-2:2011-09"); both quotes exact.
- [NULL: REF-01041 row 335] BR18 § 49 stk. 2 nr. 4 (DK 16, 24), site access areas; setting right.
  Row 336 § 56 nr. 4 (DK 88-89) is a distinct clause; setting narrower than the clause (SR-10).
- [NULL: REF-01042 rows 337, 338] GB 55019-2021 2.3.1(1) (CN 923-924); 1:12 and the 1:10 with its 150 mm
  condition in the setting (GAP-394 records why no condition edge).
- [NULL: REF-01046 rows 304-307] WAL 241-246 (415/16 1° and 2°, scope 414 §1 14° at WAL 32-33 "desservant les
  bâtiments"), WAL 92-93 (415/1 4°), WAL 128 (415/5 5°). Quotes, figures, units, locators right.
- [NULL: REF-01047 row 308] ANV 857-859 (6 § 3 mom.), quote exact, setting right.
- [NULL: lens repairs 411-413, 431-432] d465 replacements for the retired d445 links (F7) present on 294, 300,
  301; A-EFFORT on 293/303 matches parameter 3's direction rationale as stated.
- [NULL: echo edge 74] 293 (5 %) derived_from 80 (viisi prosenttia = 5 %): same figure, same decree clause.
- [NULL: translation requests] every source_value_extractions row 280-338 has a 'requested' EN translation of
  claim_text (84 requests this session).
- [NULL: code lead 100, candidate 170] HEL 39-55: the figures in lead 100 sit under the heading of the
  ministry's 2019 guide; 1200 / 1800 mm, 2 %, 8 % unsuitable above 1 m all present. Candidate 170's resolution
  (card quotes held decrees and guidance, adds no figure of its own) is true of HEL 25-67.
- [NULL: candidate 169] PROCAP 161-166: SIA 500 Ziff. 3.5, 1.20 m, max 6 %, conditionally 12 %, landings
  1.40 m; page shows no date or author (only "© 2026 Procap"). Resolution note true.

## Repairs and filed items

### SR-01
- Target: extraction_lens_links, link_id 470 (extraction 320, REF-01048, 2300 mm)
- Defect: the ICF link d450 Walking does not fit the clause: RBQ 1721-1724 set the 2300 mm clear height "au‑dessus de l’espace prévu pour l’arrêt des véhicules et tout au long des parcours d’accès et de sortie" of an interior car park, i.e. vehicle clearance (RBQ 1747-1749 tie the parking rules to adapted vehicles' platforms); the link's own reason ("unobstructed vertical clearance over a route") never names walking.
- Before: link 470: icf_code d450, basis context, basis_text "hauteur de passage libre", basis_reason "the clause states an unobstructed vertical clearance over a route", not retired.
- Command: `GUIDEBOOK_DB_PATH=$PWD/scratchpad/session_2026-12-06-ccr-806a116d-ef0v1t/guidebook8.db python3 scripts/db.py retire-lens-link --link-id 470 --reason "SR-01 spot repair by Opus-class writer: d450 Walking does not fit extraction 320. RBQ guide 3.8.3.4 2)c) sets the 2300 mm clear height above the vehicle stopping space and along vehicle access and exit routes of an interior car park (guide lines 1721-1724; ...); the clearance serves a vehicle, not a walking route. Replaced by d470 Using transportation (SR-02)." --session session_2026-12-06-ccr-806a116d-ef0v1t`
- Result: OK `{"link_id": 470, "extraction_id": 320, "retired": true}`
- After: link 470 retired, retirement_reason carries SR-01.
- TOOL-DEFECT: none, ordinary repair.
- PREVENTABLE-BY: add-lens-link accepts any ICF code with a free-text reason; a writer check that the basis_reason names (or is consistent with) the ICF title would have flagged a "route clearance" reason paired with d450. The adversarial pass would have caught it; this increment had none left.

### SR-02
- Target: extraction_lens_links, new link on extraction 320 (REF-01048)
- Defect: after SR-01 the row had no ICF link fitting the clause; RBQ 1721-1724 (vehicle stopping space, vehicle access and exit routes) warrant d470 Using transportation.
- Before: links on 320: 469 MOB, 470 d450 (retired by SR-01), 471 A-REACH.
- Command: `GUIDEBOOK_DB_PATH=$PWD/scratchpad/session_2026-12-06-ccr-806a116d-ef0v1t/guidebook8.db python3 scripts/db.py add-lens-link --extraction-id 320 --icf d470 --basis context --basis-text "l’espace prévu pour l’arrêt des véhicules" --basis-reason "SR-02 spot repair by Opus-class writer: the 2300 mm clear height is over the vehicle stopping space and the vehicle access and exit routes of an interior car park (guide 3.8.3.4 2)c)), so it serves getting an adapted vehicle to and from a barrier-free stall: using transportation" --session session_2026-12-06-ccr-806a116d-ef0v1t`
- Result: OK link_id 526 (proposals printed COM and MOB via d470; MOB already linked as 469, COM not written: the clause gives no warrant for it).
- After: links on 320: 469 MOB, 471 A-REACH, 526 d470.
- TOOL-DEFECT: none, ordinary repair. (Note: the JSON reports "identities_written": ["MOB"] although no new MOB row was created; the field reads as a write and is misleading.)
- PREVENTABLE-BY: same as SR-01.

### SR-03 (refused by a no-op verb; filed GAP-405)
- Target: evidence_population_match, match_id session_2026-12-06-ccr-8-REF-01048-MOB
- Defect: the note overstates the guide's reach. RBQ 690-702 (PDF p. 14): section 3.8 "permet principalement de fournir un parcours sans obstacles aux personnes se déplaçant en fauteuil roulant manuel", some hearing provisions, visual provisions "ailleurs dans le Code", and "l’utilisation d’aides à la mobilité motorisées (fauteuils roulants motorisés, triporteurs et quadriporteurs) peut dépasser le cadre des prescriptions minimales fixées dans le Code" (an R7 inadequacy statement no row carries). Grade PROXY is right; the note is wrong.
- Before: match_grade PROXY; mismatch_note "A guide to code rules studies no people; it states the rules serve persons with disabilities generally, including reduced sight and hearing, so MOB is the population its ramp, door and width figures concern."
- Command 1: `GUIDEBOOK_DB_PATH=... python3 scripts/db.py amend-population-match --match-id session_2026-12-06-ccr-8-REF-01048-MOB --match-grade PROXY --reason "SR-03 spot repair by Opus-class writer: grade unchanged (no participants), note corrected from the source. The guide (PDF p. 14, full-text lines 690-702) says section 3.8 principally provides a barrier-free path for people moving in a MANUAL wheelchair, ... motorised mobility aids ... may exceed the Code's minimum prescriptions. ..." --session session_2026-12-06-ccr-806a116d-ef0v1t`
- Result 1: `{"changed": false, "match_grade": "PROXY"}`; the reason was DISCARDED (re-read: mismatch_note unchanged).
- Command 2 (first try): `add-gap --category SW ... --parameter 3 --jurisdiction CA ...` -> REFUSING: "open gap GAP-404 already names exactly this subject (parameter_id=3, jurisdiction=CA)". Re-filed without subject keys (a tooling gap): `GUIDEBOOK_DB_PATH=... python3 scripts/db.py add-gap --category SW --priority P2 --skill governance --section "scripts/db.py amend-population-match; evidence_population_match.mismatch_note" --description "SR-03 spot repair by Opus-class writer: amend-population-match is a silent no-op when the grade is unchanged. ... RESOLVE: let amend-population-match append a dated note with an unchanged grade (or refuse loudly instead of returning success), then re-run it on this match. The content is also recorded on GAP-404." --session session_2026-12-06-ccr-806a116d-ef0v1t`
- Result 2: OK GAP-405.
- After: match row unchanged (defect stands); GAP-405 open; content also appended to GAP-404 (SR-08).
- TOOL-DEFECT: amend-population-match returns success and drops --reason when the grade is unchanged; it needs to append the dated reason to mismatch_note regardless of grade change (or exit non-zero). Secondary: add-gap's duplicate-subject key (parameter_id + jurisdiction) treats a tooling gap carrying those keys as the same subject as an unrelated data gap.
- PREVENTABLE-BY: add-population-match takes a free-text mismatch_note with no check against the source's scope statement; only a reader of the source's applicability section (the adversarial pass, standing subject on R13) would have caught it.

### SR-04
- Target: source_value_extractions, new row for REF-01039 (IT D.M. 236/1989, 8.2.1)
- Defect: a parameter-3 (ramp gradient) figure in the clause the batch already extracted from (row 332, 8.2.1) was missed: IT 1154-1156 "Allorquando il percorso si raccorda con il livello stradale o è interrotto da un passo carrabile, sono ammesse brevi rampe di pendenza non superiore al 15% per un dislivello massimo di 15 cm." The catalogue reading of 2026-12-04 lists it as owed (P3 "15 % over <= 15 cm kerb ramps (8.2.1)"); GAP-394's 2026-12-07 correction then claimed all P3 figures of REF-01037..01042 extracted.
- Before: no row for this figure (REF-01039 held 241, 331, 332).
- Command: `GUIDEBOOK_DB_PATH=... python3 scripts/db.py add-extraction --ref-id REF-01039 --parameter-id 3 --identity MOB --icf d465 --needs A-REACH --lens-basis context --lens-basis-text "brevi rampe di pendenza" --lens-basis-reason "the clause limits the gradient of a short ramp on an external pedestrian path, which governs moving around using equipment" --claim-type numerical --claimed-value 15 --claimed-unit % --comparator "<=" --claim-text "sono ammesse brevi rampe di pendenza non superiore al 15% per un dislivello massimo di 15 cm" --source-section "D.M. 14-6-1989 n. 236, 8.2.1" --jurisdiction IT --setting "short ramp where an external pedestrian path joins road level or is interrupted by a vehicle crossing; only for a level difference of at most 15 cm" --extraction-method full-read --extraction-status preliminary --locator-scheme section --loc-section 8.2.1 --figure-role claim --relation none --notes "SR-04 spot repair by Opus-class writer: ..." --session session_2026-12-06-ccr-806a116d-ef0v1t` (dry-run first, clean), then `request-translation --source-table source_value_extractions --source-column claim_text --source-row-id 339 --target-language EN --stage evidence --session session_2026-12-06-ccr-806a116d-ef0v1t`
- Result: OK extraction 339; lens links 527 MOB, 528 d465, 529 A-REACH; translation 317 requested.
- After: row 339 = 15 %, <=, 8.2.1, IT, condition in setting.
- TOOL-DEFECT: none for the write. The 15 cm condition cannot be an edge: relate-extraction's --to-kind vocabulary (own_sample, prior_source, standard, unnamed) has no kind for a stated condition with no row, so a condition lives in prose (setting) until a parameter-13 row exists (GAP-119).
- PREVENTABLE-BY: R16-scan only checks that a catalogue reading exists, not that the figures it lists were extracted; a check crossing GAP-394's owed list (or source_clauses) against extractions would have shown the omission. GAP-394's correction was written without re-reading the owed list.

### SR-05
- Target: source_value_extractions, new row for REF-01039 (IT D.M. 236/1989, 8.1.14 Autorimesse)
- Defect: parameter-3 figure missed: IT 1106-1112 "Le autorimesse singole e collettive, ad eccezione di quelle degli edifici residenziali per i quali non è obbligatorio l'uso dell'ascensore e fatte salve le prescrizioni antincendio, devono essere servite da ascensori ... ovvero essere raccordate alla quota di arrivo del mezzo di sollevamento, mediante rampe di modesto sviluppo lineare ed aventi pendenza massima pari all'8%." Listed owed in the catalogue reading ("8 % garages (8.1.14)").
- Before: no row for this figure.
- Command: `GUIDEBOOK_DB_PATH=... python3 scripts/db.py add-extraction --ref-id REF-01039 --parameter-id 3 --identity MOB --icf d465 --needs A-REACH --lens-basis context --lens-basis-text "rampe di modesto sviluppo lineare" --lens-basis-reason "the clause limits the gradient of a ramp joining a garage to the lift arrival level, which governs moving around using equipment" --claim-type numerical --claimed-value 8 --claimed-unit % --comparator "<=" --claim-text "mediante rampe di modesto sviluppo lineare ed aventi pendenza massima pari all'8%" --source-section "D.M. 14-6-1989 n. 236, 8.1.14" --jurisdiction IT --setting "ramp of modest linear length joining a single or collective garage to the arrival level of the lift or other lifting means, where these do not reach the parking level; garages of residential buildings with no compulsory lift excepted; fire rules reserved" --extraction-method full-read --extraction-status preliminary --locator-scheme section --loc-section 8.1.14 --figure-role claim --relation none --notes "SR-05 spot repair by Opus-class writer: ..." --session session_2026-12-06-ccr-806a116d-ef0v1t`, then `request-translation ... --source-row-id 340 --target-language EN --stage evidence --session session_2026-12-06-ccr-806a116d-ef0v1t`
- Result: OK extraction 340 (writer NOTE: REF-01039 already carries 331, 332, 339 for parameter 3); lens links 530 MOB, 531 d465, 532 A-REACH; translation 318.
- After: row 340 = 8 %, <=, 8.1.14, IT.
- TOOL-DEFECT: none, ordinary repair.
- PREVENTABLE-BY: as SR-04 (no check crosses an owed list against extractions).

### SR-06
- Target: gaps, GAP-394
- Defect: its "CORRECTED 2026-12-07" segment says "Parameter 3 (ramp gradient) figures of REF-01037 to REF-01042 are now extracted (rows 321-338)", but the catalogue reading it cites (scratchpad/session_2026-12-02-ccr-ca753641-j4c63c/catalogue-readings-01037-01042.md line 10) lists IT 8.1.14 8 % and 8.2.1 15 % for P3, neither extracted (IT 1106-1112, 1154-1156). Further gradient figures found on re-reading (CN 955, 963, 1066-1067; FR17 99-101; FR14 104-107) were never listed. Row 312 pre-empts the gap's open "square = turning circle?" question.
- Before: GAP-394 description ending "... Quotations were checked by add-extraction against the persisted text; the Italian text layer is complete for 8.1.11 and 8.2.1."
- Command: `GUIDEBOOK_DB_PATH=... python3 scripts/db.py amend-gap --gap-id GAP-394 --append-note "SR-06 spot repair by Opus-class writer: the 2026-12-07 correction above overclaimed ... both now written (extractions 339 and 340, SR-04/SR-05). Still owed for parameter 3: the IT 8.1.11 retrofit graph ... Gradient figures the catalogue reading did NOT list ... need a role judgment before extraction: CN ... 2.10.4 ... 2.4.1 ... 2.5.3 ...; FR 2017 ... ressaut up to 4 cm with a slope not over 33 % ... and the FR 2014 equivalent. Row 312 ... treat it as provisional on that answer." --session session_2026-12-06-ccr-806a116d-ef0v1t`
- Result: OK `{"gap_id": "GAP-394", "appended": true, "status": "OPEN"}`
- After: GAP-394 carries the SR-06 correction; status OPEN.
- TOOL-DEFECT: none, ordinary repair.
- PREVENTABLE-BY: amend-gap accepts any completion claim; nothing compares a "now extracted" claim with the owed list. The batch DoD (GAP-086) does not read extractions at all.

### SR-07 (no verb; filed on GAP-403)
- Target: extraction_relations, relation_id 75 (303 derived_from 80)
- Defect: the echo edge pairs different figures: row 303 holds 8 % (ANV 449-451 "Om höjdskillnaden är högst 1 000 millimeter får rampens lutning dock vara högst åtta procent"); row 80 holds claimed_value 'viisi prosenttia' = 5 % (its claim_text also quotes the 8 % sentence, but the row's figure is 5 %). An 8 % row cannot be "derived from" a 5 % row.
- Before: relation 75: from 303, derived_from, to 80, stated named, input_role base, quote "De förpliktande bestämmelserna i MBL och tillgänglighetsförordningen har här samlats i rutor med mörkad bakgrund." (ANV 178-179), notes "Echo of REF-01017 row 80."
- Command: none can repair (db.py --help lists no retire/unrelate verb for extraction_relations; relate-extraction --repoint only converts a LABEL edge). Filed: `GUIDEBOOK_DB_PATH=... python3 scripts/db.py amend-gap --gap-id GAP-403 --append-note "SR-07 spot repair by Opus-class writer: edge 75 (extraction 303 derived_from 80, input_role base) pairs different figures. ... No verb retires or repoints a row-to-row relation ..., so edge 75 stands. Owed: a retire-relation verb; then retire edge 75 and, once REF-01017's 8 % sentence has its own row, relate 303 to it." --session session_2026-12-06-ccr-806a116d-ef0v1t`
- Result: OK `{"gap_id": "GAP-403", "appended": true}`
- After: edge 75 unchanged (defect stands); GAP-403 records it. Checked before filing: GAP-403 is the open gap on the same echo subject, so amend, not add.
- TOOL-DEFECT: no verb retires or repoints a row-to-row extraction_relations edge; needs `retire-relation --relation-id N --reason` (retire in place, as retire-lens-link does) and `--repoint` for row targets.
- PREVENTABLE-BY: relate-extraction --relation derived_from does not compare the two rows' claimed_value/claimed_unit; a refusal (or a required --cross-figure reason) when a derived_from 'base' edge joins rows with different numbers would have stopped it.

### SR-08
- Target: source_value_extractions, new row for REF-01048 (RBQ guide, 3.8.3.6 3), PDF p. 47)
- Defect: a parameter-9 (door width) figure on a page the scan says was read in full was not extracted: RBQ (p. 47) "3) Dans une suite d’une habitation, les baies de portes situées dans le parcours menant à au moins une salle de bains doivent avoir une largeur libre d’au moins 800 mm lorsque les portes sont ouvertes", with the comment "Cette exigence s’applique qu’il s’agisse d’une porte sur charnières ou d’une porte coulissante."
- Before: REF-01048 parameter 9 rows: 316 only (3.8.3.6 2)).
- Command: `GUIDEBOOK_DB_PATH=... python3 scripts/db.py add-extraction --ref-id REF-01048 --parameter-id 9 --identity MOB --icf d465 --needs A-REACH --lens-basis context --lens-basis-text "largeur libre d’au moins 800 mm" --lens-basis-reason "the guide reproduces a Quebec Construction Code rule on clear door width in a dwelling suite, which governs moving around using equipment" --claim-type numerical --claimed-value 800 --claimed-unit mm --comparator ">=" --claim-text "doivent avoir une largeur libre d’au moins 800 mm lorsque les portes sont ouvertes" --source-section "Guide RBQ 2022, art. 3.8.3.6 3)" --jurisdiction CA --setting "door openings in a dwelling suite on the route to at least one bathroom, measured with the door open; swing or sliding doors" --extraction-method full-read --extraction-status preliminary --locator-scheme section --loc-section 3.8.3.6 --loc-paragraph "3)" --figure-role claim --relation none --notes "SR-08 spot repair by Opus-class writer: ..." --session session_2026-12-06-ccr-806a116d-ef0v1t` (dry-run clean first), then `request-translation ... --source-row-id 341 ...`
- Result: OK extraction 341; lens links 533 MOB, 534 d465, 535 A-REACH; translation 319.
- After: row 341 = 800 mm, >=, 3.8.3.6 3), CA.
- TOOL-DEFECT: none, ordinary repair.
- PREVENTABLE-BY: record-scan --mode catalogue records that a reading happened, not which figures it found; nothing compares a scan's read pages with the extractions on them (GAP-086).

### SR-09 (filed on GAP-404; scan and method not amendable)
- Target: gaps GAP-404; source_scans scan_id 73; extractions 314, 315; match session_2026-12-06-ccr-8-REF-01048-MOB
- Defect: (1) scan 73 says pages_read 134, pages_total 134, method full-read, while its notes say pages 29-38 and 43-51 read; (2) rows 314/315 come from PDF p. 28 (RBQ 1177-1186), outside the read-in-full pages, with extraction_method full-read; (3) the population restriction at RBQ 690-702 (SR-03) reaches no row; (4) role-judgment figures in read pages: 870 mm ramp width (RBQ 1382), 1500 x 1500 mm every 30 m (1290-1292), 1500 x 2000 mm every 30 m (1318-1321), 65 N (p. 49, 3.8.3.6 6)b)ii)); (5) 2750 mm at 3.8.3.4 1)c) on unread p. 42 (RBQ 1690-1692).
- Before: GAP-404 ended "... The scan is partial: pages 1-28, 39-42 and 52-134 (toilets, dwellings, signage, hotels) are unread and owed." Scan 73 as stated in (1).
- Attempted repair of (2): `amend-extraction --extraction-id 309 --field extraction_method --value targeted ... --dry-run` -> REFUSING: "extraction_method does not accept 'targeted'. The schema's own CHECK declares: ['auto-mined', 'full-read', 're-read', 'skim']". 'skim' would understate a clause read whole after a keyword hit, so no value in the vocabulary fits; not changed.
- Command: `GUIDEBOOK_DB_PATH=... python3 scripts/db.py amend-gap --gap-id GAP-404 --append-note "SR-09 spot repair by Opus-class writer, from a re-read of the RBQ full text (...): (1) scan 73 records pages_read 134 of 134 ... (2) Rows 314 and 315 come from PDF p. 28 ... (3) Population: ... (GAP-405). ... (4) Figures in the read pages left for a role judgment ... Missed and now written: 3.8.3.6 3) 800 mm (extraction 341, SR-08). (5) Unread p. 42 holds 3.8.3.4 1)c), a 2750 mm clear height ... owed when p. 42 is read." --session session_2026-12-06-ccr-806a116d-ef0v1t`
- Result: OK `{"gap_id": "GAP-404", "appended": true, "status": "OPEN"}`
- After: GAP-404 carries items (1)-(5). Scan 73 and rows 314/315 unchanged.
- TOOL-DEFECT: (a) no verb amends a source_scans row (pages_read, method, text_scope); record-scan should take an amend mode, and pages_read should be refused equal to pages_total when text_scope is partial. (b) extraction_method's vocabulary has no value for "clause read whole after a keyword hit" and does not tie to the scan's scope.
- PREVENTABLE-BY: record-scan accepting pages_read = pages_total together with text_scope 'partial' (a contradiction it could refuse); add-extraction accepting extraction_method full-read on a source whose only scan is partial.

### SR-10 (refused by amend-extraction; filed GAP-406)
- Target: source_value_extractions 326, 327, 328, 329, 330 (REF-01038, FR 2014) locator fields
- Defect: locator omits the division "II": FR14 79 "II. – Caractéristiques minimales :" precedes "2o Caractéristiques dimensionnelles" (FR14 92) and "a) Profil en long" (93); the figures (FR14 96-99) are at art. 2, II, 2° a). The catalogue reading (line 9) already said so for row 240.
- Before: source_section 'Arrêté du 8 décembre 2014, art. 2, 2° a)', loc_section 'Article 2', loc_paragraph '2° a)' on all five rows.
- Attempted: `GUIDEBOOK_DB_PATH=... python3 scripts/db.py amend-extraction --extraction-id 326 --field loc_paragraph --value "II, 2° a)" --reason "test" --session session_2026-12-06-ccr-806a116d-ef0v1t --dry-run` -> REFUSING: "--field 'loc_paragraph' refused. Only ['claimed_unit', 'claimed_value', 'comparator', 'device_class', 'extraction_method', 'extraction_status', 'figure_role', 'jurisdiction', 'root_id', 'root_ref_id', 'root_type', 'setting', 'value_as_written'] may be amended here"; same refusal for --field source_section.
- Command: duplicate check first (open gaps on parameter 3 + FR: none; GAP-393 item 4 covers row 240 only), then `GUIDEBOOK_DB_PATH=... python3 scripts/db.py add-gap --category AUDT --priority P3 --skill run-pipeline --section "ramp third batch" --parameter 3 --jurisdiction FR --description "SR-10 spot repair by Opus-class writer: extractions 326-330 (REF-01038, ...) carry source_section 'Arrêté du 8 décembre 2014, art. 2, 2° a)' ... the locator is art. 2, II, 2° a) ... amend-extraction refuses source_section and loc_paragraph ... Owed: correct the six locators when loc_* and source_section become amendable." --session session_2026-12-06-ccr-806a116d-ef0v1t`
- Result: OK GAP-406.
- After: locators unchanged (defect stands, minor: the clause is still findable); GAP-406 open.
- TOOL-DEFECT: amend-extraction cannot amend source_section or loc_* (GAP-087 already proposes adding them, "about 2 lines").
- PREVENTABLE-BY: add-extraction verifies the claim_text against the artefact but not the locator; a check that the locator's division labels occur in the artefact above the quote (here "II.") would have flagged it. The batch also copied the locator of row 240 that the catalogue reading had already flagged.

### SR-11 (refused by amend-extraction; filed GAP-407)
- Target: source_value_extractions 314, 317, 318, 319 (REF-01048), 331 (REF-01039), 336 (REF-01041) settings
- Defect: each setting omits or misstates a restriction of its clause:
  - 317-319: RBQ (p. 50) 3.8.3.6 8) "à l’exception des portes équipées d’un mécanisme d’ouverture électrique"; 9) "ne s’appliquent pas aux portes d’entrée des logements et ne s’appliquent pas non plus si une force supérieure à la normale est nécessaire ... en raison d’une différence de pression d’air".
  - 314: RBQ 1180-1183 "Sous réserve ... de l’article 3.8.3.6. visant les baies de portes".
  - 331: IT 64-72, art. 1 scope: "edifici privati di nuova costruzione, residenziali e non", subsidised public housing, renovation, external spaces; setting says residential new construction only.
  - 336: DK 73-77, § 56 routes "der fører til to eller flere boliger ..." including "ramper og reposer såvel i som uden for bygningen"; setting says "in the building".
- Before: 314 'barrier-free path of travel'; 317 'exterior swing door on a barrier-free path, once unlocked'; 318 'interior swing door on a barrier-free path, once unlocked'; 319 'sliding door on a barrier-free path, once unlocked'; 331 "ramp in a private or subsidised residential building (new construction); higher slopes allowed in adaptation per a graph"; 336 'ramp on a common access route in the building'.
- Attempted: `amend-extraction --extraction-id {314,317,318,319,331,336} --field setting --value probe --reason probe --session session_2026-12-06-ccr-806a116d-ef0v1t --dry-run` -> REFUSING each: "extraction N already states setting '...'. Only an EMPTY setting is filled in place (OR-3); a different applicability is a second row (db.py add-extraction)." A second row was NOT written: it would put the same figure in twice and read as a contest.
- Command: `GUIDEBOOK_DB_PATH=... python3 scripts/db.py add-gap --category AUDT --priority P2 --skill run-pipeline --section "ramp third batch" --description "SR-11 spot repair by Opus-class writer: settings of five rows written this session omit or misstate a restriction ... (a) 317, 318, 319 ... (b) 314 ... (c) 331 ... (d) 336 ... Row 303's omission is on GAP-401. Owed: amend these settings when a corrective setting writer exists (GAP-087)." --session session_2026-12-06-ccr-806a116d-ef0v1t` (duplicate check: GAP-398 covers REF-00078 settings, GAP-401 covers row 303; no open gap names these rows)
- Result: OK GAP-407.
- After: settings unchanged (defects stand); GAP-407 open.
- TOOL-DEFECT: amend-extraction fills only an EMPTY setting; a corrective writer that replaces a setting while ledgering the old value (as amend-source does) is needed; its only alternative, a second row, double-counts the figure.
- PREVENTABLE-BY: add-extraction takes setting as free prose with no prompt for the clause's scope article or its exceptions; a required "scope/exception clause read" locator (or the adversarial pass) would have caught these.

### SR-12
- Target: research_code_leads, lead_id 99 (CH, SIA 500:2009)
- Defect: recovered_from summarises the Procap page but drops its second landing figure: PROCAP 166 "In Gebäuden, die mit Aussenraumhilfsmitteln wie Rollstuhlzuggeräte oder Scooter zugänglich sind, müssen die Podeste gemäss Ziff. 3.4.3 verbreitert werden, damit sie mit einem Radius von 1.90 Metern befahren werden können". The omitted figure is the one for power-aid and scooter users. The lead's other figures (1.20 m, 6 %, 12 % conditionally, handrails above 6 %, 1.40 m) match PROCAP 162-166.
- Before: recovered_from "... landings at least 1.40 m wide. Restatement by a disability organisation, not the standard itself."; notes "Lead only: the standard text is not held; REF-00078 holds a working group's interpretations of it."
- Command: `GUIDEBOOK_DB_PATH=... python3 scripts/db.py update-code-lead --lead-id 99 --append-note "SR-12 spot repair by Opus-class writer: recovered_from omits the page's second landing figure. ... radius of 1.90 m ('mit einem Radius von 1.90 Metern befahren werden können'). ... read it from SIA 500 Ziff. 3.4.3 when the standard is held." --session session_2026-12-06-ccr-806a116d-ef0v1t`
- Result: OK `{"lead_id": 99, "changed": true, "status": "REFERENCE-ONLY", "moves": []}`
- After: lead 99 notes carry the dated SR-12 segment; status and clause unchanged.
- TOOL-DEFECT: none, ordinary repair.
- PREVENTABLE-BY: add-code-lead's recovered_from is prose with no check against the persisted page; nothing asks that every figure on the cited page be accounted for.

### SR-13
- Target: source_value_extractions, extraction 312 (REF-01048, 1500 mm, parameter 5); also gaps GAP-394
- Defect: the row files a square ramp landing under parameter 5 (turning circle, "Space for wheelchair 360° rotation"). RBQ 1408-1416: "un palier d’au moins 1500 sur 1500 mm au haut et au bas ainsi qu’aux niveaux intermédiaires des rampes conduisant à une porte, de façon à offrir, côté gâche, un dégagement ..." states no turning or manoeuvring space (contrast row 315, RBQ 1184 "aire de manœuvre d’au moins 1500 mm de diamètre"). The session's own adjudication 130 of this phrase (observation 138, 'palier') is DEFERRED: "A landing's dimensions (1500 by 1500 mm; ...) are not a flight run; no parameter names them." GAP-394 holds the square-as-turning-circle question open. The row contradicts both. (Side note, not repaired: adjudication 130 says "Same reason as adjudication 125", but 125 adjudicates 'vändutrymme' as TERM-003, a different reason; no verb amends an adjudication's rationale.)
- Before: extraction 312 live: parameter 5, 1500 mm, >=, setting "landing at top, bottom and intermediate levels of a ramp leading to a door", no relations, no specification links.
- Command: `GUIDEBOOK_DB_PATH=... python3 scripts/db.py retire-extraction --extraction-id 312 --reason "SR-13 spot repair by Opus-class writer: filed wrong. The clause (RBQ guide 3.8.3.5 1)c), full text lines 1408-1416) sets a SQUARE landing ... it states no turning or manoeuvring space, so it is not parameter 5 ... adjudication 130 ... DEFERRED ... GAP-394 holds ... open for the owner. Re-extract under parameter 5 only if that question is answered yes." --session session_2026-12-06-ccr-806a116d-ef0v1t`; then `amend-gap --gap-id GAP-394 --append-note "SR-13 spot repair by Opus-class writer: row 312 (named in SR-06 above) is now retired, not provisional: ..." --session session_2026-12-06-ccr-806a116d-ef0v1t`
- Result: OK `{"extraction_id": 312, "retired": true, "retired_at": "2026-12-07 01:26"}`; GAP-394 appended.
- After: 312 retired in place (row kept, reason recorded); its lens links 445-447 remain on a retired row; GAP-394 updated (supersedes SR-06's "provisional" wording).
- TOOL-DEFECT: add-extraction does not read term_adjudications: it accepted a figure under parameter 5 for a phrase the same session adjudicated DEFERRED (no parameter). A refusal, or a required override reason, when an extraction's claim_text contains an observed surface form whose adjudication names no term or a different term, would catch this.
- PREVENTABLE-BY: that add-extraction/adjudication cross-check; and adversarial standing subject 4.

## Finish

- `GUIDEBOOK_DB_PATH=$PWD/scratchpad/session_2026-12-06-ccr-806a116d-ef0v1t/guidebook8.db python3 scripts/audit/research_batch_dod.py --session session_2026-12-06-ccr-806a116d-ef0v1t` -> "COMPLIANT — all research definition-of-done rules met." (also COMPLIANT before any repair; the gate reads no extraction rows, GAP-086, so it says nothing about the repairs.)
- data/guidebook.db sha256 unchanged: cf944065535d1dbfa6952411ddd90e0f68880440914c82389e86da13190921f1.
- Rows written to guidebook8.db by this log: extractions 339, 340, 341; lens links 526-535; link 470 retired; extraction 312 retired; translations 317, 318, 319; gaps GAP-405, GAP-406, GAP-407 added; GAP-394 (twice), GAP-403, GAP-404 amended; code lead 99 note appended. No adversarial pass recorded.

## SR entries grouped by TOOL-DEFECT (scope for the tooling PR)

| TOOL-DEFECT | SR entries | What the verb would need |
|---|---|---|
| none, ordinary repair | SR-01, SR-02, SR-04 (write), SR-05, SR-06, SR-08, SR-12 | n/a |
| amend-extraction cannot replace a filled `setting` (OR-3), only alternative double-counts | SR-11 | corrective setting writer that ledgers the replaced value (GAP-087) |
| amend-extraction cannot amend `source_section` / `loc_*` | SR-10 | add them to the amendable set (GAP-087, "about 2 lines") |
| no verb retires or repoints a row-to-row `extraction_relations` edge | SR-07 | `retire-relation --relation-id --reason`; `--repoint` for row targets |
| relate-extraction derived_from does not compare the two rows' figures | SR-07 | refuse (or demand a reason) when a base derived_from joins different numbers |
| amend-population-match silently drops `--reason` when the grade is unchanged | SR-03 | append the dated reason regardless, or exit non-zero |
| add-gap duplicate-subject key (parameter_id + jurisdiction) catches unrelated tooling gaps | SR-03 | key on more than parameter+jurisdiction, or exempt category SW |
| no verb amends a `source_scans` row; record-scan accepts pages_read = pages_total with text_scope partial | SR-09 | amend mode for record-scan; refuse the contradiction at write |
| `extraction_method` vocabulary has no value for a clause read whole after a keyword hit, and is not tied to scan scope | SR-09 | vocabulary value or derive from the scan |
| add-extraction does not read term_adjudications (accepted a P5 figure for a phrase adjudicated DEFERRED) | SR-13 | cross-check claim_text against adjudicated surface forms |
| relate-extraction `--to-kind` has no kind for a stated condition with no row | SR-04 (note) | a 'condition' to-kind, or a parameter-13 row (GAP-119) |
| add-lens-link reports `identities_written` for links it did not create | SR-02 (note) | report only rows written |
| no check crosses an owed list / catalogue reading against extractions (R16-scan checks presence only) | SR-04, SR-05, SR-06, SR-08 (PREVENTABLE-BY) | figure-level reading record (source_clauses) checked against extractions |
