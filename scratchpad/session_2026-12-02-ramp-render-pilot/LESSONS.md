# Lessons from the ramp render pilot (2026-12-02): process, pipeline, render

Provenance: the report of an Opus subagent (general-purpose, brief given 2026-12-04), written to this file by the orchestrating session because the harness forbids a subagent writing report files. It is model output, not an owner ruling; nothing in it is ratified. The orchestrator spot-checked three claims against the repository (the K2 ledger entries at `references/project-standards.md` lines 4853, 4866 and 4873; OD-63 and T-124 at line 7371; the 20 MB under `retrieval-log/session_2026-12-02-ramp-render-pilot/`) and all three held. Every other figure is the subagent's and is not re-derived.

Scope: the ramp topic was a **test case only**. Owner, 2026-12-04: *"Treat this ramp specification draft as provisional only, ie it was only a test case to help find more rules."* No ramp figure here is a finding.

Evidence references:
- "l.N" is the 0-based line index in `/root/.claude/projects/-home-user-guidebook/bbaf83e0-ac72-5d77-a710-4b5851f4bfcd.jsonl`. The committed copy is `transcripts/harness_bbaf83e0/main.jsonl`.
- Subagent files are under `transcripts/harness_bbaf83e0/subagents/`.
- "Adv1" and "Adv2" are the two data adversarial passes (`…16-43-49_adversarial_a794b396`, `…16-52-37_adversarial_afa6b7b5`).
- "UI1" is the Opus design adjudication (`…19-54-52_other_ae88d29b`). "UI2" is the Opus UI critique (`…20-47-51_adversarial_a616d15c`).

OBSERVED means read in the record. INFERRED means the reviewer's reading of it.

**Verdict.** The exercise failed mainly on rules it did not read, not on rules that were missing:
- The owner sent 8 prompts in 21 minutes (20:17–20:39). Nearly all restated rulings already recorded: ledger 2026-10-30 and `workplan/2026-10-30-ramp-spec-pages/owner-rules/spec-page-requirements.md`.
- `run-pipeline` §7 lists those rulings under "Read first", but the session read the skill only to line 150, through `sed`.

The highest-value fixes are conventions, not code:
- Load skills whole, through the Skill tool.
- Record the 2026-12-02 owner statements in the ledger. Two of them overrule the "black on white" requirements R11 and R16.
- Add about 15 render acceptance rules (R17–R31) to the existing requirements document.
- Judgment briefs finish only when `db.py translations --due-at judgment` is empty: 191 cells were owed on the scratch copy.

Real defects found, to be filed as GAPs on main:
- The engine ignores provenance, which let a statute echo reach a ● marker.
- The engine conditions only through `condition_on` edges.
- The engine files a duplicate gap on every re-run (21 gaps for 6 cells), with the cell written into prose.

The page builder reimplemented the engine's selection logic, inverted it, and computed OD-63's four figures itself. axe reported 0 violations in 5 states and missed all three blockers the critic found. The round-2 "codes only" label contradicts a ruling the owner has already made.

## A. Owner statements this session

