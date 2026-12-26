# The critic's report on research run 19, as handed back

ADVERSARIAL PASS — research run 19 (session_2026-12-26-research-run-19-reading), HEAD 18b7db62, DB read-only. No web search was made. Nothing was written. Temporary files only under /tmp/critic19.

Coverage, stated first so absence is not read as clean: all 80 live rows of REF-01235 read against the whole payload; all 151 live rows of REF-01233 read against chapter 12 and paragraph 1-2; about 30 Norwegian translations of REF-01233 read beside their originals; REF-01234 sampled only (22 numeric rows of 241, plus a mechanical verbatim check of all 414). Run 18's repairs: pass-44 dispositions read, two of four spot repairs verified against payload. NOT read: the read_*/again_*/last_out.json reports themselves, the contents of the six search result lists (only their lengths), run 18's qc-report.md, the issuer names of REF-01233 and REF-01234 against payload.

---------------------------------------------------------------
FINDINGS, worst first
---------------------------------------------------------------

1. HIGH — settings of REF-01233 say "any building in Norway" where paragraph 1-2 of the same page says otherwise; the exception is applied to some rows and not to their neighbours.
- Rows: 6007, 6008, 6009 (door widths, § 12-13 (2) a/b, setting "buildings in Norway" / "doors inside a home in Norway"); 6026 (landing, § 12-14 (1) e, "any stair in Norway"); 6030, 6032 (stair width, (1) h); 6059, 6061, 6062, 6063-6068 (ramp, "in any building in Norway"); 6075, 6076 (§ 12-18 (1), (2), "in any building in Norway").
- Source, § 1-2 (2) d: small detached homes and holiday homes with one home must meet only "§ 12-1 første ledd, § 12-5, § 12-7 første ledd og annet ledd bokstav c og d, § 12-11 første og annet ledd, § 12-13 første ledd og annet ledd bokstav d, § 12-14 første ledd bokstav a til d og femte ledd bokstav b, § 12-15 og § 12-17". So § 12-13 (2) a/b/c, § 12-14 (1) e-i, all of § 12-16 and all of § 12-18 do not bind them. § 1-2 (1) d binds farm buildings to "§ 12-16 første ledd" only, so 6061-6068 (ramp paragraphs 2-3) do not bind them either.
- The author knew: 6012 (§ 12-13 (2) e) carries "not farm buildings, holiday homes with one home, nor detached one-storey homes of up to 30 m2 (§ 1-2)", and 5958/5959 carry it too. reader-faults.md says the last reader's fault on 6629/6631 was not applied because the exception "is in the note of the reading and is not repeated in each row" — it is repeated in three rows and the rest assert "any".
- Student homes: § 1-2 (6) a, "tilstrekkelig at 20 prosent av boenhetene oppfyller kravene til tilgjengelig boenhet i § 12-7 fjerde ledd, § 12-8 første ledd, § 12-11 tredje ledd og § 12-18 tredje ledd, og ... § 12-9 første ledd". Live rows of REF-01233 whose setting contains "student": 0 of 151 (`select count(*) ... where ref_id='REF-01233' and retired_at is null and setting like '%student%'`). Rows 5967-5970, 5977, 5978, 5980-5986, 6003, 6078-6087 are the ones it cuts.
- Scan 239's note also omits farm buildings (1-2 (1)), temporary buildings ("gjelder så langt de passer", 1-2 (4), (5)) and change of use (1-2 (8), which lifts § 12-2 and § 12-9). GAP-1057 says the student rule was "not read as part of this source" while scan 239's note summarises it.

