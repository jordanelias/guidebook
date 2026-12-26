Critic's report on value session 3, HEAD 8b87516. Database opened read-only, no repo file changed. Temporary files are in /tmp/crit3.

# PART A, worst first

**A-1 (HIGH). The reason stored for the one `same_case_as` judgment (2600 to 8814), and the page text, are contradicted by the Norwegian report they cite.**
- Claims: relation 1327 says "The findings held on this measure were looked through: none finds that more room serves anyone worse". Gate text q30 says "No source held finds that more room serves anyone worse."
- Source: `retrieval-log/session_2026-12-24-research-run-7-topics-no/a3da4a3d308e380c-full-text.txt`, lines 2278-2293. "En testperson registrerte allerede ved en snubredde på 180 cm, at døren var vanskelig å åpne ... personen ikke har registrert tilsvarende problemer ved snubredde 170, 160 og 150 cm."
- Table C-4 (line 7013), row "D 3 1 2 2 4 4 4 4 4 4", bears it out. The person scored 3 ("Vanskelig, men mulig") at 180 cm, then 1, 2 and 2 at 170, 160 and 150 cm.
- In this rig 180 cm leaves 50 cm beside the door and 90 cm leaves 5 cm (lines 2519-2521). So 170, 160 and 150 cm leave 45, 40 and 35 cm.
- This is a powered-wheelchair user with little reach, the group the Swedish figure is for. They did worse at the most room than at the next three widths.
- Limits: it is one person, and nothing above 50 cm was tried. The rule still says that where such a finding is recorded, no judgment is recorded. Here it exists in a held source and is recorded in no row and mentioned nowhere. Extraction 1871 comes from this passage and leaves it out.

**A-2 (HIGH). Path slope for blind people shows "at most 5 %", while the 2 percent source names them in the same box.**
- Row 8757 (Belgian guide, 2 percent) carries MOB, d465, A-EFFORT, d450 and A-REACH, but not BLIND, b210 or A-NOSIGHT.
- Page 35 of the guide, "VOOR WIE": "in het bijzonder voor personen met een motorische beperking **en personen met een visuele beperking**". The file is `4d6b11cb3f952fa1-full-text.txt`, from line 1887.
- Rows 8755 and 8756, from the same criterion, do carry BLIND, b210 and A-NOSIGHT.
- The session added d450 to 8757 from the "Waarom" sentence about sticks and steps. The parallel sentence about people with a visual impairment ("lopen het risico om hun voet te verzwikken of te vallen") got nothing.
- Specifications 299, 300 and 301 therefore show 5 percent. Gate text q66b names only Québec and RNIB. The 2 percent figure is not shown or named in the blind section.
- Row 8758 has the same omission. Its value does not change.

**A-3 (MEDIUM). A finding against the 500 mm answer for walking is not flagged.**
- Row 9962: "Det er heller ikke plass ved siden av døren til en rullator om avstanden er 50 cm". It has `harm_finding=0` and no `insufficient` edge; `c2.py` wrote it with no `harm=`.
- On page 30 it is missing from "Where it fails or shuts people out", and from "What else was weighed" for walking.
- The page says "at least 500 mm ● Stated" for walking. Under "Not known" it says "How much room a person with a rollator needs beside the handle of a door is not answered" (GAP-1306). A reader is told both.

**A-4 (MEDIUM). The same-case judgment breaks the written rule "for every group they are recorded for".**
- Row 8814 is recorded for MOB, d465, A-REACH **and d450**. This session added the d450 link. Row 2600 has no d450.
- The stored reason says "both are recorded for wheelchair users, for getting about with equipment and for reach". It does not say that 8814 is also recorded for walking. Reader A noted this and passed it.
- Element, setting and end point are otherwise close enough. The Swedish drawing (Bild 4, page image p0002) measures to the latch edge, the Belgian box to the handle.

**A-5 (MEDIUM). Slope to the side has no question for the unread study that holds back ramp slope.**
- REF-01002's one held sentence, stored on rows 44 and 45: "a ramp should not exceed a **maximum cross slope of 5%** or a maximum running slope of 7%."
- Gate 24 caps ramp slope at provisional because of this study. No row on parameter 34 carries the 5 percent, no gate on 34 names the study (gates 36 to 39 are all QUESTION), and q34 does not mention it.
- The wheelchair answers on 34 are therefore plain "Stated".

