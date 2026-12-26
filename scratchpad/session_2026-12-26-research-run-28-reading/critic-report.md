# Critic of research run 28 (HEAD ba17dc0d): report

Database `/home/user/guidebook/data/guidebook.db` opened read-only; nothing was written. Order followed: A, then B. Time ran out in B; what was not reached is listed at the end and in the closing block.

## Findings, worst first

**1. MEDIUM (part A, finding 1132): the repair missed at least one row, and it left 144 links with no source at all.**
- Claim (`qc-report.md`, row 1132): the American wheelchair study "stays where it measured something".
- Row 8431 (REF-00995) still carries links 28648 to 28650 with `connection_ref_id` REF-00468 and the reason "It decides whether a wheelchair can pass, stand, turn or come close".
- Row 8431 is the sentence "Vooral bij gebrek aan sanctionering en controle bleef deze wet tot op heden in hoge mate dode letter", on the Belgian law of 1975 being unenforced. A study of wheelchair sizes cannot connect anyone to that.
- Rows 8479 (lift type under EN 81-70) and 8710 (a vertical door handle "zodat hij door alle bewoners kan worden gebruikt") keep the same study; I did not test them against its text.
- The 46 repaired figures (45 off REF-00468, one off REF-01161) now hold 144 live context links, none with a connection source. By `.claude/skills/run-pipeline/SKILL.md` ("without one the link is **thin**") these are thin links whose reasons are the adjudicator's own sentences, for example "A wheel that runs over the open edge tips the wheelchair".
- `qc-report.md` reports this as a correction and never says the links became thin.
- Command: `select count(*), count(distinct extraction_id), count(connection_ref_id) from extraction_lens_links where retired_at is null and basis='context' and extraction_id in (<the 46 keys of WHY in work/qc_apply.py>)` returns 144, 46, 0.

**2. MEDIUM (part B, direction of quantity 48): the guide states the direction, but the same guide says the opposite for blind people at large widths, and the rationale claims them.**
- Stored rationale: "...says the same for people who walk with an aid and people who do not see: more room serves more people."
- Supported: printed page 13, "De afmetingen van de vrije doorgang en de manoeuvreerruimten moeten worden verhoogd wegens de plaats die wordt ingenomen door de rolstoel"; the same need is listed for blind and partially sighted people (full-text lines 1137 and 1211).
- Contrary, printed page 123 (full-text lines 7733 to 7738): guide tiles are needed "Wanneer een situatie tot een volledige desoriëntatie leidt (uitgestrekte oppervlakken, moeilijk te vinden onthaalloket,…)" and are not needed "In gangen of ruimten van minder dan 500 cm breed".
- Row 9032 holds the 500 cm sentence with `parameter_id` NULL, so nothing ties it to quantity 48 as a limit for BLIND.
- "More room serves more people" is the recorder's generalisation; the guide does not say it.
- Direction of quantity 96 holds: line 3286, "Rolstoelgebruikers hebben een bredere of langere parkeerplaats dan normaal nodig". It is stated for wheelchair users only, and as "wider or longer".

**3. MEDIUM (part B, bibliography and tier): the record names none of the five associations, and three of the five are not disability organisations by the project's own earlier reading.**
- Colophon, printed page 46: "tot stand gekomen op initiatief van het CAWaB en met de medewerking van de volgende partners : ANLH, AMT Concept, Atingo, ASPH en Plain-Pied."
- Stored: one `evidence_source_authors` row (657, corporate "CAWaB"); `evidence_sources.notes`, `author_display` and `publisher_note` are NULL.
- Every `evidence_population_match` row says "Five of the 19 associations ... whose members represent the different kinds of disability". The foreword's words are "19 verenigingen die min of meer nauw betrokken zijn bij vragen rond toegankelijkheid ... en die de verschillende types van handicap vertegenwoordigen". The qualifier "more or less closely involved in accessibility questions" was dropped.
- Run 27's critic and adjudicator read Atingo and Plain-pied, from REF-01252's foreword, as "verenigingen die gespecialiseerd zijn in toegankelijkheid", not organisations of disabled people. AMT Concept is of the same kind by its name; ANLH and ASPH are disability associations.
- Tier 2 `standard_eb` fits `governance/glossary.md` line 663 only if the issuer is a disability organisation. Whether a collective of this mix counts is a doctrinal question: withheld for the owner.
- PROXY for every group is consistent with the payload: no test and no consultation is described.

