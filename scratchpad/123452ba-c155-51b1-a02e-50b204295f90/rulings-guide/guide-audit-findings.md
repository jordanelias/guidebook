Verdict: the guide is not safe to use as a lookup yet. Its quotes are mostly accurate. I checked about 190 cited quotes against the line each cites, and the misses were line-wrap artifacts. But in several places it states a recorder's reading as the owner's answer. Its worst defects give wrong answers on translation review, jurisdiction admission and the thin marker, and on each of those a session would act wrongly.

Abbreviations below: PS = `references/project-standards.md` (the ledger, as it stands in the working tree); OM-12 = `scratchpad/123452ba-c155-51b1-a02e-50b204295f90/rulings-guide/owner-messages-2026-12.txt`; G = line numbers in the guide, `/home/user/guidebook/governance/owner-rulings-guide.md`.

## Findings, worst first

**1. HIGH: translation review is stated wider than the owner's words, and the record that settles it is left out (G263, G344).**
- **What the guide says.** G263: "Machine translation? … accept machine translation … review recorded, not required". G344 (OD-149): "Review is bypassed 'for now'". It credits "a translator never reviews their own work" to "the coordinator's relay of the owner".
- **What the question was.** `workplan/2026-12-14-all-direction-pipeline-design.md` §6 Q2: "Is review by a second model instance enough … or must a fluent person review those?"
- **What the owner said** (PS:9773): "we will note in database column if human reviewed, but for now we will bypass this and accept machine translation". "This" is human review only. The second-instance model review is the premise of the question, not something he dropped.
- **What the guide leaves out.** OD-30, a delegated resolution of 2026-11-12 (PS:5713–5720), still stands: "Show only translations reviewed by a different Opus-class instance".
- **The "relay" is not the owner.** Its only source is OM-12:1558, "Translation self-review is still forbidden.", a line inside Claude's own compaction summary.
- **The ledger is narrower than the guide.** Its second correction says "whether a **person** reviewed it is recorded, not required". The guide dropped "person".
- **Unlisted conflict.** This also contradicts `CLAUDE.md` three things (2) ("records who translated and who reviewed it"), and §5c does not list it.
- **Effect.** A session would show translations that no second instance reviewed.

**2. HIGH: jurisdiction admission is called "Not a question for him", against the writer, `CLAUDE.md` §8 and OD-79 (G338, G200).**
- **The writer refuses it.** `scripts/db.py:9996-10011` (`_owner_approval`) refuses any `--approval-ref` that is a delegated resolution: "This is a decision on research scope … and the owner's". `add_jurisdiction` (db.py:9610–9613) also requires the owner entry to name each code.
- **No owner entry names the codes.** OD-46 (PS:7990) names none. I recomputed the orphan codes read-only: 17 (MA, AT, CY, ET, GH, PH, TH, TZ, AR, CL, CO, CR, EC, GT, MX, PE, UY), and none is named there.
- **`CLAUDE.md` §8** lists "jurisdiction" among the owner's sign-offs. §5c does not list this conflict.
- **G200 states the grant with no limits.** "authority granted to opus to approve and ratify … RULED" omits OD-79 (PS:8504): the grant "does not reach … a row the schema binds to an 'Owner' ledger entry", nor "what the owner meant by the owner's own words".

**3. HIGH: the thin-marker row states the recorder's reading as the owner's answer (G219).**
- **What the guide says.** "Only if nothing recorded connects the group to the figure (… PS:9896, PS:9919) | ANSWERED".
- **What the owner said.** PS:9896: thin "if and only if there is no existing literature that can be found which connects…". PS:9919–9921: "if there is nothing in repository recorded that establishes the connection, then that is a call for targeted research as well as for mining connections". In his words, nothing recorded starts a search; it does not make the value thin.
- **Where the guide's sentence comes from.** It is the ledger's reading 2 of "Owner answers 2026-12-14 (third)", marked "the recorder's and unratified".
- **The guide contradicts itself.** G89 (T5) quotes his words correctly.

