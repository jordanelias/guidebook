Adversarial pass on research run 7 (commit 5f272354) and the run 6 repairs. Read-only. One side effect: the Bash hook appended my command lines to the tracked `scratchpad/session_2026-12-24-research-run-7-topics-no/commands.jsonl`. My scratch dumps are `/tmp/claude-0/s/093771116583/scratchpad/ext.txt` and `/tmp/claude-0/s/093771116583/scratchpad/ext2.txt`.

Shorthand: `T61` = `/home/user/guidebook/retrieval-log/session_2026-12-24-research-run-7-topics-no/a3da4a3d308e380c-full-text.txt`, `T62` = `.../62d860caf9d9d014-full-text.txt`, `T06` = `.../5cac48072b99d173-full-text.txt`, `T56` = `/home/user/guidebook/retrieval-log/session_2026-12-24-research-run-norway/00950201a9d5d0aa-full-text.txt`.

## SUBJECT 1: run 7

### 1. HIGH (L4-tier): REF-01161's grey reason contradicts the reading under which REF-00468 was regraded the same day
- **Claim:** `evidence_sources.grey_reason` for REF-01161: "the laboratory belongs to a university college and is not a disability institute (OD-172, owner 2026-12-24)".
- **Failure:** the publisher is "Norsk forskningslaboratorium for universell utforming". Its own back page (`T61`, PDF p. 111) says it runs "utstrakt kursvirksomhet innen universell utforming".
- The OD-175 reading (`references/project-standards.md` about line 10543) says "an institute whose subject is accessibility or inclusive design counts as a disability institute, and a new unreviewed report of one is tier 2".
- That reading was applied to REF-00468, whose institution is the "Center for Inclusive Design and Environmental Access (IDeA) ... University at Buffalo". It is also university-owned, so "belongs to a university college" distinguishes nothing.
- The run decided this itself and put no question to the owner.
- **Command:** `sed -n '10536,10550p' references/project-standards.md`; `tail -12 T61`; `select ref_id,institution,tier,evidence_type,grey_reason from evidence_sources where ref_id in ('REF-00468','REF-01161')`.

### 2. HIGH (L7-recognition): REF-01162's source row erases the hard-of-hearing people's organisation as project partner
- **Payload, Forord (`T62` lines 114-119):** "Prosjektet er et samarbeide mellom Hørselshemmedes Landsforbund (HLF), TØI og Folkehelseinstituttet (FHI). Steinar Birkeland har vært kontaksperson i HLF ... HLF har vært ansvarlig for rekruttering".
- **Payload, 1.2 (line 556):** "Hensikten med prosjektet er å gjøre Hørselshemmedes Landsforbund (HLF) bedre i stand til å kunne stille krav".
- **Stored:** `grey_reason` names only the funder, the inside reviewer and "that institute's subject is transport, not disability". `institution` is TØI alone; `notes` and `co1_provenance` are empty. HLF appears only inside clause text and search strings.
- **Contrast:** REF-01140's `grey_reason` records "Two autistic people were members of the research team and are credited".
- The question the run did frame (OD-179) is about the inside review only. Whether a report made with and for a disabled people's organisation is grey was not put.
- Meanwhile 23 rows of this source carry `root_type='participatory_finding'`.
- Three of the five authors are FHI staff, and FHI is nowhere on the source row.
- Search 477's `findings_note` says "by three institutes with the association"; the payload names two institutes and the association.
- **Command:** `sed -n '110,125p;553,562p' T62`; `grep -c 'Landsforbund' scratchpad/session_2026-12-24-research-run-7-topics-no/work/sources.py` prints 0.

### 3. HIGH (S1-harm-reached-row): the dropouts at the slope the report accepts have no row
- **Stored:** #1847-#1850 and #1853 carry the report's acceptance of 1:10 within a 100 cm rise (10 m). The harm at 1:10 is carried only as #1861's setting, "3 of 21 who found it considerably heavy".
- **Payload, printed p. 67:** "Ved stigningsforholdet 1:10 var det en person som ga seg etter 10 kjørte meter ... Det var 4 personer som gav seg etter 24 kjørte meter, 2 som gav seg etter 48 meter, og 14 personer som fullførte 60 meter". So 7 of 21 did not finish, and one stopped at exactly the 10 m the report then calls acceptable.
- **Also without a row:**
  - the summary's mean metres driven (58,3 / 54,6 / 52,4 / 49,6 / 45,5);
  - "En person ga seg på grunn av risikoen for spasmesmerter" (p. 31);
  - "Totalt var det to personer som rapporterte «Stor» risiko" on the slip ramp (p. 31);
  - "I de to tilfellene, der man skled langt, var resultatet urovekkende" (p. 33).