**A-6 (MEDIUM). q78 leaves out the more accommodating rule for the same kind of thing.**
- It names the Irish cane rail (at most 150 mm) beneath things that stand out.
- Held row 9795 (Scotland, 4.8.1) asks for the same purpose: "a solid element, such as kerb upstand or rail, positioned approximately 100 mm above ground level, to assist in detection by a visually impaired person using a cane." It is not mentioned.
- The list of bars that close a way ends at "51 mm". Québec's tier-2 bar of at most 40 mm (row 1413) is lower and is also missing.

**A-7 (LOW). "1000 mm" is shown without "preferred" or "at least".**
- The source says "minst 70 centimeter, men helst 1 meter". The specification stores `value_min = value_max = 1000`, and the page headline is a bare "1000 mm" on a more-is-better measure. The word "prefers" comes only in the paragraph below.
- The value note says "the figure is taken from a building rule or standard". The source is a government agency's information sheet stating its own preference. That note is not printed on the page.
- The swap also moves wheelchair users from a ● source to a ○ one. Walkers' 500 mm keeps ●. The page does not explain why the larger figure has the weaker mark.

**A-8 (LOW). The reason on the d450 links of 8757 and 8849 says more than its source.**
- The link says "People who walk with difficulty **tire sooner** going up", joined through REF-01035.
- That study tested people with multiple sclerosis who walk without an aid (mean EDSS 2.9), for six minutes. It reports higher rated effort. Row 9404 says energy cost rose by about 70 percent in them against about 120 percent in healthy controls. "Tire sooner" is not in any row held from it.
- Row 9407 (REF-01035) names REF-01254 as its joining source, while 8849 (REF-01254) names REF-01035. Each warrants the other.
- Fourteen live links written this session name the row's own source as the joining source. They are 8758 d450, 8849 A-STABLE, three on 7389, and three each on 7402, 7403 and 7470.

**Answers to the brief's questions that held**
- **English 1:60 (1983, 2005, 2074), not judged: right.** Row 2005 is a landing and 2074 a corridor. Row 1983 is one of two alternatives ("either no steeper than 1:60 ... or less steep than 1:20 with level landings").
- **American 1065 mm (2373), not judged: right.** It is the second choice for one approach (hinge side, pull) with less floor depth; 915 mm also meets the rule.
- **6660 (150 mm) and the 100 and 51 mm barriers, not judged: right.** They are a rail under a projection and bars that close a way, not a rail between sign posts.
- **4598 and 5387: the reasoning does not carry over.** 4598 belongs to a railing that closes a platform end. A two-post sign is an object standing in a way, which is what parameter 78 measures. The weak spot is that the 250 mm heads a page about all protruding objects; q78 says so in its first sentence.
- **d450 on 8849, 8814 and 8758: warranted.**
  - 8849: page 61 names "personen die moeilijk stappen/met een loophulpmiddel" and says too steep a ramp "leidt nog altijd tot valpartijen".
  - 8814: page 54 onwards names people who walk with an aid.
  - 8758: page 66 names "een persoon die moeilijk stapt" for slope to the side.
- **BLIND on 5396: warranted.**
- **Gate 2, raised again with d465: right.** The study is of wheelchair users. MOB, d465, A-REACH and A-EFFORT all stay provisional.

# PART B

**B(1), run 30's first repair migration.** All 43 rows were read one by one against the committed slide text: 9470 to 9509, 9555 and 9556 (updated), and 9565 (new). All 23 link writes (11 retired, 12 new) were read too. No number, unit or quoted sentence is wrong. Two faults run through the rows:

- **B-1 (MEDIUM). 36 rows state as fact what the same migration says is unknown.** They carry `echo_of = 'Norma SIA 500'` (the building rows, 9476 onward). The rewritten note on scan 287 says the slides "do not say which one each measure comes from". No slide from 16 to 26 names a norm. The repair of finding 1184 hedged only slides 13 to 15. Two rows are ambiguous on their face: 9486 ("Corridoi e **percorsi**") and 9477 (ramps).
- **B-2 (LOW). The same 36 settings say "blocks of flats".** Slide 11 gives the norm's scope as "**edifici residenziali**", residential buildings. Flats with a threshold appear only on slide 7, for a different law. The page on slope to the side prints this wording (row 9478).

Links: the replacements on 9428, 9500, 9525, 9526, 9528 and 9565 fit their passages. Retiring A-TACTILE on 9527 and 9562 is right, as neither sentence speaks of touch.

**Not verifiable in B(1).** The PDF of REF-01261 is not in the repository or this container. These statements rest on drawings I could not see:
- 9475 "outer edge"
- 9482 "as drawn"
- 9486, the reading of x + y
- 9496, where the toilet lies
- 9501 and 9502, what 45 and 65 measure
- 9506 and 9507, which side is which
- 9508, "50 to 90 cm"
- 9556, "shorter side"