**4. MEDIUM (part B): the Dutch text is itself a translation, and the record does not say so.**
- Colophon: "Nederlandse vertaling : Crossword sprl", with two named translators.
- Stored: `lang_detected` NL, `original_title` NULL; the note on the reading (`source_scans` 278) says nothing of it.
- Every figure's "original" kept beside its English is therefore a commercial translation of a French original that was not fetched.
- The self-contradictions the scan note lists (rail "110 to 1130 cm", "250 cm²", "groups of five") may be translation or typesetting slips rather than the collective's words. Nothing held can tell which.

**5. LOW (part B, alias types): three aliases name the wrong term or are too wide.**
- 3811 "strapontijnen", SYNONYM of "spring-activated seats", defined "Whether the seat of a toilet is raised by a spring". Source, line 6749: "Vouwbare stoeltjes met veren (strapontijnen) kunnen gevaarlijk zijn", in a list of chairs under AFGERADEN. These are tip-up chairs, not toilet seats.
- 3772 "vrije ruimte", SYNONYM of "free height under a bed or bath for a hoist". The phrase occurs 54 times in the guide (`grep -c -i "vrije ruimte"`), mostly for knee space and floor space ("Vrije ruimte onder het werkblad", "vrije ruimte van minimum 50 cm aan de zijde van de").
- 3779 "evacuatieroute", BROADER than "withdrawal space and exit legibility" ("Somewhere to withdraw to that is not necessarily a room, plus a legible visible route out of it"). The guide's word is the fire escape route (lines 1664 to 1666), a different thing, not a wider one.
- 3804 "brandweerliften", SYNONYM of "evacuation lift": a firefighters' lift is one kind. The guide puts the word in quotation marks itself (line 5177).

**6. LOW (part A, REF-00995): the reason logged for the hand change of the title is false in one clause.**
- `spot-repairs.jsonl` line 3: "one of its words (betreffende) is not the page's (inzake)".
- The saved page `d1c5bac99a304245.html` has both. Its heading reads "...verordening inzake toegankelijkheid"; its own amending article (offset 169526) cites "het besluit van de Vlaamse Regering van 5 juni 2009 tot vaststelling van een gewestelijke stedenbouwkundige verordening betreffende toegankelijkheid".
- The new title matches the page heading and `<title>` exactly, so the stored value holds. The date "van 5 juni 2009" was dropped from the title and survives only as `pub_year` 2009 and the page's "Datum 05/06/2009".

**7. LOW (part B, REF-01004 as paywalled): supported by two indexes, but no archive route was tried.**
- Manifest: Sage answered 403 (5154 bytes); OpenAlex gives `oa_status` "closed" and `any_repository_has_fulltext` false; Semantic Scholar gives "CLOSED".
- `CLAUDE.md` §7 says a publisher 403 "is not terminal — try the Internet Archive"; the manifest has no archive request.
- The row also reads `data_capture_status` "captured" beside `processing_blocked_reason` "paywalled". I did not trace who set the former.

**8. LOW (the brief): "the eight `condition_on`" is fourteen.**
- `select count(*) from extraction_relations where created_by_session='session_2026-12-26-research-run-28-reading' and relation='condition_on'` returns 14 (relations 1163 to 1176).
- Six of them hang three slopes twice (8852/8854/8856 and 9169/9171/9173) on the same row 9165; I did not check whether the second set duplicates the first.

## What held

- **Open questions 22 and 23 (thresholds).**
  - Pushing 44 against 6 percent and pulling 18 against 11 percent are doors 3 and 2 of REF-00468 (lines 4186 to 4189). Door 2 is the one with no closer and no threshold.
  - The confound sentence matches: "door 3 had a 6 mm (1/4 in.) threshold, and was the narrowest".
  - Both questions carry the bevel clause, and their predecessors 18, 19 and 21 are resolved with reasons.
  - I did not re-open the American rule for the 6.4 mm figure.
