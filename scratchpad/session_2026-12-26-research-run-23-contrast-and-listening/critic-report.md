Critic's report, research run 23 (HEAD e630aff3). Read-only; nothing written. Paths: D = /home/user/guidebook/scratchpad/session_2026-12-26-research-run-23-contrast-and-listening/, R = /home/user/guidebook/retrieval-log/session_2026-12-26-research-run-23-contrast-and-listening/. Scripts I ran are in /tmp/critic23/ (x.py, y.py, z.py, w.py).

**Coverage, stated first because it limits everything below.** The ten minutes went on part A. Of part B I read only the two lines of run 22's `spot-repairs.jsonl` and the live rows of specifications 29 to 39. I did NOT read `data_20261226091017`, `data_20261226091041`, `qc-report.md`, `work/answers_compared.txt`, or any of value session 1's five migrations (`080237`, `080350`, `080612`, `081213`, `082306`). I cannot say whether each holds; they remain read by no critic. Also not read: `read_1_out.json`, `again_1_out.json`, the 15 `source_clauses`, the 22 `gap_occurrences`. No web search was made.

## Findings, worst first

**1. HIGH — extractions 7643 and 7654: findings about sighted people in goggles stored as this source's own primary measurement, linked to the low-vision lenses, and 7643 sits on parameter 8.**
- Rows: `source_value_extractions` 7643 (parameter_id 8, "The effects of target–background contrast were greater than the effects of lighting arrangement") and 7654 ("a coarse texture pattern on the ground plane detracted from performance"). Both carry `echo_of` (Legge 2010; Bochsler 2012), `root_type='measurement_primary'`, `measurement_paradigm='field_observation'`, `root_ref_id` NULL.
- The row's own `setting` says: "sighted people whose sight was blurred by goggles ... an earlier study of the same group (Legge and others 2010), not people with low vision".
- `extraction_lens_links` 26188–26190 and 26221–26223 attach them to BLIND / b210 / A-NOSIGHT, basis `context`, reason "Goggles stood in for low vision".
- The same run grades its other echoes differently: 7638, 7639, 7656, 7657 are all `root_type='untraced'`, `stated_unmeasured`.
- Failure case: 7643 is one of the two rows the brief says answers 15 and 17 will take in. A contrast finding measured on 48 sighted young adults (payload line 286–287: "48 normally sighted young adults with a mean age of 22 years") enters the low-vision answer as tier-1 primary measurement of REF-01244, whose own finding (7642) is the opposite. Candidate 864 (the Legge 2010 paper itself) is "Not read"; if admitted later the same data counts twice.
- Command: `python3 /tmp/critic23/x.py | grep -A4 -E '#7643|#7654'`; `python3 /tmp/critic23/y.py | grep -E "'extraction_id': (7643|7654)"`.

**2. MEDIUM — REF-01243 and REF-01244 are `metadata_quality='COMPLETE'` with no journal, volume, issue or page fields.**
- `evidence_sources`: `journal_name`, `volume`, `issue`, `pages_start`, `pages_end`, `author_count`, `first_author_last` are all NULL on both.
- The payloads state them: R/b9a1ca4b23a5581c-full-text.txt lines 44–45 "Gerontol Geriatr Med . 2015 Jul 8;1:2333721415591935"; R/a62cb7ae8d5158ae-full-text.txt line 112 "Investigative Ophthalmology & Visual Science, January 2013, Vol. 54, No. 1".
- Corpus check: 5 of 31 `journal_article` rows have `journal_name` NULL; these are two of the five. So the column is in use and the gate that set COMPLETE did not ask for it.
- `author_count_is_complete=0` on all three sources although full bylines are stored; I did not check whether 0 is the corpus default.

**3. MEDIUM — GAP-1168 says no occupational therapists' body was found; search 651's own note lists one, unopened.**
- GAP-1168: "no occupational therapists' body was found to say anything on listening systems (two searches of 2026-12-26). Thin, not proven absent."
- `search_executions` 651 `findings_note`: "a product of the Canadian association of occupational therapists (caot.ca, item 1201)".
- 651 staged one candidate, 876 (a student project). The CAOT item was neither staged nor given a reason for rejection. "Not found" is therefore "found and not opened".
- "two searches" is a hand-typed count; the two listening searches (642, 651) do exist, so it is true today.

