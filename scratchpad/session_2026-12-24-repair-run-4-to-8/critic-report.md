Adversarial pass on `83b52e2` (tooling) and `dd18cb7` (data), branch `claude/repair-3-data`. Each commit has real defects: the engine change closes the finding path and leaves the claim path open on the same recorded fact, and the row judgements are inconsistent with the author's own rule in at least seven places.

Read-only throughout; scratch work is in `/tmp/critic`. One side effect I did not cause deliberately: the repository's command hook appended my Bash calls to `/home/user/guidebook/scratchpad/session_2026-12-24-repair-run-4-to-8/commands.jsonl` (now `M`) and created untracked `/home/user/guidebook/transcripts/harness_1a8664df/`. Look at both before committing.

## Findings, worst first

### 1. HIGH. A rule repeat still governs a cell through the claim path, and the data commit made one such row the sole basis of four cells
- **Artefact:** `/home/user/guidebook/scripts/assess/assess_cell.py`, `_no_rule_repeat` (wired into `gather_findings`, `gather_confirmers`, `_confirmed_bands` only; `gather_sources` is untouched). Rows 866, 688, 935.
- **Claim:** `RULE_VERSION` comment and the skill say a rule "is never counted twice"; brief-notes say parameter 66 simply changed.
- **Failure case, parameter 66 (path slope):**
  - Before: `66|MOB`, `66|d450`, `66|d465`, `66|A-REACH` were refused with OD-92 (referred to the owner: REF-01126 and REF-01135 state the same value with different markers).
  - Both rows repeat DIN 18040's 3 %. Row 935 (REF-01135, "(DIN 18040-3)") was made a silenced finding.
  - Row 866 (REF-01126, "Längsneigung maximal 3 %", `root_ref_id` REF-01040 = DIN 18040, printed in a column headed "Normkriterien") stayed a claim.
  - After: all four cells read `provisional ◐ T3-only, value_max 3.0, governing_refs [REF-01126], regulatory_stratum_only 0`. The owner question is gone from them and DIN's figure carries a tier 3 marker.
