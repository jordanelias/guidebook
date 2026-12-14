# Adjudicated: C5 database and render

Sources are relative to the repository root or, for `owner-messages-*`, `pr-corpus.txt` and `commit-messages-owner.txt`, to the rulings-guide folder.
`PS:n` means `references/project-standards.md:n`. `OM-09:n` means `owner-messages-2026-09.txt:n`, and likewise for the other months.
(rep.) marks a quote whose surviving record is a recorder's sentence, not the owner's own words.
This guide supplements `CLAUDE.md`, `governance/` and the glossary. Where it differs from them, or from a later owner statement, they win.

## A. Through-lines (most prominent first)

### A1. Point, do not copy. Only the reference ID crosses a stage.
- 2026-08-23: "If a DOI is recorded in more than one table in evidence phase, there is duplication." [commit-messages-owner.txt:8016]
- 2026-08-23: "The only data I would truly expect to see from evidence phase onwards is the REF# for cross-referencing specific rows, and population codes / access needs / ICF codes for grouping items." [PS:767]
- 2026-08-24: "A crossing row only takes its reference ID. If it is providing a reason, then that reason is specific to the new table." [commit 8442]
- 2026-08-24: "It is better to have a table cell point to another table cell than to rewrite." [CLAUDE.md:121, rule 5]
- 2026-08-24: "only the data in tables can hop from stage to stage" [workplan/2026-08-22-master-execution-plan.md:130]
- 2026-08-25: "Reference IDs carry from table to table across stages. Data relevant in one stage does not cross to another stage." [workplan/2026-11-12-bidirectional-pipeline/01-handshake-ledger.md:189]
- Carve-out, 2026-08-24: "We do not care about information in the clues table being duplicated." [workplan/2026-08-24-pointer-discipline-queue.md:156]
- Corollary, cited by recorders: "Do not add parity checks to police a copy — remove the copy" [pr-corpus.txt:7751; commit 16400]
- **Governs:** rule 5. A fact or reason lives in the table of the stage that produced it, and later stages reach it by ref_id.

### A2. Facts go in typed columns, one value per cell. Prose is a supplement and never the reasoning itself.
- 2026-08-21: "prose should only be a supplement if it is ever used, never as the body which contains our reasoning itself because it means that our research and reasoning isn't being ingested by relevant tables." [workplan/2026-08-20-provenance-walk-execution-plan.md:320] The same day he added: "I would prefer having THAT digested into lengthy table columns" [:339]
- 2026-08-24: "we are supposed to be storing things in columns/fields. why are we talking about text strings?" [master-execution-plan:91]
- 2026-09-20: "Please interrogate all instances whereby prose is incorrectly being used instead of machinery" [OM-09:1962]
- 2026-11-06: "we do NOT want to have data joined in cells that will cause issues further down the pipeline or have data stored in the wrong cell" [PS:4963]
- 2026-11-06: "more columns = more specificity = more flexibility imo" [PS:4965]
- 2026-12-09: "it's evidence? just add a column if need be?" [PS:9721]
- Several rows per source, ~2026-09-13: "multiple rows for a single source is acceptable as that way we can handle different claims properly" [OM-09:1196]
- 2026-08-27 (withdrawing 1:1): "one evidence source may provide many rows of judgment (eg a code document like Canada's NBC 3.8)" [01-handshake-ledger.md:180]
- **Governs:** `CLAUDE.md` §4, schema shape. Content without a home gets a column or a row, never a blob or a note.

### A3. Render reads the database dynamically. No committed artefact is relied on. A page is the specification rendered.
- ~2026-08, quoted in the migration 046 header: "the entire pipeline is dynamic rendering on site" and "do not rely on artifacts for rendering the site" [PS:1658]
- 2026-08-04: "must not depend on an expiring CI artifact" [workplan/2026-08-11-remediation-and-pipeline-anatomy.md:6226]
- 2026-08-27: "no committed file is one" (rep., `CLAUDE.md` §3). The static generator was deleted on 2026-10-14 (rep., pr-corpus.txt:8557).
- 2026-10-29, OW-1: "I expect the rendering to occur on the basis of whatever specification has been synthesized accordingly, and I expect the render table to be one where the specification table rows have been converted into complete prose, bibliographic information etc accordingly from the preceding tables such that it can be displayed properly on the website repository." [PS:4729]
- 2026-10-29, OR-14: "This derivation is what I expect the specifications pass to be doing--adjudicating, deriving and synthesizing across rows of related evidence." [PS:4679]
- 2026-10-30: "i want it to be coming from database directly in ideal world" [PS:4840]
- 2026-11-06: "renders: must be able to process specifications to be readable for a webpage, must be able to compile all evidence in tables for comparison, must be radically transparent in approach, must ensure proper bibliographic citations, etc." [OM-11:135]
- 2026-10-30 (rep.): "simply PRESENTING information without claiming correctness" [PS:5545]
- **Governs:** the render row in §3 and the glossary entry **render**. A render table inside the database fits "no committed file" [reading, unratified].

