# Decision log, session_2026-12-06-ccr-806a116d-ef0v1t: the owed role questions (unreviewed)

Decider: Opus-class writer under the pipeline protocol, 2026-12-07. Worked only on
`scratchpad/session_2026-12-06-ccr-806a116d-ef0v1t/guidebook9.db`, copied from `data/guidebook.db`
(sha256 5aa1775e72ca4ebbb4514d37f32dac8bef2fdf2040b0976689e5844cf88e182d at copy; the canonical file already
carries the spot repairs SR-01 to SR-13: extractions to 341, GAP-405 to GAP-407 present, 312 retired). No SQL by
hand, no migration emitted or applied, nothing committed or pushed, no adversarial pass recorded. Every db.py call
carried `GUIDEBOOK_DB_PATH=$PWD/scratchpad/session_2026-12-06-ccr-806a116d-ef0v1t/guidebook9.db` inline and
`--session session_2026-12-06-ccr-806a116d-ef0v1t`.

Warrants read this run (quoted where cited): CLAUDE.md; decisions/DR-2026-08-19-research-restart-operative-instrument.md
(§A, §C, §9); governance/decision-protocol.md (§1, §2); references/project-standards.md (OD-125 to OD-135 and the
corrections of 2026-12-02, the owner statements 2026-10-09 and 2026-11-12 (second), the 2026-08-26 parameter
ruling, the 2026-09-09 minting rule); terms TERM-001, -002, -003, -005, -061, -091, -095 (definitions and scope
notes, read from guidebook9.db); gaps GAP-070, -119, -391, -392, -394, -395 to -399, -404 to -407; the spot-repair
log; the catalogue readings of REF-01037 to REF-01042; scratchpad/session_2026-12-02-ccr-ca753641-j4c63c/adjudication-p13-owed.md
and adjudication-p13-candidates.md.

Full texts read this run (line numbers are lines of these files):
- CN = retrieval-log/session_2026-12-02-ccr-ca753641-j4c63c/a95fe8fde0b1997e-full-text.txt (REF-01042), lines 905-963, 1055-1075
- DE = .../761f03d4bf36ec49-full-text.txt (REF-01040), lines 316-362, 1560-1600, 1686-1708
- IT = .../3ad61c8f3686ff66-full-text.txt (REF-01039), lines 720-760, 915-935, 1120-1160
- FR17 = .../4c39f5a610b9b2dc-full-text.txt (REF-01037), lines 88-108; FR14 = .../29fd8521aad4171c-full-text.txt (REF-01038), lines 94-110
- RBQ = retrieval-log/session_2026-12-06-ccr-806a116d-ef0v1t/4317a2db52ed0775-full-text.txt (REF-01048): PDF p. 31 (lines 1284-1295), p. 32 (1314-1324), p. 34 (1376-1386), p. 41 and p. 42 whole (1648-1713), p. 48 end and p. 49 whole (1940-1996)
- BE = retrieval-log/session_2026-10-30-rest-landing-parameter/e798af6d9a90f764.html (REF-00995, the codex page with the nota van toelichting), and its derived text retrieval-log/session_2026-12-02-ramp-render-pilot/e798af6d9a90f764-full-text.txt lines 266-300, 487-494

Class A = decidable by an Opus-class model under the protocol (decision-protocol §2.2: "D-METH | DG-NON for new
methodology; DG-REVIEW for application of existing methodology"; every A here is an application, so it is
DG-REVIEW: the owner reviews before it is canonical). Class B = reserved to the owner (not executed; the question is
in owner-questions.md).

Entry fields: D-NN, question, class, warrant, decision, commands and results, rows written, TOOL-DEFECT, PREVENTABLE-BY.