| # | Time (UTC) | Owner's words | Already recorded? | Action |
|---|---|---|---|---|
| 1 | 12-02 15:25 | "Session start. Pilot a rendering of ramp. Log all I/O/null/etc events for auditing" | No | Exercise-specific; the logging preference goes in the ledger entry below |
| 2 | 15:27 | "Please develop a ramp specification then for rendering." / "Our goal is to process whatever ramp information we have through pipeline for rendering." | n/a | None |
| 3 | 15:37 | "Please run all ramp evidence through full pipeline for this exercise. Please address all gaps for this exercise on a provisional basis in the scratch database. Please refer to previous renderings for precedent in organization." | Precedent pointer: yes, `run-pipeline` §7 "Read first" | Unread rule (B1) |
| 4 | 15:57 | "Show me as an artifact" / "Mobile friendlt" | Mobile: yes, requirements §"Fit for any screen", R7 | None |
| 5 | 16:00 | "This artifact isn't useable. Where is the reference to precedent work? Why aren't we using tables, accordions, popups? Why aren't we providing filters? Why aren't we showing the best practice re most accommodating as the headliner, etc?" | **Yes**: ledger "Owner rulings 2026-10-30" items 1, 4, 5; owner-rules memory (accordions, master table, filters) | Restatement; see B1 |
| 6 | 16:02 | "You also need to see how judgment, synthesis, specification, and rendering all apply to it!" / "Hence run it through entire pipeline!!" | Spine, CLAUDE.md §3 | None |
| 7 | 19:54 | "Pass off to Opus for a critical adjudication … useability, applicability for designers/architects, usefulness, organization of information, clarity of presentation, graphic design quality" / "It should take a pessimistic, adversarial stance with an emphasis on constructive output" | No | Ledger (critique stance); brief template (F) |
| 8 | 20:03 | "Great work. From there, read the project's mission statement and doctrine." / "Read the governance folder." / link to `adversarial-use-framework.md` | n/a | Shows the reading was prompted by the owner (B1) |
| 9 | 20:07 | "Yes, add the disclaimer and convergence line." | Disclaimer: legal-regulatory §3.3; convergence line: evidence-architecture I3 | None |
| 10 | 20:08 | "Please organize and unify the Opus findings as well as your most recent readings, plan out how to rebuild the artifact, then do so" | n/a | Its output, `REBUILD-PLAN.md`, survived two compactions (G) |
| 11 | 20:17 | "From a graphic design perspective, isn't that very difficult to identify salient information? It is an overload. Shouldn't there be accordions and pop-ups? …" | Yes: requirements tenets, R14 length budget | Restatement |
| 12 | 20:18 | "What about our previous attempts at rendering pages that should be in the repository?" | Partly: skill §7 names the reports; the v3 rendered pages were only on branch `origin/ramp-spec-pages-work` | Now copied to `workplan/2026-10-30-ramp-spec-pages/reference-pages/` (this branch) |
| 13 | 20:21 | "Question: where is the lens that filters for access needs versus functional codes versus population identity?" | Yes: ledger 10-30 item 4 | Restatement |
| 14 | 20:23 | "If we are prioritizing things like "access needs versus functional codes versus population identity", "universal versus population versus individual", "advocate vs disabled user vs architect/designer vs therapist vs policymaker", shouldn't we be allowing for our pages to be filtered and organized by those accordingly?" | Partly: lens and four audiences (10-30 item 4); scale tiers (owner-rules memory, "three tiers … design_scale"). **New:** five roles, with advocate and therapist named | Ledger; Q2 |
| 15 | 20:24 | "remember dimensions.com design precedent, and you need to use far more from previous attempts for this project re page rendering esp re accordions/popups/outlines/colour coding etc" | dimensions.com: yes, requirements l.40, 44. Colour coding: **in tension** with 10-29 "no pills/chips … no tinted section colours" | Ledger; Q3 |
| 16 | 20:25 | "i REALLY dislike the amount of text clutter" / "we have to CURATE what we show" | Partly: "keep text short and values prominent" (memory), R14 | Ledger |
| 17 | 20:32 | "Is this after implementing Opus findings as well?" | n/a | None |
| 18 | 20:32 | "where is the colour coding that was from this one and might be in guidebook.css on repository" / "tbf i want it less bone/yellow" | Less yellow: yes, memory "never yellow/cream" | Restatement |
| 19 | 20:35 | "i don't think this webpage passes the computer accessibility stuff, and i definitely don't want it to be some harsh black and white thing" | Accessibility: yes, 10-30 item 6. **"Harsh black and white": new; overrules R11 and R16** | Ledger (rule 0) |
| 20 | 20:35 | "this amount of visual contrast is painful" | **New; overrules R11 ("white ground, black text") and R16 ("near-black on white")** | Ledger (rule 0) |
| 21 | 20:37–20:39 | "If you were to return to the previous renditions of pages throughout repository history as well as review …/_archived/site etc you will find stuff you are missing"; part04 link: "this may have clues too about what to icnlude for an item"; `_archived/specs` link | No | Ledger; /orient note (H) |
| 22 | 20:47 | "pass to Opus for another adversarial graphic design/user interface critique based upon modern best practices for navigating repositories of information/dense data as well as web accessibility standards and precedents like dimensions.com" | No | Brief template (F) |
| 23 | 21:03 | "Recreate accordingly" | n/a | None |
| 24 | 12-04 16:11 | "Send to Opus to identify all lessons… Treat this ramp specification draft as provisional only, ie it was only a test case to help find more rules." | No | Ledger: the pilot's scratch determinations are never emitted |

Source: owner turns at l.3, 299, 641, 707, 1272, 1343, 1377, 1446, 1470, 1676, 1892 (summary), 2169, 2253, 2564, 2629, 2783. Queued messages, which arrive as `attachment`/`queued_command` events and not as user turns, are at l.108, 129, 658, 734, 749, 1282, 1498, 1690, 1774, 1831, 1850, 1878, 1881, 2057, 2088, 2190, 2321, 2322. **A transcript search that reads only `type=user` misses 18 of the owner's statements.**