### A4. A page is curated, puts information first, reuses earlier precedent, and is accessible without being harsh.
- 2026-10-29: "I need exhaustive jurisdiction comparisons ... accordion drop-downs" [workplan/2026-10-30-ramp-spec-pages/reports/spec-page-design-requirements-2026-10-29.md:12]
- 2026-10-29: "the idea is to make this as clearly presented and formatted as possible with information as primary." [:44]
- 2026-10-30: "the filters have to precede the information" [PS:4843]
- 2026-10-30: "ensure that minimalism does not come at the expense of readability/legibility especially as it pertains to accessibility practices for website navigation" [PS:4848]
- 2026-11-14, OD-63: "all values when synthesizing and making determinations, but on the render page itself, we just have the minimum, mode, median and maximum colour coding the jurisdiction code bodies that we surveyed for comparison purposes" [OM-11:834]
- 2026-12-02: "Why aren't we showing the best practice re most accommodating as the headliner, etc?" [OM-12:323]
- 2026-12-02: "we have to CURATE what we show" [PS:9477]
- 2026-12-02: "you need to use far more from previous attempts for this project re page rendering esp re accordions/popups/outlines/colour coding etc" [PS:9479]
- 2026-12-04: "Advocate is a reader role." and "Yes, use colour chips." [PS:9483]
- **Governs:** page builds. The glossary entries **page** and **reader-lens** apply, as does `.claude/skills/run-pipeline/SKILL.md` §7.

### A5. Derive mechanically. Hand fixes are allowed only for qualitative cells and failed writes, and they are logged.
- 2026-09-13: "Shouldn't we ALWAYS be deriving from tables and writers, ie always mechanical and through code? Anything that is 'reasoned' by Claude is called for by a script and it just fills in that field of whatever table row?" [OM-09:1274; the origin of rule 8]
- 2026-09-18: "add the verb -- do not claim the write happened" [attestations/sessions_session_2026-09-18-research-batch-18-archive-route-ramp-threshold.json:42]
- 2026-09-20: "ensure you fix mechanisms, not hand edit" [OM-09:1812]
- 2026-11-18: "pipeline must not have hard coded behaviours" [workplan/2026-11-12-bidirectional-pipeline/tasks/T-137-units-and-kinds-as-data.md:17]
- 2026-11-21: "We don't need a tool for many qualitative judgments/corrections because Claude IS a tool. We just need to ensure that you make transparent and record your hand fixes" [PS:8272]
- 2026-12-02, OD-123: "fixed by hand is qualitative or for failed writes, the latter of which needs logging for future correction to tool" [PS:9211]
- 2026-12-07: "spot repairs can touch canonical database though? we just have to log what we spot repaired to pass on for future tool correction" [PS:9504]
- 2026-12-07: "and then migration for the repairs" [OM-12:1048]
- **Governs:** rule 3 (AMENDED), rule 8, and the glossary entry **fixed by hand**.

### A6. History is retired in place and never deleted. The status words are the owner's own.
- 2026-08-14: "ADOPT RETIRED, DROP WITHDRAWN"; "THEN REPLACE 'OPEN' WITH 'ACTIVE'. ONLY ONE SURVIVES" [decisions/DR-2026-08-14-status-vocabulary-ratification.md:51, :61]
- 2026-08-14: DEFERRED "counts the times we chose not to address something" [commit 5396]
- 2026-08-15: "yes we keep superseded" [sessions/session_2026-08-15-owner-decisions-group-1.md:33]
- 2026-09-16: "retire in place then" [PS:3540]. This supersedes "I think we just delete the table rows…" of 2026-09-13 [OM-09:1076].
- 2026-08-12 rationale (rep.): "never left rendered where it can be read as current" [decisions/DR-2026-08-12-migration-history-baseline.md:63]
- **Governs:** data rows and identifiers. Code is not covered; git history is its archive (§8).

