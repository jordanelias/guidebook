# Owner rulings guide

Status: a reference, built 2026-12-15 (first built 2026-12-14) from the owner's own words. It supplements, and never overrides, `CLAUDE.md`,
`governance/`, skill text, or any later owner statement.

## 0. What this is and how to use it

**What.** The owner's rulings, arranged so a session can answer from his earlier words the kinds of question it would
otherwise put to him again (owner, 2026-12-14: "I believe every thing you have asked for my decisions are covered by
previous rulings and context." [OM-12:1123]).

**Precedence.** `CLAUDE.md`, `governance/`, skill text and any later owner statement win over this file. Under `CLAUDE.md`
rule 0, a live owner statement beats every ratified record, this one included. Where a rule has a home in `CLAUDE.md` or the glossary,
the guide points to it and does not restate it (rule 5); it quotes the owner's words as the evidence for each ruling.

**How to use it.** Before putting any question to the owner: (1) find its type in §2 or §4; (2) if the record settles it,
apply it and cite the ruling; (3) if it does not, ask, numbered with the next OD-n, framed by what it changes in the book.
Read it with `governance/glossary.md`, which fixes what a word means; this guide never redefines a word.

**Standing of an entry.** RULED: the owner's ruling or ratification fixes it. ANSWERED: his answer to a put question.
INSTRUCTION: how he wants work done. *Reported*: a recorder's sentence about him; it supports, and never settles alone.
*Recorder's reading* or `[reading, unratified]`: an inference, never a ruling. *Ratified default*: a delegate's text he
ratified by a blanket yes; RULED, but not his words, so it is described and never put in quotation marks. *Delegated
resolution*: a model's decision under his grant, within the grant's limits (OD-79, §2a); it stands until he reverses it
and never overrides his ruling.

**Keys.** `PS:n` = `references/project-standards.md` line n as of 2026-12-14. Line numbers drift as the ledger grows:
locate every `PS:n` by the words quoted beside it, never by the number. `RG` = `scratchpad/123452ba-c155-51b1-a02e-50b204295f90/rulings-guide/`; `OM-MM:n` = `RG/owner-messages-2026-MM.txt:n`;
`PR:n` = `RG/pr-corpus.txt:n`; `CM:n` = `RG/commit-messages-owner.txt:n`. Text in quotation marks is the owner's, copied.
No count of anything the repository can compute is typed here.

---

## 1. Through-lines

### T1. The project is simple: least machinery, minimum correct code, delete freely
- 2026-08-18: "as little code as possible without sacrificing data integrity." [workplan/2026-08-18-cull-execution-plan.md:19]
- 2026-08-19, reported only: a commit message of that day records, in the recorder's words, an owner ruling that the restraint was the pathology [RG/claude-md-commit-messages.txt:760]; it supports and never settles alone.
- 2026-10-12: "the more code we have, the more likely we are to have conflicts, errors and issues." [OM-10:424]
- 2026-11-06: "we don't require a net negative because the extreme of that means we end up with no code" [OM-11:17]; "what I mean is for there to be the minimum code possible to perform the action correctly" [OM-11:146]
- 2026-11-20: "the more exceptions we have the more complexity we guard against which is the more we spiral" [PS:8193]
- 2026-11-21: "We don't need a tool for many qualitative judgments/corrections because Claude IS a tool" [PS:8272]
- 2026-11-25: "this is a simple project where we build as little machinery as possible to enact our goal" [OM-11:1516]
- 2026-12-14, the premise: "this is a simple project insofar as we have a large list of concepts/terms to research across languages and jurisdictions, and our goal is to perform research and record evidence with academic rigour such that we have a large repository of knowledge from which to adjudicate, interrogate and synthesize such that we can compile a comprehensive set of design specifications with provenance." [PS:9757]
- 2026-12-14: "this is actually a simple research project with proper SQL infrastructure and Python hooks" [OM-12:1285]
- 2026-12-14, Python style, pasted by him and adapted ("Adjudicate best choices then fully implement"): "Make the smallest change that satisfies the request." [OM-12:1151]; carried by `.claude/rules/python.md`, which applies to code added or changed.

Governs every proposal to add a check, table, verb or script. Carried by `CLAUDE.md` Goal and §8, and `.claude/rules/python.md`.

### T2. He is a director and overseer: decide from his record, log for his vetting, ask only what it leaves open
- 2026-05-09: "whatever makes sense for long-term integrity and health" [decisions/DR-2026-05-09-adversarial-research-protocol.md:3]
- 2026-09-10: "yeah, I want it to decide as much as possible. I'm an overseer" [OM-09:780]
- 2026-11-06: "i want you to resolve everything based upon my rulings and what you can logically infer from their careful reading" [OM-11:143]
- 2026-11-12, the criteria a delegate decides by: "(1) long-term integrity of project in terms of accuracy, academic rigour and provenance, (2) making information legible for different user types, and (3) ensuring comprehensive coverage across all disability lenses, ethical approaches and universal/population/individual design modes" [PS:5386]; ordered 2026-11-13: "Yes: 1, then 2, then 3" [PS:6199]
- 2026-11-20: "all you have to do is look through my previous rulings, claude.md, mission and doctrine and all other high-level messages that i have sent historically" [OM-11:1356]
- 2026-11-25: "authority granted to opus to approve and ratify" [PS:8482]
- 2026-12-02: "Opus to adjudicate resolve ratify all issues identified for me. Just log decisions for my future vetting." [OM-12:14]
- 2026-12-04: "My rulings always override." [PS:9483], an answer to a question of that day's lessons review (the recorder read it as overruling the colour clauses of R11 and R16); the general rule is `CLAUDE.md` rule 0.
- 2026-12-14: "opus or fable to resolve the issues identified for me based upon high level rulings and doctrine etc" [PS:9801]; "I am a high level director." [OM-12:1285]
- 2026-12-14, the premise check: "we should be able to check the premise of the pipeline as well as the premise for each stage from a high level conceptual abstract level and from there we can evaluate the actual machinery in terms of whether it behaves according to director expectations" [PS:9744]; carried by the `premise-check` skill.

Limits. Content and doctrine sign-off stays his (`CLAUDE.md` §8), jurisdiction included. The grant's reach is OD-79 (a
delegated resolution of 2026-11-25, PS:8504): it covers approving the coordinator's work and decisions of schema, method
and ordering that satisfy methods he has ruled; it does not reach population-taxonomy structure or the statement that a
group has a need, what the owner meant by his own words, a row the schema binds to an `Owner` ledger entry, or a task the
convention opens only on his answer. A delegated resolution is cited as delegated, never overrides a standing owner ruling,
and he may reverse it: that is the recorder's convention of 2026-11-12 (PS:5386 to PS:5397), which he has not disowned.
His own words there were only "I guess opus can do it" [OM-11:222], in answer to how many decisions a model could resolve
by his three criteria; he later ratified the criteria's order ("Yes: 1, then 2, then 3", PS:6199). He vets the final
result: "I will likely be the one vetting everything you do for accuracy at final stage" [PS:9774].

### T3. Present, never prescribe: a thinking tool, radically transparent, claiming no authority
- 2026-07-21: "it is never acclaiming authority as itself" [decisions/DR-2026-07-21-product-posture-thinking-tool-not-authority.md:52]; and "The machinery must adjudicate evidence in order to surface the best concepts/values/figures/dimensions" [same DR:43]
- 2026-10-30: "remember that our guidebook doesn't take positions." [PS:4822]; "i want to be as radically transparent for my audience as possible while simply PRESENTING information without claiming correctness myself" [OM-10:1678]
- 2026-11-14: "does not claim with own authority that something is the correct way to design" [OM-11:735]; "remember that we are showing data, not determining. the minimum is a factual data point. acceptable isn't relevant as that's a value judgment." [PS:6783]
- 2026-12-14: "it's not so much a strict computation as a contextual adjudication" [PS:9774]