**None of these statements is in `references/project-standards.md`.** The ledger ends at "Owner answer 2026-11-28". The contrast supersession was recorded only in the scratchpad file `REBUILD-PLAN.md` ("Superseded by live owner statements"). Draft ledger entry, ready to paste (owner's words verbatim, readings marked):

> ## Owner statements 2026-12-02 — the ramp render pilot: softer contrast, curation, reading roles and scales as page organisers, precedent reuse, a pessimistic but constructive critic; 2026-12-04: the pilot was a test case only
> Given in session https://claude.ai/code/session_01Ub36iNYpMoRFUoabuoVz59 (`transcripts/harness_bbaf83e0/main.jsonl`), recorded per CLAUDE.md rule 0. Quoted verbatim:
> "i don't think this webpage passes the computer accessibility stuff, and i definitely don't want it to be some harsh black and white thing" · "this amount of visual contrast is painful" · "i REALLY dislike the amount of text clutter" · "we have to CURATE what we show" · "If we are prioritizing things like "access needs versus functional codes versus population identity", "universal versus population versus individual", "advocate vs disabled user vs architect/designer vs therapist vs policymaker", shouldn't we be allowing for our pages to be filtered and organized by those accordingly?" · "remember dimensions.com design precedent, and you need to use far more from previous attempts for this project re page rendering esp re accordions/popups/outlines/colour coding etc" · "tbf i want it less bone/yellow" · "It should take a pessimistic, adversarial stance with an emphasis on constructive output" · "What about our previous attempts at rendering pages that should be in the repository?" · (2026-12-04) "Treat this ramp specification draft as provisional only, ie it was only a test case to help find more rules."
> SUPERSEDES: the colour clauses of R11 ("white ground, black text") and R16 ("near-black on white") in `workplan/2026-10-30-ramp-spec-pages/reports/spec-page-design-requirements-2026-10-29.md`.
> 1. A rendered page uses a soft ground and ink. Every text node meets WCAG 2.2 AA and every non-text mark is at least 3:1; accessibility still wins (2026-10-30 item 6). [ASSUMPTION: "painful" refers to maximal contrast, not to AA. The pilot's ~9:1 body text drew no further complaint, but the owner did not confirm it.]
> 2. Curation: the first screen holds the labelled figures and the reader's two main controls; everything else is disclosed on demand.
> 3. A page is organised by the disability lens (identity, ICF, access need), the design scale (universal, population, individual) and the reader role. [ASSUMPTION: "organized by" a role means order, open sections and register, never the values shown (2026-10-30 item 4; RENDER-DECISIONS D8). Whether "advocate" is its own role is open (question below).]
> 4. Earlier renderings are the starting point: `workplan/2026-10-30-ramp-spec-pages/reference-pages/` and `_archived/specs/`. Their organisation is reused; their values are prior-version content (CLAUDE.md §7).
> 5. A design adjudication is pessimistic and adversarial, and pairs every defect with a fix.
> 6. The pilot's scratch determinations, figures and page are not findings and are never emitted.
> CONDITION: any session designing, critiquing or testing a rendered page, or asking whether the pilot's determinations stand. ACTION: apply 1–6; ask the owner the open questions recorded with this entry.

## B. Process failures

| # | Failure | Evidence | Root cause / how caught | Rule existed? | Cheapest preventive (a convention) |
|---|---|---|---|---|---|
| B1 | **Built before reading the render doctrine** | Skill read at l.301 as `sed -n 1,200p … \| head -150`, so §7 (line 410+), which names every precedent, was never read. Governance read at l.1348–1430 only after the owner said "read the project's mission statement" (20:03). `owner-rules/spec-page-requirements.md` read at l.2308 (20:39), after the 8th prompt | Partial read of the skill, and a render request that never mentioned "run the pipeline". Caught by the owner, repeatedly | Yes (skill §7; ledger 10-30) | **Reading would have prevented it.** Load the skill with the Skill tool, which loads it whole (CLAUDE.md edit, I-2); add a §9 row for rendering |
| B2 | **Followed an unratified draft over a ratified ruling** | The v1 page was evidence-only, per RENDER-CONTRACT l.112 ("no hero and no marker"). The ledger best-practice ruling had been read at l.73. Admitted at l.1263: "treated the render contract's 'never select a value' rule as binding, and ignored your 2026-10-30 and OD-63 rulings" | The contract is a DRAFT; the skill says its §8 positions are proposals | Yes | Reading-prevented. No new rule |
| B3 | **Page computed its own "best", then inverted the flag** | `build_ramp_data.py` l.164 `not in` (Adv2 CRITICAL: the headline set was exactly the conditioned rows) | The renderer carried eligibility logic that duplicated the engine | Yes (contract C2; CLAUDE.md rules 5 and 8) | Rule-preventable, not enforced. The rebuild (REBUILD-PLAN #1) put the hero on `specifications` and listed readings unselected. Keep that (R28) |
| B4 | **Agent over-claims relayed, and counts not derived** | Gap agent: "Parameter 13 now gives 500 mm" (handback a4cb); the main session caught it at l.616 (skim rows excluded). The main session reported "~107 extractions, 46 repairs" against 289 created and 160 updated in the DB (Adv1 finding 6) | Counts copied from hand-backs | Yes (rule 7a) | After agents finish, derive counts with `created_by_session` / `updated_by_session` before reporting |
| B5 | **Cited the wrong precedent** | About cited "the archived E-03 page" (l.1263), i.e. `_archived/site/specs/e-03.html`, the superseded v2 layout. Admitted at l.1692. The v3 page the owner called better organised was only on `origin/ramp-spec-pages-work` | Precedent lived in three places, and a branch was one of them | Partly (memory says the 72 site/specs pages show "the old, wrong layout") | Done: `reference-pages/README.md` (this branch). Add a pointer in the §9 row |
| B6 | **Engine run before judgment finished** | Early engine runs (15:27–15:50) created live scratch determinations that then refused the judgment agents' amendments ("refused while live determinations 9–13 and 16 rest on them": handbacks a01f, abb4, aecb). This forced retire-all, a repair agent and a re-run. The re-run regenerated six unsafe determinations from unchanged data (summary l.1892, "Errors") | Getting a page up fast outranked stage order | Yes (spine, CLAUDE.md §3) | Run `assess_cell` only after judgment and synthesis for the cells; until then the page shows evidence and gaps only |
| B7 | **Hand edit that moved markers** | REF-00994 set VERIFIED by hand on scratch (l.468). Six ◐ markers rested on it (Adv1 finding 3); reverted. The evidence agent declined the same pattern on its own (handback a39f) | No writer verifies a DOI-less source | Partly (rule 3; scratch-hand-edits record) | On scratch, never hand-edit a field a marker reads. Leave it UNVERIFIED and file the gap (C5) |
| B8 | **Statute echo given Co-1 ●** | Spec 21 governed by rows 269–271, a blog restating statute (Adv1 CRITICAL; `grep -c echo_of\|root_type assess_cell.py` = 0) | Engine defect, plus echoes filed as claims | Yes (ledger 2026-09-13; framework V-06) | GAP on the engine (C1). Until fixed, an adversarial pass on any ● must check governing rows' `root_type` and `echo_of` |
| B9 | **Owner statements not recorded on contact** | No ledger entry; supersession only in `REBUILD-PLAN.md`; no `sessions/<STEM>.md` | No step prompts it in an interactive render session | Yes (rule 0) | Paste the A entry. Convention: an owner statement about a page goes to the ledger in the turn it arrives |
| B10 | **Judgment ran without translation** | `db.py translations --due-at judgment` on a copy of the scratch DB lists 191 owed `claim_text` cells (main: 11). No translation rows were added. Agents wrote: "My English renderings sit in the notes, marked unreviewed" (a4cb); "English renderings sit unreviewed in notes, with no translation rows" (a01f). Render symptom: UI2 blocker 3 | Briefs said "originals stay beside translations" but named neither the verbs nor a finish test | Yes (owner 2026-11-20 "yes, translation runs before judgment"; skill §4 l.246; CLAUDE.md #2) | Brief and skill finish condition: "done when `translations --due-at judgment` lists nothing for your sources". English never goes in `notes` |
| B11 | **Stale test wrapper served old code** | `index-t.html` dated 20:43:50 against `index.html` 21:07:38. The test at l.2670 reported the role leak still present; caught by an mtime check at l.2678; fixed at l.2683 | A wrapper written as a file by hand and never rebuilt | No | Test scripts build the wrapper from `index.html` at run time |
| B12 | **Accepted a critic's label against a ratified ruling** | Round 2 labelled regulatory-only cells "Most accommodating found (codes only) … an assumption pending an owner ruling" (REBUILD-PLAN round 2; l.2761). Ledger 10-30 item 1 and "(second) … Yes, keep the ○ band and flag" already rule that the phrase stays with ○ and the flag. The session's own D1 had declined Opus's earlier rename | The critic's brief did not carry the ruling; the main session did not re-check | Yes | Hand critics the ruled positions verbatim. Before calling anything "the owner's to rule", search the ledger for it (CLAUDE.md §6, "search for both halves") |
| B13 | **PR opened at minute 7; body went stale** | PR #254 created 15:32:18, 20 commits after; body still says "Parameter 3 x MOB: refused … not worked around", yet the session later used `assess_cell_provisional.py` | Rule 9's "finished" is unclear in an owner-steered session | Partly (rule 9) | Open the PR when the owner says the work is done, or refresh the body last (`gh api -X PATCH`, not a push) |
| B14 | Treating archived item values as current | **NOT OBSERVED.** l.2343: "Reading the book-era ramp item (E-03) and Appendix A.1 for structure only" | The CLAUDE.md §7 trap worked | — | No action |

A rule would have prevented B3, B4, B8 and B12, but none of them is enforced. Only reading would have prevented B1, B2, B6, B9 and B10, whose rules exist and went unread or unfollowed. B11 and B13 are craft.

## C. Pipeline and data findings

1. **The engine ignores provenance (OBSERVED; not filed on main).** `assess_cell.py` never reads `echo_of`, `root_type` or `root_ref_id`, so a restatement can lift a cell's marker (B8; framework V-06). Recurrence high, harm high. **GAP** (tooling PR, rule 10). Without it, laundered tiers reach the guidebook's markers.
2. **Conditions held only in `setting` or `claim_text` are invisible to the engine.** `conditioned_governing()` reads only `condition_on` edges (Adv2 finding 2: specs 32, 39, 41). The synthesis agent counted about 40 gradient rows whose rise band sits only in claim text. Adv2 finding 5 found empty-`setting` rows that are conditioned (25, 109, 110, a preference at 105), and a band table graded inconsistently (393–400 condition, 401 claim). **The remedy is data, not engine code.** Skill §4 already requires "a condition in its own row with `--relation condition_on`", and making the engine parse prose would break "one value per cell". **GAP** for a data repair of those rows (research PR). Judgment brief line: "a definition, a threshold of applicability, a band or a preference is a condition row or its own comparator, never a bare claim."
3. **The engine's gap filing is not idempotent, and it writes the cell into prose (OBSERVED).** `assess_cell.py` around l.2366 calls `next_gap_id` and INSERTs a fresh gap whenever a cell is pending, writing "Cell 3×…" into `description` while `gaps.parameter_id`, `identity_code`, `icf_code` and `needs_code` stay NULL. The scratch copy holds 21 gaps (GAP-385–405) for 6 distinct cells, e.g. p3×d450 four times (386, 391, 396, 401). This breaks rule 5 and CLAUDE.md §4's schema shape. Every re-determination repeats it. **GAP** (tooling): reuse the open gap for the cell and fill the typed columns.
4. **A live determination freezes its inputs** (amend refused: refusals.jsonl, e.g. "extraction 90 is in the provenance of live determination(s) 9…13"). This is by design. The lesson is stage order (B6), not a tool change.
5. **Writer coverage met this session** (146 refusals in `refusals.jsonl`):
   - Locators and `source_section` cannot be amended: already GAP-087.
   - A retired row's reason cannot be corrected.
   - No base unit for a share or proportion (row 73).
   - A DOI-less source cannot be verified by any writer: `correct-source` refuses ("REF-00994: no DOI…") and `amend-source` refuses VERIFIED. Check GAP-013 before filing.
   - `full_text.py` does not derive XML (Europe PMC) and drops content embedded in scripts (Finlex).
   - `fetch()` writes relative to the working directory.
   - The verbatim check strips `<…>` as markup.

   Each is a **GAP** (tooling). The 32 refusals of `--value-as-written` were the writer correctly refusing misuse; no action beyond a brief line.
6. **Qualitative cells holding English prose.** The repair agent's "no home except English prose" is **already answered**: owner 2026-11-21, "a session may correct a qualitative cell by hand, and records each hand fix openly; GAP-368 needs no writer". No gap. The agent did not know the ruling: brief line.
7. **`source_value_extractions.jurisdiction` duplicates `evidence_sources.jurisdiction` (OBSERVED on main).** Of 215 live rows, 195 equal the source's value, 19 are NULL and 1 differs (UK against US). The builder's "falls back to its source's" papered over it. Rule 5: store only an override. **GAP**, low.
8. **The page computed OD-63's four figures itself.** `ramp_page_template.html` `spread()` (l.164–168) takes min, mode, median and max over regulatory rows. OD-63 is reserved to the owner ("leave the maximum, mode and median scopes to the owner"), and T-124 puts the four figures at the specification stage. This breaks contract C2 and rule 8. Remedy: the page omits them until T-124, or the owner allows it (Q4).
9. **Synthesis was empty on main** (0 connections, 0 live specifications), so this pilot was the first end-to-end walk. `connections.opus_reviewed` has no writer (synthesis handback), which makes it an unwritable field. Low; note it in the GAP batch.
10. **Findings made only on scratch vanish with the scratch DB.** The 21 `amend-gap` notes, the candidate parameters and the defects above live only in hand-backs and the uncommitted `work.db`. This document is the carrier. Next step: file items 1, 2, 3, 5, 7 and 9 on main with `add-gap` through the emit path (gaps are data; owner 2026-11-20 "issues are filed in the gaps table").
11. **The provisional engine was committed as a full 172 KB copy** (`assess_cell_provisional.py`). §8 makes git the archive for code. Commit a patch of the two changed lines next time. Low.

## D. Render and presentation rules (proposed R17–R31)

Home: `workplan/2026-10-30-ramp-spec-pages/reports/spec-page-design-requirements-2026-10-29.md`, which skill §7 already reads first. Each item gives its basis, whether it is a doctrine rule or a craft rule, and how to test it.

| Id | Rule | Basis | Kind | Test |
|---|---|---|---|---|
| R17 | Changing the reader role changes only section order, which sections are open, and register. No value, count, marker or other control changes, and none persists after another role is chosen | Owner 10-30 item 4; 12-02 #14; UI2 blocker 1 | doctrine | Mechanical: for each role, the rendered figures and markers equal the designer's and other controls are unchanged |
| R18 | One tuple per cell: a determination renders with the same value, comparator, marker and unit mode in the hero, tables and dialogs | evidence-architecture I1; UI1 #1; UI2 #4 | doctrine | Mechanical: group renderings by `specification_id` |
| R19 | Every headline number carries a line saying what it is ("Best practice found · maximum") and its basis (stratum, weak flag, convergence-not-evidence caveat) in every mode | I3; ledger 10-30 item 1 and second; UI2 #4, #5 | doctrine | Mechanical presence; a person checks wording |
| R20 | Counts name their denominator and follow the active filter | UI2 #7 | craft | Mechanical: each "(n)" equals the rendered rows after each change |
| R21 | Non-English text carries `lang`, and either the reviewed English beside it or the words "No reviewed English rendering yet". Non-Latin scripts are never italic | CLAUDE.md #2; UI2 blocker 3; WCAG 3.1.2 | doctrine | Mechanical |
| R22 | Reordering moves DOM nodes; CSS `order` never reorders content | UI2 #9; WCAG 1.3.2, 2.4.3 | craft/a11y | Mechanical: DOM order equals visual order |
| R23 | Stacked phone tables label every cell (`data-label`) and keep table roles | UI2 blocker 2 | craft/a11y | Mechanical: aria snapshot at 390 px; a person confirms with a screen reader |
| R24 | A drawing is dimensioned in the chosen units. A slope drawn steeper than its figure says "vertical exaggerated ×N". Labels never cross lines, and the rise sits outside the landing | UI2 #11; UI1 #10 | doctrine (must not misstate) | Person |
| R25 | No internal identifiers on the reader surface (REF-, OD-, GAP-, extraction or specification ids, stage names, hashes, lens codes) outside a collapsed "Record" or the build report | Owner 10-29 "No jargon"; UI1 #6; UI2 #12 | doctrine | Mechanical regex over visible text |
| R26 | State goes in the URL (`replaceState` for filters, `pushState` for sections); print expands every section | UI2 #13 | craft | Mechanical |
| R27 | One polite live region, one short sentence per change | UI2 #14 | craft/a11y | Mechanical |
| R28 | The page selects and computes nothing. The hero is `v_best_practice` / `specifications`; readings are listed in a fixed order, none chosen; the codes' spread is labelled "Codes range", never "Population range"; OD-63's four figures come from the specification stage | Contract C2; rules 5 and 8; B3; C8; UI2 #6 | doctrine | Person reviews the builder; mechanical: the builder has no eligibility predicate |
| R29 | Counter-evidence that finds a shown figure insufficient sits beside that figure | Framework V-04; UI1 #5 | doctrine | Person |
| R30 | Non-text comparison marks (bars, bands) are at least 3:1 against their neighbours, or outlined, inside the softer palette | WCAG 1.4.11; owner 12-02 #19, #20; UI2 #15 | craft/a11y | Mechanical |
| R31 | A jurisdiction's coupled limits render as one rule per row (gradient → going → rise), grouped by the source's condition edges, never as independent "bests" | UI1 #2; UI2 #8 | doctrine (fidelity) | Person, plus data from C2 |

The first screen (curation) is covered by R14 and R7 plus owner #16. Only a person can judge salience. UI2's first-screen list is the worked example.

## E. Tooling and testing

- **axe is not an accessibility result.** It reported 0 violations in 5 states (l.2235, 2545) while the human-style pass found three blockers and a dozen majors. axe left colour contrast "incomplete" on 16 nodes, and that must be read, not ignored (CLAUDE.md §5(a) in another form). It cannot see state leaks, language of strings, DOM against visual order, stale counts, untruthful drawings, or band contrast.
- **What was never established by anyone:** a real screen reader (NVDA, VoiceOver, TalkBack), touch, real 400% zoom (320 CSS px was the stand-in), the artifact host's own `<html lang>`. State this on every report (ledger 10-30 item 6: "never self-certified").
- **Setup traps:**
  - Backgrounding `python -m http.server` was denied by the auto-mode classifier (summary l.1892). Use `file://` with `chromium.launch({args:['--allow-file-access-from-files']})`.
  - The artifact host adds doctype and viewport, so local tests need a wrapper built at run time (B11).
  - A nav `scrollIntoView` scrolled the page; manual `scrollLeft` fixed it (summary l.2501).
- **Worth keeping** (now only in `/tmp/axe/` and the harness scratchpad, both ephemeral):
  - `axe.js` (5 states).
  - `contrast.js` (every text node plus control borders, with alpha blending).
  - `tree.js` (aria snapshot and tab order).
  - `r1.js` (role invariance, order, counts, URL), which implements R17, R20, R22 and R26.

  Copy them into `scratchpad/session_2026-12-02-ramp-render-pilot/tests/` with one README line (the session record, rule 6). **Do not move them into `scripts/`:** no renderer exists (skill §7: "No specification renderer exists"), so nothing would read them (§8). Promote them when T-5 lands and a registry check runs them. Not worth keeping: `t3`–`t12`, `shot*`, `wide*`, `ov`, `spy*` (one-off diagnostics).
- **`render-events.jsonl`** holds 7,222 lines from 11 builds appended into one file, and nothing marks which build a published page came from. Convention: one log per build, named by the `data.json` sha256, or truncate the log at each build. The owner asked for this logging, so keep it.

## F. Delegation

- **Cost.** 13 subagents, about 2.97M subagent tokens (from the task notifications). The three whole-catalogue judgment agents took 0.41–0.50M each and added 169 rows on parameters outside the topic, which R16 requires (Q8).
- **Briefs worth reusing as templates** (first line of each subagent file):
  - Adv1 and Adv2, which give an ordered "ATTACK THESE … worst first, with evidence", are read-only, and run `mode=ro`. Each found a CRITICAL defect.
  - UI1, which says "Do not rely on anyone's description of the page: judge what you see" and lists audiences and viewports.
  - UI2, which carries the owner's requirements verbatim and says "LOOK at the screenshots".

  Keep them as files in the session folder and cite them in skill §7 and §8. Do not add a new skill.
- **Brief defects:**
  - Synthesis brief: its premise "synthesis stage is empty" was wrong; 88 edges existed (handback ae68). Derive premises in the brief (rule 7a).
  - Judgment briefs omitted the translation verbs and the finish test (B10), and the 2026-11-21 qualitative-cell ruling (C6).
  - UI2 was routed to `antagonist`, which has no Write tool and is told "you do not propose repairs", yet the brief asked for fixes and a report file. It wrote fixes anyway and refused the file. Route constructive design critique to a general-purpose Opus agent; keep `antagonist` for data claims.
  - **Never ask a subagent to write a report file.** The harness tells subagents to return findings in the hand-back (UI2 and the lessons pass both hit it). The orchestrator writes the file.
- **Relaying.** Spot-check a critic before relaying it. The main session did this at l.2604 ("I confirmed two of them against the code"); keep that. Never relay agent counts without deriving them (B4).
- **Concurrency.** Up to four agents wrote one scratch DB with "on 'database is locked' wait and retry". It worked; keep it.
- **Model floor.** The main session ran on Sonnet 5.5; synthesis connections were authored by Opus, per CLAUDE.md §6. INFERRED, low: the main session wrote the specifications' retirement reasons, which Adv2 finding 4 found false in two clauses. Route judged prose to an Opus agent.

## G. Repository mechanics

- **Stop hook.** 54 stop-hook summaries; 23 assistant turns spent declining log-only commits (e.g. l.270, 294, 1372, 2158, 2774). `grep -c stophook.ignorePath ~/.claude/stop-hook-git-check.sh` prints 0 and `git config stophook.ignorePath` is unset, so `scripts/fix_stop_hook_loop.sh` is not applied. CLAUDE.md §7 already says only the owner can apply it (Q6).
- **What went right:**
  - `CURRENT` was set at open (l.35), and the folder name matched.
  - PR #254 was unsubscribed at once (l.258).
  - All 20 commits follow rule 1.
  - The dbcore guard refused one `correct-source` that reached the canonical DB.
- **Compaction (twice, l.1892 and l.2501).** The summaries kept every owner message and an errors list. `REBUILD-PLAN.md` kept the plan. Lesson: keep a plan file in the session folder during multi-round work.
- **Not done:** no `sessions/<STEM>.md`, no ledger entry. `preserve_transcripts.py --check` reports unpreserved files; commit them at the end, including the lessons pass's transcript.
- **About 20 MB of re-fetched payloads committed** (`retrieval-log/session_2026-12-02-ramp-render-pilot/`, 55 files), including a byte-identical 5 MB PDF already committed on 2026-09-17 (l.533 then l.629). See K5 and Q7.

## H. Day one of a rendering task (do these first)

1. Load `/run-pipeline` with the Skill tool and read §7 whole.
2. Read `workplan/2026-10-30-ramp-spec-pages/owner-rules/spec-page-requirements.md`, the `reports/` requirements (R1–R31), and the ledger entries of 2026-10-30 and 2026-12-02.
3. Open `workplan/2026-10-30-ramp-spec-pages/reference-pages/README.md` and render e-03 v3 and e-08 locally. `_archived/site/specs/` is the superseded layout; archived values are structure only.
4. Copy the scratch DB and run `db.py cell-status`. Finish judgment (until `translations --due-at judgment` is empty for your sources) and synthesis before running `assess_cell`.
5. The hero reads `specifications` / `v_best_practice`. The builder holds no eligibility rule and computes no summary figure.
6. First screen: labelled figures and two controls. Everything else is collapsed; internals go to the build report.
7. Test from a wrapper built at run time: axe (read "incomplete"), contrast, aria snapshot, role invariance, DOM order, counts, `lang` and translation notice, phone labels. List what was not tested.
8. Critique: `antagonist` on data, a general-purpose Opus agent on design, owner requirements verbatim, report in the hand-back.
9. Record each owner statement in the ledger in the turn it arrives. Derive every count you report.
10. Open the PR when the owner says done; unsubscribe at once.

## I. Deployment list, ranked by recurrence × harm / cost

1. **Ledger entry 2026-12-02/04** (text in A) → `references/project-standards.md`. Stops the owner repeating themselves and makes the R11/R16 supersession binding.
2. **CLAUDE.md, two edits** (net −1 line):
   - §1, replace "Before invoking a skill in `.claude/skills/`, check that it does not presuppose the deleted item layer (see §7)." with: "Load a skill in `.claude/skills/` with the Skill tool, which reads it whole (a `sed` of its first lines is not a read), and check that it does not presuppose the deleted item layer (see §7)."
   - §9 table, add the row: `| Rendering a topic page | .claude/skills/run-pipeline/SKILL.md §7, then workplan/2026-10-30-ramp-spec-pages/reference-pages/README.md |`
   - To make room, delete from the §7 Wayback bullet: "Recorded here as a genuine limit of this technique, not a second success story — a prior version of this entry wrongly claimed both cases succeeded." That is correction history, which CLAUDE.md's own header sends to commit messages.
3. **R17–R31** appended to `spec-page-design-requirements-2026-10-29.md`, with R11 and R16 annotated as superseded in colour (after item 1).
4. **Skill §4, one sentence** after "Translate before you judge": "A judgment pass is not finished while `db.py translations --due-at judgment` lists a cell of its sources; an English rendering never goes in `notes`."
5. **File GAPs on main** through `add-gap` in a data PR: C1, C2 (data repair), C3, C5 (minus GAP-087; check GAP-013), C7, C9.
6. **Skill §7, one sentence:** "Run `assess_cell` only after judgment and synthesis for the cell; the page lists readings and selects none (C2); OD-63's four figures come from the specification stage, not the page."
7. **Revert the "codes only" label** in `ramp_page_template.html` before any reuse (K2). Note for the next session.
8. **Copy the four test scripts** to `scratchpad/session_2026-12-02-ramp-render-pilot/tests/` (E).
9. **Owner runs or approves `scripts/fix_stop_hook_loop.sh`** (Q6). About 20 turns saved per session.
10. **Save the UI1 and UI2 briefs** as files in the session folder, and cite them in skill §8 for design critiques (F).

## J. Questions for the owner

- Q1. Do your 2026-12-02 statements ("harsh black and white", "painful") overrule R11 and R16's black-on-white, with a soft ground and every text node at AA or better? (yes/no)
- Q2. Is "advocate" a reader role of its own, or a use of the disabled-person role (as `weighting_profile` has it: disabled_person / advocacy-brief)? (separate / use-pattern)
- Q3. May tier and evidence-state colour chips from `guidebook.css` be used, relaxing 10-29's "no pills/chips … no tinted section colours"? (yes/no)
- Q4. Until T-124 exists, may a page compute the min/mode/median/max of code figures itself (OD-63)? (yes/no; recommended no)
- Q5. Pending counsel, may the page's Notice say "figures" where legal-regulatory §3.3 says "the guidebook's recommendations"? (yes/no)
- Q6. Will you run, or approve, `scripts/fix_stop_hook_loop.sh`? (yes/no)
- Q7. When a source is re-fetched and returns identical bytes, should the session commit them again or write only a manifest line pointing to the earlier copy? (commit / manifest-only)
- Q8. In a topic pilot, do the judgment agents read the whole catalogue (R16, about 1.3M tokens here) or only the topic's parameters? (whole / topic)
- Q9. Should a pilot's PR open when you say the work is done, rather than after the first deliverable? (yes/no)

## K. Conflicts

- K1. Owner 12-02 contrast statements against R11 and R16 (whose defaults the owner took, ledger 10-30 item 5): **the owner's statements win** (rule 0). Record them (I-1).
- K2. The round-2 "Most accommodating found (codes only)" against ledger 10-30 item 1, "(second) Yes, keep the ○ band and flag", and contract C9 ("the phrase stays, under those conditions"): **the ruling wins.** Revert. No owner question is needed.
- K3. Legal-regulatory §3.3 ("the guidebook's recommendations", pending counsel) against DR-2026-07-21 and owner 10-30 ("simply PRESENTING information"): not the reviewer's to settle (Q5). §3.3 also hard-codes "24 jurisdictions", which breaks rule 7a.
- K4. Owner 12-02 "use far more … colour coding" against 10-29 "no pills/chips … no tinted section colours". The pilot added chips (v6), then removed the status chips (v8). Q3.
- K5. CLAUDE.md §5 ("a large PDF … is logged by where it was retrieved from, not committed") against `retrieval_log.fetch()` persisting bytes under the session and the session committing about 20 MB. Q7. No code change until it is answered.
- K6. The `antagonist` definition ("you do not propose repairs") against owner 12-02 ("emphasis on constructive output") for design critique. Resolved by routing (F). Doctrine is not in conflict.
- K7. Ledger 10-30 item 9(b) ("the question beneath the title is irrelevant", unsettled) against the pilot's questions block (T7–T9 in About). Consistent with that entry's marked assumption. No action.

## Honest limits

- **Read:** every owner turn and queued message; all 12 subagent briefs and hand-backs; both compaction summaries; the assistant's text turns; the tool-call list.
- **Read in part:** RENDER-CONTRACT (by grep); ledger l.4815–4900 and section headings; skill §1, §6–8 and §3–4 excerpts.
- **Not read:** most tool outputs in the 27 MB transcript; thinking blocks; `commands.jsonl` (summarised only); the subagents' intermediate steps.
- **Not done:** the reviewer did not render the page or re-run any critic measurement. Figures from UI1, UI2, Adv1 and Adv2 (e.g. 44 of 60 empty cells, band contrast 1.13:1) are theirs. The reviewer independently confirmed:
  - the inverted flag line;
  - the engine's lack of provenance reads;
  - the duplicate gaps;
  - the 191 owed translations;
  - the jurisdiction duplication;
  - the stop-hook state;
  - the wrapper mtimes;
  - the partial skill read;
  - the commit trailers.
- **Not checked:** whether `REBUILD-PLAN.md`'s claim that "every text node measured at or above WCAG AA" still holds after round 2.
