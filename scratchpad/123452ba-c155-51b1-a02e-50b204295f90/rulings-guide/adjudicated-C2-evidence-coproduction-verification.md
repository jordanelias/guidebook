# Adjudicated cluster C2: evidence, co-production, verification

Adjudicator: Opus-class, 2026-12-14. Input: `cluster-C2-evidence-coproduction-verification.txt` and the 23 collector notes.
Supplement to `CLAUDE.md`, `governance/tier-system.md` §§1, 5, 8 and `governance/glossary.md`; where they or a later owner
statement differ, they win. `PS:n` = `references/project-standards.md:n`; `OM-nn:n` = `owner-messages-2026-nn.txt:n`.
Entries marked *(reported)* are a recorder's sentence, not the owner's words, and are support only.

Authorship caveats: Core Doctrine lines (PS:17-68, ~2026-03) have no stated speaker; April-May 2026 session records are
almost wholly reported; RATIFICATION-PACKAGE G1-G7 and DR-2026-07-21 tier rulings 1-4 are assistant text ratified by blanket
one-liners, not his wording.

---

## A. Through-lines (by prominence)

### A1. The tier grades a claim; it never gates it. The markers say how strong, not whether to show.
- [2026-05-25, governance/tier-system.md:4] "t2>t3 this is enshrined"
- [2026-07-20, decisions/DR-2026-07-20-weighted-strength-anchor-model.md:4] "all evidence tiers can be used to anchor a best practice claim, but the strength of the claim is weighted by their tier … T1/2/3 full, T4/5 partial, T6/grey weak" (bands replaced by the 2026-11-14 table; first clause stands)
- [2026-07-21, DR-2026-07-21-evidence-architecture-option-a-execution.md:134] "no, it's just weak" (code-only best practice is weak, not an error)
- [2026-09-13, OM-09:1053, :1055] "Sometimes code standards come from T1. If a code standard is being confirmed as genuine best practice according to studies, then the code/regulatory input can be upgraded." / "It is when a code/regulatory input does not have research backing that it gets the empty circle"
- [2026-09-13, OM-09:1058, :1061] "Derived figures are a weighted average of their figures. If something has like two T1 and a single T4...it's probably a half circle" / "yeah round down"
- [2026-11-14, OM-11:744] "that's why we have the circles: we can say something is best practice but the empty circle makes it clear that it's not academically or clinically derived"
- [2026-11-14, OM-11:750; PS:6974; OM-11:753; PS:7196] "i think empty for code, half for tier 3/4 as 4 is above jurisdiction code, full for tier 1/2?" / "empty for 5/6" / "Co-1 stays full, Co-2 full too" / "T4 only half circle"; ratified as a table by [PS:7304] "od57 yes"
- [2026-12-14, PS:9776] "5 that's tier 4/5/6, so just a weaker grade figure"; [PS:9808] "the grading is just the evidence tier for sources"
- [2026-12-14, OM-12:1123] "Academic rigour. Solid circles only for high tier evidence provided."

Governs: every marker, every tier, and whether a weak-only value is shown (it is, marked). Carried by `CLAUDE.md` §6,
`tier-system.md` §§5, 8, glossary **marker**, **anchor**, **tier**, **regulatory stratum**.

### A2. Grey, thin and unverified are kept and shown, with ⚠ in place of the circle; thin is conjecture, not scarcity.
- [2026-10-21, PS:4540] "if we can't retrieve a study, then we can't verify it as a primary source, which means that we can't claim it as a top tier. add unverified in this context where something can't be retrieved to the empty circle alongside grey or thin"
- [2026-11-14, OM-11:747] "grey thin or unverified maybe shouldn't be included", reversed at [OM-11:756] "what are grey or thin or unverified sources? let's return to keeping them but they get a triangle warning"
- [2026-11-14, OM-11:759, :766, :769, :837] "except use the Unicode one" / "no, triangle instead if the value is coming from grey or unverified" / "thin too" / "2 triangle for all"
- [2026-11-14, PS:7088] "I think thin is when the evidence doesn't directly concern someone but is conjecture"; [OM-11:779] "this is not thin. a clinician has rendered a professional judgment that has been vetted by colleagues based upon available information"; [OM-11:785] "derivation by a clinician or academic counts"; [OM-11:782] "...we aren't clinicians so it is flagged as thin"; [OM-11:793] "because if it mixes then it's a new value proposed for something so it's conjecture because we don't have authority"
- [2026-12-14, PS:9896] "3 This is contextual. Mark as "thin" if and only if there is no existing literature that can be found which connects the unnamed group to the figure."; [PS:9919] "2 This starts with evidence of absence, ie if there is nothing in repository recorded that establishes the connection, then that is a call for targeted research as well as for mining connections. Provide that optional column."; [OM-12:1425] "1 Remove this tier limit."

