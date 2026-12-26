# Adversarial pass on research run 30 (HEAD 5f00ca61, branch claude/research-run-20261226-1759)

Read-only throughout; no project file was changed. Temporary output is in `/tmp/critic30/`.

Fourteen claims broke (none CRITICAL or HIGH; six MEDIUM, eight LOW), one question is for the owner, and seven attacks held. Several things in the brief were not reached; they are listed at the end and are not clean.

## Findings, worst first

### 1. MEDIUM — the population notes on REF-01260 misstate what the organiser's list says about the second author (S2)
- **Artefact:** `evidence_population_match` rows `session_2026-12-26-resea-REF-01260-BLIND`, `-DEAFBLIND`, `-DEAF`; `evidence_sources.co1_provenance` of REF-01260.
- **Claims:**
  - BLIND: "The organiser's list has members under visual disabilities; neither author is said to be blind".
  - DEAFBLIND: "whether a deafblind person was a member is not told on the pages read".
  - DEAF: "One of the two authors is a deaf woman … by the organiser's list".
- **Failure:** the members list files Tatjana Binggeli under the category **"Disabilità visive"**; her own statement beside it reads "Ich bin eine gehörlose Frau". Payload words: `Tatjana Binggeli AG Disabilità visive SP Ich bin eine gehörlose Frau, jahrelang politisch engagiert…`.
  - No cell records that the list's category and her own words disagree.
  - The BLIND note leaves out that one author stands under visual disabilities.
  - The DEAFBLIND note says the pages do not tell, when the page read shows one author with a visual category and a deaf self-description.
  - "Deaf by the organiser's list" is her own words, against the list's label.
- **Unchanged by this:** DEAF EXACT rests on her self-description and holds.
- **Command:** strip tags from `retrieval-log/session_2026-12-26-research-run-30-che-it/302342a62a08b2b2.html` (on disk, excluded via `.git/info/exclude:19`; sha256 begins 302342a62a08b2b2) and search for the surname.

### 2. MEDIUM — `echo_of = 'Norma SIA 500'` on all 42 live claim rows of REF-01261, including rows the slides themselves place under the other norm (L2)
- **Artefact:** `source_value_extractions` 9470–9509, 9555, 9556.
- **Claim:** every measure echoes SIA 500.
- **Failure:** slide 9 of the payload says SN 640 075 applies "nella progettazione di strade e marciapiedi … nelle infrastrutture di parcheggio". Rows 9470–9474 are parking bays (slides 13–14) and 9475 is "Percorsi esterni" (slide 15).
- **The run contradicts itself:** scan 287 says the slides "do not say which one each measure comes from", and GAP-1292 says the same. The column asserts what the gap says is unknown.
- **Second fault, same rows:** every `setting` opens "Switzerland; buildings open to the public, blocks of flats and workplaces, as this summary of the rules of 2020 gives it".
  - That scope is slide 11's list of SIA 500 building categories, applied to parking and outdoor ways.
  - "Rules of 2020" dates the rules by the file's creation year; `pub_year_note` says no year is printed.
- **Command:** `select echo_of,count(*) from source_value_extractions where ref_id='REF-01261' and retired_at is null group by 1`; read slides 8, 9, 13–15 in `eb125976130e84c4-full-text.txt`.

### 3. MEDIUM — a live relation hangs on a retired row and carries another sentence's quote (S3)
- **Artefact:** `extraction_relations` 1242 (from 9551); `withdrawn_reason` is NULL.
- **Failure:** 9551 was retired at 18:12 with the reason "Its relation of falling short was that of another sentence; written again with its own". The relation named as wrong was left live.
  - Its quote is "nelle situazioni di pericolo mancano possibilità di comunicazione e di chiamate d'emergenza adeguate".
  - 9551's claim is "le informazioni sono spesso esclusivamente acustiche".
- **Also:** 12 lens links are still live on the three retired rows (9510, 9551, 9557).
- **Command:** `select r.relation_id, r.withdrawn_reason from extraction_relations r join source_value_extractions x on x.extraction_id=r.from_extraction_id where x.retired_at is not null and r.created_by_session='session_2026-12-26-research-run-30-che-it'`.

