# Adversarial pass on research run 37 (part B) and value session 4's post-critic repairs (part A)

Read-only, at HEAD `0e455c89`. Nothing was written or fetched. Database opened `mode=ro`. `scratchpad/CURRENT` holds the DB session stem, and the run's rows are non-empty under it (358 extractions, 1020 lens links, 68 specifications), so nothing here was scoped to zero rows.

Paths used:
- D = `/home/user/guidebook/scratchpad/session_2026-12-27-research-run-37-reading/`
- R = `/home/user/guidebook/retrieval-log/session_2026-12-27-research-run-37-reading/`
- D4 = `/home/user/guidebook/scratchpad/session_2026-12-27-value-session-4/`
- Code text = `/home/user/guidebook/retrieval-log/session_2026-12-02-ccr-ca753641-j4c63c/1bc0a3fe0bdf78f2-full-text.txt` (REF-01027)

Findings are ranked worst first across both parts; each is tagged A or B.

---

## 1. HIGH (B). The step-height answer for blind people repeats the three defects for which relation 1605 was withdrawn 45 minutes earlier

- **Subject:** specifications 525, 526, 527 (parameter 71; BLIND, A-NOSIGHT, b210): 125 to 150 mm, ●. Governing rows 1162 (REF-01139, Québec), 5430 (REF-01223, RNIB), 11571 (REF-01274, ONCE). Gate 102.
- **Claim:** the answer is fair, and its question says so.
- **What breaks it:**
  - **Setting.** 11571 stands in chapter III "Urbanismo", 1.4.3: "El diseño y trazado de las escaleras en el exterior deberá cumplir los siguientes requisitos" (R/`b702f34ca1162fdb-full-text.txt`, about line 3943). That is stairs in streets and urban space. Gate 98, resolved by this run, kept the Danish 150 mm out "because it is for streets". Gate 102 now says the Danish figure "is for streets, and agrees with the most shown here", while the Spanish street figure sets the maximum. 1162 is "stair inside a building" and 5430 "external staircase". No `same_case_as` judgment joins the three; the engine intersected them.
  - **Dropped condition.** The same bullet ties the 15 cm to the step rule: "los peldaños cumplirán la condición siguiente: 62 cm ( (2*t + h) ( 64 cm … La altura máxima de la tabica será de 15 cm" (lines 3948 to 3950). The row's setting records it; `extraction_relations` holds no edge from or to 11571. Pass 66 finding 5 sustained exactly this for the Danish riser.
  - **A range no source gives.** Gate 102 opens: "The two ends come from two sources, and neither asks for this range itself." That is pass 66 finding 4 and GAP-1388 in a new pairing.
  - **The handbook's own indoor wording contradicts the floor.** Indoors it says "la altura de la tabica se aproximará a los 15 cm" (lines 2347, 5680, 6925): about 150, not "at most". A 125 mm step in a building does not "approach 15 cm". The answer is not scoped to outdoors.
  - **Mark.** ● stands on a composite of two tier 2 guides. The handbook's bibliography lists "Norma UNE-41510: Accesibilidad en el urbanismo" (line 10351), and whether the 15 cm and 62 to 64 come from it is untested (11571 has `echo_of` NULL). Same shape as pass 66 finding 7.
- **Command:** `select * from extraction_relations where from_extraction_id=11571 or to_extraction_id=11571` returns nothing; `grep -n -i 'tabica' R/b702f34ca1162fdb-full-text.txt`.

## 2. MEDIUM-HIGH (B). The comparator was mended on one row only, after the engine's first answer, and its same-page siblings still give "exactly" answers