**4. MEDIUM — parameter 8 is LRV contrast; the source's contrast is on an undefined scale, and the adjudication says so while filing it there anyway.**
- `base_parameters` 8 → TERM-011 "LRV contrast: Light Reflectance Value difference between adjacent surfaces".
- `term_adjudications` 1514, outcome NAMES-EXISTING: "on a scale the article does not define; the term is a difference of reflectance values". Alias 3620 is typed BROADER.
- 7642's setting: "(contrast 0.25) or black ones (0.82); how the contrast was reckoned is not said there". Payload line 330: "(contrast ¼ 0.25) or black (contrast ¼ 0.82)".
- Failure case: 0.25 and 0.82 will be read beside LRV-point figures under one parameter. GAP-1169 warns about the marked edge, not about the scale.

**5. MEDIUM — run 22's spot repair does not hold past the next recompute, by its own account (part B, partial).**
- `scratchpad/session_2026-12-26-research-run-22-reading/spot-repairs.jsonl`, both lines: `has_unverified_sources` set 1 → 0 by hand on specifications 29 and 31; reason: "the engine set the flag again ... it stood emptied by hand on the answer before".
- So this is at least the second hand-clearing; the engine restores it on each recompute (GAP-1144 open).
- The claim "no source the answer rests on is unverified" is not checkable from the row: `governing_refs` is NULL on all eleven of 29–39. I did not trace the sources by another route.
- `select count(*) from specifications where has_unverified_sources=1` returns 0 for the whole table.
- Unresolved observation, not a finding: specification 36 is `state='stated'` with `tier_basis='T4-6-only(regulatory_stratum_only)'`. I did not check whether the rules permit that.

**6. LOW-MEDIUM — retired extractions still carry relations; harm relations are doubled.**
- `extraction_relations` 969 (from 7651) and 976 (from 7658) remain, with identical quotes to 977 (from 7659) and 978 (from 7661). 7651 and 7658 are retired.
- Retired 7640, 7651, 7658 also have lens-link rows; I did not filter on the links' own `retired_at`, so those may be correctly retired.
- All 14 relations are `relation='insufficient'`, `to_kind='unnamed'`, `stated='unnamed'`. Relations 976/978 quote "The two most typical behaviors are either to avoid attending events" for `to_label` "Background noise", which the quote does not contain; 971 quotes "only 66% did so with stationary viewing" for "step down". I did not read the vocabulary's definitions, so I do not rule on the relation value.

**7. LOW-MEDIUM — search 643's note mislabels a result, and that result was not staged.**
- Note: "Also a paper in a Polish journal, 10.3766/jaaa.17128".
- R/f307f88e19ae4e66.json holds `https://www.thieme-connect.de/products/ejournals/abstract/10.3766/jaaa.17128` (Journal of the American Academy of Audiology) and, separately, one `journals.pan.pl` address.
- Candidates of 643 are 859 and 875 (the Polish file) only. The JAAA article, surfaced by a query on telecoil against microphone, has no candidate and no rejection reason.

**8. LOW — 7634 holds four figures in one qualitative cell, and the comparison row is stored nowhere.**
- `claimed_value`: "Speech test scores with t-coil M ± SD 84.44 ± 19.79 78.70 ± 20.61 97.73 ± 4.22 98.63 ± 3.05", `claim_type='qualitative'`, unit NULL.
- Payload Table 1 also gives the microphone row "64.36 ± 26.34 | 24.84 ± 20.38 | 94.68 ± 12.27 | 82.63 ± 26.39" and the self-confidence and effort rows. None appears in the value or setting of 7633 or 7634. The effect in noise (24.84 against 78.70) is the paper's main result.

**9. LOW — citation_mining EU-301 (REF-01242): forward mining stamped after the row.**
- Note: "[forward 2026-12-26 09:35] ... rewritten: The index was looked in afterwards"; row `updated_at` 09:33, `forward=1`. I did not find which artefact holds that lookup.

**10. LOW — term cells.**
- Alias 3618 'distance' (BROADER) → TERM-396 "distance between speaker and listener"; alias 3619 'electromagnetic interference' (BROADER) → TERM-398. A bare 'distance' now resolves to one specific distance.
- TERM-322 keeps canonical "consult with designers" with the definition widened to "or their organisations". The source runs the other way: "We call on venues, building planners: ... To consult with hard of hearing organisations".
- 7661 is on parameter 14 (a background noise level quantity) with a behaviour as its value and no level. The brief says it is read again after me.