- **Setting of 988.** It matches ASR V3a.2 A2.3 (2), lines 996 to 1006 of the saved German text: 1.00 m without meeting; reduction to 0.90 m "bis 5 Personen für Einbauten, Einrichtungen oder Türen" and "bis 20 Personen für Türen"; 1.50 m where people meet.
- **Third migration.** 14 updates: the pass closed and 13 dispositions; nothing else moved.
- **Answers account for every figure.** 25 live answers; none lacks a live figure of its quantity.
- **Contrast held in words.** The same treatment was already given to REF-01139's "70%" rows (settings: "(B1 - B2) x 100 / B1, not a difference of reflectance points"). The live 70 points comes from REF-01223 row 5467. The guide's sentence on printed page 130 is quoted exactly in row 9233. A consistent rule, not a figure bent.
- **No new `same_case_as`.** Of the guide's numeric figures on quantities 3, 5, 9 and 24, only 8810 (95 cm) is more accommodating than an answer, and it carries relation 1163.
- [NULL: `D/spot-repairs.jsonl` — no such file exists in the run 28 folder; no hand change is logged]
- [NULL: title "Ontwerpgids voor toegankelijke gebouwen", edition "2017 editie", year 2017 against the cover and colophon — examined, nothing found]

## Not reached

- Part A: `fix5.py`'s other four changes, `answers_compared_2.txt` beyond reading it, and the second migration as SQL (counted by table only).
- Part B: the `*_out.json` second-reader files, `term_adjudications`, the 85 `insufficient` relations, the context-link reasons for REF-00468, REF-01161 and REF-00530 on this run's rows, R1, the addition to GAP-1248 beyond its first 500 characters, the 518 translations, any page image.

