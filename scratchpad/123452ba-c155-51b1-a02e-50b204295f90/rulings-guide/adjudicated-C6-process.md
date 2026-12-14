# Adjudicated rulings — cluster C6-process

How the owner wants sessions run, agents and models used, questions asked, work reported, delegation, approval and
autonomy. Source: `cluster-C6-process.txt`. Quotes are copied from its Q fields, and `src` is relative to the repository
or to the rulings-guide folder (OM-nn = `owner-messages-2026-nn.txt`, PS = `references/project-standards.md`). This is a
supplement. `CLAUDE.md`, `governance/` and any later owner statement win over it (rule 0).

**Reading caution.** Before September 2026 the owner's voice barely survives. Session records from March to August are
the recorder's prose (`kind=reported`). A `reported` line supports a thread but is never a ruling by itself.

---

## A. Through-lines (most prominent first)

### A1. He is an overseer: decide from his record, do not ask him
**Principle.** Agents settle whatever his rulings, doctrine and `CLAUDE.md` already answer, and log it for his later vetting.

- [2026-05-09, decisions/DR-2026-05-09-adversarial-research-protocol.md:3] "whatever makes sense for long-term integrity and health"
- [2026-09-10, OM-09:780] "yeah, I want it to decide as much as possible. I'm an overseer"
- [2026-11-06, OM-11:143] "pardon me? i want you to resolve everything based upon my rulings and what you can logically infer from their careful reading"
- [2026-11-12, OM-11:222] "I guess opus can do it"
- [2026-11-20, OM-11:1356] "all you have to do is look through my previous rulings, claude.md, mission and doctrine and all other high-level messages that i have sent historically"
- [2026-11-25, PS:8482] "authority granted to opus to approve and ratify"
- [2026-12-02, OM-12:14] "Opus to adjudicate resolve ratify all issues identified for me. Just log decisions for my future vetting."
- [2026-12-14, OM-12:1123, :1417] "I believe every thing you have asked for my decisions are covered by previous rulings and context." / "opus or fable to resolve the issues identified for me based upon high level rulings and doctrine etc"

**Limits.** [2026-09-10, OM-09:526] "deciding at Layer 2 isn't allowed, and owner-gated stuff stays". He corrected the first clause the same day: "you can decide at layer 2. why wouldn't you be able to? layer 2 is reserved for actual project materials tho" (commit-messages-owner.txt:12912). The second clause stands. [2026-11-13, PS:6293] "I don't know the machinery or code".

**Governs.** The default answer to whether to ask the owner is no. An Opus-class adjudicator, or Fable where he names it, decides and logs a delegated resolution. Three rules come from the recorder's text of 2026-11-12, which "I guess opus can do it" ratifies by implication (PS:5386-5397): a delegated resolution never overrides a standing owner ruling, it is cited as delegated and never as his words, and he may reverse it. `CLAUDE.md` §8 keeps content and doctrine sign-off with him.

### A2. Ratification comes by blanket word and by merge, and never manufactures a ruling
- [2026-07-13, decisions/RATIFICATION-RECORD-2026-07-13.md:3] "resolve all accept ratify all commit all"
- [2026-07-21, decisions/RATIFICATION-RECORD-2026-07-21.md:117] "Yes, ratify ALL recent work"
- [2026-07-24, PS:585] "always assume I Ratify if I merge it unless I explicitly note otherwise"; "I want to ratify and progress, not find out something was never implemented because it was just merged without ratifying formally"
- [2026-09-27, PS:4127] "Owner nod."
- [2026-11-19, PS:7976] "Sure, append. Ratify all."
- [2026-11-26, OM-11:1559] "approve A and B all; reject C4; D1 retire" (itemised, as he asked at :1530)

**Limit.** [2026-08-24, commit-messages-owner.txt:8231] "I didn't rule the morning one -- that was machine bundled without my notice. The evening one holds." The recorder's corollary, "merge ratifies what the owner decided, it does not manufacture a decision the owner never made" (:5873), is reported. The ledger RULE's ACTION (4) at PS:580 bars using merge to auto-complete substance the owner never decided.

**Governs.** A merged PR's decisions are ratified, and their gated execution becomes owed. A recorder's reading inside a ratified slate stays a reading. That a blanket yes adopts each Recommended option is the recorder's reading (PS:4145).