- **Subject:** extraction 11742; specifications 473 to 475 (retired) and 528 to 530; specifications 480 to 482.
- **Claim (brief):** the comparator was changed "before turning room was worked out".
- **What breaks it:**
  - **Order.** Specifications 473 to 475 (parameter 5) were written at 02:15 with 11742 governing, value NULL and NULL, ◐, state `stated`. They were retired at 02:17: "Worked out once more within this batch: a comparator was mended". The change followed the engine's first result.
  - **Selective.** The reason given for 11742 applies equally to rows left at "=":
    - 11739 "Anchura libre de paso de puerta: 90 cm" is "=" and governs specifications 480 to 482: door width for MOB, A-REACH and d465 with `value_min` 900 and `value_max` 900, ●. Another governing row says "there is no need to put an upper limit on the size of doors".
    - 11743 (transfer space 80 cm, "="): the code has "anchura ≥ 80 cm" (code text line 3844).
    - 11749 (mirror 90 cm, "="): the code has "≤ 0,90 m" (line 3889).
    - 11736 to 11738 (lift car): "=" for what the code gives as least sizes.
  - **Same shape elsewhere.** Specifications 499 to 501 (parameter 78) show 200 to 200 mm ● from "=" rows.
- **What holds:** ">=" for 11742 is itself supported. The guide prints "Ø ≥ 150 cm" three times on the same page (R/`86111410c893f159-full-text.txt` lines 420, 422, 463).
- **Command:** `select specification_id,value_min,value_max,marker,retired_at,retirement_reason from specifications where specification_id in (473,480,499,528)`.

## 3. MEDIUM (B after A). The run adds six more A-STABLE links of the kind pass 66 finding 3 was "REPAIRED" for

- **Subject:** lens links of this run on 11730, 11731, 11733, 11734, 11868 (REF-01275) and 11806 (REF-01276).
- **What breaks it:** five carry the reason "the rail or step serves people who walk with difficulty"; 11806 says "people with reduced mobility who walk". Finding 1338 (HIGH) was that A-STABLE means vestibular disorders, migraine and holding the visual reference still, and that no reason names dizziness or balance. GAP-1384, filed 01:30, says "no reason names dizziness or balance trouble … Owed: a reading of each tie". These six were written after it.
- **Who is failed:** 11733 (stair flight width ≥ 100 cm) and 11734 ("Número mínimo de peldaños: 3") now stand for people with dizziness on a reason about another group.
- **Command:** `select extraction_id,basis_reason from extraction_lens_links where created_by_session='session_2026-12-27-research-run-37-reading' and needs_code='A-STABLE'`.

## 4. MEDIUM (B after A). Two forward marks rest on title-phrase searches, the defect pass 66 finding 13 sustained

- **Subject:** search executions 758 and 759 (`mining_direction='forward'`); `citation_mining` ES-611 (REF-01274) and ES-616 (REF-01275), both `forward=1`.
- **What breaks it:** both notes end "Whether each cites the handbook was not checked" / "Whether they cite it was not checked". The saved payload's own meta (R/`aa5b31f67ff28389.json`) says `fulltext.search` of the title phrase. Its first page holds, for example, "Marketing sensorial y eventos" and "Papel de las TICS en personas con baja visión". Value session 4 corrected the gap on false forward marks at 01:30: "only the mark of REF-00986 rests on a look-up of what cites it". Forty minutes later this run set two more the same way.
- **Command:** `select global_ref_id,forward,notes from citation_mining where created_by_session='session_2026-12-27-research-run-37-reading'`.

## 5. MEDIUM (A). Three findings are disposed REPAIRED where only a gap was filed, and the first rejection rests on a distinction its own gap does not make

- **Subject:** `adversarial_findings` 1342, 1343, 1338, 1344; specifications 502 to 504 and 531, 532; GAP-119.
- **REPAIRED but not mended:**
  - 1342 (2.5 m for blind people carries ● though its origin is untested): only GAP-1383 was filed. 10368 still has `echo_of` NULL, and specifications 502 to 504 show 2500 mm ●.
  - 1343 (6000 mm shown without its slope): only GAP-1389 was filed, as a software gap. Specifications 531 and 532 show "at most 6000 mm" with no slope and no condition edge.
  - 1338: the two answers were taken back (440 and 446 retired with no successor, which is right), but the links stay live and GAP-1384 defers the reading. Finding 3 above shows the consequence.
