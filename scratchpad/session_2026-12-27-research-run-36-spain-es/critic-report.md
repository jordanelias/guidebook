# Adversarial pass on research run 36 (and run 35's post-critic repairs)

Read-only. Nothing was written, fetched or searched on the web. Paths: `D35` = `/home/user/guidebook/scratchpad/session_2026-12-26-research-run-35-circulation-stairs-da/`, `D` = `/home/user/guidebook/scratchpad/session_2026-12-27-research-run-36-spain-es/`, `R` = `/home/user/guidebook/retrieval-log/session_2026-12-27-research-run-36-spain-es/`.

Findings are ranked worst first across both parts. Part A was done first and in full for the 32 rows; part B was done in part, and the "Not examined" block at the end says exactly what was skipped.

---

## Finding 1 (HIGH, part B) — 27 links on the decree name the decree as the source of a connection the decree does not make

- **Artefact:** `extraction_lens_links` on rows of REF-01272, `connection_ref_id = 'REF-01272'`. Seven of the rows link to autistic people (AUT / b156 / A-STIMULUS): 11405, 11421, 11422, 11423, 11430 and two more outside articles 7 and 8.
- **Claim:** the decree establishes the connection between the group and the provision.
- **What breaks it:** each link's own `basis_reason` ends "the regulation names no group here". The decree's text contains the string "autis" zero times (`grep -c -i autis R/320a3d263fa4b99d-full-text.txt` → 0).
- **The rule it breaks:** `.claude/skills/run-pipeline/SKILL.md` line 320: "Where a recorded source establishes the connection between the group and the figure, name it … without one the link is **thin** … takes `⚠` … and it is a call for a targeted search and connection mining."
- **Consequence:** a link resting on the run's own judgment is stored as source-connected, so it carries no ⚠ and raises no call for a search. GAP-1368 itself records "No page of a body of autistic people … came up", so the thin state is exactly what the row should show.
- **Same shape on other groups:** e.g. 11420 (tactile signs → BLIND, "Signs to be felt serve first people who do not see them; the regulation names no group here") and 11429.
- **Command:** `select count(*) from v_live_lens_links l join source_value_extractions x using(extraction_id) where x.ref_id='REF-01272' and l.basis_reason like '%names no group here%'` → 27, all with `connection_ref_id='REF-01272'`.

## Finding 2 (MEDIUM, part B) — two of the seven autism links quote words their clause does not contain

- **Artefact:** links on rows 11430 and 11423, `basis_text = 'estímulos sensoriales'`.
- **Claim:** `basis_text` is "the source's words that state the context" (SKILL line 316).
- **What breaks it:**
  - Row 11430 (art. 8.2 b) 2) reads "Atención a las necesidades sensoriales en relación con la iluminación, la acústica y la ventilación adecuada". The phrase "estímulos sensoriales" is not in it. The reason "Light, sound and movement that cannot be turned down…" is said of a clause about light, acoustics and ventilation.
  - Row 11423's clause says only "dichos estímulos"; the quoted words are in the preceding sentence.
- **Command:** the query in my run listing AUT links on REF-01272 whose `claim_text` lacks the phrase returns 11423 and 11430.

## Finding 3 (MEDIUM, part A) — finding 1308 is marked REPAIRED but the cell it named was not changed, and the new reason contradicts the link it sits on

- **Artefact:** links on rows 11013–11019 (REF-01270 section 5.5); migration `data_20261226235349_*`; `D35/work/qc_apply.py` branch `sec.startswith("5.5,")`.
- **Claim (qc-report):** "1308 … repaired. The reasons in section 5.5 now say it."
- **What breaks it:**
  - Finding 1308's method reads: "the stored basis_text is synshandicappede, without the qualifier, on links to BLIND, b210 and A-NOSIGHT". `basis_text` is still `synshandicappede` on all of them. Only `basis_reason` was rewritten.
  - The section's sentence is "Anbefalinger i dette afsnit omhandler særligt behov hos synshandicappede med en synsrest".
  - The reason now says the advice is for people "who have some sight left", on a link to A-NOSIGHT, whose `design_obligation` is "Be perceivable and operable without sight". Visual contrast cannot be perceived without sight.
