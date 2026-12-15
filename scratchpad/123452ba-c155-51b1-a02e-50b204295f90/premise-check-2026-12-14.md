# Premise check, pipeline and stages: consolidated report, 2026-12-14

Scope: PIPELINE and each STAGE, under `.claude/skills/premise-check`. Nine Opus-class agents, one per unit, each on its
own scratch copy of `data/guidebook.db` (origin sha256 `d6b71054…f89f8ee`, user_version 171). The canonical database's
sha256 was the same before and after (checked at close; `git diff origin/main -- data/guidebook.db` empty).
O (the ordinary account) is the standing design `workplan/2026-12-14-all-direction-pipeline-design.md`, read through its
Corrections block, for every unit. **No prediction was blind.** Nothing was emitted as a migration, committed to data,
or filed as a gap. The agents' tables are reproduced in condensed form; they are model reports, and only the items
marked "checked here" were re-run by the orchestrating session.

## Verdict

The pipeline does not meet its premise at the hand-over into specification, and it has nothing at render. On the
committed database no parameter carries live rows through all seven stages: there are no live determinations (8 rows,
all retired). Where the engine does compute, the most common answer is a full-strength mark beside no value. What does
hold: a search without a prior expectation is refused; a figure's digits must appear in its passage; a passage must be
in the retrieved copy; code-only evidence is never marked ●; the same rows give byte-identical determinations; tier does
not change with language; the lens rule (at least one of three) holds.

## Worst findings across the units, ranked

1. **INVERTED, evidence/judgment.** One `amend-source` call moved statutory code REF-01010 from tier 6 to tier 1; a
   free-text warrant made a source Co-1 with no co-producer row (judgment J3a/J3b).
2. **DEPARTS, evidence/base (found at render); FIXED by PR #266 (merged 2026-12-15; the pointer audit now passes).** Translations pointed at the wrong rows. Re-checked with the project's own method
   (`dbcore.read_cell` and `db.py translation_sha256`): every mismatching current row has status `translated`, none is `reviewed`,
   and each stored hash equals the hash of a different extraction's cell. Cause: a merge that renumbered extraction ids
   (commit 7c1bdeea) did not update `translations.source_row_key`, a text pointer with no foreign key: a missed caller sweep
   (rule 4). The only display path already shows reviewed rows only and nulls an original whose hash changed. Re-derive the
   count rather than trust one: group `translations` by current, status and hash match.
3. **DEPARTS, research.** `db.py cell_status` counts a search as "examined, empty" when nothing was admitted, not when
   nothing was found. *Checked here:* most non-deferred searches that found results admitted none (count
   `search_executions` where `deferred_reason` is null, `results_found > 0` and `coalesce(results_admitted, 0) = 0`). The
   OD-138(4) gap in the ledger is a sibling: a search classed `query_shape_failure` is also counted empty.
4. **DEPARTS, specification and pipeline.** For parameters with no recorded direction of benefit, the engine writes
   "stated ●" or "provisional" with no value and no gap (11 of 23 computed answers at ● with no value; 21 of 23 with
   no value). Only 3 of 21 parameters carry a direction; query: `select count(*) from base_parameters where
   accessibility_direction is null`. `run-pipeline` §6 says such a cell stays `pending` with a gap.
5. **DEPARTS, evidence.** An invented co-author is accepted and flagged afterwards by an advisory check; dropping a
   Co-1 co-producer is not detectable at all (CLAUDE.md §5(c), still open). The same source was admitted three times;
   a figure marked contradicted leaves the determination unchanged.
6. **DEPARTS, judgment/pipeline.** A non-English figure can be judged and can govern an answer before any English
   rendering exists (re-derive: live extractions whose source language is not English or unknown and that have no current translated or reviewed translation). 12 of 12 live non-English
   qualitative rows hold an English value the passage does not contain.
7. **DEPARTS, Co-1 credit.** Co-producers exist only in prose cells (`co1_provenance`); `evidence_source_authors.role` has
   no co-producer value; REF-01084 is Co-1 at tier 1 while its own warrant says the bytes do not state the authors are
   blind.
8. **INERT, synthesis.** Nothing synthesis writes (connections, conflicts) is read by any later stage; both tables hold 0
   rows. Independence counts sources or hand-typed roots, not author groups. Conflicts exist only if an agent notices
   them. Any session can write synthesis text; `opus_reviewed` is hard-coded 0.
9. **ASSERTED, render.** No specification renderer, render table, snapshot, first-screen curation, or vetting page has an
   owner in code. `scripts/generate/` holds the context map and the table browser only.