- **Rejection 1344 (condition edges 1600 to 1602) is unsound on its stated ground:**
  - It says "The edges do not run to a slope figure, the shape GAP-119 is about". Their target, 11512, is filed under parameter 3 (ramp gradient). GAP-119 defines its question as "a parameter 3 row conditioned on length, or a parameter 12 row conditioned on gradient". These are parameter 12 rows conditioned on a parameter 3 row. Numeric against qualitative is a distinction the gap does not draw. The answers were determined on the edges while the gap is open and owner-reserved.
  - It says "The Brussels rows give no answer". Specification 531's `value_note` at HEAD still says "12 figure(s) from 4 source(s) are more accommodating than this answer … the furthest is 500 mm (extraction 9301)". Row 9301's own setting is "only where 5 percent over 10 m is technically impossible". The critic's point stands on the current row.
- **Rejection 1345 is sound:** 7521 is conditioned (relation 959), 8215's source REF-01251 is `grey`, and 4316 and 2751 are conditioned (relations 568 and 986).
- **Command:** `select finding_id,disposition,disposition_ref from adversarial_findings where pass_id=66`; `select parameter_id from source_value_extractions where extraction_id=11512`.

## 6. LOW-MEDIUM (B). REF-01003's "paywalled" cell contradicts itself and claims a fetch the log does not hold

- **Subject:** `evidence_sources.metadata_integrity_detail` and `processing_blocked_reason` for REF-01003.
- **Claim:** "OpenAlex and Semantic Scholar name no open copy … a repository copy that OpenAlex lists could not be fetched in this session".
- **What breaks it:** one sentence says no open copy is named and that a repository copy is listed. R/`80e921c0482c11b6.json` lists a CiteSeerX `submittedVersion` location with `is_oa` false. R/`manifest.jsonl` holds no attempt on it. The only archive check logged is for the Sage PDF address. "Could not be fetched" records a refusal by the session's permission check as an unavailability. The mark stands on a non-attempt.

## 7. LOW (B). `root_ref_id` REF-01027 stands on at least one figure the code does not hold, and nobody has read the code whole

- **Subject:** 38 rows of REF-01275 with `root_ref_id='REF-01027'`; GAP-1392.
- **What breaks it:** 11756 is "5 cm" ("=") for the bar's distance from the wall; the code has "45-55 mm" (code text line 3859). 11749 is "90 cm =" against "≤ 0,90 m". GAP-1392, written by this run, says the code "has been read by keyword only". The brief's rule ("only where the same figure stands in the code held") was therefore applied without a reading that could support it for all 38.
- **What held in my sample:** 9 m (line 1607), 2,20 m (1809), 1,10 x 1,40 (3479), Ø 1,50 (3556), 0,85 m (3769), 45 – 50 cm (3847), ≤ 2% (3852), three steps (1310). Eight of ten sampled.

## 8. LOW (B). Parameter 95's direction quotes half a sentence, and the sentence states a threshold

- **Subject:** `base_parameters` 95, `higher_is_better`, `direction_ref_id` REF-01276.
- **What breaks it:** the source says smaller platforms "no serían utilizables por usuarios de silla de ruedas pero si por otras personas con movilidad reducida" (R/`b8a5930a99a339a5-full-text.txt` lines 570 to 572). The rationale leaves out the second half. The run command says "A rule that only sets a least or a most value does not state one"; this note explains a least value. The rationale concedes "how far a platform larger than the least helps is not said". A source-stated direction cannot be changed once set.

## 9. LOW (B). Two search notes and one gap say more than the saved lists show

- Exec 754: "An English systematic review of 2022". The saved entry is a title and a PubMed address with no year (R/`14cda8a30ea0e986.json`). GAP-1395 repeats "an English review of 2022".
- Exec 754: "an article on a mechanism for ramps". The list has "Articles | Volume 9, issue 2" at ms.copernicus.org and nothing on ramps.
- The other six notes match their lists by title or address (usal.es, uab.cat, senadis, unam, Santander, Bergondo).

## 10. LOW (B). Unreviewed cells: a constant reason, a misfiled figure, uneven alias types