The machinery adjudicates evidence; the book claims no authority over the reader. Carried by `CLAUDE.md` §9 and §6;
glossary **best practice**, **minimum**, **adjudicate**, **specification and determination**.

### T4. Best practice is the most accommodating value in the parameter's direction; convergence is only most common practice
- 2026-05-25: "remember that best practice is not the same as convergence/consensus." [sessions/session_2026-05-23-bpc-rewrite-phase-b-closure.md:187]
- 2026-10-29: "Yes, the most accommodating value wins" [PS:4659]
- 2026-10-30: "best practice =/= most common or agreed upon" [PS:4821]; "unless an academic article or some professional body improves upon germany's standard, that's identified as the best practice" [PS:4822]
- 2026-11-06: "the most commonly seen value/etc is NOT evidence of best practice but most common practice." [OM-11:133]
- 2026-11-14: "convergence is not evidence of best practice but most common practice" [OM-11:441]; "This means that my definition of best practice IS the same as ideal IS the same as most accommodating" [PS:6747]; "if the only values are from code then code determines the ideal/best" [OM-11:738]; the harm test: "does the research prove that the more accommodating value leads to worse results? if so, research wins. if no, code wins" [OM-11:799]; "remember that value direction of parameter matters." [OM-11:741]

How this is applied to a figure from a source that does not fix the state (coordinating session's reading of the two
rulings of 2026-11-14 and 2026-12-14, taken 2026-12-26, unratified): the figure is held and named beside the answer. It
takes the answer only once a session has recorded it, with a reason, as the same case as the figure that states the
answer (`relate-extraction --relation same_case_as`). The harm test is applied at that point, by the session: where a
finding of worse results at the more accommodating value is recorded, no judgment is recorded.

See §3, P2. Carried by glossary **best practice**, **most common practice**,
**convergent**, **minimum**.

### T5. The tier grades a claim and never gates it; one marker per value
- 2026-05-25: "t2>t3 this is enshrined" [governance/tier-system.md:4]
- 2026-07-20: "all evidence tiers can be used to anchor a best practice claim, but the strength of the claim is weighted by their tier" [decisions/DR-2026-07-20-weighted-strength-anchor-model.md:4]
- 2026-07-21: "no, it's just weak" [decisions/DR-2026-07-21-evidence-architecture-option-a-execution.md:134]
- 2026-09-13: "It is when a code/regulatory input does not have research backing that it gets the empty circle" [OM-09:1055]; derived figures: "yeah round down" [OM-09:1061]
- 2026-11-14: "the empty circle makes it clear that it's not academically or clinically derived" [OM-11:744]; grey, thin, unverified: "let's return to keeping them but they get a triangle warning" [OM-11:756]; "I think thin is when the evidence doesn't directly concern someone but is conjecture" [PS:7088]
- 2026-12-14: "5 that's tier 4/5/6, so just a weaker grade figure" [PS:9776]; "the grading is just the evidence tier for sources" [PS:9808]; "Solid circles only for high tier evidence provided." [OM-12:1123]; thin for an unnamed group "if and only if there is no existing literature that can be found which connects the unnamed group to the figure" [PS:9896], starting "with evidence of absence" [PS:9919]

Carried by `CLAUDE.md` §6 and `governance/tier-system.md` §§5, 8 (the marker table is there; it is not restated here).

### T6. Read and retrieve the source; nothing pending, skimmed or remembered counts
- 2026-05-09: "How do we stop you from pattern matching, defaulting to training data, opting for consensus?" [decisions/DR-2026-05-09-adversarial-research-protocol.md:15]
- 2026-07-26: "you should be reading your sources btw." [sessions/session_2026-07-26-energy-conservation-rest-points-seating-adversarial.md:5]
- 2026-08-02: "pending isn't good enough for us — anything pending may well not exist." [PR:11617]
- 2026-10-21: "if we can't retrieve a study, then we can't verify it as a primary source, which means that we can't claim it as a top tier." [PS:4540]; "skimmed findings cue tools for a dedicated pass." [OM-10:1312]
- 2026-10-29: "This applies only when the source is properly cited in an academic context, i.e. there is a valid academic route to the source." [PS:4725]
- 2026-11-06: "we just need to log where we retrieved from ie the url" [PS:5126]; "just record page number and line if need be too" [PS:5132]
- 2026-12-14: "8 yes" (private full copies, so verification can be re-run) [PS:9779]; "1 My own computer if need be." [PS:9894]

Carried by `CLAUDE.md` three things (1), §5(c).