### 4. MEDIUM — one blanket reason and one connection source (REF-00468) stamped on rows that source cannot carry (L2)
- **Artefact:** `extraction_lens_links` for this session with `connection_ref_id='REF-00468'`: 63 links on 21 Swiss rows and 30 links on 10 Danish rows. Reason: "It decides whether a person who uses a wheelchair gets through or can turn there".
- **Failures:**
  - 9428 is "jævn fast belægning" (even, firm surfacing). An anthropometry report says nothing of surfacing.
  - 9500 is "Apertura porta verso l'esterno" (which way a toilet door swings). That is neither getting through nor turning.
  - The Danish links use `basis_text` "brugerne ved egen hjælp" ("the users by their own means"), which names no wheelchair.
  - The Swiss links use "persone in carrozzella", slide 12's words about SIA 500, applied to slide 15's outdoor ways.
- **Precedent:** this is the fault of finding 1152 of pass 56 ("the study says nothing of kinds of lift").
- **Command:** `select connection_ref_id,basis_text,basis_reason,group_concat(distinct extraction_id) from extraction_lens_links where created_by_session=… and connection_ref_id is not null group by 1,2,3`.

### 5. MEDIUM (Part A, run 29) — the cushion repair wrote an untrue alias and an untrue rationale (L2)
- **Artefact:** `term_aliases` 3859 (hand cell, `P29/work/cushion.py`); `term_adjudications` 1792.
- **Claim:** "verzorgingskussens" is a SYNONYM of TERM-597, defined as "a loose cushion, big and firm enough for an older child or an adult"; rationale "The same loose cushion, in the plural".
- **Failure:** observation 1758's own quote is "Gewone verzorgingskussens zijn meestal niet groot genoeg om grotere kinderen, jongeren of volwassenen te verzorgen". The plural names the ordinary cushions that are not big enough, which is the opposite of the definition.
- **Also:** adjudication 1789 (NOT-OURS, "no provision is held for it") still stands beside 1792 for the same observation. Nothing marks which one is in force except the timestamp.

### 6. MEDIUM (Part A, run 29) — the second hand-moved alias duplicates a row and claims attestation with no observation (S3)
- **Artefact:** `term_aliases` 3862 against 3866.
- **Failure:** both rows are TERM-595 / "toegangscontrole" / nl / SYNONYM. The note on 3862 admits "one occurrence, not two".
  - 3862 has `attestation='other_source'` with `observation_id` NULL.
  - Its `source_url` and `source_page='13'` were typed by hand in `cushion.py`.
- This is the same fact in two rows (rule 5), and no gate reads it.

### 7. LOW (Part A, run 28) — the repair of finding 1161 asserts a refusal that nobody tested (L8)
- **Artefact:** `evidence_sources.notes` of REF-01004; finding 1161 has disposition REPAIRED.
- **Claim:** "The Internet Archive has not been asked for a copy: the network rules of the place where the research runs refuse it (2026-12-26)."
- **Failure:** run 28 logged no archive request at all.
  - `grep -c archive.org retrieval-log/session_2026-12-26-research-run-28-reading/manifest.jsonl` gives 0, and its `commands.jsonl` has none.
  - On the same date another session got status 200 twice from `archive.org/wayback/available` (01:06 and 01:27 UTC).
  - Only `web.archive.org/web/…` fetches failed (exit 35, four times).
- The availability question, which CLAUDE.md §7 asks first, was answerable and was not put. The finding said "no Internet Archive request was made"; the repair is a sentence explaining why not, on no artefact. REPAIRED overstates it.

### 8. LOW — REF-01260 is the only Co-1 source with no `co1_source_type`, and the record does not say its Italian is a language version (L4)
- **Command:** `select co1_source_type,count(*) from evidence_sources where evidence_type='co1' group by 1` gives one NULL (REF-01260) beside nine typed rows.
- `lang_detection_method='native_title_verified'` and `notes` is NULL.
  - Only candidate 948's note says the Italian "is one of the language versions the organiser publishes".
  - The payload header is trilingual and the members' statements are in German.
- This is finding 1156 of pass 56 (a translation not recorded on the source) happening again.

### 9. LOW — payload figures with no row and no mention in the reading note (L2, standing subject 4)
- **Artefact:** scan 287's notes; GAP-1291.
- Missing from both:
  - slide 4: "50'000 persone / 1.6 milioni di persone / 80 milioni di persone";
  - slide 7: the law's thresholds, "più di 8 appartamenti" and "più di 50 posti lavorativi";
  - slide 15: the drawing's "min 120" for an outdoor way.