- **Constant reason.** "The handbook is made for blind and low-vision people by their own organisation" stands on 161 rows for each of BLIND and b210, and 160 for A-NOSIGHT. The command says judged cells are "written per row … never by a constant". It is not reason enough on 11597 ("La separación mínima entre ellos será de 150 cm", the gap between bollards) or on 11605 to 11607, which the source itself marks "(Norma UNE 41512)", a beach standard.
- **Misfiled.** 11597 (bollard spacing) and 11538 (pavement clear width 200 cm) are filed under parameter 4, "corridor width". Alias 4112 makes "ancho mínimo de paso libre de obstáculos" a SYNONYM of corridor width.
- **Alias types.** 4121 "altura máxima de la tabica" is SYNONYM of stair riser height; 4116 "altura máxima de los bordillos" is NARROWER of kerb height. Same construction, two types. 4132 "Itinerario accesible" is SYNONYM of "circulation route", though an accessible route is a narrower thing.
- **Author positions.** REF-01274 has two rows at position 1 (Blanco Sanz as author, Martín Andrade as contributor).

## 11. LOW (B). Hand-typed counts in new gaps

- GAP-1392: "79 pages", "three figures stand from it". True today (`select count(*) from source_value_extractions where ref_id='REF-01027' and retired_at is null` gives 3). It goes stale with the first reading it asks for, and no command sits beside it. GAP-1384 and the mining gap carry their commands; this one does not.

---

## What survived

- **REF-01274 authors and tier.** The seven authors match the payload letter for letter ("Equipo de elaboración de la guía (Técnicos de Rehabilitación de la ONCE): Rosa María Blanco Sanz, Laura Blanco Zárate, Soledad Luengo Jusdado, Gerardo Pastor Martínez, Manuel Rivero Coín, Rosario Rodríguez de Luengo, María Jesús Vicente Mosquete"). The coordinator is stored as contributor. The text does not say that its makers are blind, nor whom they asked ("encargó a un cualificado equipo de técnicos en rehabilitación"). Tier 2, not Co-1, is right. The BLIND grade note ("two years of their work") matches "Durante los dos últimos años".
- **REF-01276 at tier 5.** Its section 1 calls itself "criterios de flexibilidad", applied "bajo el criterio y responsabilidad del proyectista". It is a support paper to the code, not the code.
- **Relation 1636 (German 6 m beside Spanish 9 m).** The guide has "Sin descansillo, longitud máxima de 9 m" and "Pendiente ≤ 6% con longitud ≥ 6,00 m" (R/`86111410c893f159-full-text.txt` lines 439 to 442). The code has "la longitud del tramo será de 9 m, como máximo" (line 1607). Both are for ramps of at most 6 percent. The newly recorded Norwegian finding 11519 says longer is possible, not that shorter is worse.
- **Relation 1606's new text.** Rows 53 and 54 say what it says. The "whole 12 m" is the 40 feet of table 12 ("Wheelchair Users Who Completed 40 Feet").
- **Repairs that are mended.** Links 33999 and 34007 to 34009 now say indoors. Links 39650, 39651, 39654 and 39655 (tall people to 2.5 m) are retired, and the TALL answer is 2300 mm ○ from the Flemish rule that names them. Specifications 440, 446 and 430 are retired with no successor. Gate 102 now tells the two warnings (1051, 7412). Relation 1605 is withdrawn.
- **Admissions.** The three sources are admitted through run 36's searches 737, 738 and 745, not through the eight searches fired after reading.

## Not verified

- GAP-1379's rewritten figure, "65 of 67 disabled people without a wheelchair went 9 to 12 m up at 1:12 (REF-01005, table 11 B; no row holds it)". The saved text of that report is garbled at its tables and I did not find the number. It is a figure in prose with no row behind it.
- [NULL: the 363 translations of this run — not examined]
- [NULL: the 195 clauses of this run — not examined]
- [NULL: the 29 harm marks of this run — counted only, not read]
- [NULL: the 43 adjudication rationales — outcomes counted (40 NAMES-EXISTING, 3 NOT-OURS), rationales not read]
- [NULL: `p*_out.json`, `t*_out.json`, `q1_out.json` of the second readers — not read; only D/`reader-faults.md`]
- [NULL: economics and code — out of scope by the brief]