Governs: `⚠` usage, the meaning of thin, `connection_ref_id`. Carried by `tier-system.md` §5, glossary **thin**, **grey**, **unverified**.

### A3. Read and retrieve the source; a recorded figure must match its bytes. Nothing pending, skimmed or remembered counts.
- [2026-05-09, DR-2026-05-09-adversarial-research-protocol.md:15] "How do we stop you from pattern matching, defaulting to training data, opting for consensus?"
- [2026-07-26, sessions/session_2026-07-26-energy-conservation-rest-points-seating-adversarial.md:5] "adversarial pass. you should be reading your sources btw."
- [2026-08-02, pr-corpus.txt:11617] "pending isn't good enough for us — anything pending may well not exist."
- [~2026-09, workplan/pipeline-state-graph/RULINGS.md:225] "skimmed values are not publishable"; [2026-10-21, OM-10:1312] "1. no. skimmed findings cue tools for a dedicated pass."
- [2026-09-12, PS:3070] "retrieve the abstract first, then let scope and tier follow from the bytes" (a selected option; no prose by him)
- [2026-10-21, PS:4474] "must be verified"
- [2026-10-29, PS:4725] "Confirm -- This applies only when the source is properly cited in an academic context, i.e. there is a valid academic route to the source."; [2026-11-13, PS:6187] "Yes, for T4 to T6" (registry citation is a route for codes)
- [~2026-12-14, workplan/2026-12-14-all-direction-pipeline-design.md:267] "we verify we recorded things accurately"

Persistence of what was retrieved, three steps, the last governing:
- [2026-08-19, commit-messages-owner.txt:6728] *(reported)* "Owner ruling: storage is cheap, the log is read only when auditing fidelity, and that is exactly when it is irreplaceable."
- [2026-11-06, PS:5110] "oh fuck off with the "no electronic copy"...", narrowed the same day [PS:5126] "we just need to log where we retrieved from ie the url" and [PS:5132] "just record page number and line if need be too"
- [2026-12-14, PS:9779] "8 yes" (private full copies so verification can be re-run); [PS:9894] "1 My own computer if need be."

Governs: R10, `retrieval_log.py`, locators, `verification_status`, `extraction_status`, `CLAUDE.md` §5(c) and items 1-2.