- Unlike scans 285 and 286, scan 287 lists nothing under "not recorded".

### 10. LOW — alias types (L2)
- 3895 "superficie libera" and 3896 "spazio libero" are SYNONYM of movement space (TERM-168). They are generic words for any free area: beside a parking bay on slide 14, a kitchen floor on slide 25. Pass 56's finding 1157 moved the Dutch equivalent (form 3772) to BROADER on exactly this ground.
- 3874 "sistemi di chiamata d'emergenza" is SYNONYM of "emergency call button". The petition asks for systems deaf and deafblind people can use to communicate with rescuers, which a button is not.
- 3873 stores the alias with its article and capital: "Gli allarmi antincendio".

### 11. LOW — a known fault left standing with no row to carry it (L2)
- `reader-faults.md` says: "A-TACTILE on rows 9525 to 9528 and 9562 rests on a heading that names the people, not touch".
- 9527 is "chiamate d'emergenza senza barriere" and 9562 is "orientamento autonomo e una fruizione sicura". Neither is about touch.
- The links are live. The fault exists only in a scratchpad file; no gap or issue row holds it.

### 12. LOW — candidate notes say more than was read (L2)
- 955: "28 pages, not read; it holds no measure in figures". An unread file cannot be known to hold none.
- 956: the title "Thesis of SUPSI (Pezzotti Martina)" is built from the URL's file name; the fetch returned a web page.
- 954: `tier_guess` 1 on a 42-page file of which "only the first page was read".

### 13. LOW — two new term definitions add words the sources do not carry (L2)
- TERM-599: "bend of a way **or ramp**". Slide 15 says "In tutti i percorsi" under "Percorsi esterni"; no ramp.
- TERM-598: "**without steps** or other barriers". The petition says only "vie di fuga senza barriere".

### 14. LOW — searches that the run's own gap calls empty carry no pointer to it (S3)
- GAP-1293 names searches 694, 695, 698 and 700.
- All eleven rows have `absence_class` and `gap_id` NULL, while eight earlier searches in the table do carry a `gap_id`.

### For the owner (doctrinal)
- The members list was kept out of git "because it pairs names with impairments".
- The committed database does that pairing itself: `co1_provenance` and seven `study_population` cells name the two authors with their impairments.
- Rule 3 of CLAUDE.md (Co-1 co-producers stay credited) pulls the other way. Which wins, and whether the carve-out for the page then means anything, is the owner's question.

## Attacked and held
- **Co-1 warrant (L4):** the petition prints "Autrici: Sina Eggimann, Tatjana Binggeli". The organiser's page says "I 44 membri della sessione … hanno elaborato rivendicazioni politiche concrete e redatto sedici petizioni" and "44 persone con disabilità sono state elette". Both authors are on the members list.
- **Authors and titles (L1):** stored names, title, publisher and page count match the payload. REF-01261's corporate author and its contributor match slide 28.
- **Sequence (S4):** searches are stamped 18:02–18:04; sources and admissions 18:06. The petition was fetched at 18:03:00, before search 703, which names its authors. That is a follow-up search and its note is honest about it.
- **Search notes (L8):** the saved list for 694 holds only Unitas newsletters and press pages; 695 holds no entry naming deaf people, ATIDU or hearing; 698 matches its note. Caveat: 694 was screened on titles only, and none of Unitas's own magazines was opened.
- **Harm marks (S1):** the nine live "buildings as they are" rows (9544–9550, 9559, 9560) carry `harm_finding=1`.
- **No direction (L6):** no sentence recorded by this run states one. Slide 27's "pendenza eccessiva" and "sottodimensionati" name breaches of the rule, not a direction. Parameter 161's "deve essere di 1.90 m" is an exact value.
- **Part A, run 29's parameter 34 rationale (finding 1173):** each figure it cites is in rows 7402, 7403, 7470, 5362 and 7389 as stated.
- **Part A, run 29's relation 1228:** it ended as it began (two corrections, net zero); the only residue is the history appended in `notes`.
- **Rows 243, 244, 335, 336:** values and comparators match lines 24–25 and 89–92 of the Danish text; scan 285's "4 pages" is right.