## D-01 Length cap tied to a steeper gradient: P3 conditioned on length, or P12 conditioned on gradient (GAP-394 = GAP-119); edges for rows 229-233; REF-01032 refile
- Class: B (owner-reserved).
- Warrant: GAP-119 (category DEC): "the data repair needs an owner"; references/project-standards.md OD-126: "the edge shape is the owner's open question"; the independent check of 2026-12-02 (second), OD-126 (1): "the `condition_on` edges they need have the shape GAP-119 refers to the owner"; GAP-394: "whether a length cap tied to a steeper gradient is a P3 row conditioned on length or a P12 row conditioned on gradient (the same question as GAP-119)". No owner answer found: `git grep -n GAP-119` over the tree (sessions/ included, .ignore bypassed) finds only the referrals, and the ledger tail has no answer.
- Decision: not decided. Recorded a finding on GAP-119: this session's edges 64-72 and 76-79 (P3 condition_on P12) take the opposite shape to edges 43-59 (P12 condition_on P3) while the question is open, and the twelve P12 cap rows they point at (259, 261, 262, 283, 285, 287, 300, 301, 324, 325, 329, 330) have no outgoing edge (verified by query this run), so each reads as an unconditional run ceiling.
- Command: `GUIDEBOOK_DB_PATH=... python3 scripts/db.py amend-gap --gap-id GAP-119 --append-note "D-01 decided by Opus-class writer under the pipeline protocol: classified OWNER-RESERVED (class B) ... Owner question Q1 in .../owner-questions.md." --session session_2026-12-06-ccr-806a116d-ef0v1t`
- Result: OK `{"gap_id": "GAP-119", "appended": true, "status": "OPEN", "chars": 5114}`
- Rows written: GAP-119 amended (note appended). Owner question Q1.
- TOOL-DEFECT: none for the note. relate-extraction accepts a condition_on edge in either direction between parameters 3 and 12 while GAP-119 holds the direction open; nothing reads the open DEC gap.
- PREVENTABLE-BY: a refusal in relate-extraction (or add-extraction's edge path) when an edge joins two parameters named by an OPEN DEC gap's parameter_id without an override reason naming that gap.

## D-02 Is a 150 x 150 cm square a turning circle (parameter 5)? (GAP-394; catalogue reading REF-01040 "not a circle: owner to judge", REF-01039 8.0.2)
- Class: A (which parameter a stated figure fits; application of an existing definition, DG-REVIEW).
- Warrant: TERM-003 (parameter 5) definition "Space for wheelchair 360° rotation" (amended 2026-10-10 to drop the direction; the definition names a space, not a shape). Convention: row 211 (REF-01031) files a square, "1.4미터×1.4미터 이상의 활동공간", under parameter 5 because the clause says it is "so that a wheelchair can turn" (휠체어가 회전할 수 있도록); SR-13 retired row 312 because its square landing "states no turning or manoeuvring space", and adjudication 130 of that phrase is DEFERRED. No owner ruling reserves the question: the "owner to judge" mark is the catalogue agent's (catalogue-readings line 1: "A 'role?' mark is the agent's, for the owner or an adjudicator to settle"). The owner's 2026-11-12 (second) statement asks that parameters be approached "from a higher level abstract vantage" so commonality survives, which favours one turning-space parameter over shape-split ones.
- Decision: a square fits parameter 5 if and only if the source states it as space for turning, rotation or change of direction; its value is filed as the side length with the shape in the setting. A square stated for anything else (passing, landing, rest, waiting) does not fit. Applied: DIN 18040-1 4.1 and DIN 18040-2 4.1, "150 cm Breite und 150 cm Länge für Richtungswechsel und Rangiervorgänge" (DE 338, 1584), and DIN 18040-2 4.3.2, "mindestens 150 cm × 150 cm zum Wenden vorhanden ist" (DE 1703): fit, written. DIN 4.1's 120 cm ("120 cm Breite und geringer Länge, wenn eine Richtungsänderung ... nicht zu erwarten ist", DE 340-341, 1586-1587) is expressly NOT a turning space; it is a width (parameter 4), owed on GAP-394, not written here (the catalogue's "120 x 120" is not in the text layer, which says 120 cm width). DIN 4.1's 150 x 150 cm "für die Begegnung eines Rollstuhlnutzers mit anderen Personen" (passing) does not fit parameter 5. RBQ 3.8.3.2 4) and 3.8.3.3 2) rest sections (1500 x 1500 mm, 1500 x 2000 mm, RBQ p. 31-32) are "sections de repos", not turning: not parameter 5. IT 8.0.2 figures A and F: the squares are in images (IT p. 22 has no text layer between lines 726 and 728), so add-extraction cannot verify a quote; left owed on GAP-394 under this rule.
- Commands (each dry-run first, clean):
  1. `GUIDEBOOK_DB_PATH=... python3 scripts/db.py add-extraction --ref-id REF-01040 --parameter-id 5 --identity MOB --icf d465 --needs A-REACH --lens-basis context --lens-basis-text "Nutzer von Rollstühlen oder" --lens-basis-reason "D-02 decided by Opus-class writer under the pipeline protocol: ..." --claim-type numerical --claimed-value 150 --claimed-unit cm --comparator ">=" --claim-text "150 cm Breite und 150 cm Länge für Richtungswechsel und Rangiervorgänge" --source-section "DIN 18040-1:2010-10, 4.1" --jurisdiction DE --setting "circulation area (Bewegungsfläche) of the infrastructure of a publicly accessible building, for change of direction and manoeuvring; a square of 150 cm by 150 cm (side length), not a circle" --extraction-method full-read --extraction-status preliminary --locator-scheme section --loc-section 4.1 --figure-role claim --relation none --notes "D-02 decided by Opus-class writer under the pipeline protocol: ..." --session session_2026-12-06-ccr-806a116d-ef0v1t`. A first dry-run with `--value-as-written "150 cm Breite und 150 cm Länge"` was REFUSED ("the quote states every claimed number as a numeral ... Drop it"); dropped.
  2. same for DIN 18040-2:2011-09, 4.1 (setting "... of a building with barrier-free dwellings ...").
  3. same shape, `--claim-text "mindestens 150 cm × 150 cm zum Wenden vorhanden ist" --source-section "DIN 18040-2:2011-09, 4.3.2" --loc-section 4.3.2 --lens-basis-text "zum Wenden" --setting "turning area in a corridor ... where the corridor is only 120 cm wide: at least once, and at least every 15 m in long corridors; a square of 150 cm by 150 cm (side length), not a circle"`.
  4. `request-translation --source-table source_value_extractions --source-column claim_text --source-row-id {342,343,344} --target-language EN --stage evidence --session ...`