- #1868 ("man risikerer å skli") has `harm_finding=0`. #1864 ("Ingen opplevde risiko") stands unqualified by the slip-test reports.
- GAP-845 does not mention any of this.
- **Command:** `select count(*) from source_value_extractions where created_by_session='session_2026-12-24-research-run-7-topics-no' and (claim_text like '%14 personer%' or claim_text like '%spasme%' or claim_text like '%Stor» risiko%' or claim_text like '%58,3%')` returns 0; the same patterns hit `source_clauses`.

### 4. MEDIUM (L6-contrary): REF-01162's reassuring findings are unrecorded while its harm findings are
- **No row for any of these:**
  - "De fleste er forholdsvis godt fornøyde med lydkvaliteten i egen bolig ... Kun 4 % oppgav at lydkvaliteten i egen bolig var dårlig" (5.4, line 1283);
  - "De fleste er «sjelden/aldri» bekymret eller utrygg" (line 1260), the sentence directly before #1943's 18 %;
  - "var det få som koblet dette til dårlig lydkvalitet i boligen" (7.1);
  - "Rundt 60 % ... blir sliten når de har venner eller familie på besøk hjemme", the at-home figure. #1920 records the café figure of 80 % instead, for a source about homes.
- **Command:** as in finding 3, with `'%Kun 4 %%'`, `'%godt fornøyde%'`, `'%sjelden/aldri%'`, `'%Rundt 60 %%'`: extractions 0, clauses 1 to 3 each.

### 5. MEDIUM (L2-fidelity): GAP-846 and scan 195 say only the Finnish figure was taken "that the text itself uses"; the body text uses several others
- **Same sentence as #1899 (printed p. 69-70):** "Danmark og Sverige har krav om minimum korridorbredde og snusirkel på 130 cm i boliger, mens Finland har krav om 150 cm". Only the 150 was stored.
- **Body, p. 66:** England "maksimal stigning på 1:20, maksimal lengde 10 meter og maksimal høydestigning på 0,5 m"; Italy 1:12,5; Sweden "1:12, med maksimal høydeendring på 100 cm ... 12 meter (BBR, 2013)". None has a row.
- **Also unrecorded from p. 69:** Steinfeld's 80th percentile of 150 cm, and "Median ... i Steinfeld sine undersøkelser var 143 cm, mens i våre studier var den 110 cm" with the authors' explanation.
- **Command:** `grep -n 'Danmark og Sverige har krav' -A3 T61`; `grep -n 'England har de strengeste' -A4 T61`.

### 6. MEDIUM (L2-fidelity): candidate notes state figures "by the search page" that no saved list contains
- This is run 6's finding 609 again, about an hour after its repair.
- All ten saved lists hold `title` and `url` only.
- **Notes that state more:**
  - 538: "should come to 2.40 m together ... neither be under 0.9 m. Edited by occupational therapists";
  - 544: "fewer than half were taught in rooms with hearing equipment";
  - 543: "interviews with four pupils";
  - 534: "38 test persons";
  - 547: "0.4 to 0.6 s of reverberation";
  - 545 and 548 likewise.
- **Command:** `grep -l -i '2[.,]40\|fire elever\|0,4\|38 test\|under halvparten' retrieval-log/session_2026-12-24-research-run-7-topics-no/*.json` prints nothing.

### 7. MEDIUM (L1-existence): OD-179 is cited in a database cell and registered nowhere
- REF-01162's `grey_reason` reads "Whether such an inside review is enough ... is OD-179".
- **Command:** `git grep -c 'OD-179' -- references governance sessions` prints nothing. Hits are only the database, `work/sources.py`, the migration and logs.