```json adversarial-findings
[
  {"lens": "S3-containment", "subject_table": "extraction_lens_links", "subject_key": "28648, 28649, 28650 (extraction 8431); the 144 live context links of the 46 figures in work/qc_apply.py", "claim_attacked": "finding 1132 was repaired: the American wheelchair study stays only where it measured something", "method": "listed the run 27 links that still name REF-00468 and read their rows: row 8431, on the law of 1975 being unenforced, keeps the study and the sentence about a wheelchair passing; counted the re-made links of the 46 repaired figures: 144 live, none with a connection source, which the report does not call thin", "artefact": "scratchpad/session_2026-12-26-research-run-27-bel-nl/work/qc_apply.py", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L6-contrary", "subject_table": "base_parameters", "subject_key": "48", "claim_attacked": "the guide states that more movement space is better, also for people who do not see, and nothing held says the opposite for a group", "method": "read printed pages 13 and 123 of the saved text: the increase is stated for wheelchair users and listed for blind people, but page 123 says vast surfaces lead to complete disorientation and sets 500 cm as the width below which guide tiles are not needed; row 9032 holds that sentence with no quantity", "artefact": "retrieval-log/session_2026-12-26-research-run-28-reading/4d6b11cb3f952fa1-full-text.txt lines 853, 1137, 1211, 7733-7738", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L7-recognition", "subject_table": "evidence_source_authors", "subject_key": "REF-01254 (row 657)", "claim_attacked": "the record credits the five associations that made the guide and describes the collective in its own words", "method": "compared the colophon on printed page 46 and the foreword with the author row, the source row and the twelve population rows: the five partners are in no author or note cell, and the foreword's qualifier 'min of meer nauw betrokken bij vragen rond toegankelijkheid' is dropped from the description of the 19", "artefact": "retrieval-log/session_2026-12-26-research-run-28-reading/4d6b11cb3f952fa1-full-text.txt lines 483-485, 2522-2525", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01254", "claim_attacked": "tier 2, standard_eb, as guidance of a disability organisation under OD-175 and OD-176", "method": "Three of the five named partners are accessibility associations by the reading run 27 gave two of them for REF-01252, and two are disability associations; whether a collective of that mix is a disability organisation within glossary line 663 and the rulings of 2026-12-24 is the owner's to say.", "artefact": null, "verdict": "WITHHELD-FOR-OWNER"},
  {"lens": "L2-fidelity", "subject_table": "evidence_sources", "subject_key": "REF-01254", "claim_attacked": "the Dutch text stored beside each English rendering is the source's original", "method": "read the colophon: the Dutch is a translation by a named agency; lang_detected is NL, original_title is NULL and the note on the reading (source_scans 278) does not say it, though it lists slips that may be the translation's", "artefact": "retrieval-log/session_2026-12-26-research-run-28-reading/4d6b11cb3f952fa1-full-text.txt lines 2528-2529", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "term_aliases", "subject_key": "3811, 3772, 3779, 3804", "claim_attacked": "alias types and target terms of this run's Dutch words are right", "method": "read each alias beside its term's definition and the guide's sentence: tip-up chairs filed as a synonym of a spring-raised toilet seat, the general phrase 'vrije ruimte' (54 occurrences) as a synonym of free height under a bed for a hoist, the fire escape route as broader than a sensory withdrawal term, firefighters' lifts as a synonym of any evacuation lift", "artefact": "retrieval-log/session_2026-12-26-research-run-28-reading/4d6b11cb3f952fa1-full-text.txt lines 6749, 859, 1664, 5177", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "evidence_population_match", "subject_key": "session_2026-12-26-resea-REF-01254-BLIND", "claim_attacked": "the mismatch note is true: associations of blind people belong to the collective but are not among the five named as makers", "method": "read the member list on printed page 5 (Ligue Braille, Les Amis des Aveugles, ONA among the 19) against the five partners of the colophon (ANLH, AMT Concept, Atingo, ASPH, Plain-Pied)", "artefact": "retrieval-log/session_2026-12-26-research-run-28-reading/4d6b11cb3f952fa1-full-text.txt lines 486-504, 2523-2525", "verdict": "SURVIVED"},
  {"lens": "L5-population", "subject_table": "evidence_population_match", "subject_key": "REF-01254, all twelve rows", "claim_attacked": "PROXY is the right grade for every group", "method": "searched the foreword and colophon for any test, user panel or consultation: the guide names the collective's expertise, examples and ISO 21542 (lines 591-593) and no person asked or measured, so no group can be graded above PROXY; the per-group notes were read, not each group's places in the text", "artefact": "retrieval-log/session_2026-12-26-research-run-28-reading/4d6b11cb3f952fa1-full-text.txt lines 590-593", "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "evidence_sources", "subject_key": "REF-00995", "claim_attacked": "the hand change of the title rests on a true reason: the word betreffende is not the page's", "method": "searched the saved page: the heading says inzake and the stored title matches it, but the page's own amending article cites the decree with betreffende, so that clause of the logged reason is false", "artefact": "scratchpad/session_2026-12-26-research-run-27-bel-nl/spot-repairs.jsonl", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L8-query-shape", "subject_table": "evidence_sources", "subject_key": "REF-01004", "claim_attacked": "the record supports paywalled", "method": "read the manifest and both index payloads: the publisher answered 403 and both indexes say closed, but no Internet Archive request was made, which CLAUDE.md section 7 asks for before a publisher block is taken as final", "artefact": "retrieval-log/session_2026-12-26-research-run-28-reading/manifest.jsonl", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L1-existence", "subject_table": "extraction_relations", "subject_key": "1163-1176", "claim_attacked": "this run wrote eight condition_on relations", "method": "counted the run's condition_on rows: fourteen, of which six tie two sets of three slopes to the one row 9165", "artefact": "scratchpad/session_2026-12-26-research-run-28-reading/work/critic_brief.md", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "determination_gates", "subject_key": "22, 23", "claim_attacked": "the open questions on thresholds tell the American result with both halves and its confounds", "method": "read section 3.3.16 of REF-00468: 44 against 6 percent pushing and 18 against 11 percent pulling are doors 3 and 2, door 2 having no closer and no threshold; the confound sentence is the source's; predecessors 18, 19 and 21 are resolved with reasons", "artefact": "retrieval-log/session_2026-11-06-pipeline-batch-2/e664fb2f8174f4f8-full-text.txt lines 4186-4192", "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "988", "claim_attacked": "the corrected setting states the German clause", "method": "read ASR V3a.2 A2.3 (2): 1.00 m without meeting, reduction to 0.90 m for up to 5 people at fittings, furnishings or doors and up to 20 at doors, 1.50 m where people meet; the setting says the same", "artefact": "retrieval-log/session_2026-12-23-research-run-1-deu/efd0b35345a96a8b-full-text.txt lines 996-1006", "verdict": "SURVIVED"},
  {"lens": "S4-sequence", "subject_table": "specifications", "subject_key": "all 25 live answers", "claim_attacked": "every live answer was worked out again after the guide's figures and accounts for every live figure of its quantity", "method": "for each live answer counted live figures of its quantity with no row in specification_extraction_links: none, where run 27's critic had found ten answers short", "artefact": "scratchpad/session_2026-12-26-research-run-28-reading/work/answers_compared.txt", "verdict": "SURVIVED"},
  {"lens": "L3-independence", "subject_table": "source_value_extractions", "subject_key": "9232, 9233", "claim_attacked": "holding the guide's 70 percent in words is a true reading and not a figure bent to keep the answer on contrast", "method": "read printed page 130 and the links of answer 181: REF-01139's 70 percent rows were already held in words for the same reason (a ratio, not reflectance points), and the shown 70 points comes from REF-01223 row 5467, so the guide is treated as the earlier source was", "artefact": "retrieval-log/session_2026-12-26-research-run-28-reading/4d6b11cb3f952fa1-full-text.txt PDF page 131", "verdict": "SURVIVED"},
  {"lens": "S1-harm-reached-row", "subject_table": "extraction_relations", "subject_key": "the 71 insufficient relations of run 28", "claim_attacked": "each harm or shortfall the guide states reached a row and a relation", "method": "Not reached in the time given: the relations were counted by kind (68 unnamed, 2 named, 1 inferred) and none was read against its quote.", "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "L6-contrary", "subject_table": "search_executions", "subject_key": null, "claim_attacked": "R1 was kept by run 27's searches, this run having searched nothing", "method": "Not reached in the time given: the census confirms this run wrote no search row and one admission, but run 27's searches were not read again against the rule.", "artefact": null, "verdict": "NOT-ATTACKED"}
]
```