- Results: OK extractions 342, 343 (writer NOTE: REF-01040 already carries 342 for parameter 5), 344; lens links 536-544 (MOB, d465, A-REACH on each); translations 320, 321, 322 requested.
- Rows written: extractions 342, 343, 344; lens links 536-544; translations 320-322.
- TOOL-DEFECT: none for the writes. Parameter 5's value space now holds diameters and square sides with nothing typed to tell them apart (the shape is only in setting prose); a shape column, or measurement_paradigm static_turning_circle versus a square value, would keep a determination from comparing a 150 cm side with a 150 cm diameter as equal by accident (a 150 cm square contains a 150 cm circle, so the comparison is safe in this direction only).
- PREVENTABLE-BY: the catalogue agent's "owner to judge" mark was copied into GAP-394 as an open judgment without checking the term's definition and row 211's precedent; a reading brief that sends a role question to the definition and the existing rows first would have settled it at the reading.

## D-03 Is a 2.00 m protrusion threshold headroom (parameter 11)? (GAP-394; catalogue reading REF-01042 "P11 2.00 m as a threshold (2.1.2, 2.2.5: role?)")
- Class: A (which parameter a stated figure fits).
- Warrant: TERM-061 (parameter 11) definition "Unobstructed vertical dimension above a route or usable floor area". Convention: row 186 (REF-00987, setting "protruding objects; walkway vertical clearance") and row 275 (REF-01045, "突出物限制：室內通路走廊淨高度不得小於190公分") file a protrusion-section clear height under parameter 11. No ruling reserves it (the "role?" mark is the catalogue agent's, catalogue-readings line 1).
- Decision: two clauses, two answers (CN lines 916-918, 922). 2.2.5 "自动扶梯、楼梯的下部和其他室内外低矮空间可以进入时，应在净高不大于2.00m处采取安全阻挡措施": the 2.00 m is a clear height (净高) and the clause makes any walkable space at or below it be barred, so it fits parameter 11; written with comparator '>' (the barrier is required AT 2.00 m). 2.1.2 "突出部分大于100mm且底面距地面高度小于2.00m时，其底面距地面高度不应大于600mm": the 2.00 m bounds a zone in which obstruction is PERMITTED (projections up to 100 mm, or objects whose underside is at most 600 mm), so it is not an unobstructed dimension; it does not fit parameter 11 and goes to the open pass (a protrusion-zone quantity no parameter holds; minting is the owner's, Q3).
- Lens: BLIND, d450, A-NOSIGHT, basis context (the code names no group at 2.2.5; the reason is the writer's judgment: an overhead obstruction is what a person walking without sight cannot detect with a cane).
- Commands: `GUIDEBOOK_DB_PATH=... python3 scripts/db.py add-extraction --ref-id REF-01042 --parameter-id 11 --identity BLIND --icf d450 --needs A-NOSIGHT --lens-basis context --lens-basis-text "采取安全阻挡措施" --lens-basis-reason "D-03 decided by Opus-class writer under the pipeline protocol: ..." --claim-type numerical --claimed-value 2.00 --claimed-unit m --comparator ">" --claim-text "应在净高不大于2.00m处采取安全阻挡措施" --source-section "GB 55019-2021, 2.2.5" --jurisdiction CN --setting "enterable low space under an escalator or stair, or other low indoor or outdoor space: where the clear height is at most 2.00 m a safety barrier is required, so an unguarded walkable space has a clear height above 2.00 m" --extraction-method full-read --extraction-status preliminary --locator-scheme section --loc-section 2.2.5 --figure-role claim --relation none --notes "D-03 decided by Opus-class writer under the pipeline protocol: ..." --session session_2026-12-06-ccr-806a116d-ef0v1t` (dry-run first, clean); then `request-translation ... --source-row-id 345 ...`
- Results: OK extraction 345; lens links 545-547; translation 323 requested.
- Rows written: extraction 345, lens links 545-547, translation 323.
- TOOL-DEFECT: none. (The comparator vocabulary has '>' so the strict threshold is stated exactly.)
- PREVENTABLE-BY: as D-02: the role mark could have been settled at reading time against TERM-061 and rows 186/275.

## D-04 Is a kerb-ramp or short-ramp rise a per-flight rise (parameter 13)? (GAP-394; catalogue: REF-01039 "P13 15 cm kerb ramp (8.2.1: role?)", REF-01042 "P13 150 mm as a condition on the 1:10 gradient (2.3.1(1): role?)")
- Class: A for the reading; the write depends on Q1 (B).
- Warrant: references/project-standards.md OD-126: "whether a figure is per-flight or total is decided by an Opus-class judgment pass, not by the orchestrator"; OD-133: an Opus-class model must author "contested readings of what a source asserts (OD-126)". TERM-095 scope note: "Whether a source's figure is per flight or total is recorded on its extraction". Hold precedent: adjudication-p13-owed.md item 3 ("add-extraction --relation is required and `none` is false ...; any real edge presupposes GAP-119").
- Decision (reading): both are per-flight rises. GB 55019-2021 2.3.1(1) (CN 924): "坡段起止点的高差不大于150mm" is the height difference between the start and end of a ramp segment (坡段, one flight; 2.3.1(2) uses 每段坡道 for the same unit), so 150 mm is a rise of one flight, and it conditions the 1:10 gradient of row 338. D.M. 236/1989 8.2.1 (IT 1154-1156): "brevi rampe ... per un dislivello massimo di 15 cm" is the level difference of a short ramp with no landing, i.e. one flight, so the 15 cm is both the total and the per-flight rise, and it conditions the 15 % of row 339.
- Decision (write): HELD. Each figure exists only as the condition of a gradient; `--relation none` would state it as absolute, which is false, and any `condition_on` edge takes a side on Q1. Rows to write once Q1 is answered: REF-01042, parameter 13, 150 mm, '<=', claim text "坡段起止点的高差不大于150mm", GB 55019-2021 2.3.1(1), paired with row 338; REF-01039, parameter 13, 15 cm, '<=', claim text "per un dislivello massimo di 15 cm", D.M. 236/1989 8.2.1, paired with row 339.
- Commands: none for this entry (recorded on GAP-394 and GAP-119 by D-01 and D-12).
- Rows written: none.
- TOOL-DEFECT: add-extraction cannot write a figure that is only a condition without either `none` (false) or an edge (a side on Q1); figure_role `condition` exists but still demands `--relation`.
- PREVENTABLE-BY: n/a (held by design).

## D-05 Is a ramp's width a corridor width (parameter 4)? (catalogue REF-01039 "ramp width 0.90 / 1.50 m (8.1.11: role?)"; GAP-404 (4) "ramp width as parameter 4 is an open role question")
- Class: A (which parameter a stated figure fits; an existing convention settles it).
- Warrant: TERM-002 (parameter 4) definition "Clear width of accessible circulation route", scope note "The element-level concept is TERM-048 (circulation route)": a ramp is a segment of a circulation route. Convention: rows 191 (REF-00992 "ramp between walls, upstands or kerbs"), 192 (REF-00987 "ramp run; between handrails"), 222 (REF-01028 ramp sections), 225 (REF-01031 경사로), 227 (REF-01032 rampas) file ramp widths under parameter 4. The canonical label "corridor width" is narrower than its definition, but the definition governs.
- Decision: ramp widths fit parameter 4, with "ramp" in the setting. Written: D.M. 236/1989 8.1.11 0.90 m (one wheelchair user) and 1.50 m (two persons passing) (IT 922-924); RBQ guide 3.8.3.5 1)a) 870 mm passage width (RBQ 1379-1382, PDF p. 34, inside the pages scan 73's notes say were read).
- Commands: `GUIDEBOOK_DB_PATH=... python3 scripts/db.py add-extraction --ref-id REF-01039 --parameter-id 4 --identity MOB --icf d465 --needs A-REACH --lens-basis context --lens-basis-text "sedia a ruote" --lens-basis-reason "D-05 decided by Opus-class writer under the pipeline protocol: ..." --claim-type numerical --claimed-value 0.90 --claimed-unit m --comparator ">=" --claim-text "di 0,90 m per consentire il transito di una persona su sedia a ruote" --source-section "D.M. 14-6-1989 n. 236, 8.1.11" --jurisdiction IT --setting "ramp, minimum width for the passage of one wheelchair user (1.50 m where two persons must pass is a sibling row)" --extraction-method full-read --extraction-status preliminary --locator-scheme section --loc-section 8.1.11 --figure-role claim --relation none --notes "D-05 decided by Opus-class writer under the pipeline protocol: ..." --session ...` (dry-run first, clean; the dry-run's setting carried an art. 1 scope clause taken from GAP-407 rather than from a line read this run, so it was removed before the write); the same for `--claimed-value 1.50 --claim-text "di 1,50 m per consentire l'incrocio di due persone"`; and `--ref-id REF-01048 --claimed-value 870 --claimed-unit mm --claim-text "une largeur de passage d’au moins 870 mm" --source-section "Guide RBQ 2022, art. 3.8.3.5 1)a)" --jurisdiction CA --loc-section 3.8.3.5 --loc-paragraph "1)a)"` (these two written without a separate dry-run; add-extraction verified both quotes at write). Then `request-translation` for rows 346-348.
- Results: OK extractions 346, 347 (NOTE: REF-01039 already carries 346), 348 (NOTE: REF-01048 already carries 313, 314 for parameter 4); lens links 548-556; translations 324, 325, 326.
- Rows written: extractions 346, 347, 348; lens links 548-556; translations 324-326.
- TOOL-DEFECT: none. (Parameter 4's canonical label "corridor width" invites the misreading; renaming a term is `rename-term`, a base change outside this pass.)
- PREVENTABLE-BY: as D-02 (role mark not checked against the definition and existing rows).

## D-06 Is a kerb-ramp gradient a ramp gradient (parameter 3)? (GAP-394 SR-06: "CN GB 55019-2021 2.10.4 kerb ramps 1:20 ... and 1:12 ... need a role judgment before extraction")
- Class: A (which parameter a stated figure fits; existing convention).
- Warrant: TERM-001 (parameter 3) definition "Slope of an accessible ramp expressed as ratio or percentage"; a kerb ramp (缘石坡道) is a ramp (the code itself calls it a 坡道; RBQ p. 42, read this run, defines the equivalent "bateau de trottoir" as "une rampe intégrée au trottoir"). Convention: row 339 (IT 8.2.1 short ramps where a path meets road level) is filed under parameter 3.
- Decision: fits; both figures written. CN 1065-1067: "1  全宽式单面坡缘石坡道的坡度不应大于1:20；2  其他形式缘石坡道的正面和侧面的坡度不应大于1:12。"
- Commands: `GUIDEBOOK_DB_PATH=... python3 scripts/db.py add-extraction --ref-id REF-01042 --parameter-id 3 --identity MOB --icf d465 --needs A-REACH --lens-basis context --lens-basis-text "缘石坡道" --lens-basis-reason "D-06 decided by Opus-class writer under the pipeline protocol: ..." --claim-type numerical --claimed-value 1:20 --claimed-unit "rise:run ratio" --comparator "<=" --claim-text "全宽式单面坡缘石坡道的坡度不应大于1:20" --source-section "GB 55019-2021, 2.10.4(1)" --jurisdiction CN --setting "full-width single-slope kerb ramp" --extraction-method full-read --extraction-status preliminary --locator-scheme section --loc-section 2.10.4 --loc-paragraph "(1)" --figure-role claim --relation none --notes "D-06 decided by Opus-class writer under the pipeline protocol: ..." --session ...` (dry-run first, clean); the same for 1:12, `--claim-text "其他形式缘石坡道的正面和侧面的坡度不应大于1:12" --source-section "GB 55019-2021, 2.10.4(2)" --loc-paragraph "(2)" --setting "kerb ramp of any form other than full-width single-slope; front and side slopes"` (dry-run first, clean); `request-translation` for 349, 350.
- Results: OK extractions 349 (NOTE: REF-01042 already carries 337, 338 for parameter 3), 350; lens links 557-562; translations 327, 328.
- Rows written: extractions 349, 350; lens links 557-562; translations 327-328.
- TOOL-DEFECT: none.
- PREVENTABLE-BY: the catalogue reading did not list these figures at all (SR-06 found them on re-reading); a reading record per figure (GAP-086) would have.

## D-07 Are a level-entrance floor slope, a door-threshold bevel and a "ressaut" bevel ramp gradients (parameter 3)? (GAP-394 SR-06: CN 2.4.1 1:20, CN 2.5.3 1:10, FR 2017 and FR 2014 ressaut 33 %)
- Class: A (which parameter a stated figure fits). Minting a parameter for these quantities is B (Q3).
- Warrant: TERM-001 definition "Slope of an accessible ramp". Each source sets these apart from its ramps: GB 55019-2021 2.4.1 (CN 954-957) lists three kinds of accessible entrance, "1  地面坡度不大于1: 20的平坡出人口；2  同时设置台阶和轮椅坡道的出入口", so the level-slope entrance (平坡出入口) is distinct from the entrance with a wheelchair ramp (轮椅坡道), and 2.4.2 exempts it from the landing rule; GB 55019-2021 2.5.3 (CN 962-963) is a bevel ("斜面过渡") over a door level difference "高度不应大于15mm", not a ramp; FR 2017 art. 2, II, 2° a) (FR17 99-105) treats the ressaut (a lip of at most 2 cm, or 4 cm "si le ressaut comporte sur toute sa hauteur une pente ne dépassant pas 33 %") separately from the plan incliné and says "Un plan incliné ne présente pas de ressaut"; FR 2014 the same under its own heading "Ressaut :" (FR14 104-110).
- Decision: none fits parameter 3; none written. They go to the open pass (quantities no parameter holds: a level-entrance floor slope, a threshold/lip bevel slope and its height). Whether to mint a parameter for them is the owner's (Q3). Not decided here: whether parameter 3 should be widened to every walking-surface slope; that is the grain question of Q2.
- Commands: none.
- Rows written: none.
- TOOL-DEFECT: the open pass has no home in the database (GAP-394: "the open pass ... was not recorded as source_clauses rows"); these figures live only in this log and in GAP-394's note (D-12).
- PREVENTABLE-BY: n/a.