10. **DEPARTS, base.** An ICF code or title absent from the fetched WHO file is accepted (as unverified). In the
    canonical database 108 of 110 current reviewed translations were reviewed in the session that created them, 90 under
    the translator's name plus a suffix. `set-pair-scope` discards its warrant. No degrees unit exists.
11. **DEPARTS, research.** Ordering (Co-1/T2/Co-2 before T1) and "prior written before the run" are unenforced; exclusion
    reasons are optional; one work found in two languages becomes several candidates; "done" for research has no test.
12. **INERT, specification return.** A thin basis owes research but leaves no gap row. One `derivation_sha` covers two
    different published values when a direction is recorded afterwards.

## Per-stage verdicts

| Unit | Verdict | First break |
|---|---|---|
| base | Mostly follows; 4 links depart | ICF/name not in the fetched file accepted; reviewer can be the translating session |
| research | Partly follows | Order, plan-before-run, de-duplication, "done" unenforced; `cell_status` inverted |
| evidence | Does not keep its boundary promise | Write-time acceptance of invented author and of dropped Co-1 co-producer |
| judgment | Departs | Source type reclassed to T1/Co-1 in one call; judged before translation |
| synthesis | Departs | Exit INERT; independence not by author group; conflicts never detected |
| specification | Keeps three of four promises | Value-less "stated ●" on the ordinary path |
| render | Does not meet premise | No page exists; a display path exists for translations and guards a changed original |
| pipeline | Departs at hand-over into specification | No parameter reaches specification live; ramp gradient × mobility refused on OD-92/99/100 |

## The 17 orphan jurisdiction codes (separate unit)