2. HIGH — GAP-423 closed CLOSED-FIXED with one of its named defects untouched, and the same defect repeated on both new code sources.
- GAP-423 description: "the version read was last amended 2026-09-11 and is on no column." Its resolution_ref speaks of contrast figures and issuers only.
- Payload of REF-01233 prints "Sist endret ... FOR-2026-09-11-1792 fra 01.10.2026". Stored: `pub_year=2017, pub_year_note=NULL, edition=NULL, code_currency_status=NULL, code_currency_notes=NULL, notes=NULL`. The version is still on no column, and GAP-1057 (the successor gap) does not carry it.
- REF-01234: payload head reads "N.S. Reg. 198/2024 (effective April 1, 2025) amended to N.S. Reg. 199/2024 (effective April 1, 2026) including N.S. Reg. 133/2025, N.S. Reg. 3/2026 and N.S. Reg. 78/2026". Stored `pub_year=2024`, every note and currency column NULL. The text read is the 2026 consolidation; only scan 240's note and GAP-1058 mention the 2027/2029 changes, neither the version read.
- Command: `select pub_year,pub_year_note,edition,code_currency_status,code_currency_notes from evidence_sources where ref_id in ('REF-01233','REF-01234')`.

3. MEDIUM — GAP-423's resolution says the contrast figures "are recorded under REF-01233"; they are recorded as words, while the same regulation's figures under REF-01083 are numbers.
- 6019 (doors 0.4), 6042 (step mark 0.8), 6048 (handrail 0.8), 6052 (hazard field 0.8), 6069 (ramp start 0.8), 6076 (lettering 0.8): all `claim_type='qualitative'`, claimed_value the Norwegian phrase, no comparator, no unit.
- REF-01083, same instrument, § 12-6: 420, 421, 423 are `numerical`, `>=`, `0.8`/`0.4`, unit `luminanskontrast`.
- One regulation, one quantity, two shapes; a reader of parameter 8 by number sees three of nine. I did not search `sessions/` for a ruling that unnamed-formula contrasts go in words; if one exists, 420/421/423 are the rows out of line instead.

4. MEDIUM — group links of REF-01235 rest on the writer's self-description, typed as "named in text", for codes the word does not name.
- 25 live rows (6088-6097, 6101-6103, 6105, 6109, 6111, 6536-6538, 6541, 6543, 6544, 6546, 6547, 6623) carry MOB + d530 + A-STABLE with `basis='named_in_text'`, `basis_text='rullestolbruker'`.
- "rullestolbruker" occurs once in the 11 pages (`grep -c -i rullestolbruker` = 1): the author line, "Meg selv, rullestolbruker med lang erfaring". It is who wrote, not whom each statement is about. It names wheelchair users; it names neither toileting (d530) nor a need for stability (A-STABLE), so those two are inferences recorded as namings. Ten of the 25 rows are on PDF p. 3, two pages from the word.
- Same shape across the run: 226 live links have `basis='named_in_text'` on an ICF or needs code (e.g. REF-01234, d530 and A-STABLE "named" by "limited mobility").
- 6097: TALL + A-SIZE on `basis_text='for lave til at voksne får støtte'`. "voksne" is adults. Tall people are named only on p. 5 ("passer svært dårlig for høye mennesker"), in the patient's argument, not in the writer's sentence.
- 6127 (toilet seat height 480-500 mm): linked on `basis_text='nedfellbare armstøtter'`, reason "A support to hold is for people who walk unsteadily or transfer". The words concern the armrests, not the seat height the row holds; and the need written is A-SELFCARE while the reason argues stability.

5. MEDIUM — CONF-0010 (parameter 87) frames the conflict against what the source says.
- Domain/evidence: rails on the toilet "so that staff can come from both sides" versus wall rails "for people who hold themselves up".
- The patient who asks for wall rails is herself assisted: "Hun er avhengig av en sterk personlig assistent for å kunne benytte toalettene". And she argues the toilet-fixed rails obstruct helpers: "de vil i oppfelt tilstand være til hinder for assistanse" (live row 6550). The conflict's evidence cites neither. Assistance is claimed by both sides; the record gives it to one.
- The tribunal locates the cause in where the toilet stands, not in the rail type: "Toalettene er plassert slik at det ikke er mulig å montere håndstøtter på veggen" (row 6556, uncited).
- Evidence text cites "(extractions 6123 and 6119)" for "too low, come loose and tip up, and that rails on the wall are safer"; "come loose" is 6551 and "tip up" is 6552, neither cited.
- Side order: domain names wall first, toilet second; side a is A-SELFCARE (the toilet/assistance side), side b A-STABLE.
- The conflict sits on parameter 87 (grab bar height); wall-versus-toilet fixing is not a height.