- **In its favour:** the rewritten sentence itself is true to the section's opening.

## Finding 4 (MEDIUM, part A) — every one of the 105 rewritten reasons carries its correction history inside the reason cell

- **Artefact:** `extraction_lens_links.basis_reason`, 105 links over 32 rows; migration `data_20261226235349_*` lines 123 onward.
- **Claim (qc-report):** "Its reason now says so."
- **What breaks it:** the cell reads, for example, `The section describes these people and lists what they need || CORRECTED 2026-12-26 by session_2026-12-26-research-run-35-circulation-stairs-da: rewritten: Chapter 4 describes the groups and has no sentence on whom its advice serves`.
- **Ruling it meets:** owner, 2026-11-06 (CLAUDE.md §4): "a correction appended to a note is data joined in a cell or in the wrong one".
- **Scale:** 229 `basis_reason` cells database-wide carry `|| CORRECTED`. The same shape appears on run 36's candidate 1001 note and in `notes` of run 36's extractions (`|| 2026-12-27 extraction_status SET…`).
- **Caveat:** this is what the `correct-cell` verb writes, not a hand edit. The cell content is still what any reader of the reason gets.

## Finding 5 (MEDIUM, part B) — the population grade of REF-00986 was left untouched after the full text was read

- **Artefact:** `evidence_population_match` row `session_2026-09-16-resea-REF-00986-MOB`: PROXY, `mismatch_note` NULL, study population "ten able-bodied participants performing wheelchair activities".
- **Claim:** the study's population is graded honestly against wheelchair users.
- **What breaks it:** run 36 read all 9 pages, wrote 16 rows and put 11382 and 11383 into the conditioning set of the MOB, d465 and A-EFFORT answers (`D/work/answers_compared.txt`). It wrote no grade and no note. The paper names the mismatch as its own limitation: "Another limitation of the study is the inclusion of able-bodied par[ticipants]" (full-text line 574).
- **Scope:** the run's seven new population rows are all for REF-01273. Whether PROXY or MISMATCH is right I did not decide; the absent note is the defect.

## Finding 6 (LOW-MEDIUM, part A) — row 11043's reason is true, but it shows the link has no basis in the section's own words

- **Artefact:** links on row 11043 (section 5.7.2), `basis='context'`, `basis_text='synshandicappede'`.
- **Claim (new reason):** "A sound signal tells people who see badly or not at all when to cross. The opening sentence of the section names those of them who also hear badly."
- **What breaks it:**
  - The second sentence is true. The opening names "synshandicappede med nedsat hørelse, herunder døvblinde".
  - The first sentence is the adjudicator's own knowledge, not the section's.
  - `basis_text` is a truncation of the section's phrase that changes whom it names.
  - The row has only three live links (BLIND, b210, A-NOSIGHT). The group the section actually names, people who see and hear badly and deafblind people, has none.

## Finding 7 (LOW, part A) — a carried-over second sentence on rows 10925 and 10926 attributes an inference to the section

- **Artefact:** links on rows 10925 and 10926 (section 4.2.3).
- **Claim:** "Section 4.2.3 asks for materials that lead heat badly, for people whose sense of touch differs."
- **What breaks it:**
  - The section asks for low-conductivity materials ("Der bør benyttes materialer, som har lav varmeledningsevne") but never says for whom within the group.
  - On 10925 ("Betjening af trykknapper og lignende kan ske uden brug af hånden") the sentence is about a different need altogether.
- **Origin:** the sentence was kept by `why.replace(OLD, new)`, not written by the adjudicator.

## Finding 8 (LOW, part B) — row 11426's setting adds a rule the decree does not state

- **Artefact:** extraction 11426, `setting` ends "an old building that is left as it is owes nothing".
- **What breaks it:** art. 7.3 says only where "las condiciones de accesibilidad contenidas en este artículo" are enforceable. It says nothing of the regulation's other articles (information, transport, services). The sentence is the run's inference and reads as the decree's.
- **Smaller, same family:**
  - Rows 11419–11424 compress 7.3 to "in existing ones only on renovation or works", dropping the split between large works and works where only the affected elements count. Rows 11415–11418 keep it.
  - 11423's English setting drops "cuando se trate de realizar las actividades de la vida diaria".
  - GAP-1365 says the pictogram catalogue "is due by September 2029". The only text I found (preamble, line 387) says "proponer, en el plazo de tres años desde la publicación", which is a proposal. I did not read the second additional provision.