All 17 are ISO 3166-1 alpha-2 countries (AR AT CL CO CR CY EC ET GH GT MA MX PE PH TH TZ UY), every pair already
`scoped-out`, created by `session_2026-07-24-research-matrix-completion`. OD-46 (`references/project-standards.md`,
under "Owner ratification 2026-11-19") ruled "admit as declared, scoped-out codes", status answered; #256 and the
2026-12-02 entry called them open in error. `db.py add-jurisdiction` refuses because the approving ledger entry must name
each code and OD-46's does not (dry run on a scratch copy: `does not name 'GH'`). Effect: a source or lead from these
countries cannot be recorded with its country. No view, key or table is degraded; `jurisdiction_db_vocabulary` exempts
`lang_jur_map`, with a reason OD-46 has made stale. UN M49 names fetched to `retrieval-log/session_2026-12-14-lang-jur-map-codes/`
(Tanzania's M49 form is "United Republic of Tanzania"; held names use short forms). No migration was prepared.
`[UNVERIFIED]` the names of the 37 held codes were written without a retrieval I could find.

## Maintainer's fixes (listed, not built)

Rule 10 applies: tooling in tooling-only PRs, research rows apart. In order of what wrong thing reaches the book:

- Engine writes `pending` plus a gap naming `set-parameter-direction` when no direction exists; `v_best_practice` excludes
  or flags no-value rows; thin links file a gap.
- `amend-source` refuses a code/standard/guideline moving to a tier-T1–T3 evidence type; Co-1 requires a credited
  co-producer row with locator and a co-producer role.
- `add-source` runs the author-presence diff and refuses duplicates by URL/DOI/title; contradicted figures are excluded.
- Retire and re-request the translations whose stored hash disagrees with their row, sweep `source_row_key` after any renumbering (rule 4); `translations --show` already refuses a row whose stored hash
  differs from its original; refuse a reviewer equal to the translating session or model; refuse a translation identical to
  its original.
- Refuse a non-English passage with no current translation at `add-lens-link`/`add-extraction`, or have the engine exclude
  it with a stated reason.
- `cell_status` splits on `results_found`; candidate de-duplication; exclusion reasons from a CHECK vocabulary; order
  refusal for T1 before Co-1/T2/Co-2.
- Refuse an ICF code/title not in the fetched payload; store the approval heading, session and date on scope changes;
  degrees unit; CHECK on `terms.domain`.
- Synthesis: lens-range overlap view; author-group independence; model check or drop `opus_reviewed`; refuse unadmitted
  members; lens columns on `conflicts`; re-entry carriers.
- Stale prose: `run-pipeline` §7 "waits on the owner (OW-1b)" (OD-12 resolved it); the contract's base re-entry list;
  run-pipeline "until scope_status is recorded"; #256's and the 2026-12-02 entry's "17 codes open".
- Glossary: entries missing for judgment, soundness, conflict, finding, connection, first screen, provenance, dissent,
  research, search, plan, prior expectation, exclusion, candidate, zero-yield; "independent", "claim", "evidence",
  "adjudicate" are OWNER DECISION NEEDED and make their links AMBIGUOUS.

## Owner questions (numbering continues the OD series; OD-142 was the question that sent the orphan codes to review)

- **OD-143.** The 17 countries named in the language map but absent from the jurisdiction list: confirm them by naming
  AR, AT, CL, CO, CR, CY, EC, ET, GH, GT, MA, MX, PE, PH, TH, TZ, UY, as admitted but out of research scope. Effect:
  evidence from them can be recorded with its country; nothing about them appears on pages or is owed. Tanzania as
  "Tanzania" or "United Republic of Tanzania"?
- **OD-144.** Where strong evidence exists but no one has recorded whether more or less of a measure is better: show the
  answer at ● with no number, hold it as a gap until the direction is recorded, or show the graded range of what sources
  state?
- **OD-145.** May a figure in another language decide an answer before an English rendering exists? If a machine
  translation may stand now (answer 2), should the page show it beside the original, labelled unreviewed?
  ANSWERED 2026-12-14 (owner, in session; see the ledger entry "Owner answers 2026-12-14 (fourth)", second correction): no. A non-English source may substantiate a specification on equal footing, and everything is translated before it is used; machine translation is accepted for now. Finding 6 above therefore stands as a departure.
- **OD-146.** Must the book name a study's disabled co-researchers as credited people, each with where the source says so,
  as a condition of Co-1 standing? Should REF-01084 keep ● as it stands?
- **OD-147.** Should the determination read recorded conflicts and connections? If not, synthesis findings never change or
  annotate any page.
- **OD-148.** Do two papers by one research team count as one basis for agreement? ("Independent" is open in the glossary.)
- **OD-149.** Must a translation's reviewer be a separate session or instance, or is the same model under another name
  enough? Today most displayed translations would fail the stricter test.
- **OD-150.** Should a controlled-research search be refused until lived-experience, synthesis and OT-guideline searches
  exist for the same topic and language?
- **OD-151.** What makes research on a topic done: a session declaring saturation, or a computed rule (for example N
  consecutive searches adding nothing)?
- **OD-152.** Should empty searches appear on the rendered page, and should a page list searches tied to its parameter
  only, or all under its topic?
- **OD-153.** When one code is the only source, should its value appear at ◐/○ marked as a single source, or stay hidden
  until two jurisdictions agree? Is a code-only answer "provisional" (thin) or "stated" at ○?
- **OD-154.** Is a spread of code values (e.g. 5–12 %) dissent to be shown side by side, or the normal set of figures?
- **OD-155.** Should a pair left out of scope carry its reason on the record, so an unsearched pair is never read as "no
  literature"? Should next-work follow your P1, P2, P3 order?
- **OD-156.** When a source is withdrawn or folded into another, should its claims show as stale and hold the page back
  until re-judged?
- Already numbered and blocking the pilot page: OD-92, OD-99, OD-100 (ramp gradient × mobility). The pipeline agent asks
  whether OD-137 ("grading is the evidence tier for sources") settles OD-92.

Held back as questions the maintainer can settle from existing rulings: refusing an invented author at write time;
excluding a contradicted figure; one claim per source counted once; refusing a code retyped to T1.

## Disclosures

- [CONFIDENCE: medium] Most findings were run by one agent on one scratch copy; none was independently re-run, except
  the two noted as checked here (research inversion, translation hash, the latter unconfirmed).
- [GAP] No specification renderer, so the exit links of specification and the whole of render are untested at the page.
- [GAP] FIRES depth (what the committed record shows from real batches) was measured only in places; the committed
  database has no live determination, so most FIRES links read NOT OBSERVED.
- [UNVERIFIED] `raise-determination-gate --trigger-tier` letting a session assert a strength with no source; whether
  any registry check would go red on the tier-reclassing call; the returns link `owner_query`.
- [ASSUMPTION] "Orchestrate as a unified whole" was read as reconciling stage findings by shared cause (value-less
  answers, translation integrity, Co-1 credit, synthesis exit); the unification is mine, not the agents'.
- [NULL] Nothing found that contradicts a ruling in CLAUDE.md §6 on the model-typed-value rule: no verb lets a model type
  a determination's value, state or marker.


## Status

The findings above are to be addressed in a later PR, conditioned on this PR being merged so that the ecosystem (the ledger entries, the rulings guide, the check and the hooks) is updated first (owner, 2026-12-14; ledger "Owner instructions 2026-12-14 (fifth)"). Tooling and research data go in separate PRs (CLAUDE.md rule 10). Findings that wait on an owner question: the value-less answer (the second half of OD-144).


## Currency (2026-12-15)

Finding 2 is closed by PR #266. The owner treats the ecosystem clarifications on main as superseding this session where they differ; re-derive any finding against main before acting on it.