**4. MEDIUM-HIGH: in T7, two texts the owner did not write are quoted as his, and one is misdated (G106, G109).**
- **G106.** "A Co-1 tier is unwarranted-pending unless co1_provenance NAMES the co-production." [CM:10889] is the question/register wording ("OD-D …", CM:10888–10889; DR-2026-08-31 title). The owner adopted it; he did not write it. §0 says text in quotation marks is the owner's.
- **G109.** "2026-11-14 (OD-51): 'yes, on retrieved proof of authorship'". PS:7999 has it as "OD-51: yes, on retrieved proof of authorship (the adjudication's recommended default, ratified)", under "Owner ratification **2026-11-19**" (PS:7968).
- **What is wrong.** It is misdated. It is the guide's own "Ratified default" class but carries no such label. It is cited to a workplan audit note, not the ledger.

**5. MEDIUM: OD-157 and OD-158 are listed OPEN although his record answers them (§5a, G339, G347).**
- **He said it was covered.** On 2026-12-14: "every thing you have asked … covered by previous rulings and context" (PS:9963 block; OM-12:1123).
- **OD-157 (what the page shows with no direction).** OR-2 (PS:4616): "Branches, and an empty headline when all are conditioned". The empty-card ruling (PS:4845). "9 side by side" (PS:9780). The guide's own "Meanwhile" sentence already applies these.
- **OD-158 (empty searches on the page).** The curation reading of 2026-12-04 (PS:9486: "everything else is disclosed on demand"), plus "radically transparent" (OM-10:1678) and "accordions" (PS:9479).
- **Effect.** Re-asking is the pattern the guide names itself as P1.

**6. MEDIUM: OD-148 is dismissed on a premise the record contradicts (G343).**
- **What the guide says.** "Convergence grades nothing (2026-11-14) … No marker or state turns on it". "Convergence grades nothing" is not his wording.
- **What the record says.** OR-6c (PS:6177–6181): for two sources of the same tier, "neither is stated over the other, and the divergence waits for an approach". So agreement and divergence do decide what is stated. On 2026-11-14 he said "tier 1 item convergence is more significant than tier 4 item convergence" (PS:6648).
- **Same-day ledger reading.** The 2026-12-14 OD-147 ledger reading 4 lists convergence as an input to state and marker.

**7. MEDIUM: rule 0 misapplied on OD-155's ordering (G350).**
- **What the guide says.** It answers "Should next-work follow your P1, P2, P3 order?" with "have opus decide whatever is best to do then follow that" (2026-11-20).
- **Why that quote does not fit.** OM-11:1347–1350 shows that line answered "Orient on remediation plan", not research order.
- **What it ignores.** The later 2026-12-14 answer 1 (PS:9772): "we have a set of jurisdictions/languages to prioritize". OD-138 (2) and OD-34 (PS:5986–5987) also bear on it.

**8. MEDIUM: a supersession is claimed that no record makes (G241).**
- **What the guide says.** "Opposed needs … 9 side by side … overtakes OD-36's ordering", with no reading mark.
- **What the record says.** OD-36 (PS:6049–6056) approves the harm ordering, with the engine defaulting to the less harmful option. No ledger entry after PS:9700 mentions OD-36 or the harm ordering.
- **Effect.** A session would drop an owner-approved rule.

**9. MEDIUM: two rows of §5c are stale or mislabelled (G399, G400).**
- **G399.** It says ledger reading 2 holds "a figure may decide before any English rendering exists". The working-tree ledger (see `git diff references/project-standards.md`) now reads "everything is translated before it is used".
- **G400.** It pins "research only where literature exists" on "OD-138". OD-138's decision (PS:9864) already says literature "is established by searching it". The uncorrected sentence is reading 1 of "Owner answers 2026-12-14" (PS:9786).

**10. MEDIUM: one §5c row is factually wrong (G403).**
- **What the guide says.** R1's "Tier 2" is "on the retired ladder … (T2 is synthesis)".
- **What the files say.** `governance/tier-system.md:17` gives T2 two streams, including "(b) named-organisation evidence-based standards (DPO guidelines…)". `governance/research-contract.yaml:68-72` defines R1's Tier 2 as "disability-led NGO/advocacy publication".
- **The guide contradicts itself.** G229 (a DPO restatement = "T2", PS:9513) agrees with R1.