6. MEDIUM — one recommendation of 80 cm is held three times inside REF-01235 under echo strings that cannot be matched, one of them a joined cell.
- 6094 (P87 = 80 cm): `echo_of = 'REN Veiledning til TEK 97; NS 11001-1:2009 (printed "NS 1001-1:2009"); Byggforsk 879.201; Norges Handikapforbund, Toalett og bad, detaljer som teller'` — four sources and an erratum in one cell.
- 6130 (P87 = 800 mm): `echo_of='Byggforsk 879.201'`. 6125 (P87 approx 80 cm): `echo_of='Norges Handikapforbund'`, and `root_type='untraced'` where its siblings are `committee_assertion`.
- Same pair for the 60 cm: 6095 and 6129.
- The source itself contradicts 6094's "= 80 cm" for two of the four: Byggforsk is "800 mm (± 20 mm)" (p. 10) and the 1997 rules are "0,80-0,85 meter" (p. 5, row 6116). 6094 records the writer's summary as a finding of all four with comparator "=".
- Scan 241 already notes that writer and complainant may be one person; if so, the writer's and the patient's rows are one testimony counted twice.

7. MEDIUM — the tribunal's decision is stored as part of an unnamed writer's 2017 grey letter.
- Pages 4-11 are "Sak nr. 41/2012, Vedtak av 22. februar 2013" of Likestillings- og diskrimineringsnemnda, five named members, unanimous. 44 of the 80 live rows come from it. They carry `ref_id=REF-01235`: author "Meg selv, rullestolbruker med lang erfaring", `pub_year=2017`, tier 3, grey.
- The tribunal's own statements (6134, 6556, 6557) have `root_type='untraced'`, no echo_of; only `source_section` says whose they are. A reader of tier and year takes a 2013 unanimous tribunal finding for a 2017 anonymous opinion.
- `grey_reason`: "A submission by one wheelchair user in their own name". The brief's stated ground is that the writer gives no name; "in their own name" reads as the opposite.
- `is_corporate=1` for the writer string: a person stored as a corporate body.

8. LOW-MEDIUM — alias 3535 contradicts the term the run minted two hours later.
- 3535: "Repos" (from § 12-14 (1) e, a stair) → 'intermediate landing', type BROADER. That term's definition: "A level platform between successive ramp runs".
- Adjudication of "mellomrepos" (NAMES-NEW 'stair landing'): "The terms held are the platform between two runs of a ramp ...; this is the landing of a stair". Row 6027 was retired and rewritten as 6629 under 'stair landing'. Alias 3535 was left pointing at the ramp term.
- 3558: "mellomrepos" → 'stair landing' typed SYNONYM. TERM-562's definition is "at the head, the foot or between the flights"; mellomrepos is the between-flights one only: NARROWER.
- 3548: "access aisle" → 'accessibility zone' SYNONYM, with the rationale "the term is its width or length" — the same relation the run types BROADER for opptrinn, Inntrinn, setehøyden, rim height.
- TERM-555 'drinking fountains', TERM-561 'soap holders', TERM-560 'doors and gates': plural canonicals; the first four new terms needed a hand repair of `domain` because the script wrote domains no term holds (spot-repairs.jsonl; the five cells there read as logged for the four I checked against `terms`).

9. LOW — parameter fit in REF-01235.
- 6091, 6095, 6129 (60 cm / 0.6 m "senteravstand") are filed under P56 'clear distance between toilet grab rails'. The definition tolerates "unless the row says that the source does not say so"; here the source does say, and says centre to centre. A centre distance of 600 mm is a clear distance of 600 minus one rail.
- 6131 (P55 'toilet projection' = 850 mm): "Støttene bør rekke fram til forkanten av klosettskålen, det vil si 850 mm" — the sentence gives how far the rails reach. No row holds 850 mm as a rail length.

10. LOW — nine relations still hang on rows retired because their quotes were wrong.
- Relations 793, 795, 798, 799, 801, 803, 806, 807, 808 point from 6100, 6104, 6107, 6108, 6110, 6112, 6115, 6117, 6118, all retired with "The quote of the relation belonged to the sentence before. Written anew." The relations themselves have no retirement column and keep the faulted quotes.
- Command: `select x.relation_id,x.from_extraction_id from extraction_relations x join source_value_extractions e on e.extraction_id=x.from_extraction_id where x.created_by_session like '%run-19%' and e.retired_at is not null`.

