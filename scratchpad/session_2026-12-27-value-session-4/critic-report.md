# Adversarial pass on value session 4 (part A) and the repairs of run 36 (part B)

The attack was read-only, at commit 223abeb. Pages were rendered to `/tmp/crit4_vs4/`; nothing in the repository was changed. "Page" means the output of `/home/user/guidebook/scratchpad/session_2026-12-27-value-session-4/work/render_page.py`.

## Part A, worst first

### 1. HIGH. The ramp-run answer leaves out the American length tests that are held, and says there is one test
- **Subject:** `specifications` 431 to 434; relation 1604 (242 to 9168); gates 74 and 75; GAP-1379.
- **Claims:** relation 1604 says "The findings held on this measure were looked through". The page tells only the Norwegian test, where "all 21 people … went up at least 10 m at every slope from 1:20 to 1:10". GAP-1379 says "In the one test held".
- **What breaks it:** these rows are filed under ramp slope (3), not ramp run (12), so no one met them.
  - 53 (REF-01005, 1979): "almost half of the wheelchair users were unable to negotiate the full length of the steepest ramp (1:12). Approximately one third of the test sample could not complete a distance of even 5 feet."
  - 54 (same source): "Both studies found a 1:16 slope for 20 feet to be accessible to at least 95 percent of the wheelchair users."
  - 45 (REF-01002, tier 1, summary only): "for a transit distance of up to 20 feet, a ramp should not exceed … a maximum running slope of 7%".
  - 64 (REF-01008): 1:16 recommended for a 20-foot ramp.
  - 55 (REF-01005): "Some ambulant users with stamina limitations and walking aid users may also have difficulty with steep ramps."
- **Why it matters:** 20 feet is 6.1 m, the closest evidence held to the 6 m shown. The page gives only the reassuring test, run on what GAP-845 calls "the stronger users". The project's own gates 25 and 26 on slope already tell the American test. The brief asked for a search "in any parameter".
- **Command:** `select extraction_id, parameter_id, claim_text, setting from source_value_extractions where extraction_id in (45,53,54,55,64)`

### 2. HIGH. The full mark (●) on headroom for tall people is not warranted
- **Subject:** specifications 429 (TALL) and 430 (A-SIZE), at least 2500 mm ●; links of 10368 and 8759 to TALL and A-SIZE.
- **Rule** (`governance/tier-system.md` section 5): a figure is thin (⚠) where nothing "connects the unnamed group to the figure"; "the project's own inferences" are thin, and so is "a value that mixes a source's finding with a project inference".
- **What breaks it:**
  - The page says so itself, beside the ●: "Its guide does not speak of tall people; that the same height serves them is this project's reading."
  - The link names REF-01229 as the joining source. It says tall people "need to stoop to avoid low-hanging objects", and its own figure is L ≥ 2200. It connects tall people to low-hanging things, not to 2.5 m.
  - REF-00995, which names tall people, asks for 2.30 m.
- **Consequence:** the literature that names the group asks for less than the figure shown at full strength.
- **A-SIZE:** the need also covers little people, fat people, children and others. Its question speaks only of tall people.

### 3. HIGH. Tread and riser answers are published for people who need "the visual reference still"
- **Subject:** specifications 440 (tread, A-STABLE, ●) and 446 (riser, A-STABLE, ○).
- **What breaks it:** in `access_needs`, A-STABLE means "Hold the visual reference still; no auto-playing motion/parallax; handrails, signalled level changes, rest points", for "vestibular disorders, migraine, motion sensitivity, post-concussion, pregnancy".
  - The page heads the answers "Access need: hold the visual reference still", then opens the text "This is for people who walk and climb stairs with difficulty".
  - The reason on the A-STABLE link of 5430 is that "high risers strain the knees and hips".
  - 85 live A-STABLE links stand on the two measures. None has a reason with "dizz", "vestib" or "balance".
- **Who is failed:** a person with dizziness is shown a figure from sources that never considered them. The coding is older than this session, but these two answers are new.

### 4. MEDIUM-HIGH. "150 mm" for the step is a figure neither source gives, and the lower limit is told two ways
- **Subject:** specifications 444 to 449; relation 1605.
- **Walking (MOB, d450, A-STABLE):**
  - The page prints a bare "150 mm" (minimum 150, maximum 150) under "Less is better".
  - The Danish source says "maksimalt 150 mm", which allows 120. The British says 150 to 180.
  - Joined, they rule out every step but one height, and the lower limit is one the page says nobody explains.
  - The note calls 130 mm "more accommodating" than an answer whose own minimum excludes it.