```json adversarial-findings
[
  {"lens": "L2-fidelity", "subject_table": "specifications", "subject_key": "525, 526, 527", "claim_attacked": "125 to 150 mm with the full mark is a fair answer on step height for blind and low-vision people", "method": "read 11571 in the handbook: it stands under Urbanismo 1.4.3 for stairs outdoors, tied in the same bullet to the rule 62 to 64 cm with no condition edge recorded; indoors the handbook says the riser is to approach 15 cm; the Danish street figure was kept out for being for streets; gate 102 itself says neither source asks for the range", "artefact": "retrieval-log/session_2026-12-27-research-run-37-reading/b702f34ca1162fdb-full-text.txt lines 2347, 3943 to 3950, 5680, 10351", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "S4-sequence", "subject_table": "source_value_extractions", "subject_key": "11742, 11739, 11743, 11749", "claim_attacked": "the comparator of 11742 was changed before turning room was worked out, and honestly", "method": "read specifications 473 to 475, written 02:15 with 11742 governing and retired 02:17 for the mended comparator; compared same-page rows left at equals: 11739 governs door width 900 to 900 mm in specifications 480 to 482, and the code gives 11743 and 11749 as a least and a most", "artefact": "scripts/migrations/data_20261227021848_2026-12-27-research-run-37-reading.sql", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L7-recognition", "subject_table": "extraction_lens_links", "subject_key": "A-STABLE links of 11730, 11731, 11733, 11734, 11806, 11868", "claim_attacked": "the groups given to this run's figures are ones the people named would recognise", "method": "read the six new A-STABLE reasons: all speak of people who walk with difficulty, the tie pass 66 finding 1338 sustained and GAP-1384 says is owed a reading", "artefact": "scripts/migrations/data_20261227021848_2026-12-27-research-run-37-reading.sql", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L8-query-shape", "subject_table": "search_executions", "subject_key": "758, 759", "claim_attacked": "the forward marks on REF-01274 and REF-01275 rest on a look-up of what cites them", "method": "read the saved payload meta: a full-text search of the title phrase; both notes say citing was not checked; citation_mining has forward=1 for both, the shape pass 66 sustained for execution 749", "artefact": "retrieval-log/session_2026-12-27-research-run-37-reading/aa5b31f67ff28389.json", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S3-containment", "subject_table": "adversarial_findings", "subject_key": "1338, 1342, 1343, 1344", "claim_attacked": "each finding of pass 66 called repaired is mended and the two rejections are sound", "method": "compared dispositions with rows at HEAD: 1342 and 1343 filed gaps only (10368 has no echo and 502 to 504 keep the full mark; 531 and 532 show 6000 mm without slope); rejection 1344 says the edges run to no slope figure while 11512 is a parameter 3 row and GAP-119 names that shape; specification 531 still calls the Brussels 500 mm the furthest", "artefact": "scripts/migrations/data_20261227013232_2026-12-27-value-session-4.sql", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L1-existence", "subject_table": "evidence_sources", "subject_key": "REF-01003", "claim_attacked": "a repository copy could not be fetched, so the source is paywalled", "method": "read the manifest for any attempt on the CiteSeerX location that the OpenAlex payload lists: none; the cell also says no open copy is named and that one is listed", "artefact": "retrieval-log/session_2026-12-27-research-run-37-reading/manifest.jsonl", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L3-independence", "subject_table": "source_value_extractions", "subject_key": "11756, 11749 and the other rows of REF-01275 with root REF-01027", "claim_attacked": "root_ref_id REF-01027 stands only where the same figure stands in the code held", "method": "sampled ten rooted figures in the code's saved text: eight stand; 5 cm is 45-55 mm in the code and the mirror is at most 0,90 m; GAP-1392 says the code was read by keyword only", "artefact": "retrieval-log/session_2026-12-02-ccr-ca753641-j4c63c/1bc0a3fe0bdf78f2-full-text.txt lines 3859 and 3889", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "base_parameters", "subject_key": "95", "claim_attacked": "REF-01276 states that a larger lifting platform is better", "method": "read note 1 to the table: smaller platforms are unusable by wheelchair users but usable by other people with reduced mobility; the rationale leaves out the second half and the sentence explains a least size", "artefact": "retrieval-log/session_2026-12-27-research-run-37-reading/b8a5930a99a339a5-full-text.txt lines 570 to 572", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "search_executions", "subject_key": "754; GAP-1395", "claim_attacked": "the notes say only what the saved lists show", "method": "compared all eight notes with their saved lists: 754 gives a year, 2022, and a subject, a mechanism for ramps, that the list does not hold; the gap repeats the year; the other notes match by title or address", "artefact": "retrieval-log/session_2026-12-27-research-run-37-reading/14cda8a30ea0e986.json", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L5-population", "subject_table": "extraction_lens_links", "subject_key": "context links of REF-01274 with the handbook reason, e.g. on 11597, 11605, 11606, 11607", "claim_attacked": "that the handbook is made for blind and low-vision people is reason enough on every row it stands on", "method": "grouped the run's link reasons: one sentence on 161 rows per group; read rows on bollard spacing and on a beach route that the source marks as from UNE 41512, where the reason ties nothing to the figure; 11597 and 11538 are filed as corridor width", "artefact": "retrieval-log/session_2026-12-27-research-run-37-reading/b702f34ca1162fdb-full-text.txt lines 5407 to 5409", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01274, REF-01276", "claim_attacked": "the ONCE handbook is tier 2 and not Co-1, and the ministry's support paper is tier 5 and not a code", "method": "read the edition page and the presentation: a team of the organisation's rehabilitation staff, no word on whether they are blind or whom they asked; read section 1 and 2 of the paper: criteria of flexibility applied on the designer's responsibility", "artefact": "retrieval-log/session_2026-12-27-research-run-37-reading/b702f34ca1162fdb-full-text.txt page 1 and page 9; and b8a5930a99a339a5-full-text.txt lines 66 to 84", "verdict": "SURVIVED"},
  {"lens": "L1-existence", "subject_table": "evidence_source_authors", "subject_key": "REF-01274", "claim_attacked": "the stored authors are the ones the payload names", "method": "compared the eight stored names with the edition page, letter for letter", "artefact": "retrieval-log/session_2026-12-27-research-run-37-reading/b702f34ca1162fdb-full-text.txt page 1", "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "extraction_relations", "subject_key": "1636, 1606", "claim_attacked": "the German 6 m and the Spanish 9 m are the same case, and relation 1606's new text says what the American rows say", "method": "read the guide's ramp lines and the code's clause on runs of accessible routes: both for ramps of at most 6 percent; read rows 53 and 54 and table 12 of the report for the 40 feet", "artefact": "retrieval-log/session_2026-12-27-research-run-37-reading/86111410c893f159-full-text.txt lines 439 to 442", "verdict": "SURVIVED"},
  {"lens": "S3-containment", "subject_table": "adversarial_findings", "subject_key": "1345", "claim_attacked": "the rejection of the finding on furthest figures is sound", "method": "checked each fact it gives: 7521 conditioned by relation 959, REF-01251 grey, 4316 and 2751 conditioned by relations 568 and 986", "artefact": "scripts/migrations/data_20261227013232_2026-12-27-value-session-4.sql", "verdict": "SURVIVED"},
  {"lens": "L6-contrary", "subject_table": "gaps", "subject_key": "GAP-1395", "claim_attacked": "the eight Spanish searches found no review, no measuring study and no occupational therapists' guide", "method": "read the eight saved lists against the gap: it claims no proof of absence and stages what lay nearer; the lists hold rules, news and advice pages as it says", "artefact": "retrieval-log/session_2026-12-27-research-run-37-reading/c44b5b34377618f6.json and the other seven lists", "verdict": "SURVIVED"},
  {"lens": "S1-harm-reached-row", "subject_table": "source_value_extractions", "subject_key": "the 29 harm-marked rows of this run", "claim_attacked": "each harm finding of this run reached the row and the answer it bears on", "method": "Not reached in the time given: the harm marks were counted but not read against their passages, and GAP-1391 on splayed corners was read only as a gap text.", "artefact": null, "verdict": "NOT-ATTACKED"}
]
```