### 8. MEDIUM (L3-independence): echo row #1898 restates a held source with a different statistic and no pointer
- **#1898:** parameter 4, `>=` 170 cm, "90% persentil", `echo_of` "Steinfeld and others 2010 (REF-00468)", `root_ref_id` NULL.
- **REF-00468's own row #196:** `>=` 1700 mm "would accommodate 95% of manual and power wheelchair users".
- One figure sits under two ref_ids with two different percentiles, joined only by prose in `echo_of`. I did not check whether the convergence engine excludes `echo_of` rows.
- **Command:** `select extraction_id,ref_id,claimed_value,claimed_unit,echo_of,root_ref_id,substr(claim_text,1,120) from source_value_extractions where extraction_id in (196,1898)`.

### 9. MEDIUM (L5-population): REF-01106's population row omits that no totally blind participant completed the routes
- **Stored note:** "Blind and low-vision people, but few, young, educated, and in a building most of them know well."
- **Payload:** "no NPLS participant could complete all the walking tasks"; "P1 and P11 ... could not walk alone".
- The route findings (#1843, #1844: "seven people", skin conductance) therefore come from people with residual vision, filed against target BLIND.
- **Command:** `grep -o '.\{80\}no NPLS participant.\{80\}' T06`.

### 10. MEDIUM (L2-fidelity): scan 196 claims page renders that no artefact shows
- **Scan 196 note:** "the charts of chapters 4 and 5 were looked at on page renders".
- The run 7 manifest has no `derived:page-render` line and the folder has no PNG. Run 6's manifest logs four renders.
- **Command:** `grep -c page-render retrieval-log/session_2026-12-24-research-run-7-topics-no/manifest.jsonl` prints 0.

### 11. MEDIUM (L2-fidelity): the new terms repeat run 6's finding 611 (definitions that add reasons)
- TERM-328: "...so that a talk can be held apart from other sounds".
- TERM-329: "...which keeps noise and cold out".
- TERM-330: "...chosen because they make little noise".
- TERM-331: "...beside a way that people walk". The writer refused the canonical "planting along a walking route" (occurrence 1389, OR-17), and the same idea went into the definition instead.
- **Command:** `select term_id,canonical_en,definition from terms where created_by_session='session_2026-12-24-research-run-7-topics-no'`.

### 12. LOW (L2-fidelity): turning-table rows cite pages of a different table than the one they name
- #1900, #1902, #1908 and #1912 are labelled "Table 3.3.2-2 ... printed p. 9". That page is the uncaptioned summary table, which GAP-844 says disagrees with Table 3.3.2-2 and was not the one recorded.
- All nine "Table 3.3.2-1" rows cite printed p. 8. The captioned table is on printed p. 53.
- #1906 quotes the body label "Elektrisk rullestol for innebruk m/motorisert styring", while its setting says "all-round manual chair with motor". The join is right by D-4 legend G, but unstated.

### 13. LOW (L2-fidelity): comparator and root inconsistencies
- #1863 (parameter 12, `>=` 10 m) encodes what people managed on a parameter whose direction is `lower_is_better`. Read as a design value it says the run should be at least 10 m.
- #1853 (10 m) is `measurement_primary`, but the text derives it ("Det tilsvarer et lengdestrekk på 10 meter"). Its siblings #1854 and #1855 are `derived_calculation`.

### 14. LOW (S4-sequence): order of reading, logging and review
- Both reports were read from unlogged extractions (`/tmp/gj.txt`, `/tmp/toi.txt`, command log 13:32:43 to 13:32:58) before the logged full texts existed (manifest, 13:34:35). The PDFs themselves were logged first.
- Reviewer 2 wrote `{"read": 51, "corrections": []}` in the same command as, and ahead of, its only mechanical check (13:44:21).
- Both reviewers ran from about 13:43:43 to 13:44:31. `apply_review.py` then stamped all 104 translations "Compared with the Norwegian in full; accurate and complete."
- I did not read the two reviewer transcripts.

### 15. LOW: bibliographic details of REF-01162
- `pages` is 48 (PDF pages); the title page states "Antall sider: 34".
- "ISSN elektronisk: 2535-5104" is printed and not stored, although the ISBN from the same page was hand-corrected in.

## SUBJECT 2: run 6 repairs

### 16. MEDIUM (S3-containment): the three "exceeds" links the QC called wrong are still live
- **QC report:** "613 ... All three links were wrong. Rows written again (1808 to 1810)".
- `extraction_relations` 221, 222 and 223 (`exceeds`, `to_kind='standard'`) still exist on the retired rows 1722, 1724 and 1735. Any reader that does not join on `retired_at` reads them.
- The rewritten rows carry the comparison as prose row-pointers inside `setting` ("The building rule quoted on page 2 has 1.5 m (extraction 1797)"), not as a typed edge.
- **Command:** `select * from extraction_relations where relation_id in (221,222,223)`; `select extraction_id,setting from source_value_extractions where extraction_id in (1808,1809,1810)`.

### 17. MEDIUM (L2-fidelity): the repair left two rows naming a rule in `echo_of` and the association's own voice in the root
- #1727 and #1757 carry `echo_of='Norwegian building regulation (TEK10) § 12-9 ...'` with `root_type='committee_assertion'`, `root_ref_id='REF-01156'`.
- The same repair emptied the root on #1725 and #1726, and wrote #1823-#1828 as `untraced`.
- #1727's value is "Armstøtter på begge sider, montert i bakvegg". The rule as the booklet quotes it says only "Håndstøtte på begge sider av toalettet" (`T56`, p. 2). #1825's own setting says "no height or distance is given". So "montert i bakvegg" is attributed to a rule that does not say it.

### 18. MEDIUM (L2-fidelity): the repaired `echo_of` cells hold several facts each
- #1725, #1726 and #1809 each hold: the standard's name, its figure, "as the equality tribunal's ruling 41/2012 quotes it", and "which came first is not told". Sibling rows hold a name only ("Goodman 2008").
- The attribution is third-hand. By the critic report it comes from a ruling attached to an individual's hearing answer (`30e57a782f02843e.pdf`, logged, not committed). I did not retrieve it again.

### 19. LOW: stale hand count and inconsistent rewording
- `qc-report.md` says "70 cells were changed by hand". `spot-repairs.jsonl` has 75 lines and `gap_handfixes` has 75 rows for the session.
- "stellerom" ended as "changing room ('stellerom')" on #1764 and as "a room for changing diapers and for care" on #1780. The second repair's reason was that "changing room" misleads.

## Examined, nothing found
- `[NULL: all 74 distinct cells in spot-repairs.jsonl — each read back equal to its logged "after"]`
- `[NULL: verbatim presence of claim_text and qualitative claimed_value, 113 run-7 rows and 22 run-6 repair rows of REF-01105/01155/01156, plus 36 observed terms — all found in the saved texts]`
- `[NULL: GAP-844 arithmetic against table D-4 — every figure recomputed and holds: 3 of 9 attendant-steered powered chairs hard or impossible at 160 cm; one front-wheel chair hard at 170; none at 180; D-4 reproduces Table 3.3.2-2 and not the summary; counts per category sum to 38]`
- `[NULL: #1885-#1888 against D-4 — hold]`
- `[NULL: authors, title, year and number of REF-01161 and REF-01162 against their title pages — match, nobody added or dropped]`
- `[NULL: every harm_finding=1 row of run 7 has an "insufficient" edge]`
- `[NULL: results_found of the ten searches against the saved lists — equal]`
- `[NULL: CON-0031 to CON-0034 against the texts — supported]`
- `[NULL: mismatch notes of REF-01161 and REF-01162 against 2.5 Testpopulasjon and 2.3 — hold]`
- `[NULL: echo_of on #1856, #1870, #1896, #1897, #1899, #1925-#1929, #1932 — each sentence does attribute to the named rule or work]`
- `[NULL: pass 29 — 16 SUSTAINED all disposed REPAIRED, pass closed; successor translations 1755-1757, 1784, 1785 reviewed]`

## Not examined
- The 379 lens links' reasons.
- The English of the 104 translations.
- REF-01155 row content.
- REF-01105 beyond quote presence.
- "aged 21 to 37" in REF-01106's population row.
- Every UPDATE of migration 123305 made through verbs, as opposed to the logged hand fixes.
- The two run-7 reviewer transcripts.

```json adversarial-findings
[
 {"lens":"L4-tier","subject_table":"evidence_sources","subject_key":"REF-01161","claim_attacked":"REF-01161 is grey because its laboratory belongs to a university college and is not a disability institute","method":"read the laboratory's own description on PDF p. 111 and the OD-175 reading in references/project-standards.md, and compared with REF-00468, a university-owned inclusive-design centre regraded tier 2 under that reading","artefact":"retrieval-log/session_2026-12-24-research-run-7-topics-no/a3da4a3d308e380c-full-text.txt PDF p. 1 and 111; references/project-standards.md OD-175","verdict":"SUSTAINED","severity":"HIGH"},
 {"lens":"L7-recognition","subject_table":"evidence_sources","subject_key":"REF-01162","claim_attacked":"REF-01162's source row and grey reason describe who produced the report","method":"read the Forord and section 1.2 against grey_reason, institution, notes and co1_provenance; the association of hard-of-hearing people is a named project partner and the stated beneficiary and is absent from the source row; search 477's note says three institutes where the payload names two","artefact":"retrieval-log/session_2026-12-24-research-run-7-topics-no/62d860caf9d9d014-full-text.txt lines 110-125 and 553-562","verdict":"SUSTAINED","severity":"HIGH"},
 {"lens":"S1-harm-reached-row","subject_table":"source_value_extractions","subject_key":"1853","claim_attacked":"the harms REF-01161 reports on the ramp reached rows","method":"searched the run's extractions for the 1:10 dropouts (1 after 10 m, 4 after 24 m, 2 after 48 m, 14 of 21 finishing), the spasm-pain withdrawal and the two reports of great risk on the slip ramp; all are in clauses and none is in an extraction, and #1868 is flagged harm 0","artefact":"retrieval-log/session_2026-12-24-research-run-7-topics-no/a3da4a3d308e380c-full-text.txt printed p. 31, 33, 67","verdict":"SUSTAINED","severity":"HIGH"},
 {"lens":"S1-harm-reached-row","subject_table":"extraction_relations","subject_key":"251-278","claim_attacked":"every run-7 row flagged harm_finding=1 carries an 'insufficient' edge","method":"listed the harm-flagged extraction ids and matched each to a relation row","artefact":"scripts/migrations/data_20261224134527_2026-12-24-research-run-7-topics-no.sql","verdict":"SURVIVED"},
 {"lens":"L6-contrary","subject_table":"source_value_extractions","subject_key":"REF-01162","claim_attacked":"REF-01162's rows carry what the survey found, favourable and unfavourable alike","method":"searched extractions for the report's reassuring findings (only 4 % rate home sound quality poor, most are fairly content, most are seldom or never worried, few link their trouble to the home, the 60 % at-home fatigue figure); none has a row while the adjacent harm figures do","artefact":"retrieval-log/session_2026-12-24-research-run-7-topics-no/62d860caf9d9d014-full-text.txt lines 1252-1264 and 1283","verdict":"SUSTAINED","severity":"MEDIUM"},
 {"lens":"L2-fidelity","subject_table":"gaps","subject_key":"GAP-846","claim_attacked":"no figure of other countries' rules was taken but the Finnish one the text itself uses","method":"read the discussion chapter: the same sentence gives Denmark and Sweden 130 cm, and the body gives England 1:20, 10 m and 0.5 m, Italy 1:12.5 and Sweden 1:12 with 100 cm and 12 m; none has a row, nor do Steinfeld's 80th percentile and median","artefact":"retrieval-log/session_2026-12-24-research-run-7-topics-no/a3da4a3d308e380c-full-text.txt printed p. 66 and 69-70","verdict":"SUSTAINED","severity":"MEDIUM"},
 {"lens":"L2-fidelity","subject_table":"search_candidates","subject_key":"538","claim_attacked":"candidate notes that say 'by the search page' rest on the saved search payload","method":"grepped all ten saved result lists for the figures in the notes of candidates 534, 538, 543, 544, 545, 547 and 548; the lists hold titles and addresses only","artefact":"retrieval-log/session_2026-12-24-research-run-7-topics-no/7925293d0aade3c8.json and the other nine lists","verdict":"SUSTAINED","severity":"MEDIUM"},
 {"lens":"L2-fidelity","subject_table":"source_scans","subject_key":"196","claim_attacked":"the charts of REF-01162 were looked at on page renders","method":"looked for page-render lines in the run's manifest and PNG files in its retrieval folder; none exist, while run 6's manifest logs its renders","artefact":"retrieval-log/session_2026-12-24-research-run-7-topics-no/manifest.jsonl","verdict":"SUSTAINED","severity":"MEDIUM"},
 {"lens":"L2-fidelity","subject_table":"terms","subject_key":"TERM-331","claim_attacked":"the five new terms' definitions say what the thing is and no more","method":"read the definitions: TERM-328, 329 and 330 add a reason, and TERM-331 adds the walking-route sense the writer had refused as a name; run 6 finding 611 repaired the same defect","artefact":"scripts/migrations/data_20261224134527_2026-12-24-research-run-7-topics-no.sql","verdict":"SUSTAINED","severity":"MEDIUM"},
 {"lens":"L2-fidelity","subject_table":"source_value_extractions","subject_key":"1900","claim_attacked":"each turning-table row names the table and page it was read from","method":"compared the cited pages with the text: four 'Table 3.3.2-2' rows and all nine 'Table 3.3.2-1' rows cite the uncaptioned summary tables on printed p. 8-9, and the p. 9 table is the one GAP-844 says was not recorded","artefact":"retrieval-log/session_2026-12-24-research-run-7-topics-no/a3da4a3d308e380c-full-text.txt PDF p. 9-10, 54, 57","verdict":"SUSTAINED","severity":"LOW"},
 {"lens":"L2-fidelity","subject_table":"source_value_extractions","subject_key":"1863","claim_attacked":"comparators and root types of the ramp rows say what the source says","method":"read #1863 and #1853 against the text and the parameter's direction: #1863 encodes a capability as a floor on a lower-is-better parameter, and #1853 is a derived figure typed measurement_primary beside derived siblings","artefact":"retrieval-log/session_2026-12-24-research-run-7-topics-no/a3da4a3d308e380c-full-text.txt printed p. 24 and 67","verdict":"SUSTAINED","severity":"LOW"},
 {"lens":"L2-fidelity","subject_table":"source_value_extractions","subject_key":"run 7, 113 rows","claim_attacked":"every quote and qualitative value of run 7 stands verbatim in the saved text of its source","method":"normalised whitespace and line-end hyphens and searched each claim_text, each qualitative claimed_value and each observed term in the source's full text; 113 rows and 36 observations, none missing","artefact":"retrieval-log/session_2026-12-24-research-run-7-topics-no/a3da4a3d308e380c-full-text.txt and the two other full texts","verdict":"SURVIVED"},
 {"lens":"L2-fidelity","subject_table":"gaps","subject_key":"GAP-844","claim_attacked":"the gap's arithmetic about table D-4 is right","method":"recomputed from the D-4 rows: first width at grade 3 or 4 per chair for all nine categories, the counts at 160, 170 and 180 cm for attendant-steered powered chairs, and the category sizes","artefact":"retrieval-log/session_2026-12-24-research-run-7-topics-no/a3da4a3d308e380c-full-text.txt PDF p. 101","verdict":"SURVIVED"},
 {"lens":"L1-existence","subject_table":"evidence_sources","subject_key":"REF-01162","claim_attacked":"OD-179, which the grey reason cites, is a registered question","method":"git grep for OD-179 across references, governance and sessions; it is only in the database, the loader, the migration and logs","artefact":"references/project-standards.md","verdict":"SUSTAINED","severity":"MEDIUM"},
 {"lens":"L1-existence","subject_table":"evidence_source_authors","subject_key":"REF-01161, REF-01162","claim_attacked":"the stored authors, titles, year and report number are those printed on the title pages","method":"compared the author rows and source rows with PDF p. 1-2 of each report","artefact":"retrieval-log/session_2026-12-24-research-run-7-topics-no/62d860caf9d9d014-full-text.txt PDF p. 1-3, and a3da4a3d308e380c-full-text.txt PDF p. 1-2","verdict":"SURVIVED"},
 {"lens":"L3-independence","subject_table":"source_value_extractions","subject_key":"1898","claim_attacked":"the echo row for Steinfeld 2010 cannot be counted as a second voice beside REF-00468","method":"compared #1898 with REF-00468's own row 196: same 170 cm, different percentile (90th against 95 %), root_ref_id empty, the link only prose in echo_of; did not check whether the convergence engine excludes echo rows","artefact":"scripts/migrations/data_20261224134527_2026-12-24-research-run-7-topics-no.sql","verdict":"SUSTAINED","severity":"MEDIUM"},
 {"lens":"L5-population","subject_table":"evidence_population_match","subject_key":"session_2026-12-24-resea-REF-01106-BLIND","claim_attacked":"the population note for REF-01106 says who the route findings are about","method":"read the results: no participant without light perception completed all routes and two could not walk alone; the note does not say so","artefact":"retrieval-log/session_2026-12-24-research-run-7-topics-no/5cac48072b99d173-full-text.txt","verdict":"SUSTAINED","severity":"MEDIUM"},
 {"lens":"S2-mismatch-note-vs-payload","subject_table":"evidence_population_match","subject_key":"session_2026-12-24-resea-REF-01161-MOB","claim_attacked":"the mismatch notes of REF-01161 and REF-01162 are true against the payload","method":"read section 2.5 Testpopulasjon of REF-01161 and section 2.3 of REF-01162 against both notes: staff as attendants and passengers, own devices, home-dwelling, the low response and the authors' own caveat","artefact":"retrieval-log/session_2026-12-24-research-run-7-topics-no/a3da4a3d308e380c-full-text.txt PDF p. 17-19, and 62d860caf9d9d014-full-text.txt lines 700-720","verdict":"SURVIVED"},
 {"lens":"L8-query-shape","subject_table":"search_executions","subject_key":"471-480","claim_attacked":"no search of the run turns a thin result into a recorded absence","method":"read the ten searches, their saved lists and gaps 847 and 849: counts equal the lists, no absence_class is set, and both gaps say thin and not proven absent; the report's own reference list shows the association's 2018 letter exists and it is staged as a lead","artefact":"retrieval-log/session_2026-12-24-research-run-7-topics-no/b913e88d18a5f169.json and the nine other lists","verdict":"SURVIVED"},
 {"lens":"S4-sequence","subject_table":"source_scans","subject_key":"195, 196","claim_attacked":"reading, logging and review happened in the order the record implies","method":"ordered the command log against the manifest: both reports were read from unlogged /tmp extractions before the logged full texts existed, and reviewer 2's verdict file was written ahead of its only mechanical check, all within about 48 seconds for 104 translations","artefact":"scratchpad/session_2026-12-24-research-run-7-topics-no/commands.jsonl lines 36-45, 62, 80, 82","verdict":"SUSTAINED","severity":"LOW"},
 {"lens":"S3-containment","subject_table":"extraction_relations","subject_key":"221, 222, 223","claim_attacked":"run 6's repair of finding 613 removed the three wrong 'exceeds' links","method":"queried the relations of the retired rows 1722, 1724 and 1735 and of their replacements: the three edges are still live on retired rows, and the replacements carry the comparison as row-pointers in setting prose","artefact":"scratchpad/session_2026-12-24-research-run-norway/qc-report.md","verdict":"SUSTAINED","severity":"MEDIUM"},
 {"lens":"S3-containment","subject_table":"gap_handfixes","subject_key":"session_2026-12-24-research-run-norway","claim_attacked":"every hand fix logged for run 6 is in the database as logged","method":"read each of the 74 distinct cells of the log back from the database and compared with its 'after' value; none differs; the QC report's count of 70 is stale against 75 log lines","artefact":"scratchpad/session_2026-12-24-research-run-norway/spot-repairs.jsonl","verdict":"SURVIVED"},
 {"lens":"L2-fidelity","subject_table":"source_value_extractions","subject_key":"1727","claim_attacked":"run 6's echo repairs name the rule consistently and attribute to it only what it says","method":"compared #1727 and #1757 with #1725, #1726 and #1823-#1828 and with page 2 of the booklet: both keep the association's root beside a rule in echo_of, #1727's 'montert i bakvegg' is not in the rule as quoted, and the echo cells of #1725, #1726 and #1809 hold four facts each","artefact":"retrieval-log/session_2026-12-24-research-run-norway/00950201a9d5d0aa-full-text.txt PDF p. 2-3","verdict":"SUSTAINED","severity":"MEDIUM"}
]
```