## Finding 9 (LOW, part B) — relation 1573 marks a slope as `insufficient` with harm on a doubly hedged sentence

- **Artefact:** `extraction_relations` 1573 (from 11390, `to_label` "a slope pushed up over a longer time"); 11390 has `harm_finding=1`.
- **What breaks it:** the source says "If one rotator cuff muscle is producing high forces over a longer time, this could lead to local fatigue, possibly resulting in a less stable shoulder joint". "Over a longer time" belongs to the muscle force, not to a slope. The label is the run's construction.
- **In its favour:** the setting does say "what the authors think may follow, not measured".

## Withheld for the owner — is REF-01273 Co-1?

- The guide is stored tier 2, `co1_provenance` NULL. That is consistent with OD-176 as recorded (`references/project-standards.md` line 10572: a method of a disability organisation is tier 2 and "does not make any of them co-produced evidence, which still needs co-production named and proven").
- But co-production is named in this payload (PDF page 7): "Cooperativa Altavoz, primera cooperativa en España gestionada por personas con discapacidad intelectual o del desarrollo … La cooperativa desarrolló la metodología". The evaluating teams are people with intellectual disability.
- That is stronger than the OD-177 case (two members in eight). Whether "named" here is also "proven" is a tier-definition question, not a factual one.
- I found no OD number for it in `D/README.md`.

---

## What survived

- **32 rows of REF-01270, apart from findings 3, 4, 6 and 7.** Every rewritten reason was read against its section in `retrieval-log/session_2026-12-26-research-run-35-circulation-stairs-da/e1ebf8c5bfa8b8fc-full-text.txt`.
  - Chapter 4 (rows 10912–10933, 11312, 11313): each need is in the list of the section named. The two "it lists the same need for these people" reasons are true (4.1.2 lists "Greb og kontakter placeret indenfor rækkevidde"; 4.1.3 lists "Hvilemuligheder ved busstoppesteder…"). Section 4.3.1 does name "Personer på autismespektret" and "Personer med demens". It does not name intellectual disability; ID rests on "problemer med at forstå, behandle eller bruge information" and "indlæringsvanskeligheder".
  - Row 11070: the text reads "samt for personer med kognitiv funktionsnedsættelse, som kan blive i tvivl om vigepligtsforholdene". True.
