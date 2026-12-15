# Adjudicated rulings — cluster C1: purpose, simplicity, doctrine

Quotations are copied from the cluster file's Q fields (or, marked "opened", from the src). PS:n = `references/project-standards.md:n`;
other paths as in the brief. Unquoted sentences are mine; `reported` entries are support only.

---

## A. Through-lines (ordered by prominence)

### A1. The project is simple: least machinery, least code, delete freely

**Principle.** Build only what the goal needs; minimum code that performs the action correctly; removing apparatus needs evidence, not permission.

| Date | Owner's words | src |
|---|---|---|
| 2026-08-05 | "a very clean working tree that doesn't get bogged down by Claude Code constantly pulling up stale information or getting confused when scanning." | pr-corpus.txt:3422 |
| 2026-08-18 | "minimize code infrastructure so we can focus on proper content generation from research; as little code as possible without sacrificing data integrity." | workplan/2026-08-18-cull-execution-plan.md:19 |
| 2026-08-19 | "Owner ruling: the restraint was the pathology." (recorder's commit line, quoted as the ruling) | claude-md-commit-messages.txt:760 |
| 2026-10-12 | "try to simplify, reduce and distill everything as much as possible. the more code we have, the more likely we are to have conflicts, errors and issues. we want to have as little code as possible, which means the workplan needs to be deleting as well not just adding" | owner-messages-2026-10.txt:424 |
| 2026-11-06 | "we want to MINIMIZE code wherever possible. we don't require a net negative because the extreme of that means we end up with no code" | owner-messages-2026-11.txt:17 |
| 2026-11-06 | "you can add columns. … what I mean is for there to be the minimum code possible to perform the action correctly such that we are lean, agile and centralize data which in turn means we minimize errors and breaks and detritus" | owner-messages-2026-11.txt:146 |
| 2026-11-20 | "overall we need to make this project as simple as possible in infrastructure because the more exceptions we have the more complexity we guard against which is the more we spiral" | PS:8193 |
| 2026-11-21 | "We don't need a tool for many qualitative judgments/corrections because Claude IS a tool" (quoted inside OD-106) | PS:8955 |
| 2026-11-25 | "this is a simple project where we build as little machinery as possible to enact our goal"; "Remember that this project is simple!!!" | owner-messages-2026-11.txt:1516; PS:8552 |
| 2026-12-14 | "this is actually a simple research project with proper SQL infrastructure and Python hooks to ensure that Claude sessions correctly record research with academic rigour …" | owner-messages-2026-12.txt:1285 |

**Governs.** `CLAUDE.md` Goal and §8. The most frequent and most emphatic thread, rising from 2026-08 to 2026-12.

### A2. A thinking tool that presents, never an authority that prescribes; radically transparent

**Principle.** The book shows every value with its source and grade; it does not claim correctness or bind the reader. The machinery adjudicates evidence; the end product does not adjudicate the reader's conclusion.

| Date | Owner's words | src |
|---|---|---|
| 2026-04-24 (ledger doctrine; speaker unnamed) | "THE PURPOSE OF THIS GUIDEBOOK IS TO GET PEOPLE TO ASK THE RIGHT QUESTIONS. This is the most important principle governing the entire project." | PS:8 |
| 2026-04-24 | "There is no generic ideal for any population. Specifications provide ranges and starting points — not definitive answers." | PS:11 |
| 2026-07-21 | "The machinery must adjudicate evidence in order to surface the best concepts/values/figures/dimensions… If the machinery does not adjudicate, then it cannot determine any 'best' when it comes to best practices." | decisions/DR-2026-07-21-product-posture-thinking-tool-not-authority.md:43 |
| 2026-07-21 | "it is never acclaiming authority as itself… we are only ever suggesting methods/ways/approaches… we present as clearly and objectively as possible, and we never adjudicate a correct path or conclusion." | same DR:52 |
| 2026-10-30 | "remember that our guidebook doesn't take positions. it just presents what appears to be the most accommodating/gentle best practice for anything…" | PS:4822 |
| 2026-10-30 | "i want to be as radically transparent for my audience as possible while simply PRESENTING information without claiming correctness myself" | owner-messages-2026-10.txt:1678 |
| 2026-11-14 | "remember our project is radically transparent, presents all values/approaches/data for comparative purposes, provides citations for values/approaches/data, does not claim with own authority that something is the correct way to design but instead simply showcases the best/ideal value/approach/datum for the parameter in whatever context it's in" | owner-messages-2026-11.txt:735 |
| 2026-11-14 | "remember that we are showing data, not determining. the minimum is a factual data point. acceptable isn't relevant as that's a value judgment. our ideals are simply data points" | PS:6783 |

**Governs.** `CLAUDE.md` §9; glossary **best practice**, **specification and determination**, **minimum**, **adjudicate** ("Not: … declines authority, not adjudication"). Ratified as DR-2026-07-21-product-posture ("RATIFIED — owner directive 2026-07-21", DR:3).

### A3. What the project is: record research properly in a database, then pipeline it to specifications with provenance

| Date | Owner's words | src |
|---|---|---|
| 2026-08-27 | "you research slugs, evidence research, judge evidence, synthesize judgments, specify syntheses, and render specifications" | governance/pipeline-operations.md:118 |
| 2026-11-20 | "all i want is for the information to be properly recorded in a database that's it and then we squeeze it through a pipeline" | owner-messages-2026-11.txt:1380 |
| 2026-11-20 | "we research, we record, we verify we recorded things accurately, we evaluate things in context with other related things, we synthesize then show" | owner-messages-2026-11.txt:1394 |
| 2026-11-20 | "base is the substitute for me asking for a research topic directly" | PS:8127 |
| 2026-12-14 | "this is a simple project insofar as we have a large list of concepts/terms to research across languages and jurisdictions, and our goal is to perform research and record evidence with academic rigour such that we have a large repository of knowledge from which to adjudicate, interrogate and synthesize such that we can compile a comprehensive set of design specifications with provenance." | PS:9757 |

**Governs.** `CLAUDE.md` Goal sentence and SPINE; the premise-check skill (owner instruction 2026-12-14, PS:9742). The goal sentence is the test of whether any machinery is needed (A1).

### A4. A walkable, flexible pipeline: all directions, no hard-coding, no dead ends

| Date | Owner's words | src |
|---|---|---|
| 2026-08-27 | "the pipeline must be walkable all directions (read write both ways) · render must end up able to pull data across all tables all stages" | workplan/2026-10-23-pipeline-resolution-workplan.md:16 |
| 2026-10-12 | "the less hard coded, the better"; "centralized where possible and rely on pointers and injectable code" | owner-messages-2026-10.txt:498, :495 |
| 2026-11-12 | "ensure that our pipeline can be run in all directions at any stage in such a manner where we can dynamically research, adjudicate, synthesize, specify and render across a multitude of languages and jurisdictions." | PS:5222 |
| 2026-11-12 | "pipeline must be flexible" / "and that means pipeline must not have hard coded behaviours" / "or dead ends or whatever" | PS:5307, :5322, :5324 |

**Governs.** `CLAUDE.md` rules 5, 7a, 8 (point, derive, never curate). Recorder's gloss of 2026-11-12, "a stated rule is not hard-coding" (commit-messages-owner.txt:19053), is `reported` only.

### A5. Decide for long-term integrity; the three ordered criteria

| Date | Owner's words | src |
|---|---|---|
| 2026-05-09 | "DR-2026-05-09 marked ADOPTED per owner directive 'long-term integrity and health'." (reported) | commit-messages-owner.txt:110 |
| ~2026-09-13 | "We need to ensure that we are making the best possible choices for long-term integrity." | owner-messages-2026-09.txt:1355 |
| 2026-11-12 | "(1) long-term integrity of project in terms of accuracy, academic rigour and provenance, (2) making information legible for different user types, and (3) ensuring comprehensive coverage across all disability lenses, ethical approaches and universal/population/individual design modes" | PS:5386 |
| 2026-11-13 | "Yes: 1, then 2, then 3" (OI-14) | PS:6199 |

**Governs.** Any delegated adjudication, this guide included.

**Secondary threads** (real but narrower): the individual is irreducible (Person Mode, "probably the most important principle in the entire project", 2026-07-13, workplan/ratification-execution-register-2026-07-13.md:151) yet generalisation is a legitimate floor ("something is better than nothing, and a solution that serves 95% beats one that serves 50%.", 2026-07-21, governance/functional-taxonomy.md:110; RULED); a clean search surface so sessions do not meet stale material (2026-08-06 pr-corpus.txt:3664; 2026-09-09 commit-messages-owner.txt:12369; 2026-12-02 owner-messages-2026-12.txt:564); best practice is the current, most accommodating practice (2026-10-30 PS:4820, :4822, :4826).

---

## B. Rulings by question type

| Question type | Ruled answer (owner's words, date, src) | Standing | Supersedes / narrows | Already carried by |
|---|---|---|---|---|
| Should I add a check, table, verb or script for this? | "this is a simple project where we build as little machinery as possible to enact our goal" (2026-11-25, owner-messages-2026-11.txt:1516); "the more exceptions we have the more complexity we guard against which is the more we spiral" (2026-11-20, PS:8193) | INSTRUCTION | — | `CLAUDE.md` Goal, §8 |
| Does a qualitative judgment or correction need a tool? | "We don't need a tool for many qualitative judgments/corrections because Claude IS a tool" (2026-11-21, PS:8955) | ANSWERED (quoted within OD-106, which stays REFERRED BACK) | — | none explicitly; `[reading, unratified]` supports §8 "do nothing" |
| Must a PR's code total shrink (net-negative)? | No: "we don't require a net negative because the extreme of that means we end up with no code" (2026-11-06, owner-messages-2026-11.txt:17) | RULED | Supersedes the 2026-10-12 net-negative rule (claude-md-added-lines.txt:1805; commit 184bb6fe) | `CLAUDE.md` §8 Minimise code |
| May I add columns? | "you can add columns." (2026-11-06, owner-messages-2026-11.txt:146) | RULED | — | `CLAUDE.md` §4 schema shape |
| A tooling PR adds many lines; is that allowed? | "Name the exception" (2026-10-28, PS:4582) | ANSWERED, for the owner-interface PR only; the entry's own ACTION (4) forbids reading it as a ruling on other PRs | `[reading, unratified]`: largely moot since 2026-11-06 dropped net-negative | `CLAUDE.md` §8 ("names what the added code reads …") |
| May I delete code/scripts/checks without asking? | "Owner ruling: the restraint was the pathology." (2026-08-19, claude-md-commit-messages.txt:760; recorder's line) | RULED (via OD-10 signing) | Reverses earlier owner-gating of retirements (H1 notes) | `CLAUDE.md` §8 |
| Where does retired material go? | "git history is the archive for CODE … _archived/ IS allowed to grow and is the right home for retired CONTENT" (2026-08-19, commit-messages-owner.txt:6948, recorder's statement of the ruling); "archive prior corpus so it can't be found by tools we use commonly." (2026-09-09, commit-messages-owner.txt:12369) | RULED | 2026-08-19 reverses the 2026-08-05 archive-fork premise (DR-2026-08-19:606) | `CLAUDE.md` §7 (.ignore), §8 |
| May data rows or identifiers be hard-deleted? | "retire in place then" (2026-09-16, PS:3540, opened from LED-169's src) | RULED | LED-169's boundary sentence (workplan/pipeline-state-graph/RULINGS.md:101) is the recorder's, not the owner's | C5 territory; hand-off |
| Is a hard-coded list/threshold acceptable? | "the less hard coded, the better" (2026-10-12); "pipeline must not have hard coded behaviours" (2026-11-12, PS:5322) | INSTRUCTION | — | `CLAUDE.md` rules 7a, 8 |
| Does the book recommend or rule on a design? | "our guidebook doesn't take positions" (2026-10-30, PS:4822); "does not claim with own authority that something is the correct way to design" (2026-11-14, PS:6837) | RULED | Overrides 2026-10-30 "in that it tells you the correct way to design something" (PS:4827; glossary) | glossary **specification and determination**, **best practice** |
| Then does the machinery adjudicate at all? | "The machinery must adjudicate evidence in order to surface the best …" (2026-07-21, DR-product-posture:43); determination is "not so much a strict computation as a contextual adjudication" (2026-12-14, PS:9768 answer 3; C3) | RULED (DR ratified 2026-07-21) | 2026-12-14 narrows the 2026-09-09 "computed" rule (C3) | `CLAUDE.md` §6; glossary **adjudicate** (OWNER DECISION NEEDED on which sense) |
| Is "acceptable" a rung beside minimum and ideal? | "acceptable isn't relevant as that's a value judgment" (2026-11-14, PS:6783) | RULED | retires the "Ideal → Best Practice → Acceptable → Minimum" rung (glossary **minimum**, OD-60) | glossary **minimum**; OD-60 "it is stale" (owner-messages-2026-11.txt:823) |
| What is best practice when only a code speaks? | "unless an academic article or some professional body improves upon germany's standard, that's identified as the best practice" (2026-10-30, PS:4822) | RULED | — | glossary **best practice** ("where only code informs it, code determines it") |
| What do "inclusive / accessible / universal" mean? | Inclusion of persons with disabilities (2026-05-11, PI v10.14:33, reported) | recorder's reading, carried by `CLAUDE.md` §9 | ~2026-03-15 "Universal design is co-extensive with code compliance — the floor" (PS:23) is stale against OD-48 | glossary **universal** |
| Do we need licences for sources or classifications? | "We do not need licenses as this is a not-for-profit advocacy project." (2026-11-12, OD-15, PS:5957); "oh fuck off with the "no electronic copy". we are doing a not for profit volunteer advocacy project. this is fine" (2026-11-06) | ANSWERED | Does not touch the output licence (A11 CC BY-SA 4.0, 2026-04-30, reported only). `OPEN:` whether A11's output licence still stands; nothing in this cluster revisits it | — |
| By what criteria does a delegate decide? | the three numbered criteria (2026-11-12, PS:5386); "Yes: 1, then 2, then 3" (2026-11-13, PS:6199) | ANSWERED | — | ledger only; `[GAP]` not in `CLAUDE.md` |
| Several governing documents disagree; which rules? | "why would we want multiple authorities" (2026-11-26, PS:8659) | ANSWERED as a correction (one order of authority) | reopens sweep C4 | `CLAUDE.md` preamble (instrument → this file, rule 0 over both) |

---

## C. Test set (OD-143 to OD-156; OD-92, OD-99, OD-100)

C1 holds posture, not the operative rules most of these turn on.

| OD | Settled by C1? | Rulings |
|---|---|---|
| OD-143 (17 orphan countries) | **No.** | Belongs to C4. The ledger's 2026-12-14 (fourth) reading cites OD-46 (2026-11-19) and the 2026-10-30 "do not include countries outside of the major identified countries for now" (PS:4832, outside this cluster). |
| OD-144 (no direction of benefit) | **In part.** The solid-circle half is answered 2026-12-14 ("Solid circles only for high tier evidence provided", PS:9954; C2). C1's posture bears on the rest: "remember that we are showing data, not determining. the minimum is a factual data point" (2026-11-14, PS:6783) and "presents all values/approaches/data for comparative purposes" (2026-11-14, PS:6837). `[reading, unratified]`: these favour showing the recorded values over hiding them. `OPEN:` whether gap, graded range or both; the record does not choose. |
| OD-145 (foreign figure decides; unreviewed MT) | **Answered elsewhere** (2026-12-14, PS:9954: "a foreign language can decide an answer before English exists"; answer 2 of PS:9768, machine translation accepted for now; C4/C2). C1 adds only the posture "radically transparent" (2026-10-30, 2026-11-14), which `[reading, unratified]` supports labelling an unreviewed translation as such. |
| OD-146 (co-researchers; REF-01084 at ●) | **No** (C2). Answered 2026-12-14 "Co-researchers as per academia". |
| OD-147 (determination reads conflicts/connections) | **Yes, with the 2026-12-14 answer.** The goal sentence "we evaluate things in context with other related things, we synthesize then show" (2026-11-20, owner-messages-2026-11.txt:1394) and the spine "specify syntheses" (2026-08-27, governance/pipeline-operations.md:118) state it; the owner's "Determination/specification obviously works from syntheses as well given pipeline" (2026-12-14, PS:9954) confirms it. |
| OD-148 | **No** (C2). |
| OD-149 (separate reviewer instance) | **No.** C1's simplicity thread weighs against new apparatus but does not answer it. Related: the ledger's 2026-11-25 ACTION (a different instance checks each delegated resolution) is about delegated rulings, not translation (C6). |
| OD-150 (refuse T1 search until Co-1/T2/Co-2 searches exist) | **No.** `[reading, unratified]`: a refusal is machinery, so §8 and "build as little machinery as possible" (2026-11-25) put the burden of naming what wrong thing reaches the book on whoever proposes it. `OPEN:` needs C4's research-order rulings. |
| OD-151 (research "done") | **No** (C4: "4 stops finding anything new", 2026-12-14, PS:9768). |
| OD-152 (show empty searches; scope of listing) | **No.** "presents all values/approaches/data" (2026-11-14) is about values, not searches; extending it to search logs would pass its words. `OPEN.` |
| OD-153 (code-only value) | **In part.** "something is better than nothing" (2026-07-21) and "unless an academic article or some professional body improves upon germany's standard, that's identified as the best practice" (2026-10-30, PS:4822) rule against hiding a code-only answer; "You do not need to find evidence for why 1:12 was the code floor" (2026-10-30, PS:4818–4836, outside this cluster) and answer 5 of 2026-12-14 ("that's tier 4/5/6, so just a weaker grade figure", C3/C2) settle the grade. `OPEN` in C1: "provisional" versus "stated"; that is C3. |
| OD-154 (spread of code values) | **In part.** "presents all values/approaches/data for comparative purposes" (2026-11-14, PS:6837) settles that the spread is shown. The form (side by side versus a normal set) is not settled here; answer 9 "side by side as it's contextual/conditional" (2026-12-14) concerns opposed needs between groups (C3), and must not be read as answering this without saying so. |
| OD-155 (scope-out reason; P1/P2/P3 order) | **No.** Caution for the orchestrator: "Yes: 1, then 2, then 3" (2026-11-13, PS:6199) orders the three **delegation criteria**, not jurisdictions P1, P2, P3. The jurisdiction words are "Yes it is P1+P2+P3" (2026-10-30, PS:4832; C4). |
| OD-156 (withdrawn or folded source) | **In part.** "We are interested in what are best practices NOW … the current state of everything" (2026-10-30, PS:4826) and "retire in place then" (2026-09-16, PS:3540) give: the row stays, retired, and a withdrawn source does not speak for current practice `[reading, unratified]`. `OPEN:` whether its claims hold the page back. |
| OD-92, OD-99, OD-100 | **No.** Ledger texts (PS:8759–8878) concern markers and unretrievable sources (C2). C1 gives only the ramp-slope session's best-practice rule (2026-10-30, PS:4822). |

---

## D. What keeps going wrong

**D1. Building machinery the goal does not need.** The owner has had to stop plan growth repeatedly.
- 2026-09-02: "Why is our repair plan so big if we can do research already?" (owner-messages-2026-09.txt:13)
- 2026-09-27: "What guarantees can be provided that this all isn't just spurious excessive infrastructure work?" (sessions/session_2026-09-27-repo-data-status-check-ht2rsn.md:9)
- 2026-11-20: "is it REALLY that complicated?" (owner-messages-2026-11.txt:1368); 2026-11-27: "how much of this, realistically, actually needs to be done?" (:1580)
- 2026-12-14: "I am a high level director." (owner-messages-2026-12.txt:1285); "Why are tests being evaluated if they're tests?" (:1288)

**Standing instruction:** size every plan against the goal sentence; apply §8's order.

**D2. Over-reading a simplicity rule into its extreme.** The net-negative rule.
- 2026-11-06: "net negative rule? that is supposed to be reserved for minimizing code infrastructure?" (owner-messages-2026-11.txt:14); "another session has pointed out that there is an erroneous "net negative" rule which taken to extreme means we have no code" (:146). 
**Standing instruction:** minimise code means minimum *correct* code; columns, refusing writers and tests that can go red are not waste.

**D3. Writing the book as an authority.** Recorded statements that the book tells the reader "the correct way" had to be overridden (glossary on PS:4827 against PS:6837); "acceptable" had to be struck as a value judgment (2026-11-14); the prose register was called stale: "od60 prose register needs to be rewritten according to doctrine mission etc it is stale" (2026-11-14, owner-messages-2026-11.txt:823).

**Standing instruction:** present values with sources and grades; never "the project decides", never an "acceptable" rung.

**D4. Putting to the owner what his rulings already answer.** "I believe every thing you have asked for my decisions are covered by previous rulings and context." (2026-12-14, PS:9954); "the owner will not answer now, carry it out, the project is simple" (2026-11-25, commit-messages-owner.txt:21412, reported); the owner's own "I don't want to answer these right now so just make it happen" and "Remember that this project is simple!!!" (2026-11-25, PS:8545–8552, opened).

**Standing instruction:** search this guide, the ledger and the glossary first; ask only what no ruling reaches, with context, numbered OD-n.

**D5. Stale material found in the repository.** "Remember that we need to prevent Claude from reading the repository and coming across stale/bad information because it isn't organized correctly" (2026-12-02, owner-messages-2026-12.txt:564). The same aim drove `.ignore` (2026-08-06) and the 2026-09-09 archive ruling.

**Standing instruction:** retire superseded content out of the common search path; never file into a prior-version container (`CLAUDE.md` §7).

---

## E. Hand-offs, dependencies, and authorship flags

**Belongs elsewhere (by content, though tagged here):**
- D-0165 room acoustics (2026-10-29, owner-messages-2026-10.txt:1604): C3.
- Audience lens (2026-10-30, notes-B-doctrine.md:310) and G5 (2026-07-13, RATIFICATION-PACKAGE-2026-07-12.md:38): C3/C5.
- Owner review interface (2026-10-27, owner-messages-2026-10.txt:1463): C5.
- Five layers (2026-09-09, PS:2594–2598) and the 2026-09-10 broken-path ruling (owner-messages-2026-09.txt:523): C6/C5.
- Base as a multilingual matrix (2026-11-06, PS:5180; 2026-11-12, PS:5224): C4.
- "retire in place then" (2026-09-16): C5.

**Rulings this cluster depends on:** the 2026-12-14 marker answer (C2); determination as contextual adjudication and its reach (C3, OD-136); research order, scope and saturation (C4); translation rules (C2/C4); delegation conventions and different-instance checks (C6).

**Not the owner's words, or unestablished speaker (do not cite as rulings):**
- Core Doctrine, PS:8–54 (2026-03/04): no speaker named. The "ask the right questions" sentence binds through `CLAUDE.md` §9, not as a dated owner quote. [CONFIDENCE: medium these are the owner's.]
- LED-169's boundary sentence (RULINGS.md:101): recorder's; the owner's words are "retire in place then".
- All `reported` entries (DIR-24, DIR-28, A11 licensing, "clean data, transparent methodology", the 2026-08-02 "destination" twelve-stage table, superseded by the 2026-08-27 spine, the "owner's test" line, the 2026-11-12 "stated rule is not hard-coding" gloss, the four-capabilities list): support only.
- PI v10.14 lines (2026-05-11, ~2026-05-20): PI text, authorship not shown.
- The 2026-12-14 Python style brief (owner-messages-2026-12.txt:1129–1161) was pasted by the owner, then he asked "how well would the abovoe work for our project?" (:1171). It is a brief he offered, not a ruling adopted for the project. [ASSUMPTION: treated as an INSTRUCTION only for its consistency with §8; `OPEN:` whether a `python.md` is adopted.]

**Suspected missed (not collected into C1):** "Please ensure Fable works from correct high-level project context (eg mission, conceptual model, evidence architecture) … the pipeline needs to actually work according to its premises." (2026-12-14) sits in C6 and belongs with A3; the 2026-11-20 "all you have to do is look through my previous rulings…" is in C6 and is the strongest single warrant for this guide.
