ADVERSARIAL PASS — research run 5 (`session_2026-12-24-research-run-5-topics-fr`, commit d684a038) and the run-4 repairs (`data_20261224081511_…run-4-can-fr.sql`). Read-only; DB opened `mode=ro`. Nothing was written to the repository. Two external retrievals were made to scratch only: the REF-01139 PDF again from its manifest URL (sha256 prefix `ecf9d5598a07a766`, identical to the logged one) and one search result of exec 456.

Paths used throughout:
- /home/user/guidebook/data/guidebook.db
- /home/user/guidebook/retrieval-log/session_2026-12-24-research-run-5-topics-fr/623448d55bcdd3e3-full-text.txt (REF-01147), …/0c1239350d1e01db-full-text.txt (REF-01060)
- /home/user/guidebook/retrieval-log/session_2026-12-16-research-run-3-lrv-contrast/31f9211e4d57cc24-full-text.txt (REF-01104)
- /home/user/guidebook/retrieval-log/session_2026-12-24-research-run-4-can-fr/ecf9d5598a07a766-full-text.txt (REF-01139), …/28320bc5294a8658-full-text.txt (REF-01140)
- /home/user/guidebook/scratchpad/session_2026-12-24-research-run-5-topics-fr/spot-repairs.jsonl, …/work/load_rows.py
- /home/user/guidebook/scratchpad/session_2026-12-24-research-run-4-can-fr/spot-repairs.jsonl, …/qc-report.md

=====================================================================
SUBJECT 1 — RUN 5, worst first
=====================================================================

**F1 [HIGH] term_aliases — bare French words registered as SYNONYM of specific terms; one antonym registered as a synonym.**
Rows (observation → alias → term): 519 `largeur` → SYNONYM of TERM-256 "garage width"; 520 `longueur minimum` → SYNONYM of TERM-257 "garage length"; 521 `dimensions suffisantes` → SYNONYM of TERM-258 "bedroom length"; 522 `dimensions` → SYNONYM of TERM-283 "bedroom width"; 527 `sols glissants` (slippery floors) → SYNONYM of TERM-263 "slip-resistant surface"; 551 `sèche-mains` → SYNONYM of TERM-278 "sound level of a hand dryer"; 518 `l’axe de la cuvette` → SYNONYM of TERM-255 (a distance); 549 `musique forte` → SYNONYM of "background music".
Failure case: any later French source that writes "largeur" or "dimensions" resolves to garage width / bedroom width. The rationale of adjudication 522 itself says "the same French word names the size of a lift button". For 527 the same session adjudicated `surfaces dures` (541), `glare` (555) and `intense colors` (566) NOT-OURS because they "name its lack"; `sols glissants` got the opposite treatment.
Command: `select o.observation_id,o.surface_form,a.outcome,t.canonical_en,x.alias_type from observed_terms o join term_adjudications a using(observation_id) join terms t on t.term_id=a.term_id join term_aliases x on x.observation_id=o.observation_id where o.observation_id in (518,519,520,521,522,527,549,551)`.

**F2 [MEDIUM] L3 — figures of the French rules stored as REF-01147's own root; the code rows are already held.**
78 of 79 REF-01147 rows carry `root_type='committee_assertion', root_ref_id='REF-01147', echo_of NULL` (set for every row by `load_rows.py` `main("b")`). Among them #1464 (≤ 5 %), #1583 (resting place every 10 m from 4 %), #1463, #1587 (1.40 m), #1492 (≤ 50 N, the regulation's sentence word for word), #1488 (83 for 90), #1514/#1515 (1.30 × 0.80), #1584/#1593/#1595 (1.50). The session's own population note says "several dimensions are those of the French rules", candidate 484 says the same, and the memento states its drawings "proviennent du Guide illustré … 2019" (p. 18).
Failure case: the DB already holds the code figures as other roots — #321 REF-01037 `<= 5 %`, #239 REF-01037 and #240 REF-01038 `<= 10 m` (tier 6). `v_value_independence` counts distinct roots, so the same norm now counts once as code and once as a T2 disability-organisation voice.
Command: `select extraction_id,ref_id,parameter_id,claimed_value,root_type,root_ref_id,echo_of from source_value_extractions where jurisdiction='FRA' and parameter_id in (3,12) and retired_at is null`.