### T7. Co-1's warrant is co-production; it is co-primary with T1 and credited as academia credits
- 2026-07-20: "I don't trust most architects etc to understand the way an OT would or someone with lived experience" [decisions/DR-2026-07-20-weighted-strength-anchor-model.md:6]
- 2026-08-31 (D-0178, the register's wording, which he adopted; not his words): a Co-1 tier is unwarranted-pending unless `co1_provenance` names the co-production [CM:10888]
- 2026-10-29: "Co-1 figures may set a value insofar as the source is academically sound. Otherwise, they set the direction, not the number." [PS:4622]
- 2026-11-13: "Co-1 and T1 are same value" [PS:6177]
- 2026-11-19 (OD-51, ratified default under his ratification of that date, PS:7968): Co-1 on retrieved proof of authorship [PS:7999]
- 2026-12-14: "Co-researchers as per academia." [OM-12:1123]

Carried by `CLAUDE.md` three things (3) and §6; glossary **Co-1**, **co-production**.

### T8. Record in a database and pipeline it: point, do not copy; typed columns; derive; render reads the database
- 2026-08-21: "prose should only be a supplement if it is ever used, never as the body which contains our reasoning itself" [workplan/2026-08-20-provenance-walk-execution-plan.md:320]
- 2026-08-23: "If a DOI is recorded in more than one table in evidence phase, there is duplication." [CM:8016]
- 2026-08-27: "you research slugs, evidence research, judge evidence, synthesize judgments, specify syntheses, and render specifications" [governance/pipeline-operations.md:118]
- 2026-09-13: "Shouldn't we ALWAYS be deriving from tables and writers, ie always mechanical and through code?" [OM-09:1274]
- 2026-10-30: "i want it to be coming from database directly in ideal world" [PS:4840]
- 2026-11-06: "more columns = more specificity = more flexibility imo" [PS:4965]
- 2026-11-12: "pipeline must not have hard coded behaviours" [PS:5322]
- 2026-11-20: "all i want is for the information to be properly recorded in a database that's it and then we squeeze it through a pipeline" [OM-11:1380]; the goal sentence [OM-11:1394]
- 2026-12-09: "it's evidence? just add a column if need be?" [PS:9721]

Carried by `CLAUDE.md` Goal, SPINE, rules 5, 7a, 8 and §4 (schema shape).

### T9. Disabled people through three lenses, never effaced
- 2026-07-13: "disingenuous and effacing while ignoring comorbidities and individual-specific matters." [decisions/DR-2026-07-13-person-mode-functional-capacity-not-population-range.md:5]
- 2026-09-01: "but a link MUST be tied to at least one" [PS:2554]; "and ideally it ties into many" [PS:2555]
- 2026-10-29: "a determination should never be limited to only one lens because we have different models for discussing disability (ICF, population identity, access needs)--we need to have each model filled out accordingly." [PS:4614]
- 2026-11-16: "delete medical taxonomy , medical maps and medical codes btw" [PS:7693]
- 2026-11-20: "this project will die upon itself if it doesn't treat disability identities properly." [PS:8137]
- 2026-12-14: "All evidence recorded needs to be understood in context of all people who may be impacted by what has been recorded across all lenses of ICF/needs/identities" [PS:9895]; "Use identity-need-ICF to propose links. I will correct it if need be later." [PS:9921]

Carried by `CLAUDE.md` §6 (Lens); glossary **disability-lens**, **identity**, **parameter-by-disability-lens**.

### T10. His words fix the vocabulary, and no container may predispose a finding
- 2026-08-19: "AX???? we declared using ICF codes with name." [sessions/session_2026-08-19-research-batch-01-room-acoustic-performance.md:97]; 2026-08-23: "I don't want axis to be used!!!!" [decisions/DR-2026-08-24-scaffolding-is-phase-specific.md:93]
- 2026-08-27: "reserve the word substrate for construction elements." [PS:2207]; 2026-08-28: "we don't use the word 'population' though." [PS:2457]
- 2026-09-01: "IF WE ALREADY HAVE E-08 ETC, THEN ALL OF YOUR WORK IS PREDISPOSED TO FILING IT INTO A PLACE THAT ALREADY EXISTS WHICH IS A MAJOR BIAS AND LIMITING FACTOR FOR WORK BEING PERFORMED" [PR:5823]
- 2026-12-07: "treat my example as what I want going forward." [PS:9574]; "it supersedes all." [PS:9587]; "it is better to use a hyphenated term where the relationship is clearly demarcated rather than invent/assign a new word" [PS:9672]

Carried by `governance/glossary.md` (whole) and `CLAUDE.md` §7 (item layer).

### T11. Every listed language, no English bias, everything translated; search by slug, mine everything; effort logged
- 2026-04-09: "there should have been no language weighting for evidence" [audits/_archived/language-bias-audit-2026-04-09.md:5]
- 2026-07-21: "it's okay if nothing surfaces so long as we know that we tried hard to find something to surface." [workplan/coverage-completion-loop-methodology-2026-07-21.md:119; PR:1706]
- 2026-10-09: "Slugs guide our searches, but they do not guide what we derive and mine from sources!" [OM-10:178]
- 2026-10-29 (OR-17): "It is not acceptable for the model to generate its own phrases/names/aliases." [OM-10:1592]
- 2026-11-06: "we are trying to avoid english BIAS" [PS:5206]; "you obviously can have English words for these rows." [PS:5204]
- 2026-11-20: "i only know english, so the base has to record all the translation work for me" [PS:8129]; "yes, translation runs before judgment" [PS:8139]
- 2026-11-28: "Please increase your searching intensity." [PS:9085]
- 2026-12-14: "4 stops finding anything new" [PS:9775]; "English is not to be prioritized, ie a foreign language can decide an answer before English exists" [OM-12:1123]; "No, the project is presented in English. What I mean is that I expect our research for every topic to have been performed in all listed jurisdiction languages and accordingly for our evidence to have rows that may not be English" [OM-12:1126]
- 2026-12-14, clarifying the above (this session's owner message): "I thought you were questioning whether a non-English source could substantiate a specification. Yes, everything needs to be translated in order to be usable." [PS:9983]
- 2026-12-14, on "only where there is literature" (this session's owner message): "If research has been exhausted in all languages/jurisdictions and literature is not surfaced, then this applies. Otherwise it is a call to perform more research" [PS:9989]

Carried by `CLAUDE.md` three things (2); `governance/jurisdiction-philosophy.md`; glossary **slug**, **alias**, **form**.

### T12. Record everything; retire, never delete; hand fixes are logged
- 2026-08-15: "yes we keep superseded" [sessions/session_2026-08-15-owner-decisions-group-1.md:33]
- 2026-08-20: "the scratchpad needs to be getting saved always for provenance." [PR:5015]
- 2026-09-16: "retire in place then" [PS:3540]
- 2026-11-06: "explicitly record all issues so that they can be resolved later." [OM-11:8]
- 2026-11-20: "file all in gap table" [PS:8088]
- 2026-11-28: "whatever doesn't work in a session just gets fixed by hand logically within context of project then recorded as a tooling issue to resolve" [PS:9071]; "Please log all instances of hand editing, ie overriding tools." [PS:9087]
- 2026-12-07: "spot repairs can touch canonical database though? we just have to log what we spot repaired to pass on for future tool correction" [PS:9504]; "and then migration for the repairs" [OM-12:1048]

Carried by `CLAUDE.md` rules 3 (AMENDED) and 6; glossary **fixed by hand**, **gap**.

### T13. Two hands: an agonist does, an antagonist attacks, a fresh model where one is available
- 2026-09-02: "Perform research using a multi-agentic approach: agonist to research and vet sources before writing to table, adversarial to ensure compliance with infrastructure and filing protocols, tracer to log all actions/errors/gaps/failures that occur for auditing purposes." [OM-09:30]
- 2026-11-12 (OD-32): "Independent model review suffices; I can still question any cell" [PS:5995]
- 2026-11-20: "whatever opus produces will need to have an antagonist audit for logic and accuracy and scope and applicability" [OM-11:1385]
- 2026-12-02: "Double check your work carefully with a fresh Opus." [OM-12:555]
- 2026-12-12, the counterweight: "Please note that a successful Claude session is allowed to find no problems or issues." [OM-12:1114]

Carried by `CLAUDE.md` §1 (agents), `/adversarial`, `governance/orchestration.md`.

### T14. Spend his attention sparingly
- 2026-09-03: "stop checking in because you waste my context whenever you do that" [OM-09:218]
- 2026-10-09: "you have developed a vocabulary that I don't have" [OM-10:158]
- 2026-10-28: "waiting on me decisions need to be prompts with full context" [OM-10:1507]
- 2026-12-14: "We should use running continuous numbered items instead of restarting at 1 to prevent issue of me responding to a number that gets repeated later" [PS:9937]

Carried by `CLAUDE.md` rule 9, §1 (suites), §7 (stop hook) and the OD-n line in its Goal section.

---

## 2. Rulings by question type

Columns: the question a session is tempted to ask → the ruled answer → standing → what narrowed or superseded it → where
it is already carried.

### 2a. Purpose, simplicity, authority

| Question | Ruled answer | Standing | Narrowed / superseded | Carried in |
|---|---|---|---|---|
| Should I ask the owner this? | No, if his record answers it: "all you have to do is look through my previous rulings" (2026-11-20, OM-11:1356); "Just log decisions for my future vetting." (2026-12-02, OM-12:14) | INSTRUCTION, repeated | Content and doctrine stay his | `CLAUDE.md` §8; this guide |
| If I must ask, how? | "waiting on me decisions need to be prompts with full context" (2026-10-28, OM-10:1507); numbered continuously (2026-12-14, PS:9937) | INSTRUCTION | none | `CLAUDE.md` Goal (OD-n line) |
| May Opus decide, approve, ratify? | "authority granted to opus to approve and ratify" (2026-11-25, PS:8482), within OD-79's limits: not population-taxonomy structure or that a group has a need, not what he meant by his own words, not a row the schema binds to an `Owner` ledger entry (T2, Limits) | RULED; the limits a delegated resolution (OD-79, PS:8504) | His vetting stays open (2026-12-02) | not in `CLAUDE.md` (§5c) |
| Should I add a check, table, verb or script? | T1; "build as little machinery as possible" (2026-11-25) | INSTRUCTION | none | `CLAUDE.md` §8 |
| Must a PR's code shrink? | No: "we don't require a net negative" (2026-11-06, OM-11:17) | RULED | supersedes the 2026-10-12 net-negative rule | `CLAUDE.md` §8 |
| May I add columns? | "you can add columns." (2026-11-06, OM-11:146) | RULED | none | `CLAUDE.md` §4 |
| May I delete code or checks unasked? | Yes, with evidence, as `CLAUDE.md` §8 says; the owner basis is reported only (a commit message of 2026-08-19, T1), with his minimum-code statements (T1) in support | `CLAUDE.md` §8; owner basis reported | reverses earlier owner-gating | `CLAUDE.md` §8 |
| Does the book recommend a design? | No: "our guidebook doesn't take positions." (2026-10-30, PS:4822); "does not claim with own authority" (2026-11-14) | RULED | overrides 2026-10-30 "tells you the correct way" | glossary **best practice** |
| By what criteria does a delegate decide? | The three numbered criteria, in order (2026-11-12, -13) | ANSWERED | none | not in `CLAUDE.md` (§5c) |
| Several governing files disagree; which rules? | His live word, by `CLAUDE.md` rule 0; "why would we want multiple authorities" (2026-11-26, PS:8659); "My rulings always override." (2026-12-04, PS:9483) answered one lessons-review question | RULED | none | `CLAUDE.md` preamble, rule 0 |
| Licences for sources? | "We do not need licenses as this is a not-for-profit advocacy project." (2026-11-12, PS:5957) | ANSWERED | does not reach the book's output licence | none |
| Must a session find problems? | "a successful Claude session is allowed to find no problems or issues." (2026-12-12) | INSTRUCTION | none | not in `CLAUDE.md` (§5c) |

### 2b. Evidence, tiers, markers, co-production, verification

| Question | Ruled answer | Standing | Narrowed / superseded | Carried in |
|---|---|---|---|---|
| Show a code-only value, or hide it? | Show it, weaker grade: "no, it's just weak" (2026-07-21); "5 that's tier 4/5/6, so just a weaker grade figure" (2026-12-14, PS:9776) | RULED | marker per the 2026-11-14 table | tier-system §§5, 8 |
| What earns ●? | "Solid circles only for high tier evidence provided." (2026-12-14) | ANSWERED | narrows nothing; confirms §5 | tier-system §5 |
| What is a grade? | "the grading is just the evidence tier for sources" (2026-12-14, PS:9808) | ANSWERED (OD-137) | none | tier-system §5 |
| Grey, thin, unverified: drop them? | Keep, with ⚠ in place of the circle (2026-11-14, OM-11:756) | RULED | reverses "maybe shouldn't be included" the same hour | tier-system §5; glossary **thin** |
| When is a value for an unnamed group thin? | "if and only if there is no existing literature that can be found which connects the unnamed group to the figure" (2026-12-14, PS:9896). Nothing recorded in the repository is where it starts, and it calls for research, not a mark: "if there is nothing in repository recorded that establishes the connection, then that is a call for targeted research as well as for mining connections" (PS:9919); "Thin is typically a call to perform more targeted research to interrogate the connection" (PS:9910) | ANSWERED | narrows the 2026-11-14 working view. Reading "none can be found" as "none recorded" is the ledger's reading 2 of "(third)", unratified; the engine now marks a context link with no recorded connection ⚠ on that reading (carried out 2026-12-14) | tier-system §5 |
| Who sets a source's tier? | "od70 yes": type and scope judged, tier computed (2026-11-17, PS:7741) | ANSWERED | supersedes DR-2026-08-19 §12.2 | glossary **tier** |
| Does a study confirm a code value? | Upgrade where studies confirm it (2026-09-13, OM-09:1053) | RULED | absence at a tested value confirms (OR-22) | tier-system §5 |
| Derived figure's marker? | weighted mean, "yeah round down" (2026-09-13) | RULED | how ⚠ enters it: not ruled | tier-system §5 |
| Grey that repeats a code value? | "Yes, presume an echo" (2026-10-29, PS:4717) | RULED | none | glossary **regulatory stratum** |
| Does convergence raise a marker? | No (T4) | RULED | none | glossary **convergent** |
| Convergence tolerance? | "just ignore the 2% and convergence because it doesn't matter enough" (2026-11-14) | ANSWERED: not his to decide | 5% then 2% earlier the same day | glossary **convergent** |
| Is a Co-1 tier warranted? | Only if the co-production is named on retrieved proof (D-0178, register wording he adopted; OD-51) | RULED (OD-51 a ratified default, 2026-11-19) | `published_corpus` is no warrant | glossary **Co-1** |
| How are co-researchers credited? | "Co-researchers as per academia." (2026-12-14) | ANSWERED (OD-146) | none | `CLAUDE.md` three things (3) |
| May a Co-1 figure set the number? | If academically sound; else the direction (2026-10-29, PS:4622) | RULED | soundness test partly answered (OR-5b) | methodology-evidence-hierarchy-mapping.md |
| DPO restating a norm? | "T2" (2026-12-07, PS:9513) | ANSWERED | none | glossary **T2** |
| A T1 study and a T4 code state the same value: which marker? | Each value carries its own source's marker (OD-59, tier-system §5); which one when several sources state it was **OD-92**, answered 2026-12-06: "Strongest verified, non-grey" (ledger, "Owner answers 2026-12-06 (second set)"). Consistent with it: "Solid circles only for high tier evidence provided." and "tier 1 item convergence is more significant than tier 4 item convergence" (2026-11-14, PS:6648) | ANSWERED, built in part | Built where every stating source is verified and none is grey or thin; otherwise the engine still refuses the cell and names OD-92. | tier-system §5 |
| Two sources of the same rank diverge? | OR-6c: "Co-1 and T1 are same value"; at the same rank neither is stated over the other, and the divergence waits for an approach written by an Opus-class session (the same for two sources of one tier) (2026-10-29, PS:6177) | ANSWERED | none | none |
| Keep full copies of sources? | Log URL and locator; private copies "My own computer if need be." (2026-12-14) | ANSWERED | narrows 2026-11-06 (fifth) | `CLAUDE.md` §5(c), in part (§5c) |
| Refuse evidence lacking a classification? | No: "evidence shouldn't be getting refused because it doesn't have a classification yet" (2026-11-28, OM-11:1637) | RULED | none | glossary **evidence** |
| A figure a source takes from a rule or standard: whose grade? | The rule's, unless a study confirms the figure (**OD-180**, option (b): a recommendation he ratified, "yes to all recommendations", ledger "Owner rulings 2026-12-26"). Built as: same value and state, the rule's mark where that is weaker (recorder's reading). The engine reads the origin cells as recorded; rows that name a rule and are typed otherwise are still to be repaired by reading | ANSWERED 2026-12-26; engine built, origin cells still to be repaired | replaces the default (a), the source's grade | tier-system §5; `rule_bands` in `scripts/assess/assess_cell.py` |
| No source says which way is better: may the project say it? | Yes, only where every rule found sets the limit on the same side and no source says the opposite, with the reason written and marked as the project's judgment (recorder's reading: a recorded conflict on the parameter bars it); where a source says the opposite for some people, record that the groups differ and show no single value (**OD-187**: ratified, "yes to all recommendations") | ANSWERED 2026-12-26; built | narrows "not hand-set" (2026-10-30, ACTION 6) | `db.py set-parameter-direction --our-judgment`; `dbcore.judgment_bar` |
| May a statement about what a building must provide be marked verified? | Yes, once the second reader is shown the statement's words and the provision it is filed under (**OD-191**: ratified, "yes to all recommendations") | ANSWERED 2026-12-26; built | replaces the refusal of `verified` for provision rows | `db.py amend-extraction` on a provision row |

### 2c. Model, lens, determination, terms

| Question | Ruled answer | Standing | Narrowed / superseded | Carried in |
|---|---|---|---|---|
| Which value does a determination point at? | The most accommodating, in the parameter's direction (T4) | RULED | harm test (2026-11-14, OM-11:799) | glossary **best practice** |
| Computed or chosen? | State and marker computed ("you have to compute it", 2026-09-09, PS:2690); context chosen: "a contextual adjudication" (2026-12-14) | RULED | 2026-12-14 narrows 2026-09-09 (OD-136, delegated) | `CLAUDE.md` §6 |
| Does it read synthesis (conflicts, connections)? | "Determination/specification obviously works from syntheses as well given pipeline" (2026-12-14) | ANSWERED (OD-147) | none | `CLAUDE.md` SPINE |
| Which figures does a page show? | "all values when synthesizing and making determinations, but on the render page itself, we just have the minimum, mode, median and maximum" (2026-11-14, OD-63, OM-11:834); and "Do not compute until specification stage." (2026-12-04, PS:9483): the page shows what specification computed and computes no summary itself (reading 6 there, the recorder's) | ANSWERED | "acceptable" retired | glossary **minimum** |
| What heads a determination whose figures are all conditioned? | OR-2: "Branches, and an empty headline when all are conditioned" (2026-10-29, PS:4616) | ANSWERED | none | none |
| Opposed needs between groups? | "9 side by side as it's contextual/conditional" (2026-12-14, PS:9780); OD-36's harm ordering (injury, loss of independent use, pain, effort, discomfort), held as data with each class warranted by a held source, still stands (2026-11-12, PS:6049) | ANSWERED; OD-36 ANSWERED | no record makes answer 9 supersede OD-36; see §5b | none |
| What is the key of a determination? | the canonical parameter (2026-08-26); "parameter-by-lens is fine by me" (2026-12-07, PS:9659) | RULED | "all three modes" renamed disability-lens | `CLAUDE.md` §6 |
| Rows for a lens the parameter does not concern? | No: "Do not store table rows for parameters when there is a missing lens" (2026-10-29) | RULED | none | evidence-methodology §2.5 |
| A clause names no group? | "3 all code values will have a lens even if it's not explicitly stated. use contextual judgment" (2026-11-14, PS:7404); every tier since 2026-12-14 ("1 Remove this tier limit.") | RULED | 2026-12-14 widens to all tiers | tier-system §5 |
| At which stage is a code value's lens set? | "yes lens in judgment" (2026-11-14, PS:7527), at the moment of recording | RULED | see §5b | glossary **crossing** is stale (§5c) |
| Who maps identity, need, ICF? | "this needs reasoned Opus judgment" (2026-12-14, PS:9778); proposals used before his review (PS:9921) | ANSWERED | none | glossary **umbrella** (open part) |
| Parameter or provision? | "you can reserve the term parameter for quantitative so long as we ensure that the term provision is being used for qualitative/spatial?" (2026-12-07, PS:9604) | RULED (reading unratified) | none | glossary **parameter**, **provision** |
| Is a provision graded? | What is graded is how: "the grading for sources concerns HOW to provide a hearing loop" (2026-12-14) | ANSWERED (OD-137) | none | glossary **provision** |
| Two spellings, one concept? | One: "grab bar and grab bar are obviously the same parameter" (2026-11-19, PS:8044) | RULED | not near-synonyms he distinguished (accessible route, PS:4802) | glossary **form** |
| Displayed name of a term? | "I would prefer to prioritize CSA/ISO for terminology" (2026-11-18, PS:7820) | RULED | supersedes OD-38 | none |
| Ratio or percentage? | "Present both--don't choose between ratio or percentage." (2026-09-17, PS:3644) | RULED | OR-10 adds unit conversion | none |
| Mobility identities? | Decompose by device (2026-11-12, PS:6020), then later corrections the same week | RULED, latest wins | ledger sets six to nine | base data |
| Rename "determination"? | "ahv whatever doesn't matter" (2026-11-14, OM-11:808) | declined; not to be re-asked | none | glossary §7 item 9 |

### 2d. Research, language, scope

| Question | Ruled answer | Standing | Narrowed / superseded | Carried in |
|---|---|---|---|---|
| Which jurisdictions? | OD-04 "P1+P2+P3 as recorded" (2026-11-12, PS:5946), amended "UN is IN scope." (2026-12-02, PS:9451); the groups are the owner's P1 to P3 lists, "use these, include UN and ISO" (2026-12-15, ledger "Owner answer 2026-12-15 (third)"); derive the set from `lang_jur_map.scope_status` | RULED | 24/46 lists retired | jurisdiction-philosophy §1 |
| Countries outside scope? | Admitted as declared, scoped-out (OD-46, ratified default, 2026-11-19, PS:7990); studies from them on their merits (OD-34, PS:5986). Writing a code needs an owner ledger entry that names it (`db.py` `_owner_approval`, `add_jurisdiction`); OD-46 names none (§4, OD-143) | RULED | none | `CLAUDE.md` §8 (jurisdiction is his) |
| Which languages? | every listed in-scope pair; "Ignore Arabic and Russian." for UN (2026-12-02) | RULED | OR-12a scope-outs | `lang_jur_map` |
| Must a non-English figure wait for English? | It must be translated to be used, and holds no lesser standing (2026-11-20; 2026-12-14 and its clarification, T11) | RULED | the clarification supersedes the ledger's reading 2 | `CLAUDE.md` three things (2) |
| Machine translation? | Accepted for now; what is bypassed is a person's review: "we will note in database column if human reviewed, but for now we will bypass this and accept machine translation" (2026-12-14, PS:9773). OD-30 stands: a reader is shown only a translation reviewed by an Opus-class instance other than its translator, beside the original (2026-11-12, PS:5712) | ANSWERED; OD-30 a delegated resolution | answer 2 waives a person's review only | `CLAUDE.md` three things (2); `translations.reviewed_by_kind` |
| Mine only my slug? | No: "Slugs guide our searches, but they do not guide what we derive and mine from sources!" (2026-10-09) | RULED | OD-23 allows re-reading | glossary **slug** |
| When is research done? | "4 stops finding anything new" (2026-12-14), across all listed languages and jurisdictions (clarification, T11) | ANSWERED | none | none |
| Model-coined aliases? | Never vocabulary (OR-17); flagged search aids only (E4, ratified default) | RULED | none | glossary **alias** |
| Do aliases need admitted sources? | "why would we need to admit sources when we are simply populating terms/aliases in different languages?" (2026-11-06, OM-11:87) | RULED | OD-71: ref_id "ONLY for provenance" | glossary **base** |
| Missing base terms block research? | "There are no blockers." (2026-12-06, OM-12:654) | INSTRUCTION | none | none |
| Unretrievable source: keep trying? | "if we can't access something from anywhere then we have to give up on it for now" (2026-09-25, PS:3980) | RULED | Wayback first (`CLAUDE.md` §7) | `CLAUDE.md` §7 |
| A study's jurisdiction? | "10 yes to both. almost always the country is the jurisdiction" (2026-12-14, PS:9781) | ANSWERED | none | none |
| Mine T4 to T6 backwards? | OR-20: "No — We don't need to mine backwards for T4 to T6" (2026-10-29, PS:4719) | RULED | none | none |

### 2e. Database and render

| Question | Ruled answer | Standing | Narrowed / superseded | Carried in |
|---|---|---|---|---|
| May a later stage repeat a source attribute? | No; point by ref_id (T8) | RULED | clue store exempt | rule 5 |
| A list or note in one cell? | No: "we do NOT want to have data joined in cells" (2026-11-06, PS:4963) | RULED | none | `CLAUDE.md` §4 |
| Content with no column? | "just add a column if need be?" (2026-12-09) | ANSWERED | column design is the recorder's | glossary **provision** |
| How many judgment rows per source? | Many: "one evidence source may provide many rows of judgment" (2026-08-27) | RULED | see §5b | `CLAUDE.md` §3 |
| Link table or row per combination? | "link table unless that is more prone to errors" (2026-11-06, PS:4926) | RULED | supersedes the 2026-08-28 ACTION clause against a `population_*` link table (OD-39) | ledger |
| Delete wrong rows? | No: "retire in place then" (2026-09-16) | RULED | supersedes the 2026-09-13 answer to delete | not in `CLAUDE.md` |
| Hand-edit a cell? | Qualitative cells and failed writes, logged (OD-123, 2026-12-02, PS:9211); a refusal of content that breaks a rule is corrected at the call and never hand-written (OD-129, PS:9322, superseding OD-123's ACTION (3)) | RULED (OD-129: "follow adjudicator recommendation") | narrows the 2026-09-20 instruction to fix mechanisms rather than hand-edit (reported) | glossary **fixed by hand** |
| Repair the canonical database? | Yes, logged, by migration (2026-12-07) | RULED | amends rule 3 | rule 3 (§5c) |
| How is the site organised? | "organize and render in three manners: by category of specification and then specification item, by building typology and room, and by project phase"; "All specification items, then, can be sorted according to any of the three manners"; "…can have their dependencies and neighbours discussed and related contextually by each manner"; related items follow from shared category, room or phase; the page is "very flexible and self organizing based upon user type, disability type, specific disability, manner" (2026-12-15, eighth); an item may belong in several places, the reader chooses the manner, "self-organizing" is dynamic filter and sort, "probably just be three different directories" (OD-165 to OD-167) | INSTRUCTION | "Eventually": nothing built; (b) and (c) have no data yet | none |
| Committed or static pages? | No: "do not rely on artifacts for rendering the site" (PS:1658) | RULED | static build deleted 2026-10-14 | `CLAUDE.md` §3 render row |
| What leads a page? | "Why aren't we showing the best practice re most accommodating as the headliner, etc?" (2026-12-02, OM-12:323) | INSTRUCTION | none | none |
| Show everything on the page? | "we have to CURATE what we show" (2026-12-02, PS:9477); empty card: "that just means that it shouldn't be showing on the page" (PS:4845) | INSTRUCTION | see §5b | none |
| How should a page look? | reuse earlier attempts, "accordions/popups/outlines/colour coding" (2026-12-02, PS:9479); "ensure that minimalism does not come at the expense of readability/legibility" (2026-10-30, PS:4848) | INSTRUCTION | 2026-12-02 adds: not harsh | `run-pipeline` §7 |
| Is the ramp pilot a finding? | "it was only a test case to help find more rules." (2026-12-04) | INSTRUCTION | none | glossary **page** |

### 2f. Process: working with him

| Question | Ruled answer | Standing | Narrowed / superseded | Carried in |
|---|---|---|---|---|
| Does merging ratify? | "always assume I Ratify if I merge it unless I explicitly note otherwise" (2026-07-24, PS:585) | RULED | "machine bundled without my notice" is no ruling (2026-08-24) | ledger RULE 2026-07-24 |
| Is his architecture note of 2026-08-27 a ruling? | No: "just a thought document." (PS:1848); its item #1 binds because he said to adopt it | ANSWERED, for that note | none | none |
| One PR or many? | Separate tooling from research (`CLAUDE.md` rule 10). His "no, just do a big pull request so i don't have to waste time" (2026-11-20, PS:8230) was for that one remediation pull request; the ledger reads it as superseding rule 10 for that PR only `[reading, unratified]` | INSTRUCTION, for one PR | none general | rule 10 |
| Plan first or start? | "we need to start working sooner rather than later" (2026-11-28) | INSTRUCTION | none | none |
| Leave fixes hanging? | "we do not want to leave hanging unfixed work" (2026-11-15) | INSTRUCTION | "deferred is okay so long as it runs eventually" (2026-09-18) | none |
| Report format? | "Tell me what you accomplished this session by stage, table and row." (2026-09-28) | INSTRUCTION | none | none |
| Name models by version? | "if it's specifying model number then strip that going forward" (2026-07-25, PS:609) | RULED | none | decision-protocol |
| Change logs in `CLAUDE.md`? | "ensure we strip out all extraneous stuff like change logs and version discussion etc." (2026-11-26) | RULED | none | `CLAUDE.md` header |
| Personal data to an API? | omit it; where required, stop and ask (2026-09-25, reported) | reported only; does not settle alone | none | not in `CLAUDE.md` (§5c) |

---

## 3. What keeps going wrong

| Pattern | His words, dated | Standing instruction |
|---|---|---|
| **P1. Asking what the record answers** | "pardon me? i want you to resolve everything based upon my rulings" (2026-11-06, OM-11:143); "i'm not the one responsible for resolving this mess." (2026-11-20); "I don't want to answer these right now so just make it happen" (2026-11-25); "covered by previous rulings and context." (2026-12-14) | Look here, in the ledger and the glossary first; adjudicate and log; ask only about content or doctrine no ruling reaches. |
| **P2. Best practice read as the commonest figure** | "best practice =/= most common or agreed upon. we have been through this a million times" (2026-10-30, PS:4821); "keeps understanding it as the most common figure" (2026-11-14, OM-11:712) | Read glossary **best practice** before any determination; convergence names most common practice only. |
| **P3. Building machinery the goal does not need** | "Why is our repair plan so big if we can do research already?" (2026-09-02, OM-09:13); "is it REALLY that complicated?" (2026-11-20, OM-11:1368); "Why are tests being evaluated if they're tests?" (2026-12-14, OM-12:1288) | Size every plan against the goal sentence; `CLAUDE.md` §8's order. |
| **P4. Over-reading a rule to its extreme** | "net negative rule? that is supposed to be reserved for minimizing code infrastructure?" (2026-11-06, OM-11:14) | Read a ruling at its narrowest; extensions are `[reading, unratified]`. |
| **P5. Not reading the source; topic taken for claim** | "you should be reading your sources btw." (2026-07-26); "DIN 2010 is outdated. why are you working from outdated codes?" (2026-05-25) | Retrieve and read before any figure, tier or scope; use the current edition; a citation on the topic is not support for the value. |
| **P6. Coined or retired words; private jargon** | "I don't want axis to be used!!!!" (2026-08-23); "what the hell is substrate in our pipeline?" (2026-08-27, PS:2243); "wtf is 7a tho" (2026-09-03); "I do not have immediate knowledge of things like" internal ids "as I am a human, not a computer" (2026-10-09) | Check each word in the glossary; plain words, paths and a concrete example; never a bare internal code. |
| **P7. Prior-version containers** | "yet again e-08.html appears despite me having ruled it doesn't exist a million times." (2026-08-27, PS:1603) | `CLAUDE.md` §7: every `[A-Z]-NN` met is prior-version content. |
| **P8. Manufacturing, stretching or overriding a ruling** | "I didn't rule the morning one -- that was machine bundled without my notice." (2026-08-24, CM:8231); "why the fuck would you be overriding me and dismissing me" (2026-08-24); "od61 incorrect." (2026-11-14) | Quote his words; mark readings; rule 0, never weigh his word against paperwork. |
| **P9. Narrow extraction; too few searches; gaps as blockers** | "don't move faster. just pull more from your sources" (~2026-09-18, OM-09:1579); "Please increase your searching intensity." (2026-11-28); "Perform work. These are not research blockers." (2026-12-06, OM-12:645) | Scan every source for every parameter; log every search, empties included; research proceeds and fixes are by hand, logged. |
| **P10. Misreading scope and language statements** | "Uganda is not part of the 24 jurisdiction list" (2026-09-28); "tw does NOT sit under china." (2026-12-02); "No, the project is presented in English." (2026-12-14) | Derive scope from `lang_jur_map`; read a language statement as about research unless he names the book. |
| **P11. Calling discussion a fix; losing work** | "We just talked about stuff without fixing things?" (2026-09-13); "dude. commit all of this analysis" (2026-10-22) | Report by stage, table and row; commit analyses as made (rule 6). |
| **P12. Pinging him** | "stop checking in because you waste my context whenever you do that" (2026-09-03); "I just don't want Claude to be pinging GitHub for merges incessantly for no reason." (2026-10-30) | Rule 9; one push; no watch. |
| **P13. Copies, strings, claimed writes** | "that's stupid. we need to deduplicate." (2026-08-23); "why are we talking about text strings?" (2026-08-24); "add the verb -- do not claim the write happened" (2026-09-18) | Point, do not copy; a typed column or a new one; a refused write is a logged gap. |
| **P14. Pages without precedent, harsh or cluttered** | "Where is the reference to precedent work?" (2026-12-02); "i REALLY dislike the amount of text clutter" (2026-12-02); "who on earth is that 800-1300mm for?" (2026-10-29) | Read `_archived/site` first; curate; every shown value names whom it is for. |
| **P15. Mislabelling or refusing evidence on paperwork** | "check all of our grey literature to confirm if it actually grey or if it is just foreign" (2026-07-20); "how on earth do we have evidence outside the library?" (2026-10-29) | Language is not greyness; anything relied on is recorded and cited; refuse for identity, never for a missing classification. |
| **P16. Inventing problems** | "You do not need to invent issues or create problems for the sake of appearing productive." (2026-12-12, OM-12:1114) | Confirming that something is correct is a result. |

---

## 4. Worked application, 2026-12-14

The owner's reply to these questions: "I believe every thing you have asked for my decisions are covered by previous
rulings and context." So each is applied here or routed to a delegated adjudicator (T2), and only what no ruling reaches
is listed open (§5a).

| OD | What settles it | What a session does |
|---|---|---|
| **143** the countries named in the language map but absent from the jurisdiction list (derive: `select distinct jurisdiction from lang_jur_map where jurisdiction not in (select jurisdiction_code from base_jurisdictions)`) | Admission is ruled: OD-46, admit as declared, scoped-out codes (ratified default, 2026-11-19, PS:7990); OD-04 keeps them out of research scope; OD-34 lets a study from them carry its country. The route of the review: "Yes, take the 17 orphan codes to Opus" (2026-12-14, OM-12:1120). Names: "base jurisdictions needs to have actual country name" (2026-12-02) | Opus reviews the list and the name forms. The write itself is not delegable: `db.py` `_owner_approval` refuses a delegated resolution and `add_jurisdiction` requires an owner ledger entry naming each code; OD-46 names none; `CLAUDE.md` §8 keeps jurisdiction his; OD-79 puts a row bound to an `Owner` entry outside the grant. **ANSWERED 2026-12-14 (sixth):** "Name the 17 countries as admitted and scoped out"; the ledger entry of that heading names each code, so `add-jurisdiction` may cite it. The admission itself is data, written in a data PR (rule 10). |
| **144** no recorded direction of benefit | ● only "for high tier evidence provided" (2026-12-14); "remember that value direction of parameter matters." (2026-11-14); a contested direction is recorded "Yes, when it first arises" (OR-21, PS:4721). What the page shows: OR-2's "an empty headline when all are conditioned" (PS:4616); a card with no value "shouldn't be showing on the page" (2026-10-30, PS:4845); the page shows the spread, minimum, mode, median and maximum (OD-63); "Do not compute until specification stage." (2026-12-04) | The most accommodating value cannot be picked without a direction, so the headline is empty and carries no ●, while the graded figures stay in the comparison view; recording the direction is owed judgment work, filed as a gap. This applies the record by analogy (OR-2 concerns conditioned figures) `[reading, unratified]`; logged for his vetting on the first rendered page. |
| **145** foreign figure decides before English; unreviewed MT | Settled by the clarification: "Yes, everything needs to be translated in order to be usable." with "English is not to be prioritized" (2026-12-14); answer 2 accepts machine translation | Translate first, then judge; a non-English source substantiates on equal footing. OD-30 stands: a reader is shown only a translation reviewed by an Opus-class instance other than its translator, beside the original, with who translated and who reviewed (`CLAUDE.md` three things (2)); answer 2 waives a person's review only. The ledger's reading 2 and OD-145 as drafted are superseded (rule 0). |
| **146** co-researchers; REF-01084 at ● | "Co-researchers as per academia." (2026-12-14); D-0178; OD-51 | Credit as academia credits. REF-01084 is an application for a delegated adjudicator: is co-production named on retrieved proof (else Co-1 is unwarranted-pending); is it a norm restatement (T2, 2026-12-07); which column makes it grey (glossary §7 item 15). |
| **147** determination reads conflicts and connections | "Determination/specification obviously works from syntheses as well given pipeline" (2026-12-14) | Yes, as far as his words go: it works from syntheses. The marker stays by tier (OD-137 "the grading is just the evidence tier for sources"; OD-136(2); `governance/tier-system.md` §5) and convergence shows most common practice (2026-11-14). Any change to the engine is a tooling-only PR (rule 10). |
| **148** two papers by one team: one basis? | Agreement and rank do decide what is stated: OR-6c (same rank: neither stated over the other, PS:6177); "tier 1 item convergence is more significant than tier 4 item convergence" (2026-11-14, PS:6648). For grey that repeats a code: "Yes, presume an echo" (OR-19, PS:4717) | Record both papers and their shared authorship. Whether they count as one basis is decided per case by a delegated adjudicator with the reason recorded, leaning by analogy to OR-19 that a dependent repetition is one basis `[reading, unratified]`; the word **independent** stays open in the glossary. |
| **149** reviewer separate from translator | A person's review is bypassed "for now" (answer 2); OD-30 (review by an Opus-class instance other than the translator, recorded in the reviewer columns) stands; OD-32 and "a fresh Opus" by analogy. No owner words on self-review exist; an earlier relay that a translator never reviews their own work came from a session summary, not from him | OD-30 answers it: a separate Opus-class instance, recorded in the reviewer columns, before a reader sees it. A translation reviewed only by its own translator is not shown. |
| **150** refuse a T1 search until Co-1/T2/Co-2 searches exist | Research contract R1 orders Co-1 first; "There are no blockers." (2026-12-06); `CLAUDE.md` §8 burden on any new refusal | Keep R1 as order; build no refusal gate. Not a question for him. |
| **151** when research on a topic is done | "4 stops finding anything new" with the clarification: exhausted "in all languages/jurisdictions" (2026-12-14) | Done when searches across every listed in-scope pair stop finding anything new; until then an absence is a call for more research. Saturation is judged and recorded per search log; a computed rule is a mechanism choice, delegable. |
| **152** empty searches on the page | Research half: empties are logged findings (2026-07-21). Display half: "i want to be as radically transparent for my audience as possible while simply PRESENTING information without claiming correctness myself" (2026-10-30, OM-10:1678); "we have to CURATE what we show" (2026-12-02, PS:9477); "accordions/popups/outlines/colour coding" (2026-12-02, PS:9479); searches are run by slug: "Slugs guide our searches" (2026-10-09) | Record every empty search. On the page they are disclosed on demand (an accordion), not on the first screen, which is the 2026-12-04 curation reading 2 ("everything else is disclosed on demand", the recorder's); listing by parameter or by topic is a render-method choice within the grant (OD-79). Applied `[reading, unratified]`; logged for his vetting on the first rendered page. |
| **153** single code value as only source | Shown, weaker grade (2026-07-21; 2026-12-14 answer 5); marker per tier-system §5 | Show at ◐ or ○ by its tier; never hidden until two agree. State `stated`: "Code-only answer is stated. Code is acceptable and can be used to ground specifications." (2026-12-14, seventh answer; OD-96 answered). |
| **154** spread of code values | OD-63 (all values to synthesis; page shows minimum, mode, median, maximum, colour-coded); "No, the spread is printed in the note" (PS:4661) | The normal set, not dissent; investigate causes of a spread before calling it divergence. |
| **155** scoped-out pair's reason; P1/P2/P3 order | The clarification (2026-12-14): an unsearched pair is never "no literature"; OD-138 (delegated) records scope by `scope_status` or a deferral with its reason; "explicitly record all issues" (2026-11-06). Order: answer 1, "we have a set of jurisdictions/languages to prioritize" (2026-12-14, PS:9772); OD-138 (2), the set is the in-scope rows of `lang_jur_map` and no column holds an order; OD-34, studies on their merits, the 2026-09-28 bucket order covering codes and standards | Record the reason; a scoped-out pair is not counted as searched. The in-scope set is the priority; any finer order within it is an ordering decision within the grant (OD-79), recorded with its reason. Not a question for him. |
| **156** withdrawn or folded source | "retire in place then" (2026-09-16); "We are interested in what are best practices NOW" (2026-10-30, PS:4826) | Retire the source; its claims leave the live set and the determination is recomputed `[reading, unratified]`. No "stale" state is built. |
| **92** several stating sources, different markers | "Strongest verified, non-grey" (2026-12-06) | ANSWERED: the value carries the best marker held among its verified, non-grey sources. Built where every stating source is verified and none is grey or thin; otherwise the engine still refuses the cell and names OD-92. |
| **99** retrieved but identity unconfirmed | "⚠ for UNVERIFIED, and yes" (2026-12-06) | ANSWERED: the value of a source that was retrieved but is UNVERIFIED carries ⚠; "could not be retrieved" means no logged retrieval or the method `corroborated-not-retrieved`. Not yet built; until it is, the engine refuses the cell and names OD-99. |
| **100** unretrievable, no route | "No: shown and listed, does not govern" (2026-12-06) | ANSWERED: a source that could not be retrieved and has no route is shown and listed and does not govern a value. Not yet built; until it is, the engine refuses the cell and names OD-100. |

---

## 5. Open, in tension, and where this guide differs

### 5a. Open for the owner

- **OD-144's second half and OD-152's display half** are applied from the record in §4 and logged for his vetting on the
  first rendered page; they are not put to him as questions.
- **Carried open, already numbered:** (OD-96, the code half, is answered: `stated`; OD-97, the grey half, is answered: a grey-only answer is `pending` and the specification is not rendered, "grey only answers means that the specification isn't rendered", 2026-12-15, ledger "Owner answers 2026-12-15 (sixth)"; glossary §7 items 47, 48); OD-94; glossary §7 item 29 (umbrella identities); item 22 (a category
  groups parameters, items or both: the 2026-12-07 example puts items under categories, the 2026-11-17 ruling puts
  parameters there). Whether the book's output licence (reported A11) stands has no owner words; ask only when a session
  needs it.

### 5b. Tensions between live owner statements

The owner resolved two on 2026-12-14 (translation before judgment; "only where there is literature"); see T11 and §4.
Not a tension: evidence to judgment is one to many. "each row of evidence provides one row for judgment" (2026-08-27,
PS:1538) is superseded by his ruling of the same day, "one evidence source may provide many rows of judgment (eg a code
document like Canada's NBC 3.8)" (PS:1845), and the ledger says the superseded wording is not to be cited against it.
Two remain.

1. **Where a code value's lens is set.** "that should be done in evidence stage" [PS:7446] and "at the moment of recording
   the row is when you will have best idea of context" [PS:7467], then "yes lens in judgment" [PS:7527], all 2026-11-14.
   Working reading: judgment, written in the recording call, because the last answered a question put to clarify the
   first.
2. **Opposed needs: side by side, or the harm ordering's default.** "9 side by side as it's contextual/conditional"
   (2026-12-14, PS:9780) and OD-36 (2026-11-12, PS:6049), under which the engine defaults to the less harmful option for
   the group the ordering protects and flags the supplementary provision for the other. No record says the later
   supersedes the earlier. Working reading `[reading, unratified]`: both stand; the opposed figures are shown side by
   side, each with its harm class from the ordering, and the ordering is kept as data.

### 5c. Where this guide differs from current prose (not edited from here)

| Where | Current prose (the document's words, in italics; not his) | The owner's words |
|---|---|---|
| `CLAUDE.md` rule 3 AMENDED; glossary **fixed by hand** | the repair route is *the recorder's reading, unratified* | "and then migration for the repairs" (2026-12-07, OM-12:1048): the migration route is his; the scratch copy and the log file remain readings |
| `CLAUDE.md` §5(c) | *a large file is logged, not committed* | adds: private copies kept, "My own computer if need be." (2026-12-14) |
| `CLAUDE.md` §6 | *never population umbrellas* | "3 to umbrella and to specific, yes" (2026-11-21, PS:8291); "umbrellas are bad when they erase differences" (2026-07-23, PS:570) |
| `CLAUDE.md` §7 stop hook | *An agent cannot apply it* | "Yes, run this as a normal thing to do when applicable." (2026-12-04): his approval exists; the block is the harness's |
| `CLAUDE.md` (absent) | — | the grant to Opus (2026-11-25) and its limits (OD-79); the three delegation criteria (2026-11-12, -13); "allowed to find no problems" (2026-12-12); personal data to APIs (2026-09-25, reported) |
| glossary **crossing** | *the code-value lens is assigned in the evidence stage* (glossary reading of his PS:7440 words) | "yes lens in judgment" (PS:7527; ACTION PS:7532) |
| ledger "Owner answers 2026-12-14 (fourth)", OD-144 status and reading 5; `scratchpad/123452ba-c155-51b1-a02e-50b204295f90/premise-check-2026-12-14.md` Status | *OD-144's second half and OD-152's display half stay open and wait on the owner* | his "covered by previous rulings and context" (2026-12-14); §4 applies OR-2, the 2026-10-30 empty-card ruling, OD-63 and the 2026-12-04 curation to both, for his vetting |
| `prose-style-checker` skill | *Ideal → Best Practice → Acceptable → Minimum* | "acceptable isn't relevant as that's a value judgment" (2026-11-14); "od60 prose register needs to be rewritten according to doctrine mission etc it is stale" (2026-11-14) |
| `multilingual-research` skill description | *19 languages AND 46 jurisdictions* | OD-04 as amended 2026-12-02; scope from `lang_jur_map` |
| `references/citation-tagging-protocol.md:108`, `references/phase-b-handoff.md:259`, `governance/conceptual-model.md:200` | *Owner directive: citation data stored in `.md` is to be recorded in a table.* | "I didn't rule the morning one -- that was machine bundled without my notice." (2026-08-24, CM:8231) |
