# Adversarial pass: session_2026-12-26-directions-from-sources (commit b302a0d4) and the unread hand repairs

Read-only throughout. Nothing was written to the database or the tree. All paths are under `/home/user/guidebook/`. Helper used for every source lookup: `/tmp/claude-0/s/210257203485/scratchpad/critic/k.py` (outside the repository).

Two of the ten directions do not hold (9 and 15), and one group link behind the engine trial is unwarranted. Six directions held (4, 7, 30, 99, 107, 109); two hold on their quote but ignore live rows that set a floor (26, 78). Two earlier directions (6 and 68) were kept by hand-rewritten rationales that fail this session's own test.

## Part 1. Findings, worst first

### F1. HIGH. Parameter 9 (door width) is `higher_is_better`; by the session's own rule it is contested
- **Artefact:** `scripts/migrations/data_20261226022242_2026-12-26-directions-from-sources.sql` (the `WHERE "parameter_id" = 9` statement) and `scratchpad/session_2026-12-26-directions-from-sources/directions.json`, entry 1.
- **Claim:** REF-00468 states wider is better; REF-01105's objection "is the force a door needs, not its width".
- **What breaks it:**
  1. The deciding sentence limits itself. `retrieval-log/session_2026-11-06-pipeline-batch-2/e664fb2f8174f4f8-full-text.txt`, PDF p. 114: "The very wide door that was tested 1041 mm (41 in.) clear opening did not increase the difficulty… although doors wider than this could pose some problems." That is the same shape as "Une zone de déplacement très large peut nuire à l'orientation", on which parameter 4 was recorded `contested` in the same migration.
  2. REF-01105's authors name the width, not the force. `retrieval-log/session_2026-12-16-research-run-3-lrv-contrast/857495d89c2c4c1a-full-text.txt`, PDF p. 10: "some participants voiced concerns with regard to the demands of extra wide doorways required to ensure wheelchair access", and "the conflict between fire safety and internal doorway size should be addressed for the elderly population". The group is older blind and partially sighted residents. Recasting this as force is the author's step, which `reader-brief.md` item 2 forbids.
  3. The reader called 9 "the closest of the 'states' verdicts to being contested" and recorded that the packet left out the p. 10 passage. The brief says "doubt means no".
  4. Harm route: by this direction the engine returns "at least 1200 mm" for MOB (`engine-trial.json`, entry 1). That is beyond the 1041 mm the direction's source tested and warns about, and it gets there through the link in F2.
- **Smaller faults in the same rationale:** extraction 4154's `setting` says "up to the 1040 mm tested" where the source prints 1041 mm. The rationale says "hard for some people to open" where the source gives one participant (L5).
- **Command:** `show('REF-00468','wider doors are better',1800,1200)` and `show('REF-01105','extra wide|larger manual doors',900,900)` from `k.py`.

### F2. HIGH. The MOB link on extraction 5411 is not warranted by the passage
- **Artefact:** `extraction_lens_links` 18738, 18739, 18740 (MOB, d465, A-REACH; basis `context`; run 17). Read by `engine-trial.json`, entry 1.
- **Claim:** a 1.2 m external door "typically concerns wheelchair users".
- **What breaks it:**
  - The basis words "disabled people or older people with reduced mobility" stand in a different sentence, about door type: automatic sliding doors "provide the least barrier to…" (`retrieval-log/session_2026-12-26-research-run-17-low-vision-and-failures/e299effc1aad41d6-full-text.txt`, PDF p. 39).
  - The width sentences name only "a person with sight loss plus a sighted guide (a blind person plus a guide dog is 1.1m)" and "a blind or partially sighted person with a guide dog or helper".
  - The schema comment on `extraction_lens_links.basis` defines `context` as "a code value (tier 4 to 6) whose clause names no group". REF-01223 is tier 2 and its clause names a group.
  - These three links are the only live links with that basis text. Without them the MOB cell's numeric claims are 83 cm, 0.8 m and 0.76 m.
- **Command:** `select * from extraction_lens_links where extraction_id=5411`.