**F3 [MEDIUM] The eleven French-notation values: each value is right; the number guard was replaced in-process and the rows are ones the CLI cannot write or re-check.**
Values recomputed against the text: 1587 1m40→1.40, 1588 3m30→3.30, 1589 6m20→6.20, 1590 "1 M 05"→1.05, 1591 2m20→2.20, 1592 1m20→1.20, 1593 1m50→1.50, 1594 1m20→1.20, 1595 1m50→1.50, 1596 1m30→1.30, 1597 1m10→1.10. All eleven agree. Containment held: eleven log lines, eleven rows (ids 1587–1597).
What was got round: `load_rows.py` `hand()` reassigns `retrieval_log.number_tokens` to a wrapper that rewrites the QUOTE (`METRE.sub(r"\1.\2 m", …)`) before `_require_stated_numbers` reads it, then calls `main("b")`. CLAUDE.md rule 10: a writer gap found mid-batch is "either left unwritten or written through verbs the CLI already has". The sanctioned column cannot carry it either (a wording "1m40" states the clear numerals 1 and 40 and is refused), so the gap is real — but the rows were written, not held back. `value_as_written` is NULL on all eleven, so nothing in the row says the numeral is not a numeral of the quote; the unpatched reader returns `1` and `40` for "1m40", so `amend-extraction` (which re-runs `_require_stated_numbers`, db.py line ~14428) will refuse each of them. The log lines read `column: claimed_value, before: null` — they describe an insert, and the statement field is prose, not a statement.
Command: `python3 -c "import sys;sys.path[:0]=['scripts','scripts/research'];import retrieval_log as r;print(r.number_tokens('Les paliers de repos sont de longueur de 1m40',quote_side=True))"`.

**F4 [MEDIUM] citation_mining (REF-01060, backward) — "Ryhl 2013 is a lead already (REF-00966)" is false.**
`source_locators` REF-00966 = MacLennan et al. 2023, "It Is a Big Spider Web of Things" (its author string holds the garbled "andsensory E"). No locator, candidate or source row anywhere holds Ryhl 2013. Ryhl 2013 is the stated origin of #1552 (too-absorbent surfaces and blind people) and of the older #452, and is therefore not staged at all.
Command: `select ref_id,authors,title from source_locators where ref_id='REF-00966' or authors like '%Ryhl%'`.

**F5 [MEDIUM] Notes that claim more than the artefact holds: "by the search page" with no search page saved; "re-described from the source" with no retrieval.**
The WebSearch artefacts hold titles and URLs only (e.g. `03cf9f86f7c3054d.json`, `1e315b1ecfa16186.json`, `d66678828bf6d8a7.json`: keys `query`, `results[].title`, `results[].url`). Yet:
- candidate 496: "By the search page it says that the French rules rest on an occupied manual wheelchair of 125 cm by 75 cm"; GAP-805 then states it without the qualifier ("A question in the French parliament says that …"). The artefact title for that hit is `questions.assemblee-nationale.fr`.
- candidate 495 ("1500 mm … 1800 mm for a scooter, after CSA B651-12"), 491 ("turning space of 150 cm"), 494; exec 452 findings_note ("turning circle 1.50 m, door spaces 1.70 and 2.20 m"), exec 455 ("Gatineau (1800 mm to turn a scooter)").
- candidates 62 and 100 were closed OUT-OF-SCOPE with "R15, re-described from the source: … its inclines are settings of the treadmill" / "the incline is a condition of the test". The run-5 manifest holds no retrieval of `10.2196/52312` or `10.1016/j.apmr.2011.10.023`; candidate 100 is still `locator_status='UNVERIFIED'`.
- candidate 485 (Lorient, not admitted, `locator_status='UNVERIFIED'` though retrieved 200, 3 532 973 bytes) carries a list of figures in its note ("doors 90 cm clear, sliding doors 100 cm … 30 N …") from a document "read as far as page 40 of 42"; no text extraction of it is logged.
- exec 453 findings_note names "a thesis (dumas-01812712)": artefact title is `cnrs.fr`, the fetch logged 0 bytes, and it has no candidate row.
Command: `python3 -c "import json;print(json.load(open('retrieval-log/session_2026-12-24-research-run-5-topics-fr/03cf9f86f7c3054d.json'))['results'][4])"`.