### A7. Handshakes and walkability run in every direction, and the owner must be able to see them.
- ~2026-08-02: "handshakes/pointers through tables so that there is always a link from one table to another so nothing gets orphaned" [workplan/_superseded/comprehensive-plan-2026-08-02.md:55]
- 2026-10-12: "handshake ALL directions" [OM-10:504]
- 2026-10-12: "if ideal graph is better shape uut can't load rows then issue is with the rows, no?" [OM-10:507]
- 2026-10-28: "At the moment, everything in the database is opaque to me." [PS:4580]
- 2026-11-20: "file all in gap table" [PS:8088]
- 2026-11-20: "add a resolved column and a solution provenance column or something" [PS:8090]
- **Governs:** pointer integrity, the cross-stage views, and the `gaps` table as the one issue register (glossary entry **gap**).

A narrower thread: **the base grounds itself.** On 2026-11-06: "none of the work in base needs to be verified and stored in evidence." [PS:5182] OD-71 narrowed this on 2026-11-18: evidence justifying a term is "absorbed by base and grounded as if it were always there", and "ref_id as provenance? sure. but it's ONLY for provenance" [PS:7781, :7785]. On 2026-12-02: "wtf base jurisdictions needs to have actual country name" [PS:9429].

## B. Rulings by question type

| Question | Ruled answer | Standing | Narrowed or superseded by | Carried by |
|---|---|---|---|---|
| Can a downstream row repeat a source attribute or reason? | No (§2.1, 2026-08-24) | RULED | The clue store is exempt | rule 5 |
| Should a parity check keep two copies in step? | No. Remove the copy (2026-08-24, cited by recorders) | RULED | none | rule 5 |
| Can a list, JSON or note go in one cell? | No (2026-11-06) | RULED | none | §4 |
| Where does content with no column go (a provision, a qualitative figure)? | "just add a column if need be?" (2026-12-09) | ANSWERED. It is a question, so the column design is the recorder's [reading, unratified] | none | glossary **provision** |
| How many judgment rows can one source give? | Many (1:N) | RULED | Q1's 1:1 was withdrawn on 2026-08-27 | §3 |
| Link table, or one row per combination? | "link table unless that is more prone to errors" (2026-11-06, PS:4926). This supersedes the 2026-08-28 rule "Never a population_* link table" (OD-39: "Yes, the 2026-11-06 ruling supersedes that clause", PS:6076) | RULED | none | ledger |
| Where does narrative reasoning go? | Long-text columns, as a supplement (2026-08-21) | RULED | none | not in CLAUDE.md [GAP] |
| Delete wrong rows, or retire them? | Retire in place (2026-09-16) | RULED | Supersedes the 2026-09-13 "delete" | not in CLAUDE.md [GAP] |
| Which status vocabulary applies? | RETIRED, PROPOSED, ACTIVE, RESOLVED-EVIDENCE, RESOLVED-CONSENSUS, CLOSED, DEFERRED, SUPERSEDED (2026-08-14/15) | RULED | An inference that retired SUPERSEDED was overturned | schema CHECK |
| Store rows for a lens the parameter does not concern? | "Do not store table rows for parameters when there is a missing lens for a disability population or access need" (2026-10-29, governance/evidence-methodology.md:176) | RULED | Retires `not_applicable` as a stored assertion | evidence-methodology §2.5 |
| Can Claude hand-edit a cell? | Only qualitative cells and failed writes, logged (OD-123). A refusal is never hand-written (OD-129(a), ratified default, PS:9271) | RULED | Narrows the 2026-09-20 "not hand edit" | glossary **fixed by hand** |
| Can a repair reach the canonical database? | Yes, if logged, by migration (2026-12-07) | RULED | Amends rule 3 | rule 3. See [GAP] in E |
| Reformat a value or unit in place? | "Yes, reformat in place" (OR-3, 2026-10-29, PS:4618) | ANSWERED | none | ledger |
| Does the base need admitted evidence? | No. Justifying evidence is absorbed, and its ref_id is kept for provenance only | RULED | OD-71 narrows 2026-11-06 | ledger |
| Where are unresolved issues filed? | The gaps table, with resolution and provenance (2026-11-20) | INSTRUCTION | none | glossary **gap** |
| Is a static build or committed page allowed? | No (~2026-08, 2026-10-30) | RULED | The stopgap build was deleted on 2026-10-14 | §3; glossary **render** |
| What does render hold? | OW-1 (2026-10-29) and the render definition (2026-11-06) | RULED | none | §3, in part |
| Who writes an element page? | "Written by the pass" (OR-14b, 2026-11-13, T-037-render.md:176) | ANSWERED | none | ledger |
| Which figures does a page show? | Min, mode, median and max, colour-coded by surveyed code bodies. All values go to synthesis (OD-63) | RULED | none | not in glossary [GAP] |
| A value with no named group? | "who on earth is that 800-1300mm for?" (2026-10-29) | RULED (correction) | none | recorder's page-requirements file |
| Show an empty "Not set" card? | No: "that just means that it shouldn't be showing on the page" (PS:4845) | INSTRUCTION | none | ledger |
| What leads the page? | The most accommodating value (2026-12-02) | INSTRUCTION | none | §6 |
| How should the page look? | Not yellow or bone, not harsh black and white, little clutter, accessible. Keep the book-era organisation but not its style (10-29 to 12-02) | INSTRUCTION | 12-02 adds "harsh" | none [GAP] |
| Can a page claim the correct design? | No. "PRESENTING information without claiming correctness" (rep.). The project "does not claim with own authority" (2026-11-14) | RULED | The 2026-11-14 statement supersedes the 2026-10-30 "tells you the correct way" | glossary **page** |
| Prose register? | "shall be" is retired (2026-04-26 RULE). OD-60: "prose register needs to be rewritten according to doctrine mission etc it is stale", and "od60 yes" (2026-11-14) | RULED | OD-60 makes the voice-style rules stale | prose-style-checker skill [GAP: stale] |
| Is the ramp pilot a finding? | No: "it was only a test case to help find more rules." (2026-12-04) | INSTRUCTION | none | glossary **page** |