**B(2), run 31's repairs.** All 13 extraction rows were read: 9644, 9850, 9852, 9873, 9877 to 9880, 9884, 9923, 9943, 9958, 9959. So were all 115 link writes, the author row, the alias, the search note and the source note.
- They hold against the Scottish text (`7897b543773c822c-full-text.txt`) and the review ("healthy adults wearing simulation goggles"; 25 indoor studies of 41).
- The wrong links on 9615 and 9683 are gone.
- 9923 is still `preliminary`.
- Not checked against the payload: author row 679.
- In both parts the `gap_occurrences` rows were not read (31 and 41, tool refusals).
- The second migration (`...192112`) only closes the pass, its findings and two gaps. I skimmed its dispositions and did not re-attack them.

```json adversarial-findings
[
  {"lens": "L6-contrary", "subject_table": "extraction_relations", "subject_key": "1327", "claim_attacked": "none of the findings held on room beside a door finds that more room serves anyone worse", "method": "read the Norwegian report's section on opening the door and table C-4: one powered-wheelchair user with little reach found the door hard to open at 180 cm (50 cm beside the door) and not at 170, 160 and 150 cm (45, 40, 35 cm); no row records it and the page repeats the claim", "artefact": "retrieval-log/session_2026-12-24-research-run-7-topics-no/a3da4a3d308e380c-full-text.txt", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L7-recognition", "subject_table": "source_value_extractions", "subject_key": "8757", "claim_attacked": "the strongest sources ask at most 5 percent of a path for people who see little or nothing", "method": "read page 35 of the Belgian guide: its for-whom line names people with a visual impairment beside those with a motor impairment; sibling rows 8755 and 8756 carry BLIND, 8757 does not, so answers 299 to 301 show 5 percent and never name the 2 percent", "artefact": "retrieval-log/session_2026-12-26-research-run-28-reading/4d6b11cb3f952fa1-full-text.txt", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "S1-harm-reached-row", "subject_table": "source_value_extractions", "subject_key": "9962", "claim_attacked": "the finding that 50 cm leaves no room for a rollator reached the reader as a finding against the 500 mm answer", "method": "read the row's harm_finding (0) and relations (none), then page 30: absent from the failures list and from what was weighed for walking, while the page says both Stated 500 mm and not answered", "artefact": "scratchpad/session_2026-12-26-value-session-3/work/c2.py", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "extraction_relations", "subject_key": "1327", "claim_attacked": "2600 and 8814 are the same case for every group they are recorded for", "method": "listed the live group links: 8814 has d450, added this session, and 2600 has not; the judged reason names three shared groups and does not mention the fourth", "artefact": ".claude/skills/run-pipeline/SKILL.md section 4", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "determination_gates", "subject_key": "36", "claim_attacked": "the question on slope to the side names what is held against the answer for wheelchair users", "method": "standing subject 4: the sentence stored on rows 44 and 45 of REF-01002 states a maximum cross slope of 5 percent; no row on parameter 34 carries it and no gate on 34 names the study, though gate 24 caps ramp slope for the same unread study", "artefact": "scratchpad/session_2026-12-26-value-session-3/work/questions.json", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "9795", "claim_attacked": "the text beside 250 mm names the lower figures held for the same kind of thing", "method": "compared q78 with every live row of parameter 78: the Scottish cane rail at about 100 mm beneath things that stand out is missing while the Irish 150 mm is named, and Quebec's 40 mm bar (1413) is missing from a list that ends at 51 mm", "artefact": "scratchpad/session_2026-12-26-value-session-3/work/questions.json", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "source_value_extractions", "subject_key": "9476-9509, 9555, 9556 (REF-01261)", "claim_attacked": "each of these measures is taken from Norma SIA 500", "method": "read slides 8 to 26 in the saved text: no slide from 16 to 26 names a norm, and the note on scan 287 written by the same migration says the slides do not say which one each measure comes from", "artefact": "retrieval-log/session_2026-12-26-research-run-30-che-it/eb125976130e84c4-full-text.txt", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "9476-9509, 9555, 9556 (REF-01261)", "claim_attacked": "the settings give the norm's scope as buildings open to the public, blocks of flats and workplaces", "method": "read slide 11: edifici residenziali, residential buildings; flats with a threshold stand only on slide 7 for another law", "artefact": "retrieval-log/session_2026-12-26-research-run-30-che-it/eb125976130e84c4-full-text.txt", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "specifications", "subject_key": "287, 288, 289", "claim_attacked": "1000 mm, taken from a building rule or standard, is the answer", "method": "compared the stored note, value_min and value_max of 1000 and the bare page headline with the sheet: a government agency's information sheet that says at least 70 cm but preferably 1 m", "artefact": "retrieval-log/session_2026-12-24-research-run-9-topics-sv/3fd7bef476415ceb-full-text.txt", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L5-population", "subject_table": "extraction_lens_links", "subject_key": "d450 on 8757, 8849", "claim_attacked": "REF-01035 shows that people who walk with difficulty tire sooner going up", "method": "read the rows held from REF-01035: people with multiple sclerosis who walk without an aid (mean EDSS 2.9), six minutes at 5 degrees; rated effort was higher, energy cost rose less than in controls, and tiring sooner is not reported", "artefact": "scratchpad/session_2026-12-26-value-session-3/work/c1.py", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L3-independence", "subject_table": "extraction_lens_links", "subject_key": "9407 d450 with 8849 d450; own-source links on 7389, 7402, 7403, 7470, 8758, 8849", "claim_attacked": "each joining source is separate literature that connects the group to the figure", "method": "joined this session's live links to the row's own ref_id: fourteen name the row's own source, and 9407 and 8849 name each other's source", "artefact": "scratchpad/session_2026-12-26-value-session-3/work/c3.py", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "extraction_lens_links", "subject_key": "d450 on 8758, 8814, 8849; BLIND on 5396", "claim_attacked": "the passage or its context warrants these group links", "method": "read pages 54 to 56, 61, 65 and 66 of the Belgian guide: people who walk with difficulty or with an aid are named for entrance, ramp and slope across a ramp; 5396 stands in a handbook written for people with sight loss", "artefact": "retrieval-log/session_2026-12-26-research-run-28-reading/4d6b11cb3f952fa1-full-text.txt", "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "9591, 9597, 9598, 9600, 9615, 9618, 9636, 9644, 9683, 9717, 9727, 9728, 9742, 9770, 9772, 9773, 9792-9794, 9923, 9958, 9959", "claim_attacked": "run 31's repairs of the Scottish rows and their group links agree with the source", "method": "found each sentence in the saved text and read about a page round it against the setting, the figure and the new link reasons", "artefact": "retrieval-log/session_2026-12-26-research-run-31-reading/7897b543773c822c-full-text.txt", "verdict": "SURVIVED"},
  {"lens": "L1-existence", "subject_table": "source_value_extractions", "subject_key": "2600", "claim_attacked": "the Swedish sheet prints 1 metre as preferred, from the door's latch edge to an inside corner", "method": "opened the saved page image and read figure 4 beside its caption", "artefact": "retrieval-log/session_2026-12-24-research-run-9-topics-sv/3fd7bef476415ceb.p0002.png", "verdict": "SURVIVED"},
  {"lens": "L4-tier", "subject_table": "specifications", "subject_key": "287, 291", "claim_attacked": "the marks shown on room beside a door follow the sources that state the values", "method": "compared the empty circle on 1000 mm (tier 5 agency sheet) and on 600 mm (Quebec building code) with section 5 of the tier system: both are the mark of the stating figure or of the rule it is taken from", "artefact": "governance/tier-system.md section 5", "verdict": "SURVIVED"},
  {"lens": "S3-containment", "subject_table": "extraction_lens_links", "subject_key": null, "claim_attacked": "rewriting links to name their joining source lost no group from any row", "method": "listed every link this session retired whose code has no live successor on the same row: only A-EFFORT on 947, the one the second reader rejected; the only answers retired are 278 to 281, on ramp slope", "artefact": "scripts/migrations/data_20261226195505_2026-12-26-value-session-3.sql", "verdict": "SURVIVED"},
  {"lens": "S4-sequence", "subject_table": "specifications", "subject_key": "282-315", "claim_attacked": "no answer was worked out before its rows, links and judgment stood", "method": "compared created_at: rows 19:43 and 19:49, judgment 19:43, condition 19:53, answers 19:54; row 9965 on the judged measure was recorded after the judgment but before the answer", "artefact": "scripts/migrations/data_20261226195505_2026-12-26-value-session-3.sql", "verdict": "SURVIVED"},
  {"lens": "L8-query-shape", "subject_table": null, "subject_key": null, "claim_attacked": "a zero-yield search of this session was a real absence", "method": "Not attacked because this was a value session that logged no search, and the two repair migrations made none either.", "artefact": null, "verdict": "NOT-ATTACKED"}
]
```