### A3. Agonist and antagonist, with independent review and models routed by class
- [2026-08-19, PS:645] "the plan will require adversarial reviews to ensure accuracy and factuality, and it may need to be agonist-antagonist in manner"
- [2026-09-02, OM-09:30] "Perform research using a multi-agentic approach: agonist to research and vet sources before writing to table, adversarial to ensure compliance with infrastructure and filing protocols, tracer to log all actions/errors/gaps/failures that occur for auditing purposes."
- [2026-10-11, OM-10:416] "Did Fable 5.1 do a read-only adversarial critique of the critique itself to ensure that its logic, findings, suggestions, fixes, etc are good?"
- [2026-11-20, OM-11:1385] "whatever opus produces will need to have an antagonist audit for logic and accuracy and scope and applicability"
- [2026-12-02, OM-12:555] "Double check your work carefully with a fresh Opus."
- Independence: [2026-09-27, DR-2026-09-26:812] "Require a different model where one is available; record and report where not" (Recommended default, ratified by "Owner nod."); [2026-11-12, PS:5995] "Independent model review suffices; I can still question any cell"
- Routing: [2026-07-25, PS:609] "if it's specifying model number then strip that going forward"; [2026-09-01, OM-09:7] "Fable 5 read-only to perform critique, Opus 5 extra to write."; [2026-09-02, OM-09:40] "Assign Opus and Sonnet agents appropriately. Ensure Opus works on extra effort."
- Counterweight: [2026-12-12, OM-12:1114] "Please note that a successful Claude session is allowed to find no problems or issues."

**Governs.** A read-only critic or planner, an executor, and an antagonist that sees the output but not the reasoning (`governance/orchestration.md`). Review comes from a different model where available, and otherwise from a fresh instance, with the shortfall recorded. Models are named by class (`CLAUDE.md` §6 floor). The 2026-08-19 bar on adversarial passes over plans (PS:642) is narrowed by his later commissions (PS:647, :1162).

### A4. Record everything: provenance, transcripts, issues, hand fixes, refusals
- [2026-08-20, pr-corpus.txt:5015] "the scratchpad needs to be getting saved always for provenance."
- [2026-09-01, OM-09:4] "deploy a logging agent that will be able to provenance your actions as you perform as well as surface all conflicts, errors and issues that occur as you work so that we can resolve these bugs later."
- [~2026-09-03, OM-09:239] "We need all transcripts preserved." (summary quote)
- [2026-11-06, OM-11:8] "explicitly record all issues so that they can be resolved later."
- [2026-11-28, PS:9071, :9072, :9086, :9087] "whatever doesn't work in a session just gets fixed by hand logically within context of project then recorded as a tooling issue to resolve"; "solving by hand is also a clue for how to solve a tooling problem"; "Please log all instances of refusals and denials."; "Please log all instances of hand editing, ie overriding tools."
- [2026-12-02, OM-12:11] "log all I/O/null/etc events for auditing purposes later."