## C. Test set

| OD | C5 finding |
|---|---|
| **143** | **Admission is settled by OD-46**, a ratified default (2026-11-19, PS:7990): "admit as declared, scoped-out codes". PS:9970 agrees. **Each row needs a name**, from the 2026-12-02 "actual country name" correction. **Tanzania's name form is OPEN.** Settling it needs the owner's form, or a ruling that OD-72's displayed-name rule reaches jurisdictions [reading, unratified]. |
| **144** | **Partly settled.** The owner answered the circle on 2026-12-14. For the page: an empty value is not shown ("Not set", 2026-10-29), and the headliner is the most accommodating value (2026-12-02). With no recorded direction of benefit, the choice between a gap and a graded range is **OPEN**. The rest belongs to C3. |
| **147** | Answered on 2026-12-14. Corroborated by OR-14 and OW-1. |
| **152** | **Not settled.** "radically transparent" (rep.) and "compile all evidence in tables for comparison" pull against "we have to CURATE what we show" and "i REALLY dislike the amount of text clutter". The "Not set" rule is the nearest analogue [reading, unratified]. It is OPEN until the owner chooses. |
| **153** | **The display half is settled.** A single code value is shown in the exhaustive comparison and master table (2026-10-29/30, 2026-11-06), not hidden. Its marker and its state belong to C2/C3. |
| **154** | **Settled for the page.** By OD-63, synthesis uses all values, and the page shows min, mode, median and max colour-coded by code body, with the master comparison table. "Do not highlight the steepest slope allowed in the codes" (rep., 2026-10-29). How the determination weighs the values belongs to C3. |
| **155** | **Partly settled.** For a parameter and disability-lens pair, no row is stored (2026-10-29), so no row carries a reason. Any reason belongs to the table that holds the act (§2.1). DEFERRED counts the deliberate passes (2026-08-14). For a language and jurisdiction pair, see C4. The P1/P2/P3 ordering is not in C5. |
| **156** | **Partly settled.** A withdrawn or folded source is retired in place, not deleted (2026-09-16). Nothing stays rendered "where it can be read as current" (rep.). D-0186 rejected surfaces that publish "determinations the data no longer holds" (rep., 2026-09-02). Whether the page is **held back** or shows the source as stale is **OPEN**. The 2026-11-17 propagation messages are questions, not rulings. |
| 145, 146, 148–151, 92/99/100 | Not settled by C5. The ramp pilot settles no ramp value (2026-12-04). |

## D. What keeps going wrong

