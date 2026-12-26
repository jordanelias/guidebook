# Critic of value session 2, its report as handed back

Scope: HEAD b396f44, `/home/user/guidebook/data/guidebook.db` read-only. I read rows, the rendered pages 9, 5, 24 and 3, and the saved source texts by file. A was done first; B was limited to run 25's last eleven answers, the live answers compared with them, and run 26's `qc_apply.py`. Worst first.

**1. HIGH: gate q24 (threshold; MOB, d465, A-REACH) says "No study held tries lower ones". That is false, and its own page contradicts it.**
- The gate says a Danish test used 25 mm only, then "No study held tries lower ones."
- Extraction 4180 (REF-00468, verified, same parameter and same three groups): "door 3 had a 6 mm (1/4 in.) threshold". 44 percent of pushing trials were at maximal effort or impossible, against 11 percent at a door with 3 mm and 6 percent at one with none.
- Source text, `e664fb2f8174f4f8-full-text.txt`, about line 4190: "This was expected because of the closer and also because door 3 had a 6 mm (1/4 in.) threshold, and was the narrowest". The causes are mixed, but the study did try lower thresholds.
- Extraction 7410 (Pajon) used planks of 11, 16 and 27 mm. No person took part.
- Both are printed under "What people and studies report" on the page.
- Why it matters: the answer shown is 5 mm. The one human trial near that height (6 mm) is the evidence a reader needs, and the note says it does not exist.
- See: `select extraction_id,claimed_value,setting from source_value_extractions where extraction_id in (4180,7410)`

**2. HIGH: `same_case_as` 1085 (2758, 5 mm, to 5421, 15 mm) matches the wrong clause of the Australian rule.**
- RNIB's 15 mm is only the fallback: "If an upstand or weather bar is unavoidable, its height should be restricted to 15mm maximum".
- The Australian standard has a clause for that same fallback, 2.2(d)(i): "where the requirements of (a), (b) or (c) cannot meet the weatherproofing requirements ... have no lip or upstand greater than 15 mm". It is held as extraction 2760.
- So on the same element and situation the two sources agree on 15 mm. The 5 mm is clause (b), the ordinary case, for which RNIB asks for flush.
- `judged_reason` does not mention 2760. The session's own second reader had pointed it out (`read_A_out.json`, row 2758). It went into the row's `setting` and never reached the judgment.
- Five live answers rest on this pair: specifications 127 to 131. The page says "shown in place of at most 15 mm ... which asks less".

**3. HIGH: gates q24 and q24w misstate the Australian rule.**
- Text: "The 5 mm is what that rule still allows at the entrance door of a home".
- The rule still allows 15 mm there (2.2(d)(i)), and a ramped threshold (2.2(c)).
- The "Who says so" setting just below on the same page says so, so the reader gets two statements that disagree.
- Neither gate mentions the 15 mm.
- `specification_extraction_links` excludes 2760 with "of REF-01178 only the figure shown is taken up".