- **The reasons the adjudicator left alone.** I re-tested every remaining "The section says that its advice is above all for these people" link of REF-01270 against its section's opening sentence. The apparent misses (5.3.3, 5.7.1, 5.11.4, 5.3.2, 5.4.5, 5.9.1, 5.15.1) were my own regex failing on a comma or a contents-page hit; read by eye, each opening does name the group.
- **Finding 1300 repair.** Page 2 gives exactly "DH/DHF ved Erna Christensen", "DH/DBS ved Jørgen Bak", "Ældresagen ved Marlene Rishøj Cordes"; the note and the four corporate rows match. The municipalities and consultancies of the same group have no corporate row.
- **REF-00986, the 802 N question.** Table 3 on PDF page 6, read as an image: WCprop_incline 802 (742), WCprop_fast 312 (277), WCprop_slow 302 (212), Ramp_asc 791 (778), Ramp_desc 997 (1043), Maneuvering 464 (445). Rows 11381, 11384 and 11392 are right, and the table is the right side to take (the discussion's "approximately three times higher" fits 802 against 302). Not said in any row: Results section 3 (line 323) repeats the abstract's error, and the abstract's supraspinatus "fast propulsion (184 ± 205 N)" is the incline row too. Slopes 6 % (3.4°) and 12 % (6.8°) over 0.4 m, and the withdrawal reason on row 13, are true to section 2.2.
- **Search order.** `R/manifest.jsonl` lines 4–14 are the eleven saved lists; every document named in them is fetched at lines 15–23. Lines 1–3 fetch REF-00986, already held. Judged by line order only; I read no timestamps.
- **Answers.** `D/work/answers_compared.txt`: five answers, all "5.0 % ●", states unchanged; 11382 and 11383 added to conditioning on A-EFFORT, d465 and MOB only; A-REACH and d450 "the same in every cell". The brief's "two conditions were added" is true of three of the five.
- **Bibliographic fields.**
  - REF-01272: title, ministry, BOE-A-2026-18509 and "entrará en vigor el 2 de enero de 2027" match the payload header and line 613.
  - REF-01273: "Edita: Plena inclusión España. Madrid. 2018"; Altavoz and Mercedes Belinchón are credited as the acknowledgements name them. No invented person. The "Red de Accesibilidad de Plena inclusión", thanked first, has no row.
- **Article 7.** 7.2's "podrán regular" is carried on every 7.2 row ("where the authorities take cognitive accessibility into their town planning, which they may"), and 7.3's scope is on the rows.
- **Guide's group links.** "La accesibilidad cognitiva, además, beneficia especialmente a algunas personas" lists autism, attention deficit, acquired brain injury and mental disorders (lines 444–452). The reason is true, and the PROXY grades saying none is stated to have taken part are consistent with it.

## Not examined

[NULL: none of these was examined; nothing is claimed about them.]

- Search notes 737–747 against the saved lists.
- The 22 aliases and 30 term adjudications; whether TERM-621 to TERM-627 duplicate held terms.
- GAP-1366 (page 119) and GAP-1367 (articles 32 and 47 beyond their existence in the fourth final provision).
- The three links with `connection_ref_id='REF-01028'`.
- Rows of REF-01273 against the text, including the museum visit's `participatory_finding` typing.
- `translations` (117 rows).
- `*_out.json` and `reader-faults.md`.
- Run 35 repairs 1295, 1298, 1299, 1307, 1316, 1318 and the note on REF-01271 (PDF page 35).
- The mining note on REF-01273.
- Pass-64 `mismatch_note` cells: only read where quoted above.

```json adversarial-findings
[
  {"lens": "L4-tier", "subject_table": "extraction_lens_links", "subject_key": "REF-01272 links whose basis_reason says 'names no group here' (27 live links; rows 11405, 11420, 11421, 11422, 11423, 11429, 11430 among them)",
   "claim_attacked": "connection_ref_id REF-01272 names a recorded source that establishes the connection between the group and the provision, so the link is not thin",
   "method": "read each link's basis_reason, which itself says the regulation names no group; grepped the decree's full text for 'autis' (0 matches); compared with run-pipeline SKILL line 320, under which a link with no establishing source is thin and takes the warning marker",
   "artefact": "retrieval-log/session_2026-12-27-research-run-36-spain-es/320a3d263fa4b99d-full-text.txt", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L2-fidelity", "subject_table": "extraction_lens_links", "subject_key": "links of extractions 11430 and 11423 to AUT, b156, A-STIMULUS",
   "claim_attacked": "basis_text 'estímulos sensoriales' is the source's own words stating the context of the row",
   "method": "compared basis_text with each row's clause: art. 8.2 b) 2 says 'necesidades sensoriales ... iluminación, acústica y ventilación', art. 7.2 i) second sentence says only 'dichos estímulos'",
   "artefact": "retrieval-log/session_2026-12-27-research-run-36-spain-es/320a3d263fa4b99d-full-text.txt lines 887-892 and 921", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L7-recognition", "subject_table": "extraction_lens_links", "subject_key": "links of extractions 11013-11019 (REF-01270 section 5.5)",
   "claim_attacked": "finding 1308 of pass 64 is repaired: people with low vision would recognise how the visual-contrast advice is filed",
   "method": "read the cells after the repair: basis_text is still 'synshandicappede' without 'med en synsrest', the cell finding 1308 named; the new reason says 'some sight left' on a link to A-NOSIGHT, whose obligation is 'perceivable and operable without sight'",
   "artefact": "scripts/migrations/data_20261226235349_2026-12-26-research-run-35-circulation-stairs-da.sql", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S3-containment", "subject_table": "extraction_lens_links", "subject_key": "the 105 links of 32 REF-01270 rows updated by the adjudicator",
   "claim_attacked": "the repair wrote a new reason and nothing else into the cell",
   "method": "read basis_reason on all 105: each holds the new reason followed by '|| CORRECTED 2026-12-26 by session...: rewritten: ...', a correction history joined in the reason cell, against the owner's 2026-11-06 ruling on joined cells; 229 such cells database-wide",
   "artefact": "scripts/migrations/data_20261226235349_2026-12-26-research-run-35-circulation-stairs-da.sql lines 123 onward", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L5-population", "subject_table": "evidence_population_match", "subject_key": "session_2026-09-16-resea-REF-00986-MOB",
   "claim_attacked": "the population of REF-00986 is graded honestly now that the full text is read and its rows condition the MOB, d465 and A-EFFORT answers on ramp slope",
   "method": "read the grade row (PROXY, mismatch_note NULL, unchanged since 2026-09-16) against the paper: ten able-bodied participants, named by the authors as a limitation at full-text line 574; run 36 wrote no grade or note for this source",
   "artefact": "retrieval-log/session_2026-12-27-research-run-36-spain-es/c72710dd26e98115-full-text.txt lines 181 and 574", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S1-harm-reached-row", "subject_table": "extraction_relations", "subject_key": "1573",
   "claim_attacked": "the harm mark on row 11390 and its 'insufficient' relation to 'a slope pushed up over a longer time' say what the source says",
   "method": "read the sentence: 'If one rotator cuff muscle is producing high forces over a longer time, this could lead to local fatigue, possibly resulting in a less stable shoulder joint'; the longer time is of the muscle force, the slope is the run's label, and the harm is doubly hedged",
   "artefact": "retrieval-log/session_2026-12-27-research-run-36-spain-es/c72710dd26e98115-full-text.txt lines 496-500", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "extraction_lens_links", "subject_key": "links of extractions 11043, 10925, 10926 (REF-01270)",
   "claim_attacked": "the rewritten reasons say only what the section says of whom its advice serves",
   "method": "read sections 5.7.2 and 4.2.3: 11043's first sentence is the adjudicator's own and its basis_text truncates 'synshandicappede med nedsat hørelse, herunder døvblinde', a group with no link on the row; 4.2.3 never says for whom the low-conductivity materials are, and on 10925 the sentence concerns another need",
   "artefact": "retrieval-log/session_2026-12-26-research-run-35-circulation-stairs-da/e1ebf8c5bfa8b8fc-full-text.txt lines 1110-1147 and 2606-2612", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "11426, 11419-11424; GAP-1365",
   "claim_attacked": "the settings of the article 7 rows and the gap say only what the decree states",
   "method": "read article 7.3: 'an old building that is left as it is owes nothing' is an inference beyond 'las condiciones contenidas en este artículo'; rows 11419-11424 drop the split between large works and affected elements; the preamble says a catalogue is to be proposed within three years, the gap says it is due",
   "artefact": "retrieval-log/session_2026-12-27-research-run-36-spain-es/320a3d263fa4b99d-full-text.txt lines 851-904 and 387", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "extraction_lens_links", "subject_key": "the 32 rewritten rows of REF-01270 other than 11013-11019, 11043, 10925, 10926",
   "claim_attacked": "each rewritten reason is true of the section its row comes from",
   "method": "read sections 4.1.1 to 4.4.1 and 5.9.2 against each row: every need is in the named section's list, the two 'same need' reasons hold in 4.1.2 and 4.1.3, 4.3.1 names autism and dementia, and 5.9.2 names people with cognitive impairment in the sentence after the quote",
   "artefact": "retrieval-log/session_2026-12-26-research-run-35-circulation-stairs-da/e1ebf8c5bfa8b8fc-full-text.txt lines 803-1240 and 3081-3090", "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "11381, 11382, 11383, 11384, 11392 and retired row 13 (REF-00986)",
   "claim_attacked": "802 N belongs to the 6 percent slope and not to fast pushing, and the slopes tested are 6 and 12 percent",
   "method": "read table 3 as an image on PDF page 6: WCprop_incline 802 (742), WCprop_fast 312 (277), slow 302, Ramp_asc 791, Ramp_desc 997 (1043), maneuvering 464; read section 2.2 for 6 % (3.4 degrees) and 12 % (6.8 degrees) over 0.4 m. Unrecorded: Results section 3 repeats the abstract's error",
   "artefact": "retrieval-log/session_2026-12-27-research-run-36-spain-es/c72710dd26e98115.pdf page 6", "verdict": "SURVIVED"},
  {"lens": "L1-existence", "subject_table": "evidence_source_authors", "subject_key": "REF-01272, REF-01273; REF-01270 rows 748-751",
   "claim_attacked": "the makers stored are those the payloads name, with no invented person and the cooperative credited",
   "method": "compared author rows with the decree's header (ministry, BOE-A-2026-18509), the guide's colophon and acknowledgements (Plena inclusión España 2018, Cooperativa Altavoz, Mercedes Belinchón) and the handbook's page 2 for the four organisations; the Red de Accesibilidad de Plena inclusión has no row",
   "artefact": "retrieval-log/session_2026-12-27-research-run-36-spain-es/5e18e04953c2c435-full-text.txt lines 32 and 180-220", "verdict": "SURVIVED"},
  {"lens": "S4-sequence", "subject_table": "search_executions", "subject_key": "737-747",
   "claim_attacked": "all eleven lists were logged before anything named in them was fetched or admitted",
   "method": "read the manifest in line order: the eleven lists are lines 4-14, every document from them lines 15-23; lines 1-3 fetch REF-00986, held since September. Order by line only, no timestamps read",
   "artefact": "retrieval-log/session_2026-12-27-research-run-36-spain-es/manifest.jsonl", "verdict": "SURVIVED"},
  {"lens": "L3-independence", "subject_table": "evidence_sources", "subject_key": "REF-01270, REF-01271, REF-01266, REF-01268",
   "claim_attacked": "the repair of finding 1301 states truly who sat for which body in the handbook's group",
   "method": "read page 2 of the handbook against the note written by qc_apply.py: Christensen for DH/DHF, Bak for DH/DBS, Cordes for Ældresagen match; the shared makers in the other three sources were not re-checked against their payloads",
   "artefact": "retrieval-log/session_2026-12-26-research-run-35-circulation-stairs-da/e1ebf8c5bfa8b8fc-full-text.txt lines 33-47", "verdict": "SURVIVED"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01273",
   "claim_attacked": "the guide is tier 2 and not Co-1 although a cooperative run by people with intellectual disability developed its method",
   "method": "tier 2 agrees with OD-176 as recorded (project-standards line 10572), which leaves co-production to be 'named and proven'; the payload names it on PDF page 7 ('gestionada por personas con discapacidad intelectual ... desarrolló la metodología'), a stronger case than OD-177's; whether that is proof is a tier-definition question for the owner, and no OD number for it was found in the run's README",
   "artefact": "references/project-standards.md line 10572", "verdict": "WITHHELD-FOR-OWNER"},
  {"lens": "L6-contrary", "subject_table": "search_executions", "subject_key": "737-747",
   "claim_attacked": "the notes on the eleven searches say only what the saved lists show, and the absences GAP-1368 reports are real",
   "method": "Not reached in the time given: the findings notes were not compared with the saved lists, and no absence was re-tested since the brief forbade searching.",
   "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "L8-query-shape", "subject_table": "search_executions", "subject_key": "737-747",
   "claim_attacked": "a zero yield for bodies of autistic people and occupational therapists' colleges is a real absence and not a query-shape failure",
   "method": "Not reached: the query texts were not read and the brief forbade running any search, so the shape of the queries could not be tested against a second shape.",
   "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "evidence_population_match", "subject_key": "the seven REF-01273 rows of run 36",
   "claim_attacked": "each mismatch_note is true against the guide",
   "method": "checked only that the guide lists autism, attention deficit, brain injury and mental disorders among those it 'beneficia especialmente' (lines 444-452) and nowhere in that list says they took part; the notes on old people, on the wheelchair sentence and on who took part in the museum visit were not read against the text",
   "artefact": "retrieval-log/session_2026-12-27-research-run-36-spain-es/5e18e04953c2c435-full-text.txt lines 444-452", "verdict": "SURVIVED"}
]
```