| Pattern | Owner's words (dated) | Standing instruction |
|---|---|---|
| Writing an "owner directive" he never gave, or stretching a ruling | 2026-08-24: "I didn't rule the morning one -- that was machine bundled without my notice." 2026-08-15: "yes we keep superseded" | Attribute only quoted words, and mark extensions `[reading, unratified]`. The false attribution still stands at `references/citation-tagging-protocol.md:108`, `references/phase-b-handoff.md:259` and `governance/conceptual-model.md:200` [GAP]. |
| Copying a fact | 2026-08-23: "that's stupid. we need to deduplicate." | Remove the copy (A1). |
| Strings where columns belong, and empty columns | 2026-08-24: "why are we talking about text strings?" 2026-09-20: "why are so many columns not being filled in?" and "why isn't locator structure being followed?" 2026-12-07: "so we have nothing in our database as to how to handle non-quantitative figures?" | Fill the typed column, or add one. |
| Claiming a write that was refused | 2026-09-18: "add the verb -- do not claim the write happened" | Add the verb, or log a failed write as a gap. |
| Rendering without precedent | 2026-12-02: "This artifact isn't useable. Where is the reference to precedent work?" Also: "If you were to return to the previous renditions of pages throughout repository history as well as review …/_archived/site etc you will find stuff you are missing" [OM-12:442] | Read `_archived/site`, the `guidebook.css` colour coding and the archived part04 [OM-12:499, :510] before building. Take their organisation, not their style. |
| Palette, contrast and clutter | 2026-10-29: "way less yellow". 2026-12-02: "harsh black and white", "this amount of visual contrast is painful", "tbf i want it less bone/yellow", "i REALLY dislike the amount of text clutter" | Use soft contrast that still passes accessibility, accordions and popups, and curate. |
| A value with no group | 2026-10-29: "who on earth is that 800-1300mm for?" | Every shown value names whom it is for. |
| A code with no name | 2026-12-02: "wtf base jurisdictions needs to have actual country name" | Base rows carry readable names. |
| Weighing a ruling against paperwork | SUPERSEDED, the 1:1 rule and the link-table clause were each overturned | Rule 0. |

## E. Hand-offs and caveats

**[GAP] in the spot-repair route.** Rule 3 and the glossary entry **fixed by hand** both call the migration route the recorder's reading, unratified. But the owner wrote "and then migration for the repairs" [OM-12:1048, 2026-12-07]. This was in the same harness session as the spot-repair statement. Read narrowly, the migration route is the owner's instruction. Doing the repair on scratch first, and the log file, remain the recorder's.

**Not the owner's words:**
- "anything like citation which is stored in .md should be recorded in a table." The cluster labels it "(evening)" [commit 8083], but the owner disowned it on 2026-08-24.
- The March–May 2026 reported directives: the Part restructuring, the Part 2 sort, "no BAR in Volume I" (superseded, per collect-L1), CO-0004, and "intensify economic analysis".
- "as per sqlite or whatever", which is a paraphrase.
- "that table", which is a fragment.
- The OD-17 to OD-72 default texts. They are an adjudicator's wording, ratified by "Sure, append. Ratify all." (PS:7976).

**Unusable without their questions:** OR-9, OR-19, OR-21 and OR-24 [OM-10:1582-1599].

**Belongs to other clusters:**
- **C2:** OD-140 "1 Remove this tier limit."; the 2026-11-14 glyph, triangle and thin entries; the 2026-08-13 backend extract surface; G8; "Yes, add the disclaimer and convergence line."; OD-51.
- **C3:** OD-63 to OD-66 tolerance; the lens in judgment; "lower_control on both"; D3 "keep the rule"; "Conflation is recorded, not resolved"; OD-47/48/52/62/67/69/72; the 2026-11-28 "evidence … shouldn't be getting refused" ("mission critical"); the restamp rulings; D-0183.
- **C4:** "UK is canonical, add BE HR INT ES IT to the enum"; PT/FI/UN/UG; jurisdictional_values reference-only (2026-08-12) and "restore as research_code_leads" (2026-09-02).
- **C6:** website last; the pilot process orders; "Ensure D-0184 is propagated."; the 2026-09-10 schema instructions.
- **C1:** the five layers; "table size is not a limit" (rep.).

**Dependencies:** A3 and A4 rest on C3's "most accommodating" and on OD-136.

**[CONFIDENCE]:**
- The owner lines dated 2026-10-29 come from a recorder's requirements file. They read as typed text, but their dates rest on that file.
- The parity-check corollary survives only in assistant prose.

**[ASSUMPTION]:** "do not rely on artifacts" means build artefacts, not the claude.ai review artifact the owner asked for ("Show me as an artifact", 2026-12-02).