**4. HIGH: "Walking, at least 900 mm" (specification 115; run 25's 79) rests on a figure the source gives as a permitted reduction, and nothing beside the answer says so.**
- The only figure stating it is 988 (REF-01120), read from Abb. 1.
- The text of the same annex (`efd0b35345a96a8b-full-text.txt`, lines 996 to 1005) asks 1.00 m for escape routes for people using a walking aid or wheelchair. It allows that to be locally "auf nicht weniger als 0,90 m reduziert werden", for doors only up to 20 persons.
- Extraction 988's setting is only "clear opening of a hinged door on an escape route". The 20-person limit is missing, and so is any `condition_on`.
- The session conditioned Norway's 1.16 m (6008) because its width is set by numbers of people and escape. It left 988 unconditioned.
- No question stands beside the walking answer, though the MOB question sends the reader there: "for them see the figure under walking".
- This is also the clearest Part B fault: the figure has governed since run 25 and still governs today.

**5. MEDIUM: door width and threshold were judged by opposite standards, so 900 mm is shown for every door though it is a toilet-door figure.**
- Twelve wider figures were set aside because they are for "a door of a particular kind". The 900 mm (7509) is itself for one kind, "door of a toilet in a building for the public or a workplace", and carries no condition.
- For thresholds, a home's entrance door and any British doorway were ruled the same case because "the wheel and the foot that must cross are the same". The same wheelchair crosses an entrance door.
- The English 1000 mm (175) is not only about crowds. Approved Document M 2.11 (`0e5d4dee25b341f4-full-text.txt`) says entrance doors should "allow unrestricted passage for a variety of users, including wheelchair users, people carrying luggage, people with assistance dogs". The setting of 8424 and the question omit this.
- A person designing a public entrance reads 900 mm as the headline. The rules held for that door say 950, 1000 or 1200.
- The question does list the wider figures, which softens this. I do not claim that any of the twelve is the same element as a toilet door.

**6. MEDIUM: gate q24w leaves out the only result for the people it is about.**
- It says no study tests thresholds for a person who walks with difficulty, and "the one test, in Denmark, used 25 mm".
- Extraction 3101's note, same test: "Of ten people, as observed: 10 no problem. As they said: 10 no problem."
- The page prints that row with no outcome.
- The reason written on the d450 and A-STABLE links (`a3.py` and `a6.py`, WALK) cites only that "some held on to the door frame". A favourable result is hidden and an unfavourable one is quoted.

**7. MEDIUM: the harm in 4180 is not marked as a harm.**
- `harm_finding` is 0 on 4180 and there is no `insufficient` edge. The matching door-width row 4153 has `harm_finding` 1.
- The step "look for a recorded finding" therefore had nothing flagged to find, and finding 1 followed.

**8. LOW: the reason given for leaving the Danish 1:25 (4800) held does not stand; the outcome does.**
- The brief gives "its setting is a public street". The same live cell (119) is governed by street and outdoor figures: 101 and 7502 ("public street or square in Madrid"), and 1847 to 1849 ("a sloped way outdoors").
- The recorded exclusion is different: REF-01072 "is not in the governing set".
- Not judging it is defensible for another reason. The handbook's own most value is 1:20, and the MOB question names the 1:25.

**9. LOW: two ramp cells say "an open question stands against it" and show none.**
- Page 3, A-REACH (120) and A-EFFORT (121), show "Provisional: an open question stands against it" and go straight to "Who says so".
- The open gates on parameter 3 are keyed to MOB (2) and to MOB plus d465 (9), so these readers cannot learn what the question is.

**10. LOW: the link reason WHEEL overstates the Danish result.**
- It says "people could not push over one of 2.5 cm". Extractions 3099 and 3100 record that 3 of 10 wheelchair users and 1 of 10 rollator users could not cross.
- The sentence stands on 21 live links: `select count(*) from extraction_lens_links where retired_at is null and basis_reason like '%could not push over%'`

**11. LOW: condition row 8427 (Brussels) is still `preliminary`.**
- `verify.py` tried to mark it and was refused (`refusals.jsonl`). It conditions 267, which hides 950 mm from the note. The other nine door conditions are verified.

**What held**
- 6883 to 1808 (turning space). Both are the turning space in a non-home toilet for the same groups, and a circle of 1800 fits a square of 1800. No finding held says a larger space is worse. Extraction 6884 says 1800 is too small for some, and the question says so.
- 6307 to 1808: same element, same measurement, same groups.
- 2379 and 6214 to 5421: harmless, since neither states the answer.
- The direction of parameter 5, against REF-00468 PDF p. 65: "would have to be increased to 2500 mm ... to accommodate our entire study sample".
- 712 and 713 as findings. The study derives its 1.85 by 1.85 m from them (`df8c04fbf53ffc69-full-text.txt`, lines 2581 to 2592). Question q5s describes that correctly.
- 1584, 1593 and 1595 as "at least": sound.
- "whose members use wheelchairs": the booklet says "medlemmer ... som bruker manuelle og elektriske rullestoler".
- q5's 2100, 2500 and 1525 mm match 4084, 4083 and 4082.
- "No source held finds that a wider opening is harder to pass": the 1041 mm door "did not increase the difficulty". REF-00468 only speculates that wider ones "could pose some problems".
- The two hand-emptied marks (119, 121): I read the log entry and its stated reason only.

**Part B, the rest**
- [NULL: governing lists of run 25's last eleven answers (79 to 89), and the 25 live answers compared with them. No governing figure except 988 is misfiled today.]
- 4552 (a train ramp) wrongly governed run 25's 86, 88 and 89. Run 26 retired it and it is gone from 119, 121 and 122.
- I sampled about 28 figures of these parameters that are missing from the live lists or oddly placed. The 12 missing ones whose record I opened were all retired, with reasons.
- In run 26, 24 was retired as a duplicate of 8188. 8188 carries more groups, so nothing was lost.
- Not checked: each exclusion reason one by one, and the 11 untouched rows of run 26's relations and population grades against their sources.

```json adversarial-findings
[
  {"lens": "L6-contrary", "subject_table": "determination_gates", "subject_key": "q24 (parameter 24, MOB/d465/A-REACH)", "claim_attacked": "No study held tries thresholds lower than 25 mm", "method": "listed every extraction of parameter 24 and read REF-00468 section 3.3.16 in the saved text: 4180 has 6 mm, against 3 mm and none; 7410 has planks of 11 and 16 mm", "artefact": "scratchpad/session_2026-12-26-value-session-2/work/a5.py", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L2-fidelity", "subject_table": "extraction_relations", "subject_key": "1085", "claim_attacked": "2758 (5 mm) and 5421 (15 mm) are the same case", "method": "read clause 2.2(a) to (d) of REF-01178: its limit for the unavoidable weatherproofing case, which is the RNIB case, is 15 mm (extraction 2760), and the judged reason does not mention it", "artefact": "scratchpad/session_2026-12-26-value-session-2/work/read_A_out.json", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L2-fidelity", "subject_table": "determination_gates", "subject_key": "q24 and q24w (parameter 24)", "claim_attacked": "The 5 mm is what the Australian rule still allows at the entrance door of a home", "method": "compared with REF-01178 clause 2.2(c) and (d)(i), which still allow a ramped threshold and a 15 mm lip at that door", "artefact": "scratchpad/session_2026-12-26-value-session-2/work/a5.py", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L2-fidelity", "subject_table": "specifications", "subject_key": "115", "claim_attacked": "at least 900 mm is the door width for people who walk with difficulty (extraction 988, unconditioned)", "method": "read ASR V3a.2 annex A2.3 (2): 1.00 m is required and 0.90 m is a local reduction for doors up to 20 persons; the row's setting omits this and no question stands beside the answer", "artefact": "scripts/migrations/data_20261226140812_2026-12-26-value-session-2.sql", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L7-recognition", "subject_table": "specifications", "subject_key": "112", "claim_attacked": "900 mm stands as the general door width while the twelve wider figures are special cases", "method": "compared the standard used for the door conditions with that of relation 1085, and read Approved Document M 2.11 on why entrance doors are wider; 7509 is itself a toilet door and unconditioned", "artefact": "scratchpad/session_2026-12-26-value-session-2/work/a1.py", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L6-contrary", "subject_table": "determination_gates", "subject_key": "q24w (parameter 24, d450/A-STABLE)", "claim_attacked": "the one Danish test is fairly told to people who walk with difficulty", "method": "read the note of extraction 3101: ten of ten had no problem at 25 mm, which neither the question nor the page says", "artefact": "scratchpad/session_2026-12-26-value-session-2/work/a5.py", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S1-harm-reached-row", "subject_table": "source_value_extractions", "subject_key": "4180", "claim_attacked": "recorded worse results at low thresholds are flagged and reached the judgment", "method": "read harm_finding and relations: 0 and no insufficient edge on 4180, while the matching door row 4153 has harm_finding 1", "artefact": null, "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "4800", "claim_attacked": "1:25 was left held because its setting is a public street", "method": "listed the governing figures of specification 119: 101 and 7502 are public streets and 1847 to 1849 are outdoors", "artefact": null, "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "specifications", "subject_key": "120", "claim_attacked": "the page tells the reader which open question holds the ramp answer provisional", "method": "rendered page 3: A-REACH and A-EFFORT say an open question stands and print none; the open gates are keyed to MOB and d465 only", "artefact": "scratchpad/session_2026-12-26-value-session-2/work/render_page.py", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "extraction_lens_links", "subject_key": "links with the WHEEL reason written by a3.py and a6.py", "claim_attacked": "in the Danish kitchen test people could not push over a threshold of 2.5 cm", "method": "compared with extractions 3099 and 3100: 3 of 10 and 1 of 10 could not cross", "artefact": "scratchpad/session_2026-12-26-value-session-2/work/a3.py", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S4-sequence", "subject_table": "source_value_extractions", "subject_key": "8427", "claim_attacked": "every condition that sets a wider door aside was verified before the answers were computed", "method": "read extraction_status of 8420 to 8430: 8427 is preliminary and the attempt to verify it is in refusals.jsonl", "artefact": "scratchpad/session_2026-12-26-value-session-2/refusals.jsonl", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "extraction_relations", "subject_key": "1083", "claim_attacked": "the Irish 1800 mm square and the Norwegian 1600 mm circle are the same case", "method": "compared element, setting, measurement and groups, and looked through all rows of parameter 5 for worse results at a larger space; none", "artefact": "scratchpad/session_2026-12-26-value-session-2/work/read_A_out.json", "verdict": "SURVIVED"},
  {"lens": "L6-contrary", "subject_table": "base_parameters", "subject_key": "5", "claim_attacked": "REF-00468 states that a larger turning space serves more people and nothing held says the opposite", "method": "read the quoted passages and all held rows of parameter 5 for a contrary finding", "artefact": "scratchpad/session_2026-12-26-value-session-2/work/read_A_out.json", "verdict": "SURVIVED"},
  {"lens": "L1-existence", "subject_table": "source_value_extractions", "subject_key": "7509", "claim_attacked": "the figures and sources named in the session's questions exist and resolve", "method": "resolved the figures of the questions on parameters 9 and 5 to live rows, and the booklet's words on its members' wheelchairs in the saved text", "artefact": "scripts/migrations/data_20261226140812_2026-12-26-value-session-2.sql", "verdict": "SURVIVED"},
  {"lens": "S3-containment", "subject_table": "source_value_extractions", "subject_key": "4552", "claim_attacked": "run 26's repair of the train ramp changed only the ramp answers and lost no figure", "method": "compared the governing lists of run 25's 86 to 89 with live 119 to 122: only 4552 dropped; retired row 24 is covered by 8188, which carries more groups", "artefact": "scratchpad/session_2026-12-26-research-run-26-deaf-and-mobility/work/qc_apply.py", "verdict": "SURVIVED"},
  {"lens": "L3-independence", "subject_table": null, "subject_key": null, "claim_attacked": "no dataset is counted twice in the live answers", "method": "Not tested as such: each judged answer is stated by one source, and I did not trace whether the governing sources of the ramp cells share a dataset.", "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "L4-tier", "subject_table": null, "subject_key": null, "claim_attacked": "the sources behind the live answers carry the right tier", "method": "I read only the marks the page shows for 1800 mm and 5 mm (rules only) and did not re-derive any source's tier.", "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "L5-population", "subject_table": "evidence_population_match", "subject_key": "session_2026-12-26-resea-REF-01223-MOB", "claim_attacked": "the RNIB handbook is graded honestly for people with mobility needs", "method": "read the grade: PROXY for MOB, which fits a handbook on sight loss; the page also marks the answer as resting on rules only", "artefact": "scripts/migrations/data_20261226140812_2026-12-26-value-session-2.sql", "verdict": "SURVIVED"},
  {"lens": "L8-query-shape", "subject_table": null, "subject_key": null, "claim_attacked": "zero-yield searches were real absences", "method": "This session made no literature search, only held evidence was taken to answers, so there is no search yield to test.", "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": null, "subject_key": null, "claim_attacked": "recorded mismatch notes are true against the payload", "method": "The session's migration writes no population match, and I did not reach the notes of run 26's population grades.", "artefact": null, "verdict": "NOT-ATTACKED"}
]
```