## D-08 Is the 65 N force to stop a power-assisted door an operating force (parameter 6)? (GAP-404 (4): "65 N to hold a power door (3.8.3.6 6)b)ii), p. 49)")
- Class: A (which parameter a stated figure fits).
- Warrant: TERM-005 (parameter 6) definition "Force required to operate hardware". Every live parameter 6 row is a force a user applies to open or actuate hardware (doors 152-154, 177-178, 184, 218, 269, 317-319; controls 205, 217, 226; a bin lid 204). The RBQ clause (RBQ 1940-1968, PDF p. 48 end and p. 49 whole) applies to the powered door openers of 3.8.2.7 1): "b) sauf s'ils sont munis de capteurs de sécurité : i) assurer l'ouverture complète de la porte en 3 s ou plus ; et ii) exiger une force d'au plus 65 N pour immobiliser la porte."
- Decision: does not fit parameter 6. The 65 N is the force needed to stop a moving powered door, a limit on the door's drive set for entrapment safety and waived where safety sensors are fitted; nobody operates the door by it (the same clause says operation is automatic or by a control). Not written. Open pass (a powered-door stall force); minting is the owner's (Q3). Decided before D-09 was written; logged after it (no command, so the order is immaterial to the database).
- Commands: none.
- Rows written: none.
- TOOL-DEFECT: none.
- PREVENTABLE-BY: n/a.