**11. LOW — REF-01242 `scope='national'` for a European federation with `jurisdiction='EU'`; `metadata_quality='GREY'` beside tier 2.**

## Grades the brief asked about
- REF-01242 tier 2: holds against `references/project-standards.md` line 10572, which is an `[ASSUMPTION]` line; the scan note says "by the recorder's reading", which is honest.
- REF-01243 `high_control`, tier 1: not settled. I did not locate the definition of `high_control` (no match in `governance/*.md` or `scripts/dbcore.py`). What the payload says: "cross-sectional, experimental, and randomized repeated-measures design" (line 97); "Audiometric data on these participants were not available" (95); "7 participants of 12 returning for a second session" (102); "One drawback of this study was the lack of audiometric data" (359). All 16 tier-1 `clinical` rows in the corpus are `high_control`, so the scope may not discriminate at all.
- REF-01244 `high_control`: not attacked for the same reason.

## Nulls
- [NULL: all 35 extractions' `claim_text` against the three full-text files, whitespace- and hyphen-normalised — every quote is in its payload.]
- [NULL: REF-01242 title, publisher, year against R/e3738ed8b437e8ee-full-text.txt — match.]
- [NULL: REF-01244 byline against payload line 5 "Tiana M. Bochsler, Gordon E. Legge, Rachel Gage, and Christopher S. Kallie" — four authors, same order. REF-01243 positions 1, 4, 5 seen in the payload; positions 2 and 3 (Holmes, Kricos) not checked.]
- [NULL: result counts of searches 641, 643, 645, 652, 653 against saved lists — 18, 10, 19, 8, 54, all match. The other ten notes were not compared.]
- [NULL: REF-01244 mismatch note against payload lines 275 and 278 ("16-inch step", "not representative") — true. Ages not checked.]
- [NULL: live extractions without a lens link — none.]
- [NULL: owner rulings in `sessions/` on these topics — not searched; no claim of absence made.]

```json adversarial-findings
[
  {"lens": "L5-population", "subject_table": "source_value_extractions", "subject_key": "7643",
   "claim_attacked": "extractions 7643 and 7654 are primary measurements of REF-01244 that bear on blind and low-vision people",
   "method": "read echo_of, root_type, setting and the lens links 26188-26190 and 26221-26223 against payload lines 286-287 and against the root_type of the run's other echoes",
   "artefact": "retrieval-log/session_2026-12-26-research-run-23-contrast-and-listening/a62cb7ae8d5158ae-full-text.txt lines 286-287",
   "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L3-independence", "subject_table": "search_candidates", "subject_key": "864",
   "claim_attacked": "the Legge 2010 finding is held once",
   "method": "compared extraction 7643 (an echo of Legge 2010 filed as measurement_primary under REF-01244) with candidate 864, the unread paper itself",
   "artefact": "data/guidebook.db", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "evidence_sources", "subject_key": "REF-01243",
   "claim_attacked": "REF-01243 and REF-01244 carry complete bibliographic metadata (metadata_quality COMPLETE)",
   "method": "selected journal_name, volume, issue, pages_start, pages_end for both and compared with the journal lines of the payloads; counted journal_name NULL over all journal_article rows (5 of 31)",
   "artefact": "retrieval-log/session_2026-12-26-research-run-23-contrast-and-listening/b9a1ca4b23a5581c-full-text.txt lines 44-45",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L6-contrary", "subject_table": "gaps", "subject_key": "GAP-1168",
   "claim_attacked": "no occupational therapists' body was found to say anything on listening systems",
   "method": "read the findings_note of search 651, which lists a product of the Canadian association of occupational therapists, and the candidates of 651, which do not include it",
   "artefact": "data/guidebook.db", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": "term_adjudications", "subject_key": "1514",
   "claim_attacked": "the source's target-background contrast names the LRV contrast parameter (parameter 8)",
   "method": "compared the adjudication rationale and the setting of 7642 with the definition of TERM-011 and payload line 330",
   "artefact": "retrieval-log/session_2026-12-26-research-run-23-contrast-and-listening/a62cb7ae8d5158ae-full-text.txt line 330",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S3-containment", "subject_table": "specifications", "subject_key": "29",
   "claim_attacked": "run 22's spot repair of has_unverified_sources on specifications 29 and 31 holds",
   "method": "read both lines of spot-repairs.jsonl, whose reason says the engine sets the flag again at each recompute and that it had been cleared by hand before; read governing_refs on 29-39 (NULL on all)",
   "artefact": "scratchpad/session_2026-12-26-research-run-22-reading/spot-repairs.jsonl",
   "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S3-containment", "subject_table": "extraction_relations", "subject_key": "969",
   "claim_attacked": "retiring extractions 7651 and 7658 left nothing live behind them",
   "method": "joined extraction_relations of this session to retired extractions; 969 and 976 remain beside their replacements 977 and 978",
   "artefact": "data/guidebook.db", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L8-query-shape", "subject_table": "search_executions", "subject_key": "643",
   "claim_attacked": "the note on search 643 describes the saved list",
   "method": "searched the saved list for the DOI the note calls a Polish journal paper; it is a thieme-connect address of the Journal of the American Academy of Audiology, separate from the pan.pl result, and has no candidate",
   "artefact": "retrieval-log/session_2026-12-26-research-run-23-contrast-and-listening/f307f88e19ae4e66.json",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "7634",
   "claim_attacked": "the figures of REF-01243's Table 1 are carried by the extractions",
   "method": "standing subject 4: compared Table 1 in the payload with the value and setting of 7633 and 7634; the microphone, self-confidence and effort rows are in neither, and four figures share one qualitative cell",
   "artefact": "retrieval-log/session_2026-12-26-research-run-23-contrast-and-listening/b9a1ca4b23a5581c-full-text.txt lines 105-150",
   "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S4-sequence", "subject_table": "citation_mining", "subject_key": "EU-301",
   "claim_attacked": "forward mining of REF-01242 was done before forward=1 was recorded",
   "method": "compared the note's forward stamp (09:35, 'The index was looked in afterwards') with the row's updated_at (09:33)",
   "artefact": "data/guidebook.db", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01242",
   "claim_attacked": "a statement of a disability organisation is tier 2",
   "method": "git grep for OD-176 and read the owner answer and its assumption line",
   "artefact": "references/project-standards.md lines 10563-10574",
   "verdict": "SURVIVED"},
  {"lens": "L4-tier", "subject_table": "evidence_sources", "subject_key": "REF-01243",
   "claim_attacked": "a 12-person trial with no audiometric data, and a laboratory test, are high_control tier 1",
   "method": "I did not locate the definition of high_control in governance/*.md or scripts/dbcore.py within the time, so the grade could not be judged against a rule; the payload's own design and limitation sentences are quoted in the report.",
   "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "L1-existence", "subject_table": "search_admissions", "subject_key": "601",
   "claim_attacked": "REF-01242's admission edge to run 18's search 601 resolves to a search that listed it",
   "method": "read search 601's findings_note ('its position statement on telecoils') and confirmed that the artefacts of searches 639-653 exist on disk",
   "artefact": "retrieval-log/session_2026-12-26-research-run-23-contrast-and-listening/f307f88e19ae4e66.json and the other 14 saved lists",
   "verdict": "SURVIVED"},
  {"lens": "S1-harm-reached-row", "subject_table": "source_value_extractions", "subject_key": "7631",
   "claim_attacked": "the harms the statement names carry the harm mark",
   "method": "read the whole statement and compared its two warnings (Auracast not ready; removing telecoils too early) with harm_finding on 7631 and 7649",
   "artefact": "retrieval-log/session_2026-12-26-research-run-23-contrast-and-listening/e3738ed8b437e8ee-full-text.txt",
   "verdict": "SURVIVED"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "evidence_population_match", "subject_key": "session_2026-12-26-resea-REF-01244-BLIND",
   "claim_attacked": "the mismatch note (able to step up 16 inches; authors call the group unrepresentative) is true",
   "method": "searched the payload for both statements; the ages in the note were not checked",
   "artefact": "retrieval-log/session_2026-12-26-research-run-23-contrast-and-listening/a62cb7ae8d5158ae-full-text.txt lines 275 and 278",
   "verdict": "SURVIVED"},
  {"lens": "L7-recognition", "subject_table": "evidence_population_match", "subject_key": "session_2026-12-26-resea-REF-01242-DEAF",
   "claim_attacked": "a statement by the federation of hard of hearing people's own organisations is PROXY evidence for that population",
   "method": "read the grade and note against the source's 'Our network consists of national organisations for hard of hearing and deafened people'; whether an organisation's own statement is proxy or direct is a question of doctrine",
   "artefact": null, "verdict": "WITHHELD-FOR-OWNER"}
]
```