- **Second case:** row 688 (REF-01126, claim, `echo_of` 'DIN 18040-2', `root_type` committee_assertion, `root_ref_id` REF-01040) carries exactly the predicate's marker and still makes `3|d450` `provisional ◐ T3-only, 6.0`. Retired on a scratch copy, the cell is `pending` with no governing source.
- **Ran:** `/tmp/critic/cells_*.py` (the author's `cells.py`, paths adjusted) over four engine/row combinations; `/tmp/critic/claimpath.py` (determine with and without each echo-carrying claim).

### 2. HIGH. 60 more claims of REF-01126 are recorded as DIN 18040's by pointer and were left as claims; the same table shape in REF-01139 was made findings
- **Artefact:** `work/repair_repeats.py` (`ADOPTED` holds only 688 and 852); brief-notes "the study catalogue of REF-01126 (its own criteria, column headed 'Normkriterien')".
- **Failure case:** 62 live claims of REF-01126 (tier 3, clinical) have `root_type` committee_assertion and `root_ref_id` REF-01040. Only two carry `echo_of`. The held text (full-text PDF pp. 159 onward) heads the column "Normkriterien" beside "Frage laut Fragebogen": the column says whose criteria they are.
- **Inconsistency:** in REF-01139 the column "Norme IES" was made 15 findings and the neighbouring "Intensité suggérée" kept as claims.
- **Ruling fit:** the 2026-12-07 "T2" answer is recorded as covering a disability organisation's publication "and nothing wider", and its ACTION (2) leaves the root question unsettled. REF-01126 is a state-commissioned study, not such an organisation.
- **Why the screen missed them:** it keyed on wording and `echo_of`; these rows are keyed by `root_ref_id`.
- **Ran:** `select … where figure_role in ('claim','derived') and tier<=3 and root_ref_id<>ref_id` (86 rows: 62 REF-01126, 24 REF-01147, which is out of scope).

### 3. MEDIUM. The engine change decides more than the cited rulings settle
- **Artefact:** `_no_rule_repeat` docstring.
- **What the rulings say:**
  - 2026-09-13 and OR-19 concern a grey tier 3 source whose value equals a code's. It is regulatory stratum, not an independent root, "without being re-tiered", rebuttable.
  - 2026-09-16 says findings supply direction because they examine impacts. It says nothing about a reported rule.
- **What the predicate does:** it removes direction and confirmation at every tier. Live, 91 rows are silenced: 68 tier 2, 23 tier 3 (`group by tier`).
- **Confirmation:** the 2026-09-13 upgrade ruling ("a code value confirmed by research is upgraded") is narrowed. A confirming row that names the code it confirms and is rooted committee_assertion can no longer confirm. There are 0 live `confirms` edges from the 91 rows, so this is unproven, not clean.
- **Same rationale, opposite treatment:** "examined nobody" applies equally to an `untraced` repeat of a manufacturer or guidance body (Pressalit, ArjoHuntleigh, Schweizer Fachstelle, Leitfaden barrierefreies Bauen; 12 rows of REF-01126), which still supply direction at tier 3. No live cell moves on them today (`/tmp/critic/dirpath.py`: 34 rows tried, 0 cell changes).
- **By pointer:** the predicate reads `echo_of` only. A rule-rooted finding that points with `root_ref_id` and names no work is not silenced, and the new test asserts that. 0 live rows have that shape.

### 4. MEDIUM. Seven rows judged against the author's own rule
Rule applied: reported is a finding; asked for by the source itself is a claim, even when taken from a norm.

| Row | Source | Held text | Problem |
|---|---|---|---|
| 907 | REF-01133 | Section 14: "…dürfen eine maximale Höhendifferenz von 50 mm nicht überschreiten", no attribution | The report's own demand. Made a silenced finding on an OR-19 presumption; OR-19 says "without being re-tiered" and does not change a role. Compare 403, kept a claim. |
| 936 | REF-01135 | "Die Klassifikation der Steigungen wurde in Anlehnung an die DIN 18040-3 … (6 %)" | The study's own method threshold, not a report of DIN. Compare 101 ("the method reproduces the figures of that order"), kept a claim. |
| 365 | REF-01058 | "classrooms … should have a reverberation time of close to 0.4 s (Crandell & Smaldino, 2000)" | Own-voice "should" with a citation. Compare 1002 in `ADOPTED` ("asks for it in its own words and credits the named work"). |
| 610 | REF-01121 (Co-1) | "Haptische Signale … sind davon explizit ausgenommen, da … (Enthinderungsselbsthilfe, 2008)" | Same shape as 1002, same handbook; made a finding with root `untraced`. The cited work is an autistic self-help group's text; the row's own note says it is staged as REF-01122. |
| 794 | REF-01127 | "bodengleicher Dusche 1,50 m x 1,50 m … gemäß freigegebener Planung", in the VERTRAGSSOLL column | The figure is the approved plan's; `echo_of` says DIN 18040-2 with root committee_assertion. |
| 2238, 2248 | REF-01173 | "behöver toalettstolens framkant finnas ca 70 cm…"; "Det innebär också att handtaget … kommer ca 70 cm från hörn vilket är behovet…" | The respondent's own functional reasoning, not credited to SS 91 42 21 in the sentence. `RULES_ALREADY` set committee_assertion on 38 rows under one blanket reason, though the module docstring says each row was judged against the held text. Both are now silenced. |

- **Knock-on:** the handling of 366/365 took `14|DEAF` from `stated ● T2` to `pending`.
- **Ran:** `/tmp/critic/ctx.py <ids>` (`locate_quote` plus raw context).

### 5. MEDIUM. The 0 / 16 / 3 claim is true only on the seven fields `cells.py` compares
- **Reproduced:** 0, 16 and 3 of 605.
- **Failure case:** `cells.py` filters to a hard-coded key list, four of which the engine never returns. Compared on every non-link field, the new engine over the new rows moves 91 cells:
  - `n_findings_left_out` on 91, `n_finding_sources` on 37, `n_finding_anchors` on 23.
  - The three named cells also flip `regulatory_stratum_only` 0 to 1, a stored column the notes do not mention.
  - At least twelve cells lose their only finding anchor (1 to 0). Four of them are `stated`: `13|MOB`, `13|d465`, `13|A-EFFORT`, `91|d530`.
- **Ran:** `/tmp/critic/cellsfull_{main,new}.py`.

### 6. MEDIUM. The data commit reverses a REPAIRED adversarial disposition with no record
- **Artefact:** rows 1286 to 1314 (the 15 IES rows); `adversarial_findings` 588.
- **Failure case:** each row's notes read `finding -> claim (… Critic, pass 27, finding 588)` followed by `claim -> finding (GAP-864 …)`, both dated 2026-12-24. Finding 588 still shows `REPAIRED`, with `disposition_ref` naming the run-5 migration whose effect is now undone.
- **Ran:** notes of 1286; `select * from adversarial_findings where finding_id=588`.

### 7. MEDIUM. `amend-extraction` can now write a false origin that the engine acts on
- **Artefact:** `/home/user/guidebook/scripts/db.py`, `_NOT_AMENDABLE_SVE`, `_CLEARABLE_SVE`, `amend_extraction`.
- **Failure cases, on `/tmp/critic/x.db`:**
  - `--field echo_of --value "ADA Standards"` then `--field root_type --value committee_assertion` on row 47 (REF-00979, tier 1, measured, `root_ref_id` = itself): both accepted. The engine's reason line then reads "it only repeats a rule (ADA Standards)", with `root_ref_id` still pointing at the study. Nothing checks the named work against the quote or the source.
  - `--field echo_of --value ""` empties the cell without `--clear`; the mutually exclusive group does not stop it.
  - `--field source_section --value "Chapter 99, p. 9999"` accepted on rows 47 and 64. Every other locator stays "checked against the file when the row was written"; the prose locator is now free text. The decision cited for the old refusal (D-0168) was narrowed by OR-3 for value, unit and empty setting only.
- **Guard without a subject:** the live-determination guard for the two new `ENGINE_EXTRACTION_COLUMNS` has no live subject; all 8 specifications are retired.

### 8. MEDIUM. `correct-cell` clears a harm flag and asserts a resolved locator on a reason alone
- **Artefact:** `_CORRECTABLE_CELLS["search_candidates"]`.
- **Failure cases:** `--row 2 --set harm_finding=0` accepted on a candidate whose note begins "Real Co-1 material carrying a harm finding". `--row 90 --set locator_status=RESOLVED` accepted with no retrieval.
- **Test:** IR-25 asserts only that the write succeeds (0 to 1); no case can go red on a wrong write.

### 9. MEDIUM. `correct-cell` rewrites a population-match note and drops the old sample size
- **Artefact:** `correct_cell`, the line `kept, line = (sets[trail], f"rewritten: {reason}") if trail in sets else …`.
- **Failure case:** `--table evidence_population_match --set sample_size=7000 --set "mismatch_note=wheelchair users with ten years of experience"` was accepted. The cell now reads "… || CORRECTED … rewritten: critic scratch". The old `sample_size` is recorded nowhere in the row, because the whole trail line is replaced whenever the note is among the sets; the docstring says the replaced value is kept.
- **Also:** `connections.description` was overwritten the same way, with the ledger line appended inside the description text.

### 10. LOW. The skill wording states an absolute that finding 1 falsifies and leaves two cases unsaid
- **Artefact:** `/home/user/guidebook/skills/run-pipeline_SKILL.md`, the paragraph "A figure the source only reports is a `finding`".
- **Failure cases:**
  - "so a rule is never counted twice" is false through the claim path it prescribes two sentences later.
  - A table of other bodies' values: a guidance body or manufacturer is not "a standard, code or rule", so it gets `untraced` and supplies direction.
  - An adopter is told "`--root-ref-id` or `--echo-of`" and no root type; the engine reads `echo_of` only.
  - A review's own pooled conclusion is not distinguished from a quoted study result.
  - The 2026-12-07 answer is cited for "a source", wider than its recorded scope.

### 11. LOW. The French length reading accepts figures the quote does not state
- **Artefact:** `_require_stated_numbers`, the added regex (excludes only `mm`; applies in every language).
- **Failure case:** accepted 6.12 from "une rampe de 6 m 12 % de pente", 9.12 from "a ramp of 9 m 12 degrees", 15.30 from "portée 15 m 30 dB", 3.10 from "3 m 10 places". Test T008-53 covers only "2 m 10 mm".

### 12. LOW. The context-map deletion left an empty battery and a CI job that can never run
- **Artefact:** `/home/user/guidebook/governance/check-registry.yaml` (`batteries: render` still declared, 0 checks); `/home/user/guidebook/.github/workflows/ci.yml` job `render`; `/home/user/guidebook/architecture/meta-scripts-spec.md` lines 405 and 605.
- **Failure case:** `context_map_fresh` was the battery's only check. `run_checks.py --battery render --kinds data --github` now exits 2 (NOTHING-SELECTED). CI does not break, because `--print-plan` derives wanted batteries from active checks, so the job is dead rather than red. The spec still names `context_map_fresh` and `context_map.py:59`.

### 13. LOW. Smaller items
- GAP-864's own query returns 27 claims with `echo_of`; `ADOPTED` covers 19 and the notes name REF-01156's four. Rows 668 to 671 (REF-01119) have no recorded judgement. Row 598 (same source, note: "the figure is DIN 4109's or DIN 18041's, repeated by the guide") has no `echo_of`. Row 906 (REF-01133, "werden … mit einem Quergefälle von max. 2% ausgeführt") describes practice and is a claim.
- `echo_of` 'DIN 18040-2', 'SIA 500 (SN 521 500)' and 'la norme handicapé' sit beside a `root_ref_id` that already points at the held work: one fact in two cells (rule 5).
- Row 736 ("DB 1200") is credited to Schweizer Fachstelle; the picture shows DB 1200 under Arjo-Huntleigh as well.
- T061-20 runs under `if head:` with no skip record.
- With one render held, `_refuse_exempt_with_body` accepts any reason. I found no single-render source from REF-01100 up, so that branch had no live subject in that range; the rest of the corpus was not checked.
- `is_log_search` treats any Bash line carrying both flag strings as `log-search`, whatever the command is.
- Both commits sit on one branch. Rule 10 wants tooling merged before data; I did not check the PR state.
- GAP-864 and GAP-872 are still OPEN.

## Nulls
- `[NULL: Table 1 of REF-01126, picture p0016, 13 rows against columns — examined, every value stands under the column named; the 736 ambiguity is in item 13]`
- `[NULL: REF-01139 Tableau 1 column order, read from the held text (no page render held) — examined, the 15 odd-id rows are the "Norme IES" column]`
- `[NULL: groups iso, ryhl, graham, review, home, mangel 782-784, sia, sn, tsi, din3 935, norme, walter, abnt, asha, pressalit, tek — held text read around each quote, the source reports the figure and the work named is the one it names; lths 1676 was located scoped but its context was not printed]`
- `[NULL: containment — every table of the pre-commit and post-commit databases diffed; only 135 rows of source_value_extractions and one data_migrations row moved; the 135 are exactly FOUND, RULES_ALREADY and ADOPTED]`
- `[NULL: new REPEAT tests — with assess_cell.py reverted in a copy, two of four go red; the other two are guards and pass in both]`
- `[NULL: harm — 0 of the 91 silenced rows carry harm_finding]`
- `[NULL: readers of governance/context-map.yaml — git grep over the tree at dd18cb7, no code, hook, workflow, skill or agent reads it; --selftest passes]`
- `[NULL: dropped --value-as-written — the exemption branch never reaches the wording check, so no exemption marker is lost]`
- `[NULL: "no live determination exists" — 8 specifications, all retired]`
- T117-11 failed in my scratch trees with and without the change; they hold no `retrieval-log/`, so I attribute nothing to the diff.

```json adversarial-findings
[
  {"lens": "L3-independence", "subject_table": "source_value_extractions", "subject_key": "866",
   "claim_attacked": "after GAP-872 a rule's figure is never counted through a source that only repeats it",
   "method": "ran the author's cells.py over four engine and row combinations and determine() with and without each echo-carrying claim: row 866 (REF-01126, root_ref_id REF-01040, column headed Normkriterien) is the sole governing source of 66|MOB, 66|d450, 66|d465 and 66|A-REACH at provisional T3-only 3.0 once row 935 (the same DIN 3 %) was silenced, and the OD-92 refusal is gone; row 688 does the same for 3|d450",
   "artefact": "scripts/assess/assess_cell.py and scripts/migrations/data_20261224155606_2026-12-24-repair-run-4-to-8.sql", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L8-query-shape", "subject_table": "source_value_extractions", "subject_key": "687-692 and the other REF-01126 rows with root_ref_id REF-01040",
   "claim_attacked": "every claim of a tier 1 to 3 source that only repeats another work was found and judged",
   "method": "queried claims whose root_ref_id names another held work instead of screening wording or echo_of: 60 claims of REF-01126 point at DIN 18040 with no echo_of, stand in a column headed Normkriterien, and were left as claims while the Norme IES column of REF-01139 was made findings",
   "artefact": "scratchpad/session_2026-12-24-repair-run-4-to-8/work/repair_repeats.py and retrieval-log/session_2026-12-23-research-run-2-topics-de/df8c04fbf53ffc69-full-text.txt PDF p. 159", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L4-tier", "subject_table": null, "subject_key": "_no_rule_repeat",
   "claim_attacked": "the engine change is settled by the rulings of 2026-09-13, 2026-09-16 and OR-19 and evidence-architecture 4.5",
   "method": "read the four texts against the predicate: the rulings concern a grey tier 3 source's value and independence, without re-tiering; the predicate removes direction and confirmation at every tier (68 of the 91 silenced rows are tier 2), reads echo_of but not root_ref_id, and leaves an untraced repeat of a guidance body supplying direction",
   "artefact": "scripts/assess/assess_cell.py", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L4-tier", "subject_table": "source_value_extractions", "subject_key": "1108",
   "claim_attacked": "a tier 2 organisation's criterion marked as taken from a building code may stand as stated at the full marker on that code's value",
   "method": "determine() gives 24|BLIND stated, full marker, T2, 13 mm on REF-01139 alone for a figure the source marks (C); the 2026-12-07 answer leaves the root of such figures unsettled in its ACTION (2), so which marker an adopted norm carries is the owner's to rule",
   "artefact": "references/project-standards.md", "verdict": "WITHHELD-FOR-OWNER"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "907, 936, 365, 610, 794",
   "claim_attacked": "each of the 78 rows made a finding reports another work's figure and does not ask for it itself, and names the right work",
   "method": "read the held text around the quotation with locate_quote for a sample covering every group: 907 is the report's own unattributed demand, 936 the study's own classification threshold, 365 and 610 own-voice statements with a citation (the shape of 1002, kept a claim), 794 a figure of the approved plan",
   "artefact": "retrieval-log/session_2026-12-24-research-run-3-parameter/21b00e9c47232047-full-text.txt and the full texts of REF-01135, REF-01058, REF-01121, REF-01127", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L7-recognition", "subject_table": "source_value_extractions", "subject_key": "2238, 2248",
   "claim_attacked": "each of the 38 findings given the rule root type states a building rule's or a standard's figure",
   "method": "read pp. 18-19 of the consultation response: both sentences are the respondent's own functional reasoning (about 70 cm, 'which is the need'), not credited to SS 91 42 21; one blanket reason covers all 38 rows and the engine now silences both",
   "artefact": "retrieval-log/session_2026-12-24-research-run-8-sweden/9dbbb4b9a6c78141-full-text.txt pp. 18-19", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L6-contrary", "subject_table": null, "subject_key": "work/cells.py",
   "claim_attacked": "over 605 single-lens cells the engine change alters 0 cells on the old rows and 3 on the new ones",
   "method": "reproduced 0, 16 and 3 on the seven fields cells.py compares, then compared every non-link field: 91 cells move, 37 lose finding sources, 23 lose finding anchors (at least twelve to zero, four of them stated), and the three named cells also flip regulatory_stratum_only",
   "artefact": "scratchpad/session_2026-12-24-repair-run-4-to-8/work/cells.py", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S4-sequence", "subject_table": "adversarial_findings", "subject_key": "588",
   "claim_attacked": "the recorded disposition of every earlier finding on these rows still describes them",
   "method": "read the notes of rows 1286 to 1314: finding to claim under pass 27 finding 588, then claim to finding in this commit, same day; finding 588 still reads REPAIRED and points at the migration now undone",
   "artefact": "scripts/migrations/data_20261224155606_2026-12-24-repair-run-4-to-8.sql", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L1-existence", "subject_table": "source_value_extractions", "subject_key": "47, 64 on a scratch copy",
   "claim_attacked": "amend-extraction's new fields cannot write an origin or a place that does not exist",
   "method": "on /tmp/critic/x.db: echo_of 'ADA Standards' and root_type committee_assertion accepted on a tier 1 measured finding rooted in itself, after which the engine reports it as a rule repeat; --value '' emptied echo_of without --clear; source_section 'Chapter 99, p. 9999' accepted on two rows",
   "artefact": "scripts/db.py", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S1-harm-reached-row", "subject_table": "search_candidates", "subject_key": "2 on a scratch copy",
   "claim_attacked": "correct-cell's new tables let through nothing that was rightly refused",
   "method": "on /tmp/critic/x.db: harm_finding set from 1 to 0 on a candidate noted as Co-1 material carrying a harm finding, and locator_status set to RESOLVED on candidate 90 with no retrieval, each on a free reason; test IR-25 asserts only that such writes succeed",
   "artefact": "scripts/db.py and scripts/tests/test_issue_register.py", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "evidence_population_match", "subject_key": "session_2026-09-16-resea-REF-00983-MOB on a scratch copy",
   "claim_attacked": "correct-cell keeps the value it replaces in the row's dated notes",
   "method": "on /tmp/critic/x.db: set sample_size 7000 and a new mismatch_note in one call; the cell keeps only 'rewritten: <reason>', the old sample_size is recorded nowhere in the row, and nothing compares either value with the payload; connections.description is overwritten the same way with the ledger line inside the text",
   "artefact": "scripts/db.py", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L2-fidelity", "subject_table": null, "subject_key": "skills/run-pipeline_SKILL.md",
   "claim_attacked": "a research run following the new wording handles a review, a table of other bodies' values and a guideline that adopts a norm correctly",
   "method": "read the paragraph against the predicate and finding 1: 'a rule is never counted twice' is false through the claim it prescribes for an adopter, a guidance body's column gets untraced and supplies direction, the adopter's root type is not stated, and '--root-ref-id or --echo-of' names a pointer the engine does not read",
   "artefact": "skills/run-pipeline_SKILL.md", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L2-fidelity", "subject_table": null, "subject_key": "_require_stated_numbers",
   "claim_attacked": "the French length reading admits only a length written as metres and centimetres",
   "method": "called the function directly: 6.12 accepted from '6 m 12 %', 9.12 from '9 m 12 degrees', 15.30 from '15 m 30 dB', 3.10 from '3 m 10 places'; only 'mm' is excluded",
   "artefact": "scripts/db.py", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S3-containment", "subject_table": null, "subject_key": "governance/check-registry.yaml battery render",
   "claim_attacked": "deleting the context map, its generator and its check left nothing behind",
   "method": "git grep at dd18cb7 and run_checks.py: no code reads the YAML and the selftest passes, but the render battery is declared with no check, --battery render exits 2, ci.yml keeps a render job that can never be selected, and meta-scripts-spec.md lines 405 and 605 still name the check and the script",
   "artefact": "governance/check-registry.yaml and .github/workflows/ci.yml", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L6-contrary", "subject_table": "source_value_extractions", "subject_key": "668-671, 598, 906",
   "claim_attacked": "every row GAP-864's own two queries return has a recorded judgement",
   "method": "re-ran both queries of the gap's description and crossed the result with FOUND, ADOPTED and the brief notes: four echo-carrying claims of REF-01119 are judged nowhere, 598 is noted as a repeated DIN figure with no echo_of, 906 describes practice and is a claim",
   "artefact": "scratchpad/session_2026-12-24-repair-run-4-to-8/work/repair_repeats.py", "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "S3-containment", "subject_table": "source_value_extractions", "subject_key": "the 135 updated rows",
   "claim_attacked": "the data migration moved only the rows of FOUND, RULES_ALREADY and ADOPTED",
   "method": "diffed every table of the database at d3e221e against the one at dd18cb7 row by row: 135 rows of source_value_extractions and one data_migrations row differ, the ids equal the three lists, and only figure_role, echo_of, root_type, notes and the two stamps changed",
   "artefact": "scripts/migrations/data_20261224155606_2026-12-24-repair-run-4-to-8.sql", "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": "source_value_extractions", "subject_key": "736-744, 891, 892, 1045, 1046 and 1286-1314 odd",
   "claim_attacked": "each Table 1 value of REF-01126 stands under the column named in echo_of, and the 15 IES rows are the Norme IES column",
   "method": "read the page picture cell by cell against the 13 rows and the held text of Tableau 1 against the 15 rows; all agree, DB 1200 of row 736 standing under two columns",
   "artefact": "retrieval-log/session_2026-12-23-research-run-2-topics-de/df8c04fbf53ffc69.p0016.png and retrieval-log/session_2026-12-24-research-run-4-can-fr/ecf9d5598a07a766-full-text.txt", "verdict": "SURVIVED"},
  {"lens": "L1-existence", "subject_table": null, "subject_key": "REPEAT cases of test_assess_cell_pilot.py",
   "claim_attacked": "the new engine tests have a subject and go red without the change",
   "method": "ran the test file in a copy of the 83b52e2 tree with assess_cell.py reverted to d3e221e: the two silencing cases fail and the two guard cases pass; with the change all four pass",
   "artefact": "scripts/tests/test_assess_cell_pilot.py", "verdict": "SURVIVED"},
  {"lens": "S1-harm-reached-row", "subject_table": "source_value_extractions", "subject_key": "the 91 silenced findings",
   "claim_attacked": "no harm finding is silenced by the new predicate",
   "method": "summed harm_finding over live findings with echo_of and root_type committee_assertion: 0 of 91, and no relation edge other than one condition_on leaves or reaches them",
   "artefact": "scripts/migrations/data_20261224155606_2026-12-24-repair-run-4-to-8.sql", "verdict": "SURVIVED"},
  {"lens": "L5-population", "subject_table": null, "subject_key": null,
   "claim_attacked": "the population grades and lens links of the re-roled rows are still honest",
   "method": "Not attacked: the diff changes no lens link and no evidence_population_match row (shown by the containment diff), and the grades of seven of the sources involved are open owner questions excluded from this pass.",
   "artefact": null, "verdict": "NOT-ATTACKED"}
]
```