## D-09 RBQ 3.8.3.4 1)c) 2750 mm on unread PDF p. 42: read the page, then which parameter? (GAP-404 (5): "owed when p. 42 is read")
- Class: A (read the page; which parameter a stated figure fits; existing convention).
- Warrant: TERM-061 (parameter 11) definition "Unobstructed vertical dimension above a route or usable floor area". Convention: row 320 (same guide, 3.8.3.4 2)c), 2300 mm over an interior car park's stalls and vehicle routes) is filed under parameter 11 and kept there by SR-01/SR-02, which changed only its ICF link to d470.
- Read: PDF p. 41 and p. 42 whole (RBQ 1648-1713). p. 42: "1) Toute zone extérieure d'arrivée et de départ de passagers doit : ... c) avoir une hauteur de passage d'au moins 2750 mm au‑dessus de l'espace prévu pour l'arrêt des véhicules et le long des parcours d'accès et de sortie des véhicules." The page's other figures (1500 mm by 6000 mm access aisle, 1)a)) fit no parameter (open pass); p. 41's figures are parking counts (open pass).
- Decision: fits parameter 11; written with the same lens shape as row 320 (MOB, d470, A-REACH). Not recorded as a scan: record-scan computes pages_read itself and would repeat the overstatement GAP-395/GAP-404 (1) record; this log and the row's notes carry the page read.
- Commands: `GUIDEBOOK_DB_PATH=... python3 scripts/db.py add-extraction --ref-id REF-01048 --parameter-id 11 --identity MOB --icf d470 --needs A-REACH --lens-basis context --lens-basis-text "l’espace prévu pour l’arrêt des véhicules" --lens-basis-reason "D-09 decided by Opus-class writer under the pipeline protocol: ..." --claim-type numerical --claimed-value 2750 --claimed-unit mm --comparator ">=" --claim-text "avoir une hauteur de passage d’au moins 2750 mm" --source-section "Guide RBQ 2022, art. 3.8.3.4 1)c)" --jurisdiction CA --setting "exterior passenger loading zone: clear height above the vehicle stopping space and along the vehicle access and exit routes" --extraction-method full-read --extraction-status preliminary --locator-scheme section --loc-section 3.8.3.4 --loc-paragraph "1)c)" --figure-role claim --relation none --notes "D-09 decided by Opus-class writer under the pipeline protocol: ..." --session ...` (dry-run first, clean); `request-translation ... --source-row-id 351 ...`
- Results: OK extraction 351 (NOTE: REF-01048 already carries 320 for parameter 11); lens links 563-565; translation 329.
- Rows written: extraction 351; lens links 563-565; translation 329.
- TOOL-DEFECT: no verb records a page-range reading without recomputing pages_read (GAP-089, GAP-395); a reading done in a decision pass has no scan row.
- PREVENTABLE-BY: GAP-404 (5) already named the page; reading it at the spot repair would have closed it.