- **Blind people:** the answer is 125 to 150 mm. Directly beneath it stands "The British handbook's own lower limit of 150 mm stays beside the answer". For this group it does not.

### 5. MEDIUM. 11116 to 5430 is not the same setting, and the test applied there was not applied elsewhere
- **Setting:** 11116 is from a handbook on public roads (REF-01270, 5.13.2, "stairs outdoors on public ways"). 5430 is the "External staircases" section of RNIB's Building Sight. Neither covers the other. The rule asks for the "same … setting". The reason given is "the foot that climbs them is the same".
- **A dropped condition:** the source ties the Danish riser to its tread by the step rule ("Trappen bør i øvrigt overholde 'trappereglen'"; by the row's setting, tread plus twice the riser 61 to 63 cm). At 150 mm that gives a tread of 310 to 330 mm. The tread page shows 300 to 450 mm. No `condition_on` edge records it.
- **Unequal treatment:**
  - 11103 (ramp of at most 1:25) is from the same handbook, chapter and setting, and was left aside.
  - So was the Swiss 10227: "Con un'inclinazione massima del 4% può essere usata da chiunque" (can be used by anyone).
  - The page does not say why public ways count for stairs and not for ramps. The current notes on slope (421, 423 to 425) still say "not judged".
- **Judgments not made that are right:** 6679 (foot and head only), 6699 (only in a flight of up to 18 risers that climbs above 1500 mm) and 10225 (stepped path under 20 degrees).

### 6. MEDIUM. Two recorded warnings about low heights and blind people were left out
- **Subject:** gate text q71b, relation 1605, GAP-1382.
- **Claims:** "no source held says why a step should not be lower"; "none finds a lower step worse for anyone".
- **What breaks it:** both rows are marked harm and linked to BLIND.
  - 1051 (REF-01128): people with severe sight loss "(niedrige) Hindernisse oder Höhenunterschiede schlecht erkennen können" where not marked with contrast, with "eine besondere Gefahr, zu stolpern und zu stürzen".
  - 7412 (REF-01237), a blind cane user: "a very shallow kerb … might not be as easily identifiable as … a steeper or higher one".
- **Known and dropped:** the second reader named 7412 (`read_B_out.json`) and set it aside as "another measure". Neither the reason, the page nor the gap mentions it. GAP-1382 offers "it may be that a very low step is overlooked" as a guess.
- **Limit:** neither row is about stair risers, so this does not prove the judgment wrong. It makes the absence sentence untrue as a reader takes it.

### 7. MEDIUM. The 2.5 m for blind people looks like the Danish road handbook's figure, yet carries ●
- **Subject:** 10368; specifications 426 to 430.
- **Evidence:** the guide's line is "Frihøjden over fodgængerarealer … skal mindst være 2,5 m". The road handbook (5015, REF-01072, tier 5) has "frihøjde over fodgængerområder på min. 2,5 m". The same page of the guide sends the reader to "Vejlovens bestemmelser, herunder Færdselsarealer for alle", which is that handbook.
- **Consequence:** 10368 is recorded as the association's own figure with no `echo_of`. Under OD-180 a figure taken from a rule shows the rule's mark, ○.
- **Limit:** the citation stands at the 2.20 m sentence, not at the 2.5 m line. The origin is untested, not proven.

### 8. MEDIUM. The slope limit is missing from "at most 6000 mm"
- The German figure holds only for ramps up to 6 percent ("Die Neigung von Rampenläufen darf maximal 6 % betragen"). The headline has no slope and no condition edge records it.
- For steeper ramps the page's own tier 2 source asks for 5 m, 2 m and 0.5 m. Conditioning 9170, 9172 and 9174 took those out of the headline. They remain only in the long text and in "What else was weighed".
- Someone who reads the headline and builds 6 m at 1:12 exceeds the British and Irish 2 m threefold.

### 9. MEDIUM. The three condition edges (1600 to 1602) use a shape an open gap reserves for the owner
- **What holds:** the quote is true: "indien 5% niet kan worden toegepast, dan mag …".
- **What does not:**
  - GAP-119 is open. It is about edges from ramp-run rows to slope rows, says "The shape of the edge is the owner's", and was classed OWNER-RESERVED on 2026-12-07. The session added three more without naming it.
  - Rows 9169, 9171 and 9173 were already conditioned on these three, so each slope and length pair is now conditional on both sides.
  - The identical Brussels rows (9297, 9299, 9301, "Als het technisch onmogelijk is …") were left alone. The answer's note therefore still says "the furthest is 500 mm (extraction 9301)".

### 10. LOW-MEDIUM. The stored notes give false "furthest" figures
- Specifications 435 and 436 say of landings that "the furthest is 1800 mm" from four sources. Verified rows go further: 7521 (Finland) at least 2000 mm and 8215 at 2400 mm. Gate text q35 on the same answer names both.
- Specification 431 names four sources and leaves out REF-01032 (4316, 0.83 m) and REF-01178 (2751, 1.9 m).

### 11. LOW. "Indoors" is right, but four live reasons still say outdoors
- **What holds:** the source says "Testene foregår innendørs i oppvarmede lokaler" (2.7). Every ramp row's setting and every open question now agrees.
- **What is left:** links 33999 (row 8757) and 34007 to 34009 (row 5396) still read "The Norwegian tests of wheelchairs on a slope outdoors found it harder".

### 12. LOW. A direct statement of the Norwegian testers about 6 m is not recorded
- Printed p. 67: "Ut fra våre resultater er det mulig å ha 1:10 stigning på lengre strekk enn 6 meter selv om man ikke har hvileareal."
- Printed p. 65: the risk of slipping "har lite med om kjørestrekket er 5 meter for hvert hvileareal eller om det er 10 meter".
- No row holds either sentence. The page says "No study held compares landings 6 m apart with landings 10 m apart".

### What survived in part A
- **The four directions.** Each source sentence was read in the saved file:
  - Headroom, REF-00995: "Dit is belangrijk voor grote mensen …".
  - Landing length, REF-00992, 1.23.
  - Ramp run, REF-01018: "an individual flight too long".
  - Riser height, REF-01018, 1.1.3.5 (k).
- **242 to 9168 as element, setting and measurement.** Clause 4.3.8.2 covers every ramp up to 6 percent, so also one of 5 percent. No held finding says a shorter run is worse. Finding 1 is about what was not weighed, not about the pair.
- **Tread, 300 to 450 mm ●.** REF-01018 gives the same range and names people with mobility difficulties, so the connection reaches the figure.
- **The mark ○** on ramp run and riser.

## Part B: run 36's repairs

### 13. LOW-MEDIUM. One of the two "looked for" marks does not rest on a look-up of what cites the guide
- **Subject:** search execution 749; mining record ES-606; GAP-1376 and GAP-1377.
- **Claim:** "The two marks of this run rest on a look-up since."
- **What breaks it:** 749 is a search for the guide's title words, stored as `mining_direction='forward'`. Its own note says "Whether each cites the guide was not checked". The saved list holds, for example, a thesis on housing law in Chile and a paper on consumer testing. Execution 748, for REF-00986, is a real citation look-up of five works.

### 14. LOW. The autism links lean on a study of homes
- **Subject:** links of 11405, 11421 to 11423, 11430, 11441 and 11442, joined by REF-01140.
- The study interviewed 42 autistic adults in Quebec, and its held rows are set mostly in homes and neighbourhoods. The reasons, on streets, transport and museums, do not say so.
- "Troubled most often by noise and light" is true (100 and 78 percent).
- "Spoke for control" rests on 1417, "du lieu d'habitation", and 1075, dimmers in rooms.

### Checked in part B and right
- The 26 changed rows were read: the REF-01272 rows against articles 7, 8 and 13; 11454, 11455 and 11463 against pages 18, 21 and 42 of the guide; 11043 against 5.7.2 of the handbook; 10925 and 10926 against 4.2.3. For 11013 to 11019 I read the opening sentence of 5.5 ("synshandicappede med en synsrest"), not their figures.
- All 60 new links were read.
- The note on REF-00986 matches its limitations section.
- GAP-1365 matches the second additional provision.
- GAP-1366 matches rows 2134, 4935, 5829 and 11491.

### Not read in part B
- [NULL: there is no `spot-repairs.jsonl` in run 36's folder, so there was nothing to read]
- The 39 `gap_occurrences` rows and the 17 stored findings of pass 65.
- Relation 1573's new label against its sentence.
- Alias 4096 against article 5.1.
- For 11405 and 11406, article 4.2 in the file (only their quotes and links).
- Candidates 1010 to 1013 beyond their titles.
- The payload of REF-01140 itself (its held rows only).
- The gap on red and green against page 119.

### Not read in part A
- The PDFs' drawings. The full pages for treads, landings and gradient (66) were read only for their headings, marks and question texts.

```json adversarial-findings
[
  {"lens": "L6-contrary", "subject_table": "extraction_relations", "subject_key": "1604", "claim_attacked": "the findings held on ramp run were looked through, and the Norwegian test is the one test held (gates 74 and 75, GAP-1379)", "method": "searched every ramp measure for tests that name a distance; rows 45, 53, 54, 55 and 64 are filed under ramp slope and give results at 5 and 20 feet; none is on the ramp-run page or in the reason", "artefact": "scratchpad/session_2026-12-27-value-session-4/work/judgment.json", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L4-tier", "subject_table": "specifications", "subject_key": "429, 430", "claim_attacked": "the 2500 mm shown for tall people and for the size need carries the full mark", "method": "compared the connecting source REF-01229 with the figure: it names tall people and asks for 2200, REF-00995 names them and asks for 2.30 m; the page calls the 2.5 m this project's reading, which tier-system section 5 makes thin", "artefact": "governance/tier-system.md", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L7-recognition", "subject_table": "specifications", "subject_key": "440, 446", "claim_attacked": "tread depth and riser height are answered for people whose need is A-STABLE", "method": "read the need's own registry text (vestibular disorders, migraine, visual reference still) against all rows and link reasons of parameters 70 and 71: 85 live links, none whose reason names dizziness or balance; the page text says it is for people who walk with difficulty", "artefact": "scratchpad/session_2026-12-27-value-session-4/work/questions.json", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L2-fidelity", "subject_table": "specifications", "subject_key": "444 to 449", "claim_attacked": "150 mm, and 125 to 150 mm, say what the sources say", "method": "compared with the sources: Danish at most 150, British 150 to 180; the walking answer is min 150 and max 150, which neither states; the blind answer starts at 125 while the reason printed under it says the 150 mm lower limit stays", "artefact": "scratchpad/session_2026-12-27-value-session-4/work/judgment.json", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "extraction_relations", "subject_key": "1605", "claim_attacked": "11116 and 5430 share element, setting and measurement", "method": "read both clauses: a handbook on public roads against external staircases of buildings, neither covering the other; the step rule stated with the Danish riser (tread plus twice the riser 61 to 63 cm) is not recorded as a condition; the 4 percent ramp 11103 of the same handbook and setting was left aside", "artefact": "retrieval-log/session_2026-12-26-research-run-35-circulation-stairs-da/e1ebf8c5bfa8b8fc-full-text.txt", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S1-harm-reached-row", "subject_table": "source_value_extractions", "subject_key": "1051, 7412", "claim_attacked": "no source held says why a step should not be lower, for blind people (gate text q71b, GAP-1382, relation 1605)", "method": "searched harm findings on low heights across all measures: both rows are linked to BLIND and warn that low level differences or shallow kerbs are hard to detect; the second reader named 7412 and neither page, gap nor reason mentions it", "artefact": "scratchpad/session_2026-12-27-value-session-4/work/read_B_out.json", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L3-independence", "subject_table": "source_value_extractions", "subject_key": "10368", "claim_attacked": "the 2.5 m is the blind association's own figure, independent of the road handbook, so it carries the full mark", "method": "compared its wording with row 5015 of REF-01072 (tier 5): the same 2.5 m over pedestrian areas in near the same words, and the same page of the guide refers to that handbook; no echo is recorded; the citation stands at the 2.20 m sentence, so the origin is untested rather than proven", "artefact": "scripts/migrations/data_20261227011946_2026-12-27-value-session-4.sql", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L5-population", "subject_table": "specifications", "subject_key": "431 to 434", "claim_attacked": "at most 6000 mm can be shown for wheelchair users without its slope", "method": "read DIN 18040-1 4.3.8.2: the length belongs to ramps of at most 6 percent; no slope on the headline and no condition edge; the page's tier 2 source asks for 5, 2 and 0.5 m on steeper ramps", "artefact": "retrieval-log/session_2026-12-02-ccr-ca753641-j4c63c/761f03d4bf36ec49-full-text.txt", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S4-sequence", "subject_table": "extraction_relations", "subject_key": "1600, 1601, 1602", "claim_attacked": "the condition edges on 9170, 9172 and 9174 could be written and used by the engine now", "method": "read GAP-119, open and classed owner-reserved, on edges from ramp-run rows to slope rows; the session wrote three more and determined on them without naming the gap; 9169, 9171 and 9173 were already conditioned on the same rows; the identical Brussels rows 9297, 9299 and 9301 were not conditioned", "artefact": "scripts/migrations/data_20261227011946_2026-12-27-value-session-4.sql", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "specifications", "subject_key": "431, 435, 436", "claim_attacked": "the note names the furthest figure held beside the answer", "method": "compared with live verified rows: landing 7521 at least 2000 mm and 8215 at 2400 mm exceed the stated 1800 mm and are named in the question on the same answer; ramp run leaves out REF-01032 and REF-01178", "artefact": "scratchpad/session_2026-12-27-value-session-4/work/questions.json", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S3-containment", "subject_table": "extraction_lens_links", "subject_key": "33999, 34007, 34008, 34009", "claim_attacked": "no live row still says that the Norwegian test was held outdoors", "method": "scanned every text cell of the database; the settings and open questions are right, but these four live reasons read 'a slope outdoors'", "artefact": "retrieval-log/session_2026-12-24-research-run-7-topics-no/a3da4a3d308e380c-full-text.txt", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "REF-01161, parameter 12", "claim_attacked": "what the Norwegian report says about 5, 6 and 10 m between rests is recorded", "method": "sampled the discussion on printed pages 65 to 67: 'lengre strekk enn 6 meter selv om man ikke har hvileareal' and slipping having little to do with 5 or 10 m between rests are in no row", "artefact": "retrieval-log/session_2026-12-24-research-run-7-topics-no/a3da4a3d308e380c-full-text.txt", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L8-query-shape", "subject_table": "search_executions", "subject_key": "749", "claim_attacked": "the forward mark on REF-01273 now rests on a look-up of what cites it (GAP-1376, GAP-1377)", "method": "read the saved payload and the query: a search for title words stored as a forward search; fifteen works, many on other subjects, and its own note says that citing was not checked", "artefact": "retrieval-log/session_2026-12-27-research-run-36-spain-es/5d8326d7e988983e.json", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L5-population", "subject_table": "extraction_lens_links", "subject_key": "links of 11405, 11421, 11422, 11423, 11430, 11441 and 11442 joined by REF-01140", "claim_attacked": "REF-01140 joins autistic people to provisions on streets, transport and museums as the reasons state", "method": "compared with the held rows of REF-01140: 42 adults interviewed on homes and neighbourhoods, control wished for in 'lieu d'habitation'; the reasons do not say so", "artefact": "scripts/migrations/data_20261227004423_2026-12-27-research-run-36-spain-es.sql", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L1-existence", "subject_table": "base_parameters", "subject_key": "11, 12, 35, 71", "claim_attacked": "each of the four directions rests on a sentence that exists in the source named", "method": "found and read each sentence in the saved full text of REF-00995, REF-01018 and REF-00992", "artefact": "retrieval-log/session_2026-12-26-research-run-27-bel-nl/d1c5bac99a304245-full-text.txt", "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "extraction_relations", "subject_key": "1604", "claim_attacked": "242 and 9168 are the same element, setting and measurement", "method": "read clause 4.3.8.2: it covers every ramp of at most 6 percent at a public building, so the Belgian 5 percent too; no held finding says a shorter run is worse", "artefact": "retrieval-log/session_2026-12-02-ccr-ca753641-j4c63c/761f03d4bf36ec49-full-text.txt", "verdict": "SURVIVED"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "evidence_population_match", "subject_key": "session_2026-09-16-resea-REF-00986-MOB", "claim_attacked": "the new note on able-bodied participants, paraplegia and tetraplegia is what the paper says", "method": "read section 5, Limitations, lines 574 to 586 of the full text against the note", "artefact": "retrieval-log/session_2026-12-27-research-run-36-spain-es/c72710dd26e98115-full-text.txt", "verdict": "SURVIVED"},
  {"lens": "S3-containment", "subject_table": "source_value_extractions", "subject_key": "11419 to 11424, 11426, 11441, 11442, 11454, 11455, 11463", "claim_attacked": "run 36's repairs of settings and origins are true to the sources", "method": "read each against articles 7.2, 7.3 and 13 of the regulation and pages 18, 21 and 42 of the guide", "artefact": "retrieval-log/session_2026-12-27-research-run-36-spain-es/320a3d263fa4b99d-full-text.txt", "verdict": "SURVIVED"}
]
```