**Governs.** Rule 6, `preserve_transcripts.py`, the `gaps` register, `refusals.jsonl`, and glossary **fixed by hand** (RULED; its route is the recorder's reading). C5's spot-repair ruling of 2026-12-07 extends the thread.

### A5. Spend his attention sparingly: full context, plain words, no loops
- [2026-09-02, OM-09:19] "what do i have to decide? please provide context"
- [2026-09-03, OM-09:206, :218] "Stop pushing notifications for nothing."; "stop checking in because you waste my context whenever you do that"
- [2026-09-23, CLAUDE.md:203] "Do not watch PRs. Open the PR last"
- [2026-10-09, OM-10:158] "you have developed a vocabulary that I don't have"
- [2026-10-28, OM-10:1507] "waiting on me decisions need to be prompts with full context"; [PS:4596] "I'm on mobile tho"
- [2026-11-26, OM-11:1524] "I want to see what overarching instructions you have available to you at any given moment so that we can limit the number of decisions that I need to make"
- [2026-12-14, PS:9937] "We should use running continuous numbered items instead of restarting at 1 to prevent issue of me responding to a number that gets repeated later"

**Governs.** Rule 9, the §1 suite-frequency rule, the §7 stop-hook exclusion, OD-n numbering, and phone-readable prompts.

---

## B. Rulings by question type

| Question type | Ruled answer (words, date) | Standing | Narrowed / superseded | Carried by |
|---|---|---|---|---|
| Ask the owner this? | A1: "all you have to do is look through my previous rulings…" (2026-11-20); "Just log decisions for my future vetting." (2026-12-02) | INSTRUCTION, repeated | "owner-gated stuff stays" (2026-09-10); no override of a standing ruling (PS:5397, recorder) | `CLAUDE.md` §8; `governance/orchestration.md` |
| If asking, how? | "waiting on me decisions need to be prompts with full context" (2026-10-28); "Present owner decisions required with context in a prompt" (2026-11-12); continuous numbering (2026-12-14) | INSTRUCTION | — | `CLAUDE.md` goal section |
| May Opus approve and ratify? | "authority granted to opus to approve and ratify" (2026-11-25) | RULED | His later vetting stays open (2026-12-02) | not in `CLAUDE.md` [GAP] |
| Does merging ratify? | "always assume I Ratify if I merge it…" (2026-07-24) | RULED | "machine bundled" (2026-08-24); PS:580 ACTION (4) | ledger RULE 2026-07-24 |
| Is his note a ruling? | "it's not complete, and it's not definitive -- just a thought document." (2026-08-27, commit-messages-owner.txt:10001) | ANSWERED | — | — |
| Does a DR outrank him now? | "My rulings always override." (2026-12-04, PS:9483) | RULED | — | rule 0 |
| Model version in routing text? | "strip that going forward" (2026-07-25) | RULED | — | decision-protocol.md:147 |
| Assigned model out of quota? | "work assigned to Fable but performed by another model is logged explicitly, for return to Fable when quota resumes" (2026-08-18, commit-messages-owner.txt:6297) | recorder's phrasing of a ruling | — | — |
| Is a same-model antagonist independent? | OQ-1 (2026-09-27) | RULED (ratified default) | OD-32 (2026-11-12) | DR-2026-09-26 |
| Must I find problems? | "allowed to find no problems or issues" (2026-12-12) | INSTRUCTION | — | [GAP] |
| A tool fails mid-session? | "fixed by hand … then recorded as a tooling issue" (2026-11-28) | INSTRUCTION | OD-129 "follow adjudicator recommendation." (2026-12-02): a refusal is never hand-fixed | glossary **fixed by hand** |
| Wait for merge? | "just keep building" (2026-10-14); "just automerge going forward then keep working" (2026-10-16) | INSTRUCTION | rule 9: PR last, push once | rule 9 |
| How many PRs? | "going forward, we will stack branches into single PR instead of one item per PR" (2026-11-15); "no, just do a big pull request so i don't have to waste time" (2026-11-20) | INSTRUCTION | Rule 10 split stands ("Build phase 2b as a tooling-only PR", 2026-09-28). 2026-11-20 and 2026-12-06 are one-PR waivers | rule 10 |
| Leave fixes for later? | "deferred is okay so long as it runs eventually" (2026-09-18); "we do not want to leave hanging unfixed work" (2026-11-15) | INSTRUCTION | — | — |
| Pre-plan or just start? | "fix them after the fact rather than preplanning" (~2026-09-09, summary); "we need to start working sooner rather than later" (2026-11-28); "I want this to be a fast process" (2026-11-20) | INSTRUCTION | — | — |
| Another audit round? | "this fable pass MUST be the last one…" (2026-11-12) | INSTRUCTION (that occasion) | A general bar on audit loops is [reading, unratified] | — |
| Session start? | "Load and read all required files in full" (2026-11-15) | INSTRUCTION | — | `/orient` |
| Report format? | "Tell me what you accomplished this session by stage, table and row." (2026-09-28) | INSTRUCTION | — | — |
| Commit analyses? | "dude. commit all of this analysis" (2026-10-22) | INSTRUCTION | — | rule 6 |
| Personal data to an API? | "The owner's address is not sent to Unpaywall or any similar service." (2026-09-25, relayed); "stop and ask; never substitute a guess" (PS:4015, relayed) | reported ruling | — | [GAP] |
| History in `CLAUDE.md`? | "ensure we strip out all extraneous stuff like change logs and version discussion etc." (2026-11-26) | RULED | — | `CLAUDE.md` header |
| Run the stop-hook patch? | "Yes, run this as a normal thing to do when applicable." (2026-12-04) | ANSWERED | §7 says an agent cannot apply it | [tension] |
| A bare menu pick ("1", "A", "PRA")? | binding only together with the question's text | — | where that text is lost, the content is not established | — |

---

## C. Test set

**What this cluster settles for every one: the route.** "covered by previous rulings and context" (2026-12-14) applies A1. A question the record covers is answered by an Opus-class or Fable adjudicator from the rulings, logged for his vetting, and cited as delegated. Putting it to him again is error D1.

| OD | Settled here? |
|---|---|
| 143 | The route only: "Yes, take the 17 orphan codes to Opus" (2026-12-14, OM-12:1120). [CONFIDENCE: medium] that these are OD-143's 17 countries, since the count matches but no number is attached. The content belongs to C4, and PS:9970 cites OD-46. |
| 144–147 | Answered by him directly. The content belongs to C2, C3 and C4. |
| 148, 153, 154, 156 | No. C2, C3 and C5. |
| 149 | By analogy only. OQ-1 "Require a different model where one is available; record and report where not"; OD-32 "Independent model review suffices"; "Double check your work carefully with a fresh Opus." (2026-12-02); 2026-08-16 "The owner chose to hold the pass for a session that starts cold." (reported). These rulings govern adversarial and judgment review. Applying them to translation review is [reading, unratified]. |
| 150 | No. "start working sooner rather than later" leans against a refusal gate [reading, unratified]. C4. |
| 151 | No. "a task is done when the antagonist reports what it attacked the claim with." (2026-09-11, via DR-2026-09-26:119; [CONFIDENCE: low] that it is his wording) concerns a task, not a topic. C4. |
| 152 | Recording only: "log all I/O/null/etc events" (2026-12-02). Showing nulls on the page belongs to C5. |
| 155 | Ordering is delegated: "have opus decide whatever is best to do then follow that" (2026-11-20); "whatever makes most sense is next" (2026-12-05). No ruling here names P1–P3. Recording a scoped-out pair's reason fits "explicitly record all issues" [reading, unratified]. |
| 92, 99, 100 | The content belongs to C2 and C3. Each was REFERRED BACK as turning on his meaning of his own words (PS:8769, :8862, :8877). That reservation is recorder text (PS:5386-5397). His later words license the inference ("what you can logically infer from their careful reading", 2026-11-06, plus the 2026-11-20 and 2026-12-14 statements), so rule 0 weighs against holding the three back. **OPEN:** no statement in his own words says that the meaning of his words is delegable. It needs his yes, or a finding that the three are doctrine under `CLAUDE.md` §8. |

---

## D. What keeps going wrong

**D1. Asking him what the record answers.** "pardon me? …" (2026-11-06); "are you sure you can't resolve these owner decisions using Opus based upon prior rulings, mission/doctrine and project goal?" (2026-11-13); "these aren't real decisions that you're asking of me…" (2026-11-14); "i'm not the one responsible for resolving this mess." (2026-11-20); "I don't want to answer these right now so just make it happen" (2026-11-25); "covered by previous rulings and context" (2026-12-14). **Standing:** search this guide, the ledger and `CLAUDE.md`, and adjudicate. Ask only about doctrine or content that no ruling reaches, as a numbered prompt with full context.

**D2. Pinging him.** "fix it so it fucking stops" (2026-09-03); "STOP PUSHING FOR NO REASON" / "JUST FUCKING WAIT" / "OH MY GOD STOP" (2026-09-10); "God damn it you did the stupid fucking loop" / "it constantly happens too" (2026-09-17); "I just don't want Claude to be pinging GitHub for merges incessantly for no reason." (2026-10-30). **Standing:** rule 9, the §7 hook exclusion, no `send_later`, one push.

**D3. Private vocabulary.** "wtf is 7a tho" (2026-09-03); "I do not have immediate knowledge of things like "work package 12 from PR#170" in this format as I am a human, not a computer" (2026-10-09); "1 This reads incoherently. Please provide a concrete example." (2026-10-21); "2 pardon?" (2026-11-21, recorder-quoted); "6 what you say here is unclear" (2026-12-14). **Standing:** use plain words and paths, give a concrete example, and never use a bare internal code.

**D4. Over-reading, manufacturing or overriding his rulings.** "machine bundled without my notice" and "why the fuck would you be overriding me and dismissing me" (2026-08-24); "just a thought document" (2026-08-27); the Layer 2 misrecording (2026-09-10); "re-instating a deferral the owner had overruled hours earlier" (PR #134, assistant's own list); a delegated resolution that "retired a standing owner ruling (the 2026-08-25 fan-out) on a reason the owner never gave" (OD-14); "od61 incorrect. ignore the references/bpc folder as suggested" (2026-11-14). **Standing:** "My rulings always override." Quote his words, mark every reading as a reading, and hold an extending inference for the next exchange (DR-2026-08-15:72, recorder).

**D5. Calling discussion a fix.** "We corrected all issues? We evaluated their implications and interdependencies?" (2026-09-10); "Did we fix what was found" (2026-09-11); "We just talked about stuff without fixing things?" (2026-09-13); "so did we fix the fable identified issues?" (2026-09-26); "so all of the work that we have done is inert at this point, then?" (2026-11-06). **Standing:** sweep forward and backward at the end of each batch (2026-11-15), report by stage, table and row, and settle "resolved" by an antagonist. The counterweight is 2026-12-12: do not invent issues.

**D6. Losing work.** "Why did you not update CLAUDE.md despite all my instructions to do so?" (~2026-09-09); "dude. commit all of this analysis" (2026-10-22). Recorder accounts add the transcripts at risk (2026-09-02) and a queue that lived only in one conversation (2026-08-24). **Standing:** rule 6, and commit plans and analyses as they are made.

**D7. Personal data sent to a third party** (2026-09-25 and 26, relayed): "stop doing this going forward". **Standing:** omit the contact parameter, and where one is required, stop and ask.

**D8. Harness friction.** "why the fuck is this still running" (2026-11-06) and "send now shouldn't kill" (~2026-10-13, reported). These are not rulings. They mean background agents get watched for cost and resumed if killed.

---

## E. Hand-offs, dependencies, not-his-words

**Belongs elsewhere.**
- Layers 0–2 and Layer 1's relation to Layer 2 (CLAUDE.md:241-243; architecture/meta-scripts-spec.md:93-94) go to C1 or C5.
- Stage lists and "that works for me" (PS:1010-1011), plus base as stage 1 (2026-11-26), go to C3.
- "Ensure that medical gets filled out" (2026-09-11) goes to C3. The owner deleted the medical lens on 2026-11-16, and the delegation half stands.
- The refusal-register design (PS:6265-6269) and the review-and-edit interface (PS:8948) go to C5.
- The Edmonton digest framing (2026-11-13) goes to C4.
- The premise-check skill and "executive project skeleton" (2026-12-14), and "pipeline must not have hard coded behaviours" (2026-11-12), go to C1.
- The page-critique stance and "I'm on mobile tho" as a render constraint go to C5.
- The Fable grant, "design, author, curate, orchestrate, delete as required", stays here. Its code-only scope rests on a reported "Assumption is correct" (PS:5234).

**Dependencies.** A1's owner-gated remainder depends on C1's account of doctrine and content (`CLAUDE.md` §8). A4 depends on C5's spot-repair ruling of 2026-12-07.

**Not his words, or not established.**
- "Sonnet assembles, Opus judges" (~2026-03-27), userPreferences v6.3, the 2026-10-01 summary of "Standing user preferences", and "Never commit or check in automatically. Push, and read notifications, once per session at most — never on a loop." (~2026-09-20) are summary or recorder text.
- "Method (owner, 2026-11-27): agonist design, blind antagonist, tests red first, code, second antagonist." is a PR author's summary.
- "Owner: ensure all decisions are being logged, ratified and propagated." (2026-08-27) is a commit paraphrase.
- The OQ and OD default texts are adjudicator wording, ratified by "Owner nod." or a bare yes.
- The 2026-08-20 "Permission to change CI, CLAUDE.md, skills, tools…" cannot be placed.
- Bare menu picks whose questions are lost have no established content.

**Suspected missed.** His raw voice from March to August 2026: the S1 and S2 slices hold recorder prose only.

**[GAP] for the orchestrator.**
(1) Three instructions are missing from `CLAUDE.md` and `governance/orchestration.md`: the 2026-11-25 grant to Opus to approve and ratify, the 2026-12-12 "allowed to find no problems", and the 2026-09-25 rule on personal data to APIs.
(2) His 2026-12-04 "run this as a normal thing" conflicts with §7's "An agent cannot apply it". That is a harness limit, not a reversal.
(3) Whether delegation reaches the meaning of his own words (OD-92, OD-99, OD-100) is open in his own words.