## D-10 Does a sloped-route clause (a path, not a ramp) belong under parameter 12 (or 3)? (GAP-391; catalogue REF-01039 "P12 15 m at 5 % to 10 m at 8 % rest landing on a sloped path (8.2.1: role?)"; GAP-404 (4) RBQ rest sections every 30 m)
- Class: B (owner-reserved).
- Warrant: GAP-391 (category DEC): "Whether a sloped-route clause belongs under parameter 12 is the owner's call." The question is not which existing parameter a figure fits but whether a parameter's grain is widened: TERM-091 (parameter 12) is "The horizontal length of a single ramp flight between landings" and TERM-001 (parameter 3) is "Slope of an accessible ramp", so filing a path's rest interval or slope under them widens their scope. references/project-standards.md, owner statement 2026-11-12 (second), "What it does not decide": "who judges a grouping ... are open ... Whether a granularity policy is doctrine (owner-gated) or a tooling convention is `OWNER DECISION REQUIRED`". Minting a route parameter instead is the owner's under the guard of 2026-10-09 ("Screen, then you approve"). adjudication-p13-owed.md 7b already listed "GAP-391 sloped routes" as the owner's. No owner answer found (`git grep -n GAP-391` finds only the gap's own creation, the adjudication files and refusals).
- Decision: not decided. Under the definitions as they stand, the path clauses do not fit (they are paths that the sources distinguish from their ramps: DM 236/89 8.2.1 sends slopes above 5 % to 8.1.11, IT 1141-1143; RBQ 3.8.3.2 4) applies its 30 m rest sections to "parcours intérieurs, que ceux-ci soient de niveau ou inclinés", RBQ 1290-1295), but the corpus already holds two rows that take the wider reading: the French "plan incliné" rest rule (rows 239, 240 under parameter 12, and the plan-incliné gradients 321-330 under parameter 3) and IT 8.2.1's 5 % path slope (row 332 under parameter 3). Owner question Q2.
- Commands: none.
- Rows written: none.
- TOOL-DEFECT: none.
- PREVENTABLE-BY: n/a.