**11. MEDIUM: the delegation convention is credited to the owner (G60–61).**
- **What the guide says.** The recorder's convention (PS:5386–5397) was "accepted by 'I guess opus can do it' [OM-11:222]".
- **What the source shows.** OM-11:218–222: he was answering "how many owner decisions can fable resolve". The convention's terms were written afterwards by the recorder, who quotes his line inside its own entry.

**12. MEDIUM: "One PR or many?" is made general and then contradicted (G297).**
- **What the ledger says** (PS:8230–8232): "a big pull request" covers that remediation work only, and supersedes rule 10 "for this one pull request".
- **What the guide does.** It gives a general INSTRUCTION and then says "rule 10 split stands". A reader gets both answers.

**13. LOW-MEDIUM: a ruling is marked RULED on a reported basis alone (G204).**
- "May I delete code … Yes ('the restraint was the pathology', 2026-08-19, reported) | RULED".
- The only source is Claude's commit line (`RG/claude-md-commit-messages.txt:760`). The guide's §0 says "Reported … never settles alone".

**14. LOW: a superseded statement is listed as a live tension (G379–383, §5b item 1).**
- PS:1846–1849 records an owner ruling that the second statement "supersedes" the first, and says the superseded wording "must not be cited as such".
- §5b presents the pair as "Tensions between live owner statements".

**15. LOW: wrong ruling cited for hand edits (G283).**
- "never a refusal" is cited to OD-123. That reading is OD-129 (PS:9322–9326), which superseded OD-123's ACTION (3).
- OD-129 is also narrower: it covers "a refusal of content that breaks a rule", not every refusal.

**16. LOW: misdated quote (G147).**
- "it's okay if nothing surfaces…" is dated 2026-07-22.
- `workplan/coverage-completion-loop-methodology-2026-07-21.md:119` reads "Owner directive, 2026-07-21", and PR #48 is dated 2026-07-21.