11. LOW — candidate 522 and the retrieval manifest.
- manifest.jsonl logs `https://hoering.dibk.no/Hoering/LastNedVedlegg/32539`, status 200, 1,007,103 bytes. Candidate 522 is still `PENDING-VERIFICATION` / `locator_status='UNVERIFIED'`. GAP-1057 quotes figures from it.
- The figures do hold: pdftotext of b8b91aaacc54a988.pdf gives "en snusirkel med diameter 1,5 m eller ... et snurektangel på 1,3 m x 1,8 m" and "ny bestemmelse § 12-19 om snuareal". The PDF has no text extraction in the log and no row.
- The three source payload lines in the manifest carry `ref_id: None`; only the derived text lines name REF-01233/01234/01235.

12. LOW — run 18, finding 921: disposition `REJECTED` with the reason "The fault was real and is met: the three page images were committed after the pass." A sustained, real, repaired fault is recorded as rejected. The retrieval log holds two renders of 64a581c9dca20132 (p0015, p0016), not three.

13. LOW — two live rows (6629, 6631) are `preliminary` with translations at status `translated`, unreviewed. reader-faults.md admits it; they are the rows finding 1 concerns. The other 23 unreviewed translations belong to retired rows.

---------------------------------------------------------------
WHAT HELD
---------------------------------------------------------------

- Verbatim: every live claim_text of the three sources (151 + 414 + 80) and every qualitative claimed_value is found in its payload, whitespace-normalised. 0 misses.
- Norwegian translations: the ~30 I read for REF-01233 (5963-6082 sample) and 6088 for REF-01235 say what the original says. "Rooms for permanent occupancy", "furnishing zone", "swing radius", "intermediate landings and return railings" are right. Not read: the other ~200.
- Role and rule naming in REF-01235: the writer's five proposals are `claim` (6088-6093); every quoted rule or guide is `finding` with the rule in echo_of (TEK 10, guide H-2/2011, NS 11001-1:2009, Byggforsk 879.201, TEK 97). Exceptions: 6125 (finding 6) and 6101, the writer's remark on TEK 10 § 12-9 (1) c, which names the rule in its relation (794) but not in echo_of.
- Bibliographic fields of REF-01235: title, "§ 12-9. Bad og toalett", date 04.01.2017, author string and page count match the PDF text. Issuers of REF-01233 and REF-01234 were NOT diffed against payload.
- Population grades: MOB PARTIAL, BAR PROXY ("tunge eller ustødige brukere"), TALL PROXY ("høye mennesker", p. 5) and their mismatch notes match the payload. No grade exists for BLIND although 6559/6560 link to it.
- GAP-827 closure: no "§ 12-19" in the Lovdata text; the proposal PDF confirms it was a proposal. GAP-423's claim that ledelinje and storey numbers stand under REF-01083 holds (5594, 5599).
- Lead 63's note "read whole on 2026-12-26 by an earlier session": scan 235, run 17, 2026-12-26 01:05.
- Search counts: results_found 10/10/10/18/18/10 equal the lengths of the six saved lists.
- Harm marks in REF-01235 sit on the rows that report failure; 6540 was retired for a missing mark and 6623 carries it.
- Run 18's repairs: relation 774 reads as corrected (the plate, not the 0.5 yardstick). Contributor 562 "C. W." is printed in the source's member list ("Mr C. W. Noble, United Kingdom (F)") beside the credit line's "Wyclitfe Noble". The split of TERM-549 into TERM-554 fits the passage (it lists evacuation, phased evacuation, "safety zones or refuges", non-evacuation; no lift). The other two spot repairs (observation 1368, GAP-1044) and migration 035500's gap text were not checked against payload.
- Nova Scotia sample: 22 of 22 numeric rows carry the figure, comparator and condition of their clause (e.g. 6186 "1 in 10 when the vertical rise is less than 75 mm", 6348 "230 mm high over the distance from a point 280 mm to a point 430 mm back").