Files read:
- /home/user/guidebook/scratchpad/session_2026-12-26-research-run-28-reading/work/critic_brief.md
- /home/user/guidebook/scratchpad/session_2026-12-26-research-run-28-reading/work/answers_compared.txt
- /home/user/guidebook/scratchpad/session_2026-12-26-research-run-28-reading/work/dirs.py
- /home/user/guidebook/scratchpad/session_2026-12-26-research-run-28-reading/reader-faults.md
- /home/user/guidebook/retrieval-log/session_2026-12-26-research-run-28-reading/4d6b11cb3f952fa1-full-text.txt
- /home/user/guidebook/retrieval-log/session_2026-12-26-research-run-28-reading/manifest.jsonl
- /home/user/guidebook/scratchpad/session_2026-12-26-research-run-27-bel-nl/critic-report.md
- /home/user/guidebook/scratchpad/session_2026-12-26-research-run-27-bel-nl/qc-report.md
- /home/user/guidebook/scratchpad/session_2026-12-26-research-run-27-bel-nl/spot-repairs.jsonl
- /home/user/guidebook/scratchpad/session_2026-12-26-research-run-27-bel-nl/work/qc_apply.py
- /home/user/guidebook/scratchpad/session_2026-12-26-research-run-27-bel-nl/work/fix5.py
- /home/user/guidebook/scripts/migrations/data_20261226152354_2026-12-26-research-run-27-bel-nl.sql
- /home/user/guidebook/retrieval-log/session_2026-12-26-research-run-27-bel-nl/d1c5bac99a304245.html
- /home/user/guidebook/retrieval-log/session_2026-11-06-pipeline-batch-2/e664fb2f8174f4f8-full-text.txt
- /home/user/guidebook/retrieval-log/session_2026-12-23-research-run-1-deu/efd0b35345a96a8b-full-text.txt

My one temporary script is /tmp/critic28/q.py.