**17. LOW: three of his words are read wider than they were said (G339, G296, G207).**
- **G339.** "No ● without a provided figure" adopts the ledger's unmarked [ASSUMPTION] about what "provided" means (PS:9966).
- **G296.** "Is his note a ruling? 'just a thought document.'" generalises from one architecture note (PS:1848–1850).
- **G207.** "My rulings always override." answered a specific question in the lessons review (PS:9483; PS:9485 reads it as overruling R11's colour clauses).

**18. LOW (rule 7a): unverifiable ordering claims and citations that point at uncommitted files.**
- **Ordering claims with no command behind them.** G34: "Ordered by how often…". G192: "Most likely questions first". T4: "returned to most angrily".
- **PS:9983 and PS:9989** exist only in the uncommitted ledger diff.
- **`RG/` is untracked** (`git status`: `?? …/rulings-guide/`). Unless it is committed, every OM-, PR- and CM- citation points at nothing in a fresh clone.
- "17 countries" is true today: recomputed read-only, it is 17.

**19. MEDIUM: prominent owner statements missing from sections 1–3.**
- **2026-12-04 "Do not compute until specification stage."** (PS:9483; reading 6 at PS:9490: a page computes no minimum, mode, median or maximum). G240 does not mention it.
- **2026-12-14 premise-check instruction and premise statement** (PS:9744, PS:9757): "a large list of concepts/terms to research across languages and jurisdictions … design specifications with provenance".
- **2026-12-14 Python style rules** (OM-12:1128–1176, "Make the smallest change that satisfies the request"). They were adopted in `.claude/rules/python.md` by commit 7bedfa6a, and T1 does not point to them.
- **Also missing:** OD-30 (translation review), OD-79 (limits of the grant to Opus), OR-6c (same-tier divergence), OR-2 (empty headline).

## Usability test: five invented questions, answered from §2 alone

1. **"May unreviewed machine translations be shown to readers?"** §2d answers yes, which is wrong (finding 1).
2. **"A T1 study and a T4 code state the same value; which marker?"** §2b has no row. The answer is only in §4 under OD-92, as "delegated; leans (a)". The lookup fails.
3. **"May I, as Opus, admit the 17 orphan jurisdictions?"** §2a plus §4 answer yes, but the writer refuses it (finding 2).
4. **"Should the page compute and show minimum, mode, median and maximum?"** G240 says yes and leaves out "Do not compute until specification stage". The answer is incomplete.
5. **"Does a code value reach a group it does not name, and with what marker?"** G244 answers the first half. G219 gives the recorder's thin rule (finding 3). The answer is wrong on the marker.
6. A sixth try, "Must I research in every listed language before concluding there is no literature?", is answered correctly by G261 and G265.

## What I could not check
- The two 2026-12-14 premise-check messages appear in the ledger working copy only. I found no typed-message source for them in OM-12.
- I could not find the question the 2026-12-04 lessons review put before "My rulings always override."
- `verified.jsonl` was built by the same pipeline that produced the guide. I used it only for dates. Quote fidelity was checked against PS, OM, PR, CM and the repository files.
- I did not exhaustively check that the glossary and the skills are carried as §2's last column claims.

[NULL: line-cited quote fidelity — about 190 quotes checked against the cited line or the line next to it; only line-wrap misses, no altered wording found]

```json adversarial-findings
[
 {"lens":"L2-fidelity","subject_table":null,"subject_key":"governance/owner-rulings-guide.md:263,344","claim_attacked":"answer 2 makes translation review 'recorded, not required'; a translator-never-self-reviews rule is the owner's relayed word","method":"read design Q2 wording, PS:9773, ledger second correction, OD-30 PS:5713-5720, OM-12:1558 context","artefact":"references/project-standards.md:5713-5720","verdict":"SUSTAINED","severity":"HIGH"},
 {"lens":"S3-containment","subject_table":null,"subject_key":"governance/owner-rulings-guide.md:338,200","claim_attacked":"OD-143 admission is not a question for the owner; Opus may approve and ratify generally","method":"read db.py _owner_approval and add_jurisdiction, CLAUDE.md §8, OD-79 PS:8504, OD-46 PS:7990; recomputed orphan codes read-only","artefact":"scripts/db.py:9996-10011","verdict":"SUSTAINED","severity":"HIGH"},
 {"lens":"L2-fidelity","subject_table":null,"subject_key":"governance/owner-rulings-guide.md:219","claim_attacked":"thin only if nothing recorded connects the group to the figure (ANSWERED)","method":"compared to owner words PS:9896, PS:9919-9921 and the ledger reading marked unratified","artefact":"references/project-standards.md:9896","verdict":"SUSTAINED","severity":"HIGH"},
 {"lens":"L1-existence","subject_table":null,"subject_key":"governance/owner-rulings-guide.md:106,109","claim_attacked":"D-0178 and OD-51 quotes are the owner's words, OD-51 dated 2026-11-14","method":"read CM:10888-10889, DR-2026-08-31 title, PS:7968 and PS:7999","artefact":"references/project-standards.md:7999","verdict":"SUSTAINED","severity":"MEDIUM"},
 {"lens":"L6-contrary","subject_table":null,"subject_key":"governance/owner-rulings-guide.md:362-368","claim_attacked":"OD-157 and OD-158 are reached by no ruling","method":"searched the ledger for headline, empty-card and curation rulings","artefact":"references/project-standards.md:4616","verdict":"SUSTAINED","severity":"MEDIUM"},
 {"lens":"L3-independence","subject_table":null,"subject_key":"governance/owner-rulings-guide.md:343","claim_attacked":"no marker or state turns on whether two papers by one team are independent","method":"read OR-6c PS:6177-6181, PS:6648 and the OD-147 reading 4","artefact":"references/project-standards.md:6177","verdict":"SUSTAINED","severity":"MEDIUM"},
 {"lens":"S4-sequence","subject_table":null,"subject_key":"governance/owner-rulings-guide.md:350","claim_attacked":"P1/P2/P3 order is settled by the 2026-11-20 'have opus decide'","method":"read OM-11:1347-1350 context against the later PS:9772 answer 1","artefact":"references/project-standards.md:9772","verdict":"SUSTAINED","severity":"MEDIUM"},
 {"lens":"S1-harm-reached-row","subject_table":null,"subject_key":"governance/owner-rulings-guide.md:241","claim_attacked":"answer 9 overtakes OD-36's harm ordering","method":"read OD-36 PS:6049-6056; searched the ledger after line 9700 for OD-36 and harm ordering: none","artefact":"references/project-standards.md:6049","verdict":"SUSTAINED","severity":"MEDIUM"},
 {"lens":"S2-mismatch-note-vs-payload","subject_table":null,"subject_key":"governance/owner-rulings-guide.md:399,400","claim_attacked":"ledger reading 2 and OD-138 still state the superseded readings","method":"git diff of the ledger; read PS:9864 and PS:9786","artefact":"references/project-standards.md:9864","verdict":"SUSTAINED","severity":"MEDIUM"},
 {"lens":"L4-tier","subject_table":null,"subject_key":"governance/owner-rulings-guide.md:403","claim_attacked":"research-contract R1 'Tier 2' is on the retired ladder","method":"read tier-system.md:17 stream (b) and research-contract.yaml:68-72","artefact":"governance/tier-system.md:17","verdict":"SUSTAINED","severity":"MEDIUM"},
 {"lens":"L7-recognition","subject_table":null,"subject_key":"governance/owner-rulings-guide.md:60-61,297,204","claim_attacked":"owner accepted the delegation convention; one big PR is general; deletion RULED on a reported line","method":"read OM-11:218-222, PS:5386-5397, PS:8230-8232, claude-md-commit-messages.txt:760","artefact":"references/project-standards.md:8230","verdict":"SUSTAINED","severity":"MEDIUM"},
 {"lens":"L8-query-shape","subject_table":null,"subject_key":"governance/owner-rulings-guide.md:32-185","claim_attacked":"sections 1-3 carry the prominent owner statements","method":"read OM-12 2026-12-04 to 2026-12-14 messages against the guide; grep of the guide for premise, python, 'Do not compute'","artefact":"references/project-standards.md:9490","verdict":"SUSTAINED","severity":"MEDIUM"},
 {"lens":"L2-fidelity","subject_table":null,"subject_key":"governance/owner-rulings-guide.md:147,283,379","claim_attacked":"tried-hard quote dated 2026-07-22; 'never a refusal' is OD-123; evidence-to-judgment is a live tension","method":"read the workplan line 119, PS:9322-9326, PS:1846-1849","artefact":"workplan/coverage-completion-loop-methodology-2026-07-21.md:119","verdict":"SUSTAINED","severity":"LOW"},
 {"lens":"L5-population","subject_table":null,"subject_key":"governance/owner-rulings-guide.md:28,34,192","claim_attacked":"no computable count or volatile fact is hand-typed","method":"recomputed orphan codes (17, holds); checked that PS:9983/9989 and RG are uncommitted; frequency ordering has no command","artefact":"references/project-standards.md:9983","verdict":"SUSTAINED","severity":"LOW"},
 {"lens":"L1-existence","subject_table":null,"subject_key":"governance/owner-rulings-guide.md (all line-cited quotes)","claim_attacked":"each quoted string appears at its cited source line","method":"script compared about 190 quote and citation pairs to the cited file and line, plus or minus 5 lines","artefact":"references/project-standards.md","verdict":"SURVIVED"},
 {"lens":"L2-fidelity","subject_table":null,"subject_key":"governance/owner-rulings-guide.md:393,396","claim_attacked":"'and then migration for the repairs' and stop-hook approval are the owner's words","method":"read OM-12:1036-1050 and PS:9483 with reading 8 at PS:9492","artefact":"references/project-standards.md:9483","verdict":"SURVIVED"}
]
```