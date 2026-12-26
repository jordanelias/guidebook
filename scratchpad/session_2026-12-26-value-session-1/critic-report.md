Attacked at 852c142c, database opened read-only. No suites were run, no web searches made, and nothing was written in the repository. The pages were rendered to /tmp/critic_vs1/.

## Findings, worst first

**1. The Norwegian 0.9 m was removed from door width on a reason its source does not support. This is the one same-tier organisation figure that would raise the wheelchair answer.**
- **Rows:** extraction 1805 (retired) and 7489 (parameter 151), REF-01156, tier 2, linked to MOB.
- **Claim:** the retirement reason says "the source gives the width of the door itself".
- **Break, from the source:** I looked at the page (`retrieval-log/session_2026-12-24-research-run-norway/00950201a9d5d0aa.p0003.png`, printed p. 4). Both plans draw the door standing open at 90 degrees. The 0.9 m runs from the free jamb, where the swing arc ends, to the open leaf. That is how a clear opening is drawn. The page never says "width of the door".
- **Break, from the project's own rows:**
  - Row 7489's setting says "the drawing does not say whether the clear opening is meant".
  - GAP-828 says it "is drawn between the jambs; the drawing does not say whether that is the clear width".
  - An open question was settled one way in the retirement reason.
- **Effect:**
  - This is a disability organisation's figure for wheelchair users, at the same tier as the 860 mm (extraction 216). By the engine's own rule, the most accommodating figure within the strongest tier, it would push the answer to 900 mm.
  - It is absent from the page, from gate 3, and from GAP-1122 and GAP-1126.
- **The Québec rows:** 920 and 860 mm are defensible, because one says "vantail". The 1200 mm for sliding doors (7486) is not known to be a leaf either; its own setting says so. It still sits under a term (TERM-563) whose definition says the opening "is smaller".

**2. The headline figures do not follow the owner's rule. The first software fault is correct.**
- **The rule:** `references/project-standards.md` line 7178, "if so, research wins. if no, code wins". The recorder's note at 7182 says "neither the tier nor the stratum of a value decides which value is best", and it expressly resolves OR-4.
- **Door width, MOB:** 860 mm is shown. Held clear-width rules are higher: 1160 mm (6008), 1000 mm (175, 6780) and 1200 mm (3186, sports wheelchairs, scoped to them).
- **Ramp slope:** 5 % is shown. 4 % is held (4800, "Anbefalet længdehældning 40‰ / 1:25").
- **What the reader sees:** the big number is the less accommodating one, and the correction is in a paragraph beneath it. The session knew this and published.

**3. Gate 3, shown to the reader word for word, has two statements the rows contradict.**
- **"The figure shown is the widest that research asks for."**
  - Extraction 693 (REF-01126, tier 3, clinical, live claim, MOB) asks for "lichte Durchgangsbreite von 90 cm" at the entrance door.
  - The engine itself lists REF-01126 as a supporting source for this cell. Its root is a DIN standard, but the gate does not say that.