## Not examined — not clean
- `[NULL: P28/work/fix6.py — read whole; nothing false found in the script text, but its link rewrites were not checked row by row in the database]`
- `answers_compared.txt`: only its tail was seen. The claim that no `same_case_as` was needed was not attacked.
- The second readers' `*_out.json` files were not opened.
- The 47 new Danish rows beyond the ones named above. In particular, whether "kan håndlister undlades" at 1:25 or less is recorded anywhere.
- Rows 9501 (45 cm) and 9502 (65 cm), read from a drawing: the image was not rendered.
- `translations`, `source_clauses`, `convergence_*`, `specification_*` rows of this run.
- Run 29's ten other `qc_apply.py` edits and 19 of its 21 hand cells.
- The glossary's definition of EXACT. MOB EXACT was not tested against it.
- Whether the echo row 9485 (25 mm threshold) is counted as an independent voice. The tail of `answers_compared.txt` shows it joining the governing set for parameter 24 MOB.

```json adversarial-findings
[
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "evidence_population_match", "subject_key": "session_2026-12-26-resea-REF-01260-BLIND, -DEAFBLIND, -DEAF",
   "claim_attacked": "neither author is said to be blind, whether a deafblind person was a member is not told, and one author is deaf by the organiser's list",
   "method": "stripped the tags from the fetched list of the 44 members and read the entry of the second author: the list files her under visual disabilities and her own words beside it say she is a deaf woman; no cell records the disagreement",
   "artefact": "retrieval-log/session_2026-12-26-research-run-30-che-it/manifest.jsonl (the list itself is on disk only, sha256 beginning 302342a62a08b2b2)", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "9470-9509, 9555, 9556 (REF-01261)",
   "claim_attacked": "every measure of the slides echoes the norm SIA 500 and applies to buildings open to the public, blocks of flats and workplaces under rules of 2020",
   "method": "read slides 8, 9, 11 and 13 to 15: slide 9 puts parking and roads under SN 640 075, and the run's own scan 287 and GAP-1292 say the slides do not tell which norm a measure comes from; 2020 is the file's year, not the rules'",
   "artefact": "retrieval-log/session_2026-12-26-research-run-30-che-it/eb125976130e84c4-full-text.txt slides 9, 11, 13-15", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S3-containment", "subject_table": "extraction_relations", "subject_key": "1242 (from 9551)",
   "claim_attacked": "the retirement of 9551 removed the relation its retirement reason calls another sentence's",
   "method": "joined this run's relations to retired extractions: relation 1242 is live on retired row 9551 with a quote that is not that row's sentence, and 12 lens links are still live on the three retired rows",
   "artefact": "scripts/migrations/data_20261226181627_2026-12-26-research-run-30-che-it.sql", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "extraction_lens_links", "subject_key": "connection_ref_id REF-00468 on 9428, 9500 and the Danish rows 9427-9451",
   "claim_attacked": "the anthropometry report carries the reason that the figure decides whether a person in a wheelchair gets through or can turn",
   "method": "grouped the context links by reason and connection source and read the rows: 9428 is surfacing, 9500 is the side a door opens to, and the Danish basis text names no wheelchair",
   "artefact": "scripts/migrations/data_20261226181627_2026-12-26-research-run-30-che-it.sql", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "term_aliases", "subject_key": "3859 (adjudication 1792, run 29)",
   "claim_attacked": "verzorgingskussens is a synonym of the cushion big enough for an adult, the same cushion in the plural",
   "method": "read observation 1758's own quote, where the plural names the ordinary cushions that are mostly not big enough; adjudication 1789 NOT-OURS still stands beside 1792",
   "artefact": "scripts/migrations/data_20261226174113_2026-12-26-research-run-29-circulation-and-stairs-bel-nl.sql", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S3-containment", "subject_table": "term_aliases", "subject_key": "3862 against 3866 (run 29)",
   "claim_attacked": "the hand move of form 3862 left one true row per occurrence",
   "method": "read both rows: same term, alias, language and type; 3862 claims attestation other_source with no observation and a hand-typed page, and its note admits it repeats 3866",
   "artefact": "scratchpad/session_2026-12-26-research-run-29-circulation-and-stairs-bel-nl/spot-repairs.jsonl", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L8-query-shape", "subject_table": "evidence_sources", "subject_key": "REF-01004 (finding 1161 of pass 56)",
   "claim_attacked": "the Internet Archive could not be asked because the network rules refuse it, and finding 1161 is repaired",
   "method": "searched run 28's manifest and command log for any archive request (none) and the other manifests of the same date: the availability address answered 200 twice, only snapshot fetches failed",
   "artefact": "retrieval-log/session_2026-12-26-research-run-28-reading/manifest.jsonl", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01260",
   "claim_attacked": "the Co-1 record of the petition is complete",
   "method": "counted co1_source_type over all Co-1 sources: this is the only one left empty; the source row also does not say that the Italian is a language version, which only the candidate note says",
   "artefact": "scripts/migrations/data_20261226181627_2026-12-26-research-run-30-che-it.sql", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "source_scans", "subject_key": "287 (REF-01261)",
   "claim_attacked": "the reading note and GAP-1291 account for every figure of the slides that has no row",
   "method": "sampled the payload for figures without a row: slide 4's three counts of people, slide 7's thresholds of 8 flats and 50 workplaces, and the 120 of slide 15's drawing stand in no row, note or gap",
   "artefact": "retrieval-log/session_2026-12-26-research-run-30-che-it/eb125976130e84c4-full-text.txt slides 4, 7, 15", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "term_aliases", "subject_key": "3895, 3896, 3874, 3873",
   "claim_attacked": "the alias types of the new Italian words are right",
   "method": "read each alias against its term and the slide or petition line: two generic words for free area and one for call systems are filed as synonyms, where pass 56 moved the Dutch equivalent to BROADER",
   "artefact": "retrieval-log/session_2026-12-26-research-run-30-che-it/eb125976130e84c4-full-text.txt slides 14, 25", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "extraction_lens_links", "subject_key": "A-TACTILE on 9525-9528, 9562",
   "claim_attacked": "every fault of the readings was applied",
   "method": "read reader-faults.md, which itself says these links rest on a heading that names the people and not touch, and found the links live with no gap or issue row",
   "artefact": "scratchpad/session_2026-12-26-research-run-30-che-it/reader-faults.md", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "search_candidates", "subject_key": "955, 956, 954",
   "claim_attacked": "the candidate notes say only what was read",
   "method": "read the notes: 955 is called not read and yet said to hold no measure, 956's title is built from the address of a fetch that returned a web page, 954 guesses tier 1 from one page of 42",
   "artefact": "retrieval-log/session_2026-12-26-research-run-30-che-it/manifest.jsonl", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "terms", "subject_key": "TERM-598, TERM-599",
   "claim_attacked": "the definitions of the two new terms say what the sources say",
   "method": "compared each definition with its source line: 'or ramp' and 'without steps' are the recorder's words",
   "artefact": "retrieval-log/session_2026-12-26-research-run-30-che-it/ce3cb098983da4fb-full-text.txt page 3; and the slides text, slide 15", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S3-containment", "subject_table": "search_executions", "subject_key": "694, 695, 698, 700",
   "claim_attacked": "the searches that found nothing of the organisations sought are tied to the gap that says so",
   "method": "read absence_class and gap_id on the eleven rows: all empty, though GAP-1293 names these searches and eight earlier searches carry a gap_id",
   "artefact": "scripts/migrations/data_20261226181627_2026-12-26-research-run-30-che-it.sql", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L7-recognition", "subject_table": "evidence_sources", "subject_key": "REF-01260 co1_provenance and seven study_population cells",
   "claim_attacked": "naming the two authors with their impairments in the committed database is right while the list page is kept out of git for pairing names with impairments",
   "method": "compared the reason given for excluding the page with the cells written; whether credit to Co-1 authors or the privacy carve-out governs is a question of doctrine",
   "artefact": null, "verdict": "WITHHELD-FOR-OWNER"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01260",
   "claim_attacked": "Co-1 is warranted: the petition was written by elected disabled members",
   "method": "read the author line of the petition, the organiser's sentence that the 44 members drew up the demands and wrote the sixteen petitions, and both authors' entries on the members list",
   "artefact": "retrieval-log/session_2026-12-26-research-run-30-che-it/f8536cc2bf5f7761.html and the petition text, page 1", "verdict": "SURVIVED"},
  {"lens": "L1-existence", "subject_table": "evidence_source_authors", "subject_key": "671-674",
   "claim_attacked": "authors, titles, publisher and page counts of REF-01260 and REF-01261 are the payload's",
   "method": "compared the stored fields with page 1 of the petition and slides 1 and 28",
   "artefact": "retrieval-log/session_2026-12-26-research-run-30-che-it/ce3cb098983da4fb.pdf page 1; slides text, slides 1 and 28", "verdict": "SURVIVED"},
  {"lens": "S4-sequence", "subject_table": "search_executions", "subject_key": "693-703",
   "claim_attacked": "all eleven searches were recorded before the first admission",
   "method": "compared created_at of searches (18:02 to 18:04), sources and admissions (18:06) and the manifest's fetch times",
   "artefact": "retrieval-log/session_2026-12-26-research-run-30-che-it/manifest.jsonl", "verdict": "SURVIVED"},
  {"lens": "L8-query-shape", "subject_table": "search_executions", "subject_key": "694, 695, 698",
   "claim_attacked": "the notes say only what the saved lists show, and the record says that nothing of the organisations sought was found",
   "method": "searched the three saved lists for the organisations' names and subjects; the notes and GAP-1293 match, though 694 was screened on titles only and no Unitas magazine was opened",
   "artefact": "retrieval-log/session_2026-12-26-research-run-30-che-it/5d0bb0bf40e6b3de.json and 5c4e49c47b722008.json, 06876dfabf737274.json", "verdict": "SURVIVED"},
  {"lens": "S1-harm-reached-row", "subject_table": "source_value_extractions", "subject_key": "9544-9550, 9559, 9560",
   "claim_attacked": "what the petition says shuts disabled people out or raises their risk is marked on its rows",
   "method": "read the grounds on page 4 of the petition against harm_finding on the rows",
   "artefact": "retrieval-log/session_2026-12-26-research-run-30-che-it/ce3cb098983da4fb-full-text.txt page 4", "verdict": "SURVIVED"},
  {"lens": "L6-contrary", "subject_table": "base_parameters", "subject_key": "161, 35 and the other quantities left without a direction",
   "claim_attacked": "no sentence recorded by this run states a direction",
   "method": "read the slides and petition for comparative wording: slide 27 names breaches of the rule, slide 15 gives an exact value",
   "artefact": "retrieval-log/session_2026-12-26-research-run-30-che-it/eb125976130e84c4-full-text.txt slides 15, 27", "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "base_parameters", "subject_key": "34 (finding 1173 of pass 57)",
   "claim_attacked": "run 29's rewritten reason for the direction of cross slope cites figures the held rows carry",
   "method": "read rows 7402, 7403, 7470, 5362 and 7389 against each figure in the rationale",
   "artefact": "scripts/migrations/data_20261226173425_2026-12-26-research-run-29-circulation-and-stairs-bel-nl.sql", "verdict": "SURVIVED"},
  {"lens": "L5-population", "subject_table": "evidence_population_match", "subject_key": "REF-01260 DEAF, MOB",
   "claim_attacked": "EXACT is fair for DEAF and MOB and PARTIAL for the others",
   "method": "The authors' own entries on the list were read and support both groups, but the glossary's definition of EXACT was not read, so the grade itself was not tested against its rule.",
   "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "L3-independence", "subject_table": "specification_extraction_links", "subject_key": "parameter 24, row 9485",
   "claim_attacked": "the slides' restatement of SIA 500 is not counted as a second voice beside the norm",
   "method": "Time ran out before the governing sets in answers_compared.txt could be traced; row 9485 is seen joining the governing claims for threshold height and this was not followed.",
   "artefact": null, "verdict": "NOT-ATTACKED"}
]
```

Paths: `/home/user/guidebook/scratchpad/session_2026-12-26-research-run-30-che-it/` (brief, `reader-faults.md`, `work/answers_compared.txt`), `/home/user/guidebook/retrieval-log/session_2026-12-26-research-run-30-che-it/`, `/home/user/guidebook/scratchpad/session_2026-12-26-research-run-29-circulation-and-stairs-bel-nl/work/cushion.py`, `/home/user/guidebook/scratchpad/session_2026-12-26-research-run-28-reading/work/qc_apply.py`, `/home/user/guidebook/data/guidebook.db`.