## D-11 REF-00995 Art. 19 para 4: is the 50 cm a per-flight rise or a total? (GAP-070, "contested readings held for an Opus-class judgment pass"; row 252 contested=1; adjudication-p13-owed.md 7b listed it as the owner's)
- Class: A (a contested reading of what a source asserts). The 2026-12-04 listing of it as the owner's is contrary to the ruling and is corrected here.
- Warrant: references/project-standards.md OD-126: "whether a figure is per-flight or total is decided by an Opus-class judgment pass, not by the orchestrator"; OD-133: an Opus-class model must author "delegated resolutions and their checks, by a different instance". The 2026-12-04 adjudication (adjudication-p13-candidates.md line 12) read it per-flight; this entry is the different-instance check.
- Read: the persisted codex page retrieval-log/session_2026-10-30-rest-landing-parameter/e798af6d9a90f764.html, nota van toelichting on Artikel 19: "Per overbrugging van 50 cm niveauverschil of na een lengte van 10 m helling, moet een tussenbordes voorzien worden met een minimale lengte van 150 cm. Dit om de nodige rustpunten te voorzien door te vermijden dat een helling te lang aanhoudt"; the article text, derived text lines 487-489 ("§ 4. Bij een overbrugging van een niveauverschil van meer dan 50 cm of een helling van meer dan 10 m ... moet voor een tussenbordes van 120 cm op 150 cm gezorgd worden"). (The derived text file elides the note's table at lines 274-277, so the note was read in the HTML.)
- Decision: CONFIRMED per-flight. "Per" 50 cm bridged, a landing for rest, set beside a 10 m run already filed per flight (row 118), is the rise between landings. Para 1's gradient bands (row 30) remain totals. The contested flag on row 252 cannot be cleared by any verb (GAP-393); recorded on GAP-070.
- Command: `GUIDEBOOK_DB_PATH=... python3 scripts/db.py amend-gap --gap-id GAP-070 --append-note "D-11 decided by Opus-class writer under the pipeline protocol (a check by a different instance, OD-133): ... CONFIRMED ... GAP-070 stays OPEN for: the rise rows held on GAP-119 (... Q1 ...), REF-00997 (...) and the unrecorded D18/E7 approval (... Q4)." --session session_2026-12-06-ccr-806a116d-ef0v1t`
- Result: OK `{"gap_id": "GAP-070", "appended": true, "status": "OPEN", "chars": 9739}`
- Rows written: GAP-070 amended.
- TOOL-DEFECT: no verb sets or clears `contested` on an existing extraction (GAP-393); a confirmed reading leaves a row flagged contested.
- PREVENTABLE-BY: the 2026-12-04 owed-items table classed the reading as the owner's without citing a rule; the ruling (OD-126) said otherwise.

## D-12 Record the answers on the gaps that held the questions (GAP-394, GAP-404)
- Class: A (recording decisions D-02 to D-10 where the next reader looks; no gap closed, because each still holds owed figures or owner items).
- Warrant: CLAUDE.md §5(b) (prose that contradicts the database) and rule 0's "Record the supersession": a gap that still calls a question open after it is answered misleads the next session, as GAP-394's 2026-12-07 overclaim did (SR-06).
- Commands: `GUIDEBOOK_DB_PATH=... python3 scripts/db.py amend-gap --gap-id GAP-394 --append-note "D-12 decided by Opus-class writer under the pipeline protocol: the role questions this gap held open are answered (...D-02 to D-07): (1) ... (7) ... Still owed on this gap: ..." --session session_2026-12-06-ccr-806a116d-ef0v1t`; `... amend-gap --gap-id GAP-404 --append-note "D-12 decided by Opus-class writer under the pipeline protocol: item (4) and (5) answered (...): ... Items (1) to (3) stand ..." --session ...`
- Results: OK `{"gap_id": "GAP-394", "appended": true, "status": "OPEN", "chars": 4913}`; OK `{"gap_id": "GAP-404", "appended": true, "status": "OPEN", "chars": 2796}`
- Rows written: GAP-394, GAP-404 amended.
- TOOL-DEFECT: none.
- PREVENTABLE-BY: n/a.

## D-13 Mint parameters for the open-pass quantities met here (threshold and lip bevel slope, level-entrance floor slope, protrusion-zone height, powered-door stall force, landing and rest-area size)
- Class: B (owner-reserved).
- Warrant: references/project-standards.md, owner statements 2026-10-09: the guard on names for the parameter list is "Screen, then you approve"; the 2026-09-09 rule: "Mint parameter names with `db.py add-term --from-observation`, never by hand"; OD-134: "When an admitted source uses the concept, run `observe-term`, then adjudication, then `add-term` and `add-parameter`"; catalogue-readings line 15: "They are not minted as parameters here (the owner's decision)." CLAUDE.md §8: "Owner sign-off is required for content and doctrine only".
- Decision: not decided. Owner question Q3.
- Commands: none. Rows written: none.
- TOOL-DEFECT: the open pass has no database home short of a full catalogue record-scan with --clauses (GAP-394).
- PREVENTABLE-BY: n/a.

## D-14 The owner's 2026-10-30 approval of landing spacing as a headline parameter (D18/E7) is not in the rules ledger (GAP-070)
- Class: B (owner-reserved: only the owner can confirm an approval; recording an approval reference by a model is barred, OD-129 answer ACTION (3): "Never hand-written in either case: ... an owner-approval reference").
- Warrant: GAP-070: "The owner's 2026-10-30 approval (D18/E7) is not recorded in references/project-standards.md; record it when this is settled"; base_parameters row 12 notes: "E7 asks that the approval be confirmed, and it is not yet in references/project-standards.md".
- Decision: not decided. Owner question Q4.
- Commands: none. Rows written: none.
- TOOL-DEFECT: none. PREVENTABLE-BY: n/a.

## D-15 Gaps on the list that hold no decidable role question
- Class: neither A nor B: work or tooling owed, nothing to decide.
- GAP-392: catalogue readings of REF-01037 to REF-01042 are recorded; REF-01043's catalogue reading is owed reading work.
- GAP-395: scans 62-67, 69, 70 overstate their reading; owed: re-reading REF-01044, REF-01045, REF-00078 with true scope, and a verb to amend a scan.
- GAP-396: REF-00078 carries SIA 500's standard number and a reused locator; owed: a writer or retire-and-readmit route.
- GAP-397: sequence defects; owed: a Co-1 and Co-2 pass before further admissions.
- GAP-398: rows 264, 265, 271 restate SIA 500:2009 with no root. Executable in principle with `register-root` and `amend-extraction --field root_id/root_type` (both in the amendable set), but `external_root_registry` holds no row yet (a first-of-kind write) and REF-00078 pages 6-9 are unread (GAP-395); not done in this pass, which was limited to role questions.
- GAP-399: REF-01044's edition and Brussels-only scope have no column; owed: tooling.
- GAP-405, GAP-406, GAP-407: tooling (amend-population-match no-op; loc_*/source_section and filled settings not amendable).
- GAP-404 (1)-(3): tooling (scan, extraction_method, population note).
- Commands: none. Rows written: none.

## Finish
- `GUIDEBOOK_DB_PATH=$PWD/scratchpad/session_2026-12-06-ccr-806a116d-ef0v1t/guidebook9.db python3 scripts/audit/research_batch_dod.py --session session_2026-12-06-ccr-806a116d-ef0v1t` -> "COMPLIANT — all research definition-of-done rules met." It reads no extraction row's parameter fit (GAP-086), so it says nothing about D-02 to D-09; R2 and R13 examined 0 tier-1..3 anchors.
- data/guidebook.db sha256 unchanged: 5aa1775e72ca4ebbb4514d37f32dac8bef2fdf2040b0976689e5844cf88e182d.
- Rows written to guidebook9.db: extractions 342-351 (10); lens links 536-565 (30); translations 320-329 requested (10); gaps GAP-119, GAP-070, GAP-394, GAP-404 amended. Nothing retired, no gap closed, no adversarial pass recorded, nothing emitted or committed.
- Owner questions: Q1 (GAP-119 edge shape), Q2 (GAP-391 sloped routes), Q3 (minting open-pass quantities), Q4 (D18/E7 approval) in owner-questions.md.