### F3. MEDIUM. Parameter 15 (visual character height): the sentence does not state a direction for the quantity
- **Artefact:** migration statement for parameter 15; `retrieval-log/session_2026-12-25-research-run-16-can-en/12052d156f917bb9-full-text.txt`, PDF pp. 9 and 11.
- **Claim:** "A participant with a developmental disability states it."
- **What breaks it:**
  - Participant 2's sentence is a remedy for one building's plaques: "The plaques did have small writing… Make sure that all signage is in a larger font". `reader-brief.md` item 2 files "says that one particular size is too small or is needed" under "does not state".
  - The rationale supplies the missing step itself: "the size of the font, with which the height of its letters rises". The brief forbids a reader's step and "another quantity than the parameter's definition".
  - Participant 3's sentence is about a proposed digital board, not a sign.
  - The direction comes from three ID-linked finding rows (5228, 5230, 5313). It now governs a parameter whose other 28 rows are BLIND-linked floors conditioned on reading distance.
  - The same source (PDF p. 14) asks for "appropriate fonts and sizes", not larger ones.
- **Contrary search:** I found no row saying larger is worse. `[NULL: all live claim_text and setting cells, patterns for visual field, tunnel vision and "too large" in six languages — examined, nothing found]`.

### F4. MEDIUM. Parameter 68 (horizontal gap, platform to vehicle): the hand-rewritten rationale fails the 26 December test
- **Artefact:** `scratchpad/session_2026-12-24-qc-adjudication/spot-repairs.jsonl`, line 50 (`base_parameters.direction_rationale` #68); `retrieval-log/session_2026-12-24-research-run-3-parameter/b00b847dba17bba0.p0009.png` (statement page 5/6, read as an image).
- **Claim:** "The source states it: getting on is 'besonders kritisch'…"
- **What breaks it:**
  - The sentence reads "Besonders kritisch erweist sich die Situation wenn aufgrund von Toleranzen die Spaltbreite und Niveaudifferenzen im Bereich der maximal zulässigen Vorgaben bewegen oder diese sogar überschreiten." It says what happens at or beyond a maximum. Reader 1 refused parameter 34 on exactly that ground on 26 December.
  - The sentence that does state a direction follows it and names only the height difference: "Die Niveaudifferenzen Perron-Fahrzeug sollten daher möglichst gering sein und bestenfalls null sein."
  - The original warrant ("Spaltbreiten sollen möglichst nahe Null sein") was found to be about joints in the platform surface (`reports/G.json`, finding 503). The direction was kept by swapping in a weaker sentence, with no second reader.
  - `adversarial_findings` 503 still reads SURVIVED with no disposition, though its own adjudication calls it wrong for 68.

### F5. MEDIUM. Parameter 6 (operating force): source pointer and rationale overwritten by hand
- **Artefact:** `spot-repairs.jsonl` (qc-adjudication), lines 52 and 53: `direction_ref_id` REF-01120 to REF-01028, and the rationale.
- **Claim:** "the Spanish order states the direction outright."
- **What breaks it:**
  - The text is "palancas de fácil manejo y requerirán poco esfuerzo" (extraction 205; `d3a11fd3b687a168-full-text.txt`, art. 34.3.f). That is a qualitative requirement on the controls of one toilet cabin. `reader-brief.md` files "asks for 'enough'" and a single special case under "does not state".
  - Extraction 205 is an `absent` row, status `absent-confirmed`. The direction now points at a row recording that the source gives no figure.
  - `scripts/db.py`, `set_parameter_direction`: "RE-STATING A DIRECTION IS REFUSED… If it is wrong, that is a decision (governance/decision-protocol.md), not an amendment." OD-129 ACTION (2): "A refusal of content that breaks a rule is corrected at the call and is never hand-written."
  - `git grep` over `decisions/`, `sessions/`, `governance/` and `references/project-standards.md` found an owner basis for hand-correcting the qualitative rationale cell (ledger line 9145). It found none for re-pointing `direction_ref_id`.
- **Related, outside the listed migrations and not attacked:** migrations `data_20261224014147` and `data_20261224081511` set the directions of 5, 9, 48, 63 and 4 to NULL by hand. Parameters 4 and 9 are therefore being set a second time. The brief's premise that a direction "cannot be changed… once set" has not held in practice.

### F6. MEDIUM. The engine trial ran half the cells
- **Artefact:** `engine-trial.json`; the script that wrote it is `/tmp/claude-0/s/210257203485/scratchpad/trial.py`, which takes `g[0][0]`, the most populous identity only.
- **Claim:** it answers "would the engine choose a harmful value".
- **What breaks it:** ten cells were run of the twenty live (parameter, identity) cells. Not run:
  - 9/BLIND, the group REF-01105 speaks for;
  - 15/ID, the group the direction for 15 is drawn from;
  - 26/LPA; 4/BLIND; 4/AUT; 7/BLIND; 7/AUT; 7/ADHD; 30/BLIND; 107/BLIND.
- **Other limits:** ICF and needs lenses were not run at all. Two of the ten cells returned "INCOHERENT INTERVAL" (15, 78) and one `pending` (109), so they show nothing either way.
- **Command:** `select l.identity_code, count(distinct x.extraction_id) from source_value_extractions x join v_live_lens_links l using(extraction_id) where x.parameter_id=? and x.retired_at is null and l.identity_code is not null group by 1`.

### F7. MEDIUM. Parameter 25 (reach height) was left unset against its reader's verdict
- **Artefact:** `packet-directions-2-answer.json`, id 25: verdict `contested`.
- **Decisive sentence:** REF-00468, PDF p. 105: "the upper limit of reach could be increased for wheeled mobility users but this may result in limitations for people of small stature."
- **What breaks the account:** the brief says "31 proposals were refused by the readers". That is the count of "does not state" verdicts (9 in packet 1, 22 in packet 2). Parameter 25 is neither among them nor among the ten. No committed paper says why it was dropped. `README.md` names `sessions/session_2026-12-26-directions-from-sources.md` as the account; that file does not exist.
- **Rest of the sample:** I read the readers' reasons for 5, 8, 10, 14, 33, 34, 39, 45, 48, 70, 89 and 96; all were principled. A comparative-phrase sweep over the 90 never-proposed parameters turned up 31, 50, 62, 121 and 147; none is a missed statement. `[NULL: 12 refused and 5 never-proposed parameters — examined, no missed direction but 25]`.

### F8. LOW. Parameters 26 and 78 are `lower_is_better` while live rows under each set a floor
- **26:** extraction 3769 (REF-00139, 5.8.5.1(f)) puts the tap "between 300 mm and 400 mm from the front edge of the basin". Rows 3112, 3113 and 3136 file "Kitchen counter depth 60 cm" under reach depth. The deciding sentence (4171) is about storage and lifting tasks, as the rationale admits.
- **78:** rows 3549 ("between 400 mm and 580 mm"), 5003 ("15-20 cm") and 5005 ("10-20 cm") give a lower bound. The rationale's "ideally, to the floor" is silent on them.
- Both quotes, translations and pages are right. No row states the opposite for a group.

### F9. LOW. The contrary search could not see half the parameters
- **Artefact:** `/tmp/claude-0/s/210257203485/scratchpad/contra.py`.
- It runs ten regexes over `claim_text` only; `setting` cells and source texts are not read. It has no pattern at all for 26, 30, 78, 99, 107 or 109.
- The strongest contrary passage for 9 (REF-01105, p. 10) is in no extraction. Only the reader found it.
- My wider search over `claim_text` and `setting` found nothing further for 30, 99, 107 and 109.

### F10. LOW. Claims in the papers that the tree does not support
- **Brief, Part 2:** "spot-repairs.jsonl holds each cell changed by hand". No such file exists in `scratchpad/session_2026-12-23-repair-1-register/` or `scratchpad/session_2026-12-24-repair-2-queue/`.
- **Brief, Part 2:** "24 jurisdiction cells" were set by the verb `set-research-priority`, not by hand.
- **Brief, Part 2:** "194 figures updated". 123 of those 194 UPDATEs change nothing but notes and stamps.
- **Notes cells:** `base_parameters.notes` for 4, 7 and 9 still say "Direction left unset until an admitted source states which way is better". Parameter 9's also says "The direction set on 2026-12-23 from REF-01120 is an inference". Both now contradict the same row.
- **Reader independence:** reader 2 was told its packet held "the doubtful ones". Each direction had one reader, who was shown the proposed direction.

### Held
- **Parameter 4 (contested):** both quotes, pages and groups right.
- **Parameter 7 (contested):** right. The contested side rests on one paragraph of REF-01060 restating Ryhl 2013, which the rationale says.
- **Parameter 30:** right; Norwegian and Swedish sources agree.
- **Parameter 99:** right; Advisory 302.2, PDF p. 108.
- **Parameter 107:** right.
- **Parameter 109:** right. The quoted sentence names no group; the report's title does. The four VINST tables are on PDF pp. 5 to 8.
- **Entry 94:** the sentence bears it (REF-01223, PDF p. 82).
- **GAP-990:** commit 0057e8c2 is an ancestor of `origin/main` and its message names the fix.
- **Containment:** the session's stamp is on exactly 10 `base_parameters` rows and 1 `gaps` row.
- **Authors:** stored authors of REF-01215, REF-01175 and REF-01105 match their payloads.

## Part 2. Hand repairs: what I read

| Session / migration | Cells read | Result | Not read |
|---|---|---|---|
| repair-1-register, `data_20261223232423` | 24 of 24 jurisdiction cells, against the owner's three lists (ledger line 10163) | Match exactly (9 P1, 10 P2, 5 P3). UN is in scope with no group; the owner's "include UN and ISO" can be read either way | 1,173 register inserts |
| repair-2-queue, `data_20261224030453` | 0 | n/a | all (8 gaps, 4 updates, 9 occurrences) |
| qc-adjudication, `data_20261224063648` | All 76 logged cells compared with the live database; 9 against saved sources | 75 unchanged, 1 superseded by a later logged cell (#554). Seven hold: #524, #661, #664, #792, #855 settings; #68 `quantity_kind_source_page`. Three fail: F4 and F5 | 27 other settings, 8 locators, 8 `source_section` pages, 4 `basis_reason`, 7 register cells, scan note, alias note; all 91 new figures, 387 links, 100 translations |
| qc-adjudication, same migration, other checks | #858 and #807 `claimed_value` against the row's own quote; #610, #611, #907 state and history; 5 candidate harm flags (notes only) | Coherent. Author row 460 (REF-01134, by verb) is in the payload, lines 251-252. The REF-01126 BLIND mismatch note is true (PDF pp. 31, 86-87) | — |
| qc-adjudication, `data_20261224065321` | 0 | n/a | 1 gaps note |
| repair-run-9-to-13, `data_20261225003232` | 5 of 5 hand cells against payloads (#33, #37, #40, #69, #1976) | All hold | the other 189 updates |
| research-run-14, three migrations | 4 of 5 (three declination reasons, #33) | All hold: gloss 50 / ISO 2813 (REF-01204 p. 43); 0.4 m/s (REF-01032); 6 to 4 characters per second (REF-01203 p. 18) | `source_locators.recovered_from` (footnote 5) |
| research-run-17, two migrations | 16 of 21: all 4 quote cells and the quotes behind all 12 `stated` cells | Every quote verbatim in REF-01223 or REF-01224. I judged named/inferred for 6 (699, 715, 719, 724, 727, 741); all hold | 6 `stated` judgments, 5 `term_aliases.attestation` cells |

No hand cell I read changes a tier, mints a code or number, alters a critic's finding row, or writes an unfetched bibliographic field. The cells that cross a verb's rule are the three direction cells of F4 and F5.

## Closing block

```json adversarial-findings
[
  {"lens": "L6-contrary", "subject_table": "base_parameters", "subject_key": "9",
   "claim_attacked": "parameter 9 (door width) is higher_is_better; REF-01105's objection is about force, not width",
   "method": "read REF-00468 PDF p. 114 and REF-01105 PDF pp. 10 and 18; the deciding sentence warns that doors wider than the 1041 mm tested could pose problems, and REF-01105's authors name extra wide doorways and internal doorway size for older visually impaired residents; compared with parameter 4, recorded contested on the same sentence shape",
   "artefact": "retrieval-log/session_2026-12-16-research-run-3-lrv-contrast/857495d89c2c4c1a-full-text.txt PDF p. 10; and retrieval-log/session_2026-11-06-pipeline-batch-2/e664fb2f8174f4f8-full-text.txt PDF p. 114",
   "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L5-population", "subject_table": "extraction_lens_links", "subject_key": "18738",
   "claim_attacked": "extraction 5411 (1.2 m external door for a blind person with a guide dog or helper) concerns MOB by context",
   "method": "read REF-01223 PDF p. 39; the basis words stand in the sentence on automatic sliding doors, the width sentences name only people with sight loss with a guide or dog; basis 'context' is defined for tier 4 to 6 clauses naming no group and REF-01223 is tier 2 naming one; links 18738 to 18740 are the only ones with that basis text and they carry the engine trial's 1200 mm for MOB",
   "artefact": "retrieval-log/session_2026-12-26-research-run-17-low-vision-and-failures/e299effc1aad41d6-full-text.txt PDF p. 39",
   "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L2-fidelity", "subject_table": "base_parameters", "subject_key": "15",
   "claim_attacked": "a participant states that larger is better for visual character height",
   "method": "read REF-01215 PDF pp. 9, 11 and 14; Participant 2's sentence is a remedy for one building's small plaques, the rationale adds the step from font size to letter height itself, Participant 3 speaks of a proposed digital board, and the direction drawn from three ID rows governs 28 BLIND-linked distance-conditioned rows",
   "artefact": "retrieval-log/session_2026-12-25-research-run-16-can-en/12052d156f917bb9-full-text.txt PDF pp. 9, 11, 14",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "base_parameters", "subject_key": "68",
   "claim_attacked": "the hand-rewritten rationale of parameter 68 (qc-adjudication spot repair) rests on a sentence that states lower is better for the horizontal gap",
   "method": "read the page image; the 'Besonders kritisch' sentence says what happens at or beyond the permitted maximum, and the following sentence that states a direction names only the height difference; adversarial_findings 503 still reads SURVIVED though its adjudication calls it wrong for 68",
   "artefact": "retrieval-log/session_2026-12-24-research-run-3-parameter/b00b847dba17bba0.p0009.png; and scratchpad/session_2026-12-24-qc-adjudication/spot-repairs.jsonl line 50",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S4-sequence", "subject_table": "base_parameters", "subject_key": "6",
   "claim_attacked": "parameter 6's direction_ref_id and rationale could be overwritten by hand because the Spanish order states the direction outright",
   "method": "read REF-01028 art. 34.3.f ('requerirán poco esfuerzo', toilet-cabin controls, extraction 205 an absent row); read set_parameter_direction in scripts/db.py, which refuses re-stating a direction as a decision not an amendment; git grep over decisions, sessions, governance and the ledger found owner backing for hand-correcting the rationale cell only, none for re-pointing direction_ref_id",
   "artefact": "scratchpad/session_2026-12-24-qc-adjudication/spot-repairs.jsonl lines 52 and 53; and scripts/db.py set_parameter_direction",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S1-harm-reached-row", "subject_table": "base_parameters", "subject_key": "9",
   "claim_attacked": "the engine trial shows whether the ten directions make the engine choose a harmful value, and recorded harms reach the cells tried",
   "method": "read the trial script and counted live identity cells per parameter: 10 of 20 were run, omitting 9/BLIND and 15/ID; the harm-flagged rows 1655 and 1656 on wide heavy doors are filed under parameter 6 and TERM-310 and never enter a parameter 9 cell; two trial cells returned INCOHERENT INTERVAL and one pending",
   "artefact": "scratchpad/session_2026-12-26-directions-from-sources/engine-trial.json",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L7-recognition", "subject_table": "base_parameters", "subject_key": "25",
   "claim_attacked": "no parameter was left unset although a recorded sentence states its direction; 31 proposals were refused by the readers",
   "method": "recounted the readers' verdicts: 31 'does not state', and parameter 25 'contested' on REF-00468 PDF p. 105 (wheeled mobility users against people of small stature), written nowhere and accounted for in no committed paper; sampled 12 refusals and 5 never-proposed parameters and found no other miss",
   "artefact": "scratchpad/session_2026-12-26-directions-from-sources/packet-directions-2-answer.json id 25",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "base_parameters", "subject_key": "26",
   "claim_attacked": "lower is better holds for reach depth as defined, for every live row filed under it",
   "method": "listed the 21 live rows; extraction 3769 sets a floor of 300 mm from basin edge to tap and three rows file a 60 cm counter depth under it; the deciding sentence 4171 is about storage and lifting tasks; quote, translation and pages are right",
   "artefact": "retrieval-log/session_2026-11-06-pipeline-batch-2/e664fb2f8174f4f8-full-text.txt PDF p. 105",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "base_parameters", "subject_key": "78",
   "claim_attacked": "lower is better, ideally to the floor, holds for every live row under the lowest edge of a protruding object",
   "method": "listed the 22 live rows; 3549 (between 400 and 580 mm), 5003 (15 to 20 cm) and 5005 (10 to 20 cm) set a lower bound the rationale does not mention; the quoted French and its page are right",
   "artefact": "retrieval-log/session_2026-12-24-research-run-4-can-fr/ecf9d5598a07a766-full-text.txt PDF p. 21",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L8-query-shape", "subject_table": "base_parameters", "subject_key": "26",
   "claim_attacked": "the author's search for opposing rows could have found an opposite for each of the ten parameters",
   "method": "read the ten regexes of the author's contrary search: claim_text only, no pattern for parameters 26, 30, 78, 99, 107 or 109, and the strongest contrary passage for 9 is in no extraction; re-ran wider patterns over claim_text and setting",
   "artefact": "scratchpad/session_2026-12-26-directions-from-sources/commands.jsonl (the command that writes contra.py)",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L1-existence", "subject_table": "gaps", "subject_key": "GAP-990",
   "claim_attacked": "the papers the brief and README cite exist: spot-repairs.jsonl for each repair session, and the session account",
   "method": "listed the six repair folders and sessions/: no spot-repairs.jsonl in repair-1-register or repair-2-queue, no sessions/session_2026-12-26-directions-from-sources.md; the 24 jurisdiction cells were set by a verb; 123 of 194 'figures updated' change only notes and stamps; notes of parameters 4, 7 and 9 still say the direction is unset",
   "artefact": "scratchpad/session_2026-12-26-directions-from-sources/README.md",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "base_parameters", "subject_key": "4",
   "claim_attacked": "parameter 4 is contested: wider is better for reduced mobility, very wide can harm orientation for people with a visual impairment",
   "method": "read both sentences in place with pages, extraction numbers 1599 and 1265, groups and the 1200 mm free width of the same item",
   "artefact": "retrieval-log/session_2026-12-24-research-run-4-can-fr/ecf9d5598a07a766-full-text.txt PDF p. 19; and the REF-01147 full text p. 9",
   "verdict": "SURVIVED"},
  {"lens": "L3-independence", "subject_table": "base_parameters", "subject_key": "7",
   "claim_attacked": "parameter 7 is contested on two sides that are separate evidence",
   "method": "read REF-01119 PDF p. 11 and REF-01060 PDF p. 45; the shorter side has its own source, the too-short side is one paragraph of REF-01060 restating Ryhl 2013 held as extractions 452 and 1551, which the rationale presents as one page and does not count twice",
   "artefact": "retrieval-log/session_2026-12-24-research-run-5-topics-fr/0c1239350d1e01db-full-text.txt PDF p. 45",
   "verdict": "SURVIVED"},
  {"lens": "L6-contrary", "subject_table": "base_parameters", "subject_key": "30",
   "claim_attacked": "nothing recorded says the opposite of the directions of parameters 30, 99, 107 and 109",
   "method": "read every live row of the four parameters and the passages around each deciding sentence, and re-ran a second query shape over claim_text and setting of all live extractions; found bounds and one 'small gain beyond 30 cm' qualification, no opposite for a group",
   "artefact": "retrieval-log/session_2026-12-24-research-run-7-topics-no/a3da4a3d308e380c-full-text.txt PDF p. 49; and the full texts of REF-01176, REF-00987 and REF-01175",
   "verdict": "SURVIVED"},
  {"lens": "L4-tier", "subject_table": "base_parameters", "subject_key": "99",
   "claim_attacked": "the sources the ten directions point at are admitted at the tiers the rationales imply, and a tier 6 advisory may carry parameter 99's direction",
   "method": "read tier and evidence_type of the thirteen sources cited; the verb asks only for an admitted source holding an extraction for the parameter, and the Advisory 302.2 wording is on PDF p. 108 as quoted; no hand cell sampled in Part 2 changes a tier",
   "artefact": "retrieval-log/session_2026-12-06-visual-aids-wayfinding/7925d75c58cde555-full-text.txt PDF p. 108",
   "verdict": "SURVIVED"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "evidence_population_match", "subject_key": "session_2026-12-23-resea-REF-01126-BLIND",
   "claim_attacked": "the mismatch note amended by qc-adjudication is true: average age 72, and the authors put cross-impairment answers down to the sample's age (pages 86 and 87)",
   "method": "read REF-01126 at the page ends 86 and 87 and the sample description",
   "artefact": "retrieval-log/session_2026-12-23-research-run-2-topics-de/df8c04fbf53ffc69-full-text.txt pp. 31, 86, 87",
   "verdict": "SURVIVED"},
  {"lens": "S3-containment", "subject_table": "base_parameters", "subject_key": "4,7,9,15,26,30,78,99,107,109",
   "claim_attacked": "the migration moved only the ten parameters and GAP-990",
   "method": "read the migration whole (11 UPDATEs) and counted the session's stamp across every table: 10 base_parameters rows and 1 gaps row; 0057e8c2 is an ancestor of origin/main",
   "artefact": "scripts/migrations/data_20261226022242_2026-12-26-directions-from-sources.sql",
   "verdict": "SURVIVED"},
  {"lens": "L1-existence", "subject_table": "evidence_source_authors", "subject_key": "460",
   "claim_attacked": "bibliographic fields touched by the repairs, and the authors of the direction sources, are in the logged payloads",
   "method": "diffed author row 460 (REF-01134 contributor, inserted by qc-adjudication through correct-source) against the payload, lines 251 and 252, and the stored authors of REF-01215, REF-01175 and REF-01105 against their title pages",
   "artefact": "retrieval-log/session_2026-12-24-research-run-3-parameter/b00b847dba17bba0-full-text.txt lines 251-252",
   "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "gap_handfixes", "subject_key": "sampled hand cells of six repair sessions",
   "claim_attacked": "the hand-changed cells, as they stand now, say what their saved sources say",
   "method": "compared all 107 logged cells with the live database and read against saved payloads: 24 jurisdiction cells against the owner's lists, 7 qc-adjudication cells that hold (524, 661, 664, 792, 855, 68 page, plus history of 907), 5 of 5 of repair-run-9-to-13, 4 of 5 of run 14, and the quotes behind 16 of 21 of run 17; the three that fail are the separate rows for parameters 68 and 6; unread cells are listed in the report",
   "artefact": "scratchpad/session_2026-12-24-qc-adjudication/spot-repairs.jsonl; and the spot-repairs.jsonl of repair-run-9-to-13, research-run-14-eu-fr and research-run-17",
   "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "standing subject 4",
   "claim_attacked": "figures the payloads state that no extraction carries, and concepts no observation records",
   "method": "The session searched nothing and admitted no source, so there is no admitted source of this batch to sample; the 91 figures, 387 links and 100 translations added by qc-adjudication were not sampled for lack of budget.",
   "artefact": null, "verdict": "NOT-ATTACKED"}
]
```