### A4. Co-1's warrant is co-production; it is co-primary with T1 and is credited as academia credits authors.
- [~2026-03-15, PS:35] "Lived experience evidence (Co-1) is co-primary with Tier 1 on the claim types it anchors" ... "unconditionally" (speaker unestablished)
- [2026-04-26, PS:488] *(reported)* "Co-1 evidence is engaged through the published corpus ... — not through Co-1 collaborators directly." (the solo, pre-launch correction)
- [2026-07-13, commit-messages-owner.txt:5833] *(reported)* the cultural-claim protection: community-rooted claims "fully assertable as population_only", "anchored by Co-1/participatory provenance rather than self-declared"
- [2026-07-20, DR-2026-07-20-weighted-strength-anchor-model.md:6] "I don't trust most architects etc to understand the way an OT would or someone with lived experience"
- [2026-08-31, commit-messages-owner.txt:10889] "OD-D  A Co-1 tier is unwarranted-pending unless co1_provenance NAMES the co-production." (D-0178; `published_corpus` is not a warrant, pr-corpus.txt:5667, reported)
- [2026-10-29, PS:4622] "Co-1 figures may set a value insofar as the source is academically sound. Otherwise, they set the direction, not the number."; soundness test OR-5b [2026-11-13, PS:6171], only partly answered
- [2026-11-13, PS:6177] "Co-1 and T1 are same value" and "Yes, both (1) and (2)"
- [2026-11-14, workplan/2026-12-02-governance-audit/notes-C-evidence.md:57] "yes, on retrieved proof of authorship" (OD-51)
- [2026-12-07, PS:9513] "T2" (a disability organisation's restatement of a norm is T2, not Co-1 or T5)
- [2026-12-14, PS:9958] "Co-researchers as per academia."

Governs: `co1_provenance`, `co1_source_type`, Co-1 tier warrant, author credit. Carried by `CLAUDE.md` items 3 and §6,
glossary **Co-1**, **co-production**, **Co-2**.

### A5. Agreement is not merit: evidence on the topic is not support for the claim; convergence shows most common practice.
- [2026-05-09, sessions/session_2026-05-09-co0009-gap-verify.md:22-23] *(reported)* "GAP-097: My CI 60-75%, owner's 25-40%. Owner correct"; [2026-05-10, commit:190] *(reported)* "I conflated 'evidence on the topic' with 'evidence supporting the specific claim'."
- [2026-05-10, sessions/session_2026-05-10-bpc-audit.md:31] "most cited / highest convergence ≠ best practice unless justified by Tier 1/2 source" (tightened to Tier 3 at his instruction, reported)
- [2026-05-25, sessions/session_2026-05-23-bpc-rewrite-phase-b-closure.md:187] "important: DIN 2010 is outdated. why are you working from outdated codes? remember that best practice is not the same as convergence/consensus. a 5' wide hallway sucks"
- [2026-10-30, governance/glossary.md:624] "best practice =/= most common or agreed upon"
- [2026-11-14, OM-11:436, :441] "...tier 1 item convergence is more significant than tier 4 item convergence but you can still converge across tiers like a tier 1 and a tier 6 proposing same value" / "convergence is not evidence of best practice but most common practice"
- [2026-11-14, OM-11:444] "...then we have divergence between two sets of converged values and that itself should cue further investigation/analysis to see what is happening for that parameter"

Governs: what convergence may and may not do; currency of codes; confidence. Carried by glossary **convergent**,
**most common practice**, **divergent**, **confidence**. Best-practice definition itself is C3's.

### A6 (narrower). Verification status is a standing, never a graded history; evidence is what is recorded.
- [2026-08-04, DR-2026-08-04-verification-status-is-a-standing-not-a-history.md:41, :163, :313, :39, :161] "VERIFIED-WITH-CORRECTION is meaningless. it's merely verified" / "PARTIAL no longer exists because that doesn't really mean anything." / "DISPUTED survives because of the possibility that there is no resolution for something." / "UNVERIFIED-1 is a problem too" / "attempt count is the third column for that set."; [pr-corpus.txt:3571] "are not verified properly"
- [2026-10-29, workplan/2026-10-30-ramp-spec-pages/reports/spec-page-design-requirements-2026-10-29.md:16] "how on earth do we have evidence outside the library? we either have evidence or we do not have evidence."
- [2026-11-28, OM-11:1637] "evidence shouldn't be getting refused because it doesn't have a classification yet"; [OM-11:1652] "Evidence is the recording of our research, and Judgment is the vetting of it to show saliency"

---

## B. Rulings by question type

| Question type | Ruled answer | Standing | Supersedes / narrowed by | Carried by |
|---|---|---|---|---|
| Who sets a source's tier? | "od70 yes" [2026-11-17, PS:7741]: type and scope judged, tier computed | ANSWERED | supersedes DR-2026-08-19 §12.2 permanently-manual | glossary **tier**; `derive_tier` |
| Is SR/meta T2 or T3? | "t2>t3 this is enshrined" [2026-05-25, tier-system.md:4]; scoping/framework papers T3 (accepted defaults, 2026-07-21) | RULED | none | `tier-system.md` §§1, 9 |
| Grey repeating a code value? | "If T3-grey is the same value as T6, I think T3-grey is not T3 but T6" [2026-09-13]; "Yes, presume an echo" [2026-10-29, PS:4717] | RULED | none | glossary **regulatory stratum** |
| Old high-control study? | "...great for historical grounding" [2026-09-18, PS:3927]: T3 on currency | RULED | none | ledger |
| Government report tier? | "if government report is academically sound then it can be t3 I think" [2026-11-06, PS:4928] | ANSWERED (tentative "I think") | none | ledger |
| DPO restating a norm? | "T2" [2026-12-07, PS:9513] | ANSWERED | none | glossary **T2** |
| Code-only value: hide, error, or show? | "no, it's just weak" [2026-07-21]; "Yes, keep the ○ band and flag" [2026-10-30, PS:4873]; "5 that's tier 4/5/6, so just a weaker grade figure" [2026-12-14, PS:9776]; "You do not need to find evidence for why 1:12 was the code floor--just accept the 1:12 as a baseline." [2026-10-29] | RULED | marker narrowed by the 2026-11-14 table: T4-only ◐, T5/T6 ○ | `tier-system.md` §§5, 8 |
| Code value a study confirms? | upgraded [2026-09-13, OM-09:1053]; a rig setting is not confirming; absence at a tested value confirms ("Reading A...", 2026-10-21, PS:4521; OR-22, PS:4723); marker "The study's own band" [2026-11-13, PS:6184]; one clause does not confirm a code ("no", PS:4475) | RULED | PS:4473 "no" superseded by PS:4521 | `tier-system.md` §5 |
| Derived figure's marker? | weighted average, "yeah round down" [2026-09-13] | RULED | supersedes weakest-link design | `tier-system.md` §5. OPEN: how ⚠ enters a derived figure (§5 "Not yet ruled") |
| Several sources, different markers? | "od59 yes" [2026-11-14]: shown value carries its own source's marker | ANSWERED | OD-92 (several sources state the same value) REFERRED | see C |
| What is thin? | A2 quotes; 2026-12-14 iff-rule for an unnamed group | RULED | 2026-11-14 working view narrowed for unnamed groups | glossary **thin**. OPEN: PROXY grade, provisional, single clinician unvetted (§5) |
| Unretrievable source? | ⚠ [2026-11-14]; anchors only with academic route [2026-10-29, PS:4725], registry citation for T4-T6 [PS:6187] | RULED | 2026-10-21 "empty circle" replaced by ⚠ | `tier-system.md` §5. OPEN: OD-99, OD-100 |
| Unverifiable value or row: delete? | 2026-03-18 delete after two failed searches (speaker unestablished, PS:74); 2026-05-22 *(reported)* retire; 2026-11-14 "let's return to keeping them but they get a triangle warning" | later wins (rule 0) for sources that exist but were not retrieved; fabricated rows differ [reading, unratified] | 2026-11-14 narrows the deletion rules | glossary **unverified** |
| Verification vocabulary? | A6: one standing, closure reason, attempt count; no suffixes | RULED (D-0157) | reported "so long as it is flagged for a return" (DR-08-04:292) sits beside "PARTIAL no longer exists" (:163); the retirement governs | glossary **verified** |
| Store retrieved files? | log URL and locator [2026-11-06]; private full copies "8 yes", "My own computer if need be." [2026-12-14] | ANSWERED | 2026-12-14 narrows 2026-11-06 (fifth) | `CLAUDE.md` §5(c) |
| Is a Co-1 tier warranted? | D-0178 [2026-08-31]; "yes, on retrieved proof of authorship" [OD-51, 2026-11-14] | RULED | `published_corpus` not a warrant | glossary **Co-1**, **co-production** |
| Co-1 vs T1/T2 disagreement? | "Co-1 and T1 are same value"; "Yes, both (1) and (2)" [2026-11-13]; T1 over T2: OR-6 "...note in discussion of the item that it has been disputed by the T2 source." [2026-10-29] | ANSWERED | OR-6 narrowed by OD-66(d) closure (recorder's) | glossary **divergent** |
| May a Co-1 figure set a number? | OR-5 [2026-10-29, PS:4622] | RULED | soundness test partly answered (OR-5b) | methodology-evidence-hierarchy-mapping.md:153 |
| Must lived-experience review gate completeness? | no: "We don't have access to lived experience…" [2026-07-21] | RULED | D-03 "Operational Reviewer" superseded | functional-taxonomy.md:421 |
| Convergence tolerance? | 5% [OM-11:454] → "let's drop it down to 2% and apply everywhere" [OM-11:841] → "just ignore the 2% and convergence because it doesn't matter enough" [glossary:539] | the 2% as working tolerance is the recorder's [ASSUMPTION] | sixteenth set closes it as not his to decide | glossary **convergent** |
| Does convergence raise a marker? | no: A5 | RULED | supersedes evidence-methodology.md:245 | glossary **confidence** |
| Insufficient finding? | "finding supplies no VALUE, but is real evidence." [2026-09-13, PS:3227] | ANSWERED | none | glossary **insufficient** |
| Evidence refused for lacking a domain? | no [2026-11-28, OM-11:1637, :1646] | RULED | none | glossary **evidence** (admission still OPEN, item 17) |

---

## C. Test set

| OD | Settled by the C2 record? |
|---|---|
| OD-143 | Not C2 (C4). |
| OD-144 | **In part.** The circle half: "Solid circles only for high tier evidence provided." [2026-12-14, OM-12:1123], so ● with no figure is excluded [reading, unratified: "provided" = a recorded figure]; also "pending isn't good enough for us" [2026-08-02]. Direction must be "recorded from an admitted source and not hand-set" [2026-10-30, pipeline-contract.yaml:93]. Gap versus graded range: **OPEN** in C2 (C3/C5 may hold it; "oh God we need to include ranges" bears on it, [reading, unratified]). |
| OD-145 | **First half yes**, from the owner's 2026-12-14 blockquote at PS:9954 ("a foreign language can decide an answer before English exists") with `CLAUDE.md` item 2 unchanged. Unreviewed machine translation shown labelled: **OPEN** in C2; hand to C4. |
| OD-146 | **Test settled:** "Co-researchers as per academia." [2026-12-14]; D-0178 [2026-08-31]; "yes, on retrieved proof of authorship" [2026-11-14]; a tier with no recorded derivation is an assertion [~2026-08-20, provenance-walk.md:72, reported]; `CLAUDE.md` item 3. **REF-01084 is an application, not an owner question.** Its live row (read-only, 2026-12-14) is a DPO brochure stored `source_type = grey`, whose `co1_provenance` records cooperation with users but says the bytes do not state the authors are blind. Three rulings bear: does that name co-production on retrieved proof (D-0178, OD-51); is it a norm restatement, hence T2 (2026-12-07); does `source_type = grey` make it ⚠ (glossary **grey**: OWNER DECISION NEEDED, item 15). [GAP] |
| OD-147 | Answered 2026-12-14 (C3); C2 support: OM-11:444, OR-6. |
| OD-148 | **OPEN.** Glossary **independent** is OWNER DECISION NEEDED (item 18). Nearest rulings: the grey echo is not an independent root (2026-09-13; "Yes, presume an echo"); convergence grades nothing and defines only most common practice (2026-11-14), so same-team papers can at most affect the mode [reading, unratified]. |
| OD-149 | **OPEN.** No C2 entry addresses reviewer-translator separation; his 2026-10-22 question whether models or effort levels change what is recorded [OM-10:1344] is a question, not a ruling. Hand to C4/C6. |
| OD-150 | Not C2 (C4). The ranking in "I don't trust most architects..." [2026-07-20] orders evidence weight, not search order. |
| OD-151, OD-152, OD-155 | Not C2. |
| OD-153 | **Largely settled.** Show it, weak: "no, it's just weak"; "Yes, keep the ○ band and flag"; "5 that's tier 4/5/6, so just a weaker grade figure"; marker "T4 only half circle", "empty for 5/6". Hidden-until-two-agree is excluded by "convergence is not evidence of best practice but most common practice" [reading, unratified]. Provisional or stated: **OPEN** (OD-96 REFERRED; OD-10 "provisional = thin evidence" bears). |
| OD-154 | **Mostly settled** as not dissent: divergence is "between two sets of converged values" [OM-11:444]; "if values are drifting apart, then they aren't converging" [OM-11:847]; causes include "residential vs non-residential" [PS:6664]. Display is C3/C5. |
| OD-156 | **In part.** An outdated edition does not decide ("DIN 2010 is outdated...", 2026-05-25); an old study keeps historical grounding at T3 (2026-09-18). Whether stale claims hold the page back: **OPEN** in C2. |
| OD-92 | **OPEN.** "od59 yes" speaks to one showcased value's source; "the grading is just the evidence tier for sources" [2026-12-14] restates OD-59 and does not choose strongest or weakest among several stating sources. "tier 1 item convergence is more significant than tier 4 item convergence" leans to option (a) [reading, unratified]. |
| OD-99 | **Q1 leans settled:** "must be verified" [2026-10-21, PS:4474; the question was whether an unverified source caps the marker] and "are not verified properly" (D-0157) treat any non-VERIFIED source as not earning its band, which favours ⚠ [reading, unratified]. But his words tie "unverified" to retrieval (PS:4540), so it stays REFERRED. Q2 is mechanism, not his. |
| OD-100 | **OPEN.** OR-23's "only" [2026-10-29] bars anchoring without a route; the later "let's return to keeping them" [2026-11-14] may concern the page, not governing; the record does not say which. |

---

## D. What keeps going wrong

1. **Not reading the source; trusting metadata, memory or a claimed check.** 2026-05-09 (A3); a "double-check" claim challenged [~2026-05-13, reported]; "you should be reading your sources btw." [2026-07-26, after four sources admitted on Crossref metadata]; "Owner asked for a re-derivation. It broke two claims" [2026-08-15, commit:5707, reported]; **Standing:** retrieve and read before writing any figure, tier or scope; re-derive before claiming.
2. **Topic mistaken for claim; confidence inflated.** Spot-checks of gap closures found most adjusted [~2026-05, reported]; GAP-097 and GAP-260 lowered [2026-05-09, reported]. **Standing:** a real citation on the topic is not support for the specific value.
3. **Consensus, convergence or an outdated code read as best practice.** 2026-05-10, 2026-05-25, 2026-10-30 (A5); "convergence just means values coming together. why wouldn't that make sense for evidence methodology intuitively" and "what do you think the point of collecting data is?" [2026-11-14, OM-11:433, :847]. **Standing:** convergence yields the mode; use the current edition.
4. **Coined graded vocabulary** [2026-08-04, A6]; he read "-1" as the opposite of its documented meaning (DR-08-04:80). **Standing:** one standing word; a correction is history.
5. **Mislabelling evidence.** "check all of our grey literature to confirm if it actually grey or if it is just foreign" [2026-07-20]; "non academic doesn't follow the same process for metadata" [2026-05-21]; "evidence outside the library" [2026-10-29, A6]. **Standing:** language is not greyness; grey has its own verification route; anything relied on is recorded and cited.
6. **Co-1 premise errors.** A collaborator structure that did not exist [2026-04-26, reported]; `published_corpus` accepted as warrant until re-put [2026-08-31, reported]. **Standing:** name the co-production from retrieved proof, or the tier is pending.
7. **Marker misreadings.** Assistant claimed no band for derived values; "The owner states the scheme carries a triangle" [2026-08-11, commit:4285, reported]; ⚠ placed beside the circle, corrected "no, triangle instead" [2026-11-14]. **Standing:** one glyph, from §5.
8. **Over-reading defects or refusing on paperwork.** "1800 mm is a perfectly plausible corridor width." [2026-08-11, reported]: the defect is a value detached from its licensing words; "oh fuck off with the "no electronic copy"" [2026-11-06]; evidence refused for lacking a classification [2026-11-28].

---

## E. Hand-offs

- **C3 (determination):** best-practice definition [PS:20; spec-page-requirements.md:35]; OD-58 harm test [PS:7306, :8791]; OR-6/OR-6c; insufficient and absent findings; dose-response proxy [2026-09-16]; U1 [TERM-RESOLUTION-PLAN.md:17]; OD-137. C2's markers depend on C3's determination rulings.
- **C4 (language, research):** 403s non-English [2026-05-19]; grey-versus-foreign [2026-07-20]; OD-145 second half, OD-149, OD-150; DOI leads are research [OM-09:42]; code baselines need no research hunt [2026-10-29].
- **C5 (database, render):** DIR-25 marker note per volume; vetting surface [2026-08-13]; "values you are taking from sources" [2026-05-28]; ranges and bound words [PS:6668-6673]; optional connection column [PS:9919].
- **C6 (process):** spot-checks of closures [2026-05-09, reported]; antagonist runs [~2026-10-12, reported]; table review before Batch 13 [2026-09-18]; corpus floors cleared [2026-10-01]; circulation rows redone [2026-09-13]; manifest [2026-12-04].
- **Not the owner's words:** DIR-25/26/27; `_archive` "Author directive" lines; T-03, T-04, D-03; D-A/D-D/D-E; G1-G7 and H2 package text; DR-2026-07-21 tier rulings 1-4; OD-57/OD-59 default texts (his words are "od57 yes", "od59 yes"); the ~2026-07-12 weighting question (recorder's statement); 2026-09-12 scope selections. Commit quotes headed "Owner, verbatim" are his.
- **Dated tensions:** DIR-26 and the 2026-03-20 residential "Tier 2" use design-mode tier (glossary **tier**, item 6).

[GAP] Suspected missed: the owner's own reaction to the 2026-08-19 fabricated co-authors (`CLAUDE.md` §5(c)) is not in the cluster; the full OD-51 ledger answer is reached only through an audit note; the 2026-10-21 question texts behind "must be verified" and "no" are paraphrased by the recorder.