- **"No source held says that a wider door serves disabled people worse."**
  - Extraction 1656 (REF-01105, harm row): "wide internal fire doors are sometimes too heavy for occupants to open."
  - Extraction 1655 (harm row): "the doors are very heavy", about wide manual doors.
  - The same study: "some participants voiced concerns with regard to the demands of extra wide doorways" (5658, retired; the words are quoted in parameter 9's own direction_rationale).
  - The 860 mm source says wider doors "could pose some problems".
- The project's reading, that weight and not width is the trouble, may be right. The reader is told that no such statement exists. "extra wide" and "too heavy" occur zero times in the rendered page.

**4. The sentence that carries 860 mm is false on its source's own table, and the card gives it a full ●, "Stated".**
- **Source sentence:** 860 mm "would accommodate the widest occupied devices in our sample" (PDF p. 114).
- **Figure 3-3 (PDF p. 49):** widest manual chair 992, powered chair 1008, all devices 1008; 95th percentile 818.
- The setting and the gate disclose this. The quoted warrant under "Who says so" is still the refuted sentence. GAP-952 has it open: "A figure for the widest users is still to be found." People in the widest chairs do not fit through the door shown as their figure.

**5. "At least 70 points" is offered as the answer for "be perceivable and operable without sight".**
- **Specification 16** (parameter 8, A-NOSIGHT). The page prints that heading over a visual contrast figure, with ●. Contrast does nothing for a person without sight.
- The code's `absorbs` cell includes low vision, but the words shown to the reader do not. Every contrast row d7 re-linked carries this need code. A blind reader would not recognise the claim.

**6. Contrast: one headline for four different requirements, and a gate that misstates the table.**
- 70 is only for lettering and small shiny controls. The same table gives 30 for walls, floors, doors and handrails.
- **Gate 5 says "60 for … marks on glass".** The table (PDF p. 60) puts "visual indicators on glazed areas" at **30**, and only glazed **doors** at 60.
- Gate 5 says 40 applies to handrails where they shine. The table's 40 line names "base plates of controls", not handrails.
- Gate 5 leaves out the 50 points for tactile warning surfaces (extraction 5433, PDF p. 42), the figure that matters most at the top of a stair.
- Gate 5 points the reader to 30 for walls and doors. It does not say that a same-tier source on visual impairment (REF-01139) asks 70 % there by another formula. With a lighter surface above about 43 LRV, that is more than 30 points.

**7. The ramp's 5 % is called what "disabled people's organisations ask for". The support is thinner than that.**
- **REF-01025 (extraction 94):** FUB is an organisation for people with intellectual disability and their families. The project's own match note says: "advocacy about MOB by a non-MOB body: PROXY". The page says only "a disabled people's federation".
- **REF-01147 (extraction 1464):** its root is the French rule REF-01037, and the engine lists it under `rule_graded`.
- So one independent voice remains, and it is not a wheelchair users' body. Gate 6 and the card say neither thing.
- The APF passage also sets conditions that the 1464 setting omits: at most 10 m long, and a landing every 10 m from 4 % up. They exist only as rows of another parameter (1463, 1598).

**8. People who walk with difficulty are shown an answer that the project says it did not work out.**
- **GAP-1125:** "no answer was worked out for them". Yet the 860 mm card is headed "Disabled people with mobility needs; wheelchair users", and MOB is defined as "including walking, balance, or wheeled mobility". The 495 people measured used wheeled devices only.
- Rules alone can give a stated answer (`governance/tier-system.md` §8, OD-96). The 900 mm row (988, d450) was held and withheld.
- The gap's "800 to 900 mm" also misses 750 mm (7220, linked to d450).

**9. Page defects.**
- GAP-1125 and GAP-1126 print project jargon to the reader: "|| CORRECTED 2026-12-26 by session_… rewritten: The sentence was wrong or unclear as first written".
- The seven rows moved to parameter 151 have no pointer from the door-width page.
- The script computes no determination value; it converts units through dbcore. The rest of its text comes from rows or fixed labels.

## What held
- **5412, 5431, 5433 to ">=":** the text reads "is needed to cater for", and the handbook's table writes every figure with ≥.
- **401 to finding:** the sheet lists it under "définis par la norme NFP 98-351".
- **Connections:** REF-01223 p. 59 ("strongly correlated with the ability of people with sight loss to identify differences in colour, is the amount of light the surface reflects") ties low vision to contrast. REF-01161 tried five slopes with wheelchair and rollator users. Neither is a population stretch for BLIND/b210 or MOB/d465. A-NOSIGHT is the exception (finding 5).
- **Gate 1 replaced by gate 2:** the cap to provisional survives, the reading is still owed, and the 7 % and 20 ft match the abstract sentence.
- **Gate 4:** true. The rows linked to blind people under door width give no inner clear opening.
- **Gate 6:** its figures for Denmark and Singapore are right.
- **Population grades of the four sources:** true as written (PARTIAL for REF-00468, PROXY for the others).

## E, the run 21 migrations
- **data_20261226071541: holds** on what I checked. The kerb report's revision record reads "02 19/12/2024 … Final Issue" and "14/11/2023 Draft". Edinburgh Napier University is named as co-conductor (PDF p. 11). I did not check the 9 July 2025 page date.
- **data_20261226071542: holds.** All ten sustained findings of pass 47 carry a disposition.
- **data_20261226072515: holds.** The logged Crossref record gives 10.1371/journal.pone.0269657 and ISSN 1932-6203 to Rouvier and others. REF-00037's title carries another DOI. The three cells match `spot-repairs.jsonl` and `gap_handfixes` 897 to 899. REF-00054, REF-00063 and REF-00148 do carry the Design Guide's DOI, as GAP-1120 says.
- **qc-report.md:** agrees with the dispositions. I did not re-draw its 25-row sample.

## Not reached
- I did not re-run the engine.
- I read 9 of the re-linked rows (1757, 1829, 4552, 5763, 7243, 848, 860, 448, 3584) in part, not all 43.
- [NULL: gates 2, 4 and 6 figures against their rows — examined, no wrong figure found]

```json adversarial-findings
[
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "7489", "claim_attacked": "REF-01156 gives the width of the door itself, so its 0.9 m does not belong under door width", "method": "looked at the drawing: the 0.9 m runs from the free jamb to the leaf standing open at 90 degrees; compared with the row's own setting and GAP-828, which both say the source leaves it open", "artefact": "retrieval-log/session_2026-12-24-research-run-norway/00950201a9d5d0aa.p0003.png", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L2-fidelity", "subject_table": "specifications", "subject_key": "9", "claim_attacked": "the value shown for wheelchair users is the best one under the owner's answer of 2026-11-14", "method": "compared 860 mm with held clear-width rules 6008 (1160), 175 and 6780 (1000) and read lines 7178 to 7187 of the ledger", "artefact": "references/project-standards.md", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L2-fidelity", "subject_table": "specifications", "subject_key": "18", "claim_attacked": "5 percent is the best ramp slope under the owner's answer of 2026-11-14", "method": "compared with held extraction 4800 (1:25 recommended) and the same ledger entry", "artefact": "references/project-standards.md", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L6-contrary", "subject_table": "determination_gates", "subject_key": "3", "claim_attacked": "the figure shown is the widest that research asks for", "method": "listed live door-width claims by tier: extraction 693 of REF-01126, tier 3 clinical, asks for 90 cm clear", "artefact": "scratchpad/session_2026-12-26-value-session-1/work/engine_9_MOB.json", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "S1-harm-reached-row", "subject_table": "determination_gates", "subject_key": "3", "claim_attacked": "no source held says that a wider door serves disabled people worse", "method": "read harm rows 1655 and 1656 of REF-01105 and the direction rationale of parameter 9; searched the rendered page for their words and found none", "artefact": "data/guidebook.db", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "216", "claim_attacked": "860 mm would accommodate the widest occupied devices in the sample", "method": "read figure 3-3 of the same report: widest occupied width 1008 mm, manual chairs up to 992 mm", "artefact": "retrieval-log/session_2026-11-06-pipeline-batch-2/e664fb2f8174f4f8-full-text.txt", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L7-recognition", "subject_table": "specifications", "subject_key": "16", "claim_attacked": "a visual contrast of 70 points answers the need to perceive and operate without sight", "method": "rendered parameter 8 and read the heading beside the figure", "artefact": "scratchpad/session_2026-12-26-value-session-1/work/render_page.py", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L2-fidelity", "subject_table": "determination_gates", "subject_key": "5", "claim_attacked": "the handbook asks 60 points for marks on glass and 40 for shiny handrails", "method": "read the table on PDF p. 60: visual indicators on glazed areas are at 30 and only glazed doors at 60, the 40 line does not name handrails; the 50 points of PDF p. 42 are left out", "artefact": "retrieval-log/session_2026-12-26-research-run-17-low-vision-and-failures/e299effc1aad41d6-full-text.txt", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L3-independence", "subject_table": "determination_gates", "subject_key": "6", "claim_attacked": "the 5 percent is what disabled people's organisations ask for", "method": "traced the two anchors: 1464 is rooted in the French rule REF-01037 and listed as rule_graded, leaving one independent voice, REF-01025", "artefact": "scratchpad/session_2026-12-26-value-session-1/work/engine_3_MOB.json", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L5-population", "subject_table": "source_value_extractions", "subject_key": "94", "claim_attacked": "a disabled people's federation speaks here for wheelchair users", "method": "read the project's match note: an organisation for people with intellectual disability, advocacy about MOB by a non-MOB body; the page does not say so", "artefact": "data/guidebook.db", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L5-population", "subject_table": "gaps", "subject_key": "GAP-1125", "claim_attacked": "no answer was given for people who walk with difficulty", "method": "the 860 mm card is headed disabled people with mobility needs and MOB is defined as including walking, while the 495 measured used wheeled devices only; rule rows for d450 up to 900 mm were held and not computed", "artefact": "data/guidebook.db", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L7-recognition", "subject_table": "gaps", "subject_key": "GAP-1126", "claim_attacked": "the page is in plain words a reader can use", "method": "rendered page 9: GAP-1125 and GAP-1126 print correction stamps and session names to the reader", "artefact": "scratchpad/session_2026-12-26-value-session-1/work/render_page.py", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "5431", "claim_attacked": "5412, 5431 and 5433 are least values and not exact ones", "method": "read PDF p. 39, 42 and 60: is needed to cater for, and every line of the table is written with the sign for at least", "artefact": "retrieval-log/session_2026-12-26-research-run-17-low-vision-and-failures/e299effc1aad41d6-full-text.txt", "verdict": "SURVIVED"},
  {"lens": "L6-contrary", "subject_table": "determination_gates", "subject_key": "4", "claim_attacked": "nothing held gives the clear opening of an inner door for blind people", "method": "listed every live door-width row linked to an identity other than MOB; none gives an inner clear opening", "artefact": "data/guidebook.db", "verdict": "SURVIVED"},
  {"lens": "L1-existence", "subject_table": "source_locators", "subject_key": "REF-00037", "claim_attacked": "the DOI and ISSN emptied by hand belong to REF-01239", "method": "read the logged Crossref record and compared DOI, ISSN, title and authors", "artefact": "retrieval-log/session_2026-12-26-research-run-21-reach-and-thresholds/8d879b4cd6f66fbc.json", "verdict": "SURVIVED"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-00468", "claim_attacked": "a measurement report without peer review is rightly tier 2 and so carries the full mark", "method": "read the source's notes: filed as tier 2 on the owner's ruling OD-175, which settles it; the mark follows section 5 of the tier system", "artefact": "governance/tier-system.md", "verdict": "SURVIVED"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "evidence_population_match", "subject_key": "session_2026-11-06-pipel-REF-00468-MOB", "claim_attacked": "495 wheeled mobility device users, no ambulant person, grade PARTIAL", "method": "compared with figure 3-3: 276 manual, 189 powered, 30 scooters, 495 in all", "artefact": "retrieval-log/session_2026-11-06-pipeline-batch-2/e664fb2f8174f4f8-full-text.txt", "verdict": "SURVIVED"},
  {"lens": "S3-containment", "subject_table": "source_locators", "subject_key": "REF-00037", "claim_attacked": "the last run 21 migration changed only the three logged cells and their record", "method": "read the whole migration beside the spot-repair log: one locator row with three cells, one gap text, three handfix rows", "artefact": "scripts/migrations/data_20261226072515_2026-12-26-research-run-21-reach-and-thresholds.sql", "verdict": "SURVIVED"},
  {"lens": "S4-sequence", "subject_table": "specifications", "subject_key": "9", "claim_attacked": "the answers were computed after the rows, directions and second readings they rest on", "method": "compared the latest updated_at of the linked extractions with created_at of the answers: both 07:54, so order within the minute cannot be shown from the rows", "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "L8-query-shape", "subject_table": null, "subject_key": null, "claim_attacked": "a search with no yield was read as absence", "method": "the value session made no search for sources, by the owner's answer OD-186, so there is no query to attack", "artefact": null, "verdict": "NOT-ATTACKED"}
]
```