[NULL: fabricated or invented author on the three new sources — examined for REF-01235 only, nothing found]
[NULL: session-id form — rows are stamped with the bare stem and all queries scoped to non-zero rows; nothing found]

```json adversarial-findings
[
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "6007",
   "claim_attacked": "the settings of REF-01233's rows state where each rule binds, exceptions included",
   "method": "read paragraph 1-2 (1), (2) and (6) on the same page against the settings of all 151 live rows; counted settings naming students",
   "artefact": "retrieval-log/session_2026-12-26-research-run-19-reading/a11c4251ff6462b2-full-text.txt (paragraph 1-2; rows 6007-6009, 6026, 6030, 6032, 6059-6068, 6075, 6076)",
   "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "S3-containment", "subject_table": "gaps", "subject_key": "GAP-423",
   "claim_attacked": "GAP-423 is fixed and what remains is carried into the new gap",
   "method": "compared each defect named in the gap's description with its resolution_ref, GAP-1057 and the version columns of REF-01233 and REF-01234",
   "artefact": "retrieval-log/session_2026-12-26-research-run-19-reading/a11c4251ff6462b2-full-text.txt ('Sist endret FOR-2026-09-11-1792 fra 01.10.2026'; pub_year 2017 and 2024, all note and currency columns NULL)",
   "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "6019",
   "claim_attacked": "the six contrast figures outside paragraph 12-6 are recorded under REF-01233",
   "method": "compared claim_type, comparator and unit of rows 6019, 6042, 6048, 6052, 6069, 6076 with rows 420, 421, 423 of REF-01083, the same regulation",
   "artefact": "scripts/migrations/data_20261226044226_2026-12-26-research-run-19-reading.sql",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L5-population", "subject_table": "extraction_lens_links", "subject_key": "6088",
   "claim_attacked": "each group link of REF-01235 rests on words in the text that concern the group, and named_in_text means the words name the code",
   "method": "grouped live links by basis and basis_text, counted occurrences of 'rullestolbruker' in the payload, read the passages of rows 6097 and 6127",
   "artefact": "retrieval-log/session_2026-12-26-research-run-19-reading/30e57a782f02843e-full-text.txt (the word occurs once, in the author line; 25 rows cite it for MOB, d530 and A-STABLE)",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L7-recognition", "subject_table": "conflicts", "subject_key": "CONF-0010",
   "claim_attacked": "the conflict on parameter 87 sets people who hold themselves up against people helped by staff, as the source does",
   "method": "read the patient's, the hospital's and the tribunal's passages on pages 5, 6 and 9 against the conflict's domain, sides and cited extractions",
   "artefact": "retrieval-log/session_2026-12-26-research-run-19-reading/30e57a782f02843e-full-text.txt (the patient depends on an assistant and says the folded rails hinder assistance, row 6550, uncited; row 6556 uncited)",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L3-independence", "subject_table": "source_value_extractions", "subject_key": "6094",
   "claim_attacked": "the 80 cm and 60 cm recommendations in REF-01235 are each traceable to one named origin",
   "method": "compared echo_of and root_type of rows 6094, 6095, 6125, 6129, 6130 and the figures the tribunal quotes for the same guides",
   "artefact": "retrieval-log/session_2026-12-26-research-run-19-reading/30e57a782f02843e-full-text.txt (four guides joined in one echo_of cell; Byggforsk and Handikapforbundet held again under other strings)",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01235",
   "claim_attacked": "a 2013 unanimous tribunal decision attached to an unnamed writer's letter is rightly held under the letter's author, year and grey tier",
   "method": "counted live rows by source_section and read root_type and echo_of of the tribunal's own statements (6134, 6556, 6557)",
   "artefact": "retrieval-log/session_2026-12-26-research-run-19-reading/30e57a782f02843e-full-text.txt (pages 4-11, Sak 41/2012, Vedtak av 22. februar 2013; 44 of 80 live rows)",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01235",
   "claim_attacked": "a disabled person's own unnamed response to a government consultation is tier 3 grey and not Co-1",
   "method": "read governance/tier-system.md, the Co-1 row: 'CRPD Art. 4.3 consultation outputs' and 'only where the record names the co-production on retrieved proof'; whether one unnamed wheelchair user's submission meets it is doctrine",
   "artefact": null, "verdict": "WITHHELD-FOR-OWNER"},
  {"lens": "L2-fidelity", "subject_table": "term_aliases", "subject_key": "3535",
   "claim_attacked": "the alias types and targets of the new aliases are right",
   "method": "read each new alias with its adjudication rationale and the definition of its target term",
   "artefact": "scripts/migrations/data_20261226044226_2026-12-26-research-run-19-reading.sql (3535 Repos to a ramp term; 3558 mellomrepos SYNONYM; 3548 access aisle SYNONYM)",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "6091",
   "claim_attacked": "the figures of REF-01235 are filed under the parameter that names what was measured",
   "method": "read the definitions of parameters 55 and 56 against the sentences of rows 6091, 6095, 6129 and 6131",
   "artefact": "retrieval-log/session_2026-12-26-research-run-19-reading/30e57a782f02843e-full-text.txt (senteravstand under 'clear distance'; 'Støttene bør rekke fram ... det vil si 850 mm' under toilet projection)",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S3-containment", "subject_table": "extraction_relations", "subject_key": "793",
   "claim_attacked": "rows withdrawn for a wrong relation quote took the wrong relation with them",
   "method": "joined this run's relations to extractions with retired_at set",
   "artefact": "scripts/migrations/data_20261226044226_2026-12-26-research-run-19-reading.sql (relations 793, 795, 798, 799, 801, 803, 806, 807, 808)",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L1-existence", "subject_table": "search_candidates", "subject_key": "522",
   "claim_attacked": "candidate 522 is unverified and unretrieved",
   "method": "read the manifest for its address and extracted the saved PDF's text",
   "artefact": "retrieval-log/session_2026-12-26-research-run-19-reading/manifest.jsonl (status 200, 1007103 bytes; candidate still PENDING-VERIFICATION, UNVERIFIED; GAP-1057 quotes it)",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S1-harm-reached-row", "subject_table": "adversarial_findings", "subject_key": "921",
   "claim_attacked": "run 18's sustained findings carry the disposition that fits what was done",
   "method": "read the dispositions of pass 44 against their own reasons and listed the page renders held",
   "artefact": "scripts/migrations/data_20261226035146_2026-12-26-research-run-18-eu-en.sql (finding 921: REJECTED, 'The fault was real and is met')",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "REF-01233, REF-01234, REF-01235",
   "claim_attacked": "every live claim_text and qualitative value of the three sources is the source's own words",
   "method": "whitespace-normalised substring test of all 645 live rows against the three text payloads; 0 misses",
   "artefact": "retrieval-log/session_2026-12-26-research-run-19-reading/b1e5128111d782e6-full-text.txt and the other two full-text files",
   "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "translations", "subject_key": "REF-01233",
   "claim_attacked": "the English translations of the Norwegian claim texts say what the original says",
   "method": "read about 30 reviewed translations (rows 5963 to 6082) and row 6088 beside the Norwegian; the other roughly 200 were not read",
   "artefact": "retrieval-log/session_2026-12-26-research-run-19-reading/a11c4251ff6462b2-full-text.txt",
   "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "REF-01234",
   "claim_attacked": "the numeric rows of Nova Scotia's section 3.8 carry the clause's figure, comparator and condition",
   "method": "random sample of 22 of 241 numeric and range rows read against their clause text",
   "artefact": "retrieval-log/session_2026-12-26-research-run-19-reading/b1e5128111d782e6-full-text.txt",
   "verdict": "SURVIVED"},
  {"lens": "L5-population", "subject_table": "evidence_population_match", "subject_key": "REF-01235",
   "claim_attacked": "the three population grades of REF-01235 are honest about who spoke",
   "method": "read study_population and grades against pages 1, 5 and 6",
   "artefact": "retrieval-log/session_2026-12-26-research-run-19-reading/30e57a782f02843e-full-text.txt",
   "verdict": "SURVIVED"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "evidence_population_match", "subject_key": "REF-01235",
   "claim_attacked": "each mismatch_note says what the payload says",
   "method": "looked for the heavy users, the tall people and the one patient in the text",
   "artefact": "retrieval-log/session_2026-12-26-research-run-19-reading/30e57a782f02843e-full-text.txt ('tunge eller ustødige brukere', 'høye mennesker')",
   "verdict": "SURVIVED"},
  {"lens": "L8-query-shape", "subject_table": "search_executions", "subject_key": "610-615",
   "claim_attacked": "each search's results_found is the length of its saved result list",
   "method": "counted the results array of each of the six saved lists",
   "artefact": "retrieval-log/session_2026-12-26-research-run-19-reading/49e91314588f1e94.json and the other five",
   "verdict": "SURVIVED"},
  {"lens": "L1-existence", "subject_table": "research_code_leads", "subject_key": "63",
   "claim_attacked": "paragraph 12-6 was read whole on 2026-12-26 by an earlier session and paragraph 12-19 is not in the regulation",
   "method": "read source_scans for REF-01083 and searched the Lovdata text and the proposal PDF for 12-19",
   "artefact": "retrieval-log/session_2026-12-26-research-run-19-reading/a11c4251ff6462b2-full-text.txt",
   "verdict": "SURVIVED"},
  {"lens": "S3-containment", "subject_table": "evidence_source_authors", "subject_key": "562",
   "claim_attacked": "run 18's hand repairs of relation 774 and contributor 562 stand as logged and are warranted by the source",
   "method": "read both cells back and looked for both name forms in the payload; the other two of the four cells were not checked",
   "artefact": "retrieval-log/session_2026-12-26-research-run-18-eu-en/22f988e4d3dae78d-full-text.txt (lines 65 and 517)",
   "verdict": "SURVIVED"},
  {"lens": "S1-harm-reached-row", "subject_table": "source_value_extractions", "subject_key": "6623",
   "claim_attacked": "the statements of failure in REF-01235 carry the harm mark",
   "method": "read harm_finding of all 80 live rows against the passages; 6540 was retired for a missing mark and 6623 carries it",
   "artefact": "retrieval-log/session_2026-12-26-research-run-19-reading/30e57a782f02843e-full-text.txt",
   "verdict": "SURVIVED"},
  {"lens": "L6-contrary", "subject_table": "gaps", "subject_key": "GAP-1056",
   "claim_attacked": "one search for a guide by an organisation of disabled people listed government and standards pages only",
   "method": "Not reached in the time given: only the lengths of the saved result lists were read, not their entries, and no second query shape was run.",
   "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "S4-sequence", "subject_table": "source_value_extractions", "subject_key": "6629",
   "claim_attacked": "a row changed after it was read was read again as it stands",
   "method": "Not reached in the time given: the second readers' reports were not opened, so write order against reading order was not tested. Seen in passing only: 6629 and 6631 are live, preliminary and carry unreviewed translations, as reader-faults.md admits.",
   "artefact": null, "verdict": "NOT-ATTACKED"}
]
```

Files: /home/user/guidebook/scratchpad/session_2026-12-26-research-run-19-reading/work/critic_brief.md, /home/user/guidebook/scratchpad/session_2026-12-26-research-run-19-reading/reader-faults.md, /home/user/guidebook/scratchpad/session_2026-12-26-research-run-19-reading/spot-repairs.jsonl, /home/user/guidebook/retrieval-log/session_2026-12-26-research-run-19-reading/a11c4251ff6462b2-full-text.txt, /home/user/guidebook/retrieval-log/session_2026-12-26-research-run-19-reading/30e57a782f02843e-full-text.txt, /home/user/guidebook/retrieval-log/session_2026-12-26-research-run-19-reading/b1e5128111d782e6-full-text.txt, /home/user/guidebook/retrieval-log/session_2026-12-26-research-run-19-reading/manifest.jsonl, /home/user/guidebook/scripts/migrations/data_20261226044226_2026-12-26-research-run-19-reading.sql, /home/user/guidebook/scripts/migrations/data_20261226035146_2026-12-26-research-run-18-eu-en.sql, /home/user/guidebook/governance/tier-system.md