**F6 [MEDIUM] `insufficient` edges that point at something the source does not call insufficient.**
- relation 170 (#1585 → "niveau de bruit recommandé pour les bureaux ouverts (ISO, 2021)", `to_kind='standard'`, `stated='unnamed'`). The source says the measured levels "sont conformes" and that respondents "ont déclaré avoir rencontré des difficultés dans les zones d’étude du campus" — a survey of the campus, not of rooms at the ISO level; the measured 55 dBA is above both 48 and 52. The session's own spot repair (line 18) concedes this and left the edge. The label is not a span of the source, and `stated` should on the schema's own definition be `inferred` (and ISO 2021 is named, where relation 159 says `named`).
- relation 153 (#1462 → "prolonged daylight hours"): an edge meaning "not enough" attached to too much daylight.
- relation 160 (#1546 → "les lieux du campus"): label is not in the source; no baseline is named.
- relation 155 (#1484 → "90 cm", `to_kind='standard'`): the source says "Même si on dit que 90 cm sont suffisants" — "on dit", no standard; and the same source's own row #1483 ("Le couloir doit faire au minimum 90 cm") is the figure found too little, held as a row and not pointed at.
- relations 144–147, 149–152 (REF-01104) use `to_kind='own_sample'` for samples of Gaines 2014, Parmar 2021, Nair 2022 etc., restated by a review.
Command: `select relation_id,from_extraction_id,to_label,to_kind,stated from extraction_relations where relation_id in (153,155,160,170)`.

**F7 [MEDIUM] Harm marks unevenly set (run 5).**
Marked: #1494 (round knobs), #1471, #1484, #1580. Not marked, same shape: #1552 "les surfaces trop absorbantes peuvent rendre difficile l’évaluation des distances" (a provision harming blind people — the one that matters for CON-0022); #1543 (loud sudden sounds "peuvent déclencher des réactions négatives"); #1545 ("plus pénibles et perturbants"); #1478 ("éviter les sols glissants, comme le carrelage"); #1487 (carpets "qui freinent la progression"); #1502 (furniture "autant de chutes potentielles"); #1486 (T corridors). No row at all for: carts' horns in the tunnels "décrit comme fort et anxiogène" (p. 29); avoidance of common spaces leading to worry about social isolation (p. 28); "L’exposition prolongée au bruit … peut aggraver les problèmes de santé mentale" (p. 52).
Command: `select extraction_id,harm_finding,claimed_value from source_value_extractions where extraction_id in (1478,1486,1487,1502,1543,1545,1552)`.

**F8 [MEDIUM] "niches d’accueil" read as a reception counter.**
Observation 509 → NAMES-EXISTING TERM-226 "reception counter" (alias BROADER); #1523/#1524 setting "recess at a reception counter"; translation "reception recesses"; candidate 484 "the recess at a counter". The passage stands in "Les sanitaires" of a memento on a private house (p. 13); the source names no counter. The figures it sets against the rule (30 cm, 60 cm) are the knee recess, which is why the rows are filed under knee and toe clearance depth/width (P47, P60) — the parameter and the term contradict each other.
Command: `select extraction_id,parameter_id,setting from source_value_extractions where extraction_id in (1523,1524)`.

**F9 [MEDIUM] Figures the sources state that no row carries (L2 standing subject 4).**
REF-01147: sliding door "de 1m15 par 2m02" (Schéma 11, p. 13) — no row; minimum leaf "90 cm" (pp. 6, 9) only inside settings; "sur 20 cm de hauteur" (p. 9); the 4 % condition of #1583 only in a setting; third 1.50 m turning space (Schéma 11); "barre d’appui fixe contre le mur et à l’opposé"; "lave-mains accessible et proche".
REF-01060: both classroom tables (p. 26: whispers 45–60, door 68, chairs 65–70, lecture with microphone 50–65; whispers 50–65 and 45–50, chairs 85, lecture 50–60, facing the board 55) exist only as prose inside the setting of #1545; piano 65–80 dBA and 65–70 dBA two floors up (p. 30); Lazarus 1986: 55 dBA at 1 m, voice raised from 45 dBA, 72 and 78 dBA needed in 70 dBA (p. 28); base 35–40 dBA of the test room (p. 46); "moins de 40 % de leurs professeur(e)s utilisent les microphones" (p. 16); the loss of high frequencies and of lip-reading when the teacher faces the board (p. 27). GAP-806 declares only the NS 8175 5 dB correction.
REF-01104: "Williams and Vouchilas (2013) reported minimal sensitivity … only 6.4%" (colour) — the contrary figure has no row while #1454/#1455 carry the others.
Command: `select count(*) from source_value_extractions where ref_id='REF-01147' and claim_text like '%1m15%'` → 0.

**F10 [MEDIUM] Lens links: the warrant column does not hold the warrant.**
- All 330 `heading` links of REF-01147 cite "personne à mobilité réduite". That heading can warrant MOB; it is also given as the warrant of b210, A-NOSIGHT, d440, A-PRECISION, A-STABLE, A-TIME etc., which differ row by row and are the recorder's choice. The source defines PMR on p. 4 as "personnes en situation de handicap, personnes âgées, parents avec enfants en bas âge".
- #1495 (contrast marks on glazed doors): MOB + b210 + A-STABLE. A-STABLE is the vestibular need ("hold the visual reference still"); the same code is on #1478, #1479, #1502, #1507. #1472 (shelter from rain) carries A-TIME ("impose no time pressure").
- #1567: BLIND by `context`, with the reason "it does not say who speaks here" — an identity assigned to an unidentified speaker.
- #1549/#1550: DEAF where the source says "utilisateur(trice)s avec différentes capacités".
- `evidence_population_match` REF-01060-ADHD: "Attention disorders and generalised or social anxiety are each given for about half" — the source gives one "(environ 50 %)" after both together (p. 16).
Command: `select extraction_id,identity_code,icf_code,needs_code,basis,basis_text,basis_reason from extraction_lens_links where extraction_id in (1495,1567,1549)`.

**F11 [MEDIUM] connections — CON-0021 (confidence HIGH) keeps what the hand fix took out of the rows.**
"with a door of 83 cm clear, opened towards the person, REF-01147 asks for 2.20 m". Spot-repair lines 16–17 rewrote #1591/#1592 because "That the door opens towards the person is seen in the drawing only"; the connection written from them was not touched. The 83 cm is not in Schéma 7's sentence either. CON-0022: "Loud music hinders all of them" — the source has one blind person's account of loud music in a shop; it also reports that more than 30 % listen to music to block noise and one participant who read better with a piano playing.
Command: `select con_id,confidence,description from connections where con_id in ('CON-0021','CON-0022')`.

**F12 [LOW]** 
- #1507: "plafonniers qui évitent le maximum de zones d’ombre" filed under provision "glare-free lighting"; the sentence is about shadow.
- #1454/#1455 filed under parameter 8 "LRV contrast", status `verified`: shares of teachers naming "color and tonal contrasts" / "certain colors or contrasts" as triggers; neither is a luminance contrast, and #1455 puts a harm mark on that parameter.
- 29 REF-01104 rows are `root_type='untraced'` with `echo_of` NULL while the quote names the study (Gaines 2014, Parmar 2021 …); the same loader fills `echo_of` for REF-01060 ('Ryhl 2016b', 'Drever 2017'). #1547 (Nilsson 2007) likewise.
- observation 501 `passage utile` → SYNONYM of "door width"; the source uses it of corridors too ("prévoir un passage utile plus large", p. 9).
- #1529 setting attaches "More than two thirds of the students surveyed had trouble concentrating" to the one room measured at 39 dBA; the survey is of "ce genre d’environnement".
- GAP-804 "21 of 2071 were autistic people" under "its seven studies": 2071 is the total across the ten included studies; 21 is 18 adults plus 3 pupils, a sum the source does not make.
- source_scans 186 note: drawings "agree with their captions"; on p. 9 the drawing is a cross-section (≥ 0,90 above, ≥ 1,05 at the floor, ≥ 0,20 high) with no corner in it, which GAP-803(2) itself half says; the note names two drawing-only numbers and the p. 13 plan carries more (>0,40; 1.20/1.10/0.90 against 1.16/0.80/0.80).
- At d684a038 the 18 hand-fix lines and 8 issue lines of run 5 exist only in the scratchpad: `select count(*) from gap_handfixes where created_by_session='session_2026-12-24-research-run-5-topics-fr'` → 0 (run 4's migration carried its 7).

**WITHHELD FOR OWNER (doctrinal) — type and tier of REF-01147.** Filed `standard_eb` / national / tier 2 under the answer of 2026-12-07 ("a disability organisation's restatement of a norm is T2"), whose CONDITION is a publication "whose figures it attributes to a norm". The memento attributes one figure to a norm, says "Ce document n’a pas vocation à rappeler les règles d’accessibilité", and goes past the rules from use (corridor wider than 90, recess 50 × 80, thresholds and anchoring fittings). The same answer's assumption keeps a DPO publication of its own choices at Co-1. Which of the two this document is, is not a factual question.

**NULLs and what held (run 5)**
- [NULL: all 166 claim_text quotes, 29 relation quotes, 70 observation forms and context quotes against the three texts, whitespace-normalised — examined, nothing found] (five relation `to_label`s are not spans: 154, 157, 158, 160, 170).
- [NULL: REF-01147 title, corporate author, institution, year against the payload — examined, nothing found]
- [NULL: REF-01148 to REF-01153 authors, year, title, pages and DOI against the reference list of REF-01060 — examined, nothing found]
- [NULL: measured levels of REF-01060 (#1529–1538) taken for recommendations — examined, nothing found: all are `finding`; the ISO figures #1539/#1540 are `untraced` with `echo_of='ISO 22955:2021'`]
- [NULL: mismatch notes of REF-01147-MOB (p. 20 does not say who the members are) and of the 237 sample (27 "issu(e)s du groupe de participants(e)s de la première étude", p. 16) — examined, nothing found]
- [NULL: GAP-805's absence, attacked through the one unscreened result of exec 456 whose title reads as a study ("Carre alexandra, 2021, Etude scientifique positionnement fauteuil") — retrieved: it is about wheelchair users carried in adapted vehicles, not circulation space. The gap's own words limit it to two web searches; no scholarly index was queried in French, which the gap does not hide]
- [NULL: exec 458 forward search — OpenAlex id W4407246007 is the French edition, count 0, `absence_class='wrong_index'` says so honestly]
- [NULL: candidate 103 as duplicate of 64 — same DOI, examined, nothing found]
- [NULL: English of the French, 137 reviewed texts read beside the French for REF-01147 and REF-01060 — nothing found beyond F8]

=====================================================================
SUBJECT 2 — RUN 4 REPAIRS
=====================================================================

**G1 [MEDIUM→HIGH for the claim] qc-report.md: "the whole text was read again, and each statement was compared with the rows"; finding 549 "accepted … 100 rows added". Statements of REF-01139 with a figure still have no row, live or retired, in quote or setting.**
- p. 36 (6.2), marked M M: width-to-height ratio of characters "entre 3:5 et 1:1", R R "de préférence, être de 3:4"; lower-case to capital height "d’au moins 3:4" (M M); stroke width to height "entre 1:5 et 1:10" (M M). These stand in the same bullet list as the letter heights that finding 537 rewrote.
- p. 36: border "d'une largeur équivalente à 10% de la largeur du panneau".
- p. 37: "largeur de trait entre 10% et 15% de la hauteur".
- p. 38: sloping panel "inclinaison d’au moins 45 degrés et d’au plus 60 degrés".
- p. 20 (M R): vision panel "d’au moins 1400 mm de hauteur, la base étant à 400 mm du sol" (#1136 holds only that there must be one).
- p. 27: barrier "hauteur d’au moins 900 mm et d’au plus 1070 mm"; bars "largeur d’au moins 150 mm" (only the 40 mm of #1413 is held).
- p. 24: first descending step "au moins à 900 mm de la zone de déplacement".
- p. 30: "témoins lumineux dont la plus petite dimension est d’au moins 64 mm" (the same bullet as #1262/#1263).
Command: `select count(*) from source_value_extractions where ref_id='REF-01139' and (claim_text like '%3:5%' or claim_text like '%1:10%' or claim_text like '%45 degrés%' or claim_text like '%64 mm%' or claim_text like '%1070 mm et%')` → 0.

**G2 [MEDIUM] Harm marks: the repair applied its own rule to two rows and not to their neighbours.**
The retirement reason of #902/#1061 is "The source reports a danger or a failure, and the row did not carry the mark". Same source, same shape, harm_finding still 0: #901 ("für Rollstühle nicht benutzbar"), #967 ("die Gefahr von Gleitbeginn"), #1062 ("geringe Sicherheit … überschritten"). REF-01139 states a danger in so many words five times — "Une porte ou une surface vitrée pleine hauteur constitue un danger" (pp. 20, 46), "Une hauteur libre insuffisante constitue un danger" (p. 21 = #1141, harm 0; p. 26), protruding objects "pour ne pas constituer un danger" (p. 21) — and its only harm rows are #1265 and #1268. #1377 ("sources potentielles d’éblouissement. Ils doivent être évités") likewise 0.
Command: `select extraction_id,harm_finding,claimed_value from source_value_extractions where extraction_id in (901,967,1062,1141,1377)`.

**G3 [LOW] The fifteen IES lines (#1286, #1288 … #1314) are `figure_role='finding'`, `root_type='untraced'`, `echo_of` NULL.** A standard's level that the source restates is not something the source found, and the standard ("Norme IES : de l’Illuminating Engineering Society of North America") is named only in prose in the setting.

**G4 [LOW] #1429 "des comptoirs qui sont doux" → "worktops that are smooth" (reviewed).** Under the heading of touch "doux" is soft or pleasant to the touch; "smooth" is "lisse".

**NULLs and what held (run 4)**
- [NULL: the lux table, 30 rows #1285–#1314 against the page in layout — examined, nothing found: every IES/suggested pair, general/directed assignment and the "twice as much" of each setting agrees; the table carries no M/R and no row claims one]
- [NULL: stair, landing and lift-car lux #1277–#1284 with their M M / R R marks — examined, nothing found]
- [NULL: letter heights #1252–#1261 (values, "at least", distances, the M M of the governing bullet) and #1393 (35 %) — examined, nothing found]
- [NULL: levels minimum/recommended, new/renovation — 125 live REF-01139 rows matched by script to the M/R letters of the re-fetched PDF's layout; pages 20, 26, 31, 36 and 38 read line by line for the rest (1136, 1198–1203, 1223–1229, 1379–1381, 1410–1414): nothing found. The two-column script could not place about 127 rows whose mark sits on a parent bullet; of those only the pages named were read]
- [NULL: #1262/#1263 (1830; 2000–2400), #1410–#1414 — examined, nothing found]
- [NULL: the seven hand-changed cells: parameter 4 direction, ref and rationale read back as logged and `specifications` holds no row on parameter 4; alias 2601 "hauteur des caractères" under TERM-098 as BROADER, the phrase standing in 6.2 on signs read by sight; REF-01140 publisher NULL with the funder in grey_reason; the population note — "aucun des participants … ne réside en milieu de groupe" (printed p. 29), "barrières de communication" and "relativement homogène" (printed p. 48) are in the text; the seven `gap_handfixes` rows equal the seven log lines — examined, nothing found]
- [NULL: REF-01140 co-researchers: "deux personnes autistes sont membres de l’équipe de recherche (MG et LG)"; Giroux and Guerrero are credited rows — examined, nothing found. Tier not raised, per instruction (OD-177)]
- [NULL: REF-01140 counts in settings (34, 31, 28, 11 of 42; all 42; "près du tiers"; half for heat) against tables 5 and 6 and p. 38 — examined, nothing found]
- [NULL: #1269/#1270 quotes and ranges against the German text — examined, nothing found]
- [NULL: the second reader's corrections of the 180 texts: review_4_out.json's one correction (translation 1396, CSA-B44 title) is applied as 1456 — examined, nothing found]

=====================================================================
CLOSING BLOCK
=====================================================================

```json adversarial-findings
[
  {"lens": "L2-fidelity", "subject_table": "term_aliases", "subject_key": "observations 518-522, 527, 549, 551",
   "claim_attacked": "each new French alias is a synonym of the term it was filed under",
   "method": "read every adjudication and alias of the session beside its term; largeur, dimensions, longueur minimum and dimensions suffisantes are SYNONYM of garage and bedroom dimensions, and sols glissants is SYNONYM of slip-resistant surface",
   "artefact": "retrieval-log/session_2026-12-24-research-run-5-topics-fr/623448d55bcdd3e3-full-text.txt", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L3-independence", "subject_table": "source_value_extractions", "subject_key": "1463, 1464, 1492, 1583, 1587 and the other REF-01147 rows rooted in REF-01147",
   "claim_attacked": "the figures of REF-01147 are that source's own assertions (root_type committee_assertion, root_ref_id REF-01147, echo_of NULL)",
   "method": "compared the roots with the session's own population note, which says several dimensions are those of the French rules, and with the code rows already held (321, 239, 240) that carry the same 5 % and 10 m",
   "artefact": "scratchpad/session_2026-12-24-research-run-5-topics-fr/work/load_rows.py", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S3-containment", "subject_table": "source_value_extractions", "subject_key": "1587-1597",
   "claim_attacked": "the eleven values written the French way were entered rightly and no rule was got round",
   "method": "recomputed each value from the quote (all eleven right, eleven rows for eleven log lines); read hand() in load_rows.py, which replaces retrieval_log.number_tokens and rewrites the quote before the guard reads it; ran the unpatched reader on 1m40, which returns 1 and 40, so amend-extraction will refuse these rows; value_as_written is NULL on all",
   "artefact": "scratchpad/session_2026-12-24-research-run-5-topics-fr/work/load_rows.py", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L1-existence", "subject_table": "citation_mining", "subject_key": "acoustics-speech-intelligibility-disability / ASI-15 (REF-01060)",
   "claim_attacked": "Ryhl 2013 is a lead already (REF-00966)",
   "method": "resolved REF-00966 in source_locators: MacLennan and others 2023; searched locators, candidates and sources for Ryhl 2013: none",
   "artefact": "retrieval-log/session_2026-12-24-research-run-5-topics-fr/0c1239350d1e01db-full-text.txt", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L1-existence", "subject_table": "search_candidates", "subject_key": "62, 100, 485, 491, 494, 495, 496; gaps GAP-805; search_executions 452, 453, 455",
   "claim_attacked": "what the notes say 'by the search page' or 're-described from the source' rests on a saved artefact",
   "method": "opened the search artefacts: titles and URLs only, no snippet; read the run's manifest: no retrieval of the DOIs of candidates 62 and 100, a zero-byte fetch for dumas-01812712 which has no candidate row; GAP-805 states the 125 by 75 cm claim without the qualifier",
   "artefact": "retrieval-log/session_2026-12-24-research-run-5-topics-fr/03cf9f86f7c3054d.json", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S1-harm-reached-row", "subject_table": "extraction_relations", "subject_key": "153, 155, 160, 170",
   "claim_attacked": "each insufficient edge points at the thing the source says is not enough",
   "method": "read each edge beside its passage: 170 points at an ISO level the source calls met, with measured 55 dBA above it and stated unnamed; 153 at prolonged daylight; 160 at a label not in the source; 155 calls 'on dit' a standard and passes over row 1483",
   "artefact": "retrieval-log/session_2026-12-24-research-run-5-topics-fr/0c1239350d1e01db-full-text.txt", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S1-harm-reached-row", "subject_table": "source_value_extractions", "subject_key": "1478, 1486, 1487, 1502, 1543, 1545, 1552",
   "claim_attacked": "statements of harm in the three sources carry the harm mark",
   "method": "listed rows whose quote states a harm and compared harm_finding with rows of the same shape that are marked (1494, 1580); searched for the tunnel carts, social isolation and prolonged noise statements: no row",
   "artefact": "retrieval-log/session_2026-12-24-research-run-5-topics-fr/0c1239350d1e01db-full-text.txt", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "term_adjudications", "subject_key": "observation 509; extractions 1523, 1524",
   "claim_attacked": "niches d'accueil names the reception counter (TERM-226)",
   "method": "read page 13: the phrase stands under Les sanitaires of a memento on a private house, names no counter, and its regulation figures are the knee recess under which the two rows are filed",
   "artefact": "retrieval-log/session_2026-12-24-research-run-5-topics-fr/623448d55bcdd3e3-full-text.txt", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "REF-01147, REF-01060, REF-01104 (figures with no row)",
   "claim_attacked": "every dimension, level and contrary figure the three sources state has a row",
   "method": "swept each text for numerals with units and compared with the quotes held: sliding door 1m15 par 2m02, both classroom tables, piano levels, Lazarus speech levels, the 6.4 % of Williams and Vouchilas have none",
   "artefact": "retrieval-log/session_2026-12-24-research-run-5-topics-fr/0c1239350d1e01db-full-text.txt", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L5-population", "subject_table": "extraction_lens_links", "subject_key": "extractions 1472, 1495, 1549, 1550, 1567; evidence_population_match REF-01060-ADHD",
   "claim_attacked": "each link's basis and basis_text hold the warrant of the code linked",
   "method": "read the 330 heading links: one heading, personne a mobilite reduite, is given as warrant for b210, A-NOSIGHT, A-STABLE and A-TIME; 1567 links BLIND while its own reason says the speaker is not identified; 1549 links DEAF to users of different abilities; the ADHD note splits one 'environ 50 %' into two halves",
   "artefact": "retrieval-log/session_2026-12-24-research-run-5-topics-fr/623448d55bcdd3e3-full-text.txt", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S3-containment", "subject_table": "connections", "subject_key": "CON-0021, CON-0022",
   "claim_attacked": "the connections say what the rows under them say after the hand fixes",
   "method": "compared CON-0021 with spot-repair lines 16 and 17, which removed 'opened towards the person' from rows 1591 and 1592 as seen in the drawing only; the connection still states it and adds 83 cm; CON-0022 says loud music hinders all of them against one account and two contrary ones",
   "artefact": "scratchpad/session_2026-12-24-research-run-5-topics-fr/spot-repairs.jsonl", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "1454, 1455, 1507, 1529; REF-01104 rows with echo_of NULL",
   "claim_attacked": "each figure is filed under the parameter or provision it is a figure of, and each restated author is credited in the root columns",
   "method": "read the rows beside the text: shares of teachers on colours filed under LRV contrast as verified; shadow filed under glare-free lighting; a survey share attached to one measured room; 29 restated statements untraced with no echo_of while the same loader fills it for REF-01060",
   "artefact": "retrieval-log/session_2026-12-16-research-run-3-lrv-contrast/31f9211e4d57cc24-full-text.txt", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S4-sequence", "subject_table": "gap_handfixes", "subject_key": "session_2026-12-24-research-run-5-topics-fr",
   "claim_attacked": "the hand fixes of run 5 are recorded where the next tool correction reads them",
   "method": "counted gap_handfixes and gap_occurrences for the session at d684a038: 0 and 0, against 18 lines of spot-repairs.jsonl and 8 of issues.jsonl; run 4's migration carried its 7 and 14",
   "artefact": "scratchpad/session_2026-12-24-research-run-5-topics-fr/spot-repairs.jsonl", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01147",
   "claim_attacked": "REF-01147 is a named-organisation evidence-based standard, standard_eb, tier 2",
   "method": "read the owner answer of 2026-12-07 and its condition beside the memento, which disclaims restating the rules, credits one figure to a norm and goes past the rules from use; whether that is a restated norm or a disability organisation's own publication is doctrine, not fact",
   "artefact": "retrieval-log/session_2026-12-24-research-run-5-topics-fr/623448d55bcdd3e3-full-text.txt", "verdict": "WITHHELD-FOR-OWNER"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "all 166 rows of the session; 1587-1597 for value",
   "claim_attacked": "every quote is in its source and every stored value is the figure the quote states",
   "method": "normalised whitespace and compared all 166 claim_text, the 29 relation quotes and the 70 observation forms with the three texts: 0 misses; recomputed the eleven French-notation values by hand",
   "artefact": "retrieval-log/session_2026-12-24-research-run-5-topics-fr/623448d55bcdd3e3-full-text.txt", "verdict": "SURVIVED"},
  {"lens": "L1-existence", "subject_table": "source_locators", "subject_key": "REF-01148 to REF-01153; evidence_sources REF-01147",
   "claim_attacked": "the bibliographic fields of the six staged references and of REF-01147 are those of the payload",
   "method": "compared authors, year, title, pages and DOI with the reference list of REF-01060, and title, corporate author, institution and year of REF-01147 with its first page",
   "artefact": "retrieval-log/session_2026-12-24-research-run-5-topics-fr/0c1239350d1e01db-full-text.txt", "verdict": "SURVIVED"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "evidence_population_match", "subject_key": "session_2026-12-24-resea-REF-01147-MOB; session_2026-12-24-resea-REF-01060-DEAF; session_2026-12-24-resea-REF-01140-AUT",
   "claim_attacked": "the mismatch notes say what the payloads say",
   "method": "read page 20 of the memento (no statement of who the members are), page 16 of the report (the 27 interviewed came from the 212) and printed pages 29 and 48 of REF-01140 (no group setting; barriers of communication; fairly uniform sample)",
   "artefact": "retrieval-log/session_2026-12-24-research-run-4-can-fr/28320bc5294a8658-full-text.txt", "verdict": "SURVIVED"},
  {"lens": "L6-contrary", "subject_table": "gaps", "subject_key": "GAP-805",
   "claim_attacked": "no study with wheelchair users on turning, door or corridor space was found in French",
   "method": "took the one screened result of exec 456 whose title reads as a study and had no candidate row (Carre 2021) and retrieved it: it treats wheelchair users carried in adapted vehicles, not circulation space; the gap limits itself to two web searches and says so",
   "artefact": "retrieval-log/session_2026-12-24-research-run-5-topics-fr/03cf9f86f7c3054d.json", "verdict": "SURVIVED"},
  {"lens": "L8-query-shape", "subject_table": "search_executions", "subject_key": "458",
   "claim_attacked": "the zero-yield forward search on REF-01060 is a wrong-index absence, not a genuine one",
   "method": "read both OpenAlex payloads: W4407246007 is the French edition with cited_by_count 0 and the query returned count 0; absence_class is wrong_index and the note says the English edition was not looked up",
   "artefact": "retrieval-log/session_2026-12-24-research-run-5-topics-fr/0586594ffd9df6c5.json", "verdict": "SURVIVED"},
  {"lens": "L7-recognition", "subject_table": "evidence_source_authors", "subject_key": "REF-01140",
   "claim_attacked": "the autistic co-researchers of REF-01140 are credited and the claim that two autistic people were on the team is the report's own",
   "method": "found 'deux personnes autistes sont membres de l'equipe de recherche (MG et LG)' in the text and both names as contributor rows; the tier itself was left alone as instructed (OD-177)",
   "artefact": "retrieval-log/session_2026-12-24-research-run-4-can-fr/28320bc5294a8658-full-text.txt", "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "REF-01139 (figures with no row after the run-4 repair)",
   "claim_attacked": "qc-report.md: the whole text was read again and each statement was compared with the rows; finding 549 repaired",
   "method": "swept the text for ratios, degrees, percentages and lengths and searched live and retired quotes and settings: character proportions 3:5 to 1:1, 3:4, 1:5 to 1:10, panel slope 45 to 60 degrees, vision panel 1400 and 400 mm, barrier 900 to 1070 and 150 mm, 900 mm before a descending step, 64 mm lights, 10 % border, 10 to 15 % stroke have no row",
   "artefact": "retrieval-log/session_2026-12-24-research-run-4-can-fr/ecf9d5598a07a766-full-text.txt", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S1-harm-reached-row", "subject_table": "source_value_extractions", "subject_key": "901, 967, 1062, 1141, 1377",
   "claim_attacked": "run-4 finding 543/544 repaired: rows whose source reports a danger carry the mark",
   "method": "applied the retirement reason of rows 902 and 1061 to their neighbours in REF-01133 and to the five 'constitue un danger' sentences of REF-01139: harm_finding is 0 on all of them",
   "artefact": "retrieval-log/session_2026-12-24-research-run-4-can-fr/ecf9d5598a07a766-full-text.txt", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "1286-1314 even ids (IES lines); 1429",
   "claim_attacked": "the lighting society's amounts are recorded as what they are, and 'doux' is rendered faithfully",
   "method": "read role, root and echo of the fifteen IES rows: finding, untraced, echo_of NULL, the standard named in the setting only; read 1429: doux rendered smooth under the heading of touch",
   "artefact": "scripts/migrations/data_20261224081511_2026-12-24-research-run-4-can-fr.sql", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "1252-1264, 1277-1314, 1410-1414 and 125 further REF-01139 rows",
   "claim_attacked": "lux amounts, letter heights and the level of each row (minimum or recommended, new or renovation) are those of the page",
   "method": "retrieved the PDF again from the manifest URL (same sha256), printed pages in layout and compared: the lux table pair by pair, the heights table, and the M/R letters for 125 rows by script and for pages 20, 26, 31, 36, 38 by eye; about 127 rows whose mark sits on a parent bullet were not placed by the script and only those pages were read",
   "artefact": "retrieval-log/session_2026-12-24-research-run-4-can-fr/ecf9d5598a07a766-full-text.txt", "verdict": "SURVIVED"},
  {"lens": "S3-containment", "subject_table": "gap_handfixes", "subject_key": "the seven run-4 hand-changed cells",
   "claim_attacked": "each of the seven cells holds the value logged, for the reason logged, and nothing else moved with it",
   "method": "read back parameter 4 (direction, ref, rationale; no specification uses it), alias 2601 (TERM-098, BROADER, phrase in section 6.2), the REF-01140 note and publisher; matched the seven log lines to the seven gap_handfixes rows; checked that the reviewer's one correction in review_4_out.json was applied as translation 1456",
   "artefact": "scratchpad/session_2026-12-24-research-run-4-can-fr/spot-repairs.jsonl", "verdict": "SURVIVED"}
]
```