# Governance audit, reader B: doctrine, mission and the decision process

Reader notes for the Opus auditor. Read 2026-12-02 against HEAD of the working tree. Every file in
the group was read in full. These notes record what was found; they repair nothing.

**How the figures here were measured.** Every count below is given with the command that
reproduces it (rule 7a). Re-run the command; do not trust the figure. The database was opened
read-only: `sqlite3.connect('file:data/guidebook.db?mode=ro', uri=True)`. Abbreviations used:
`PS:n` means `references/project-standards.md` line n (find a line again by its quoted text,
because the ledger is append-only and line numbers do drift).

**Two code readers cover the whole group. Read these first.**

- `scripts/doctrine_recheck.py` (registered BLOCKING as `doctrine_recheck`, `--cross-ref`,
  `governance/check-registry.yaml:642`) builds its inventory from every `governance/*.md` whose
  first 1000 characters match the regex `\*\*Status:\*\*\s*CANONICAL` (`scripts/doctrine_recheck.py:65`).
  For each document in that inventory it parses a `**Doctrinal basis:**` paragraph and extracts
  `governance/X.md` references from it (`:117-127`). **The following text must survive for the
  check to keep its present subject:** the literal header form `**Status:** CANONICAL` and the
  `**Doctrinal basis:**` paragraph. In this group, six files match the header (mission-and-epistemics,
  audience-priority, pre-stage-a-decisions, adversarial-use-framework, doctrine-recheck,
  decision-protocol). Grounds, held-tensions and mission-PROVISIONAL do not, because they write
  `**Status: RATIFIED` or `**Status:** PROVISIONAL`.
  **This blocking gate cannot go red on its own subject.** Every pass-2.3 finding is created at
  severity WARNING (`:134`), and the script exits 1 only when it finds an ERROR (`:303`). ERRORs come
  only from pass 2.4 (`:176`, `:199`), and `--cross-ref` skips pass 2.4. Today it emits WARNINGs
  for 5 unresolved references and still exits 0. Reproduce the inventory without running the check:
  ```
  python3 - <<'PY'
  import glob,re,os
  d=[p for p in sorted(glob.glob('governance/*.md')) if re.search(r"\*\*Status:\*\*\s*CANONICAL",open(p).read(1000))]
  n={os.path.basename(x) for x in d}
  for p in d:
      m=re.search(r"\*\*Doctrinal basis:\*\*(.+?)(?:\n\n|\n---|$)",open(p).read(8000),re.DOTALL)
      if m: print(p,[r for r in re.findall(r"governance/([\w\-]+\.md)",m.group(1)) if r not in n])
  PY
  ```
  Two documents outside this group cite files in it from their `**Doctrinal basis:**` lines.
  `governance/legal-regulatory.md:5` names mission-and-epistemics and adversarial-use-framework.
  `governance/evidence-architecture.md:5` names mission-and-epistemics and audience-priority.
  If any of those three files is moved, renamed, or loses its CANONICAL header, the check prints
  new WARNINGs. It still stays green.
- `scripts/audit/adherence_log_audit.py:77` holds `DOCTRINE_PATH = "governance/mission-and-epistemics.md"`.
  No code reads that constant: `grep -n "DOCTRINE_PATH\b" scripts/audit/adherence_log_audit.py`
  shows only its definition. CHECK 7 reads `governance/doctrine-deltas.json` instead. Under rule 8
  the constant is unread, a dead field.

---

## 1. governance/mission-and-epistemics.md (208 lines)

**(1) What it is.** It is doctrine: the project's mission, its seven doctrinal commitments, its
epistemic commitments, its methodological boundaries, its operational reality, and the eight-question
"Test" that later decisions are measured against. CLAUDE.md §9 names it as the home of doctrine.

**(2) Readers.**
- Code:
  - `scripts/generate/context_map.py:209,217` reads the file's git blob sha by path, and
    `governance/context-map.yaml:101` records it.
  - `scripts/run_checks.py:783` uses the path as a selftest C4 case, expecting the class `governance`.
    A rename leaves that case green, because the case does not read the file.
  - `scripts/audit/adherence_log_audit.py:39,77` names the path only in a docstring and in a dead constant.
  - `governance/doctrine-deltas.json:3` (`doctrine_path`) is the manifest CHECK 7 reads.
  - The doctrine_recheck inventory parses the header (see above).
- Prose, live:
  - CLAUDE.md §9 table.
  - `governance/audience-priority.md` (lines 6, 12, 16, 114, 159, 169, 182, 200).
  - `governance/co1-operational.md` (lines 35, 64, 80, 147, 463, 467).
  - `governance/evidence-architecture.md:5,19,22,23`.
  - `governance/legal-regulatory.md:5`, which cites "L137–143", a line-number pointer.
  - `governance/held-tensions.md` throughout.
  - `architecture/storage-derivation.md:3`.
  - The ledger, by line number: `PS:8776` cites "lines 50 and 91", and
    `workplan/pipeline-state-graph/RULINGS.md:119` cites `:76` and `:53`.
  - `git grep -l -F mission-and-epistemics -- decisions | wc -l` finds 19 DRs and
    `-- attestations` finds 18. These are frozen records.
  - The state-graph atoms quote the file verbatim, and `verify_atoms.py` checks those quotes
    verbatim: `git grep -l -F mission-and-epistemics -- workplan/pipeline-state-graph/atoms`.
- **What breaks.**
  - Moving the file breaks context_map (it calls `git rev-parse HEAD:<path>`), doctrine-deltas,
    CLAUDE.md §9 and about 20 prose pointers.
  - Editing the text breaks the line-number citations (`PS:8776`, legal-regulatory L137–143,
    RULINGS :53/:76) and any atom quote that no longer matches, which turns `verify_atoms.py` red.
  - Editing the text also leaves the doctrine-deltas manifest stale (see 5).

**(3) Stated status vs actual status.** The header (`:2`) says "CANONICAL — locked at iter 4 cross-test pass (2026-04-26 05:29)".
In fact the file is still the doctrine home, but owner rulings it does not yet carry have overtaken
four parts of it:
- Commitment 2 and Test 3 (the sense of "best").
- The citation-discipline marker line.
- The ledger "Core Doctrine" block, which is a second home of the same commitments (see 7).
- GAP-276, still OPEN: "Governance prose still uses the old sense of best, most common and minimum in
  governance/mission-and-epistemics.md; carried by T-120". Reproduce with
  `select gap_id,status,description from gaps where gap_id='GAP-276'`.
- The ledger names this file as the home of U5 ("show, do not rule") and U8 ("transparency"): "Home:
  `governance/mission-and-epistemics.md`, commitment 2 and the posture section" (`PS:7874`, `PS:7877`).
  The file has no posture section, and neither ruling's words appear in it.
- T-120 (`workplan/2026-11-12-bidirectional-pipeline/tasks/T-120-doctrine-amendments-and-deletions.md` §4
  item 2) lists the amendments this file is owed. It is marked "NOT FOR SONNET: Opus-class" and has not been executed.

**(4) Outdated or superseded passages.**
- `:42` "### 2. Best practice is graded by the evidence hierarchy — code consensus anchors it only at the weak band",
  and `:46` "a best-practice claim derived solely from code consensus … is a weak-band (○) best-practice claim".
  - The Unification of 2026-11-14 (`PS:7864ff`) supersedes both as to which value is best and as to the marker.
  - U1 (`PS:7870`): "my definition of best practice IS the same as ideal IS the same as most
    accommodating"; best is selected by accommodation, not by tier.
  - U2: "convergence is not evidence of best practice but most common practice".
  - U6: "if the only values are from code then code determines the ideal/best".
  - U7 markers: a T4-only basis takes ◐, not ○ (`governance/tier-system.md:68,75`).
  - So "code consensus … weak (○)" is now false for T4.
- `:136` "● (confirmed), ◐ (policy/standards only) or ○ (grey, thin, or unverified because the source could not be retrieved)".
  - This contradicts the marker table of 2026-11-14 (`governance/tier-system.md:63-72`; CLAUDE.md §6):
    ● T1, T2, Co-1, Co-2; ◐ T3, T4; ○ T5, T6; ⚠ for grey, unverified or thin, used instead of a circle.
  - The file has no ⚠.
  - The old gloss of ○ is exactly what T-120 item 2a replaces.
- `:177` Test 3 "treating code consensus as the weak (○) band, flagged". Superseded by U2, U6 and U7, as above.
- `:149` "the guidebook specifies the evidence-based value and notes the code value as the regulatory minimum".
  - U5 (`PS:7874`) says "we gather and show … we are showing data, not determining".
  - U3 says "minimum is code stratum unless there is no code data".
  - T-120 rewords this line as "shows the most accommodating identified value with its citation".
- `:132` "The synthesis specifies which dimension governs the best-practice claim". T-120 item 2 says it
  should point to U1's selection rule.
- `:44` "Tier 3 … supporting evidence, rarely the sole basis". This is in tension with `tier-system.md` §8
  ("Every tier can anchor a best-practice claim; the strength … is weighted") and with U1 ("No study is
  needed for a value to be named", `PS:4853`).
- `:93` gives Co-2 as "parallel to Tier 2". The owner said on 2026-11-26: "Co-2 is co-primary with tier 2."
  (`PS:8654`). The sweep that would apply this (item C1) was "not approved by these words and is not
  done" (`PS:8667`). This is a wording difference to record, not yet an edit to make.
- Pointers into the superseded A/B workplan that no longer guide work:
  - `:72` "B3 specifies the navigation mode".
  - `:126` "Empirical testing is staged in B6 pilot validation".
  - `:151` "an A11 decision".
  - `:165` "A5 … produces a design specification".
  - `:197` "Deferred to iter 5".
  - `:208` "A3 begins after A1-A2 closes".
  - The current instrument is DR-2026-08-19 (CLAUDE.md §9). The roadmap these phases come from lives
    under `workplan/_superseded/`.
- `:40` "Population codes are organizing scaffolding". `population_code` was retired in favour of three
  lens columns (CLAUDE.md §6; owner 2026-08-28). The stance survives, but the term names a retired column.
- `:111` "Each cell (a parameter under at least one lens…)" is current, but see (7) for its duplication.
- `:201-208` §"What this file does not do" is mostly iteration narrative ("Citations committed", "Iter 5 …").

**(5) Hand-typed volatile facts.**
- `:2,4,192,195` "iter 4 cross-test pass 2026-04-26 05:29" is historical. It is harmless but is narrative.
- `governance/doctrine-deltas.json` `current` = `0f2f525` (2026-07-21). HEAD's blob is different
  (`git rev-parse HEAD:governance/mission-and-epistemics.md | cut -c1-7`, which gives `2518e1b` today).
  Three later commits touch the file (`git log --format='%h %ad' --date=short -- governance/mission-and-epistemics.md`
  gives 498057c and f23947e on 2026-10-21, and 183a6d6 on 2026-11-26), and none appended a state.
  498057c changed the marker line, which is material to the scope "best-practice" in
  `material.path_contains`. CHECK 7 therefore cannot see that doctrine change. This is false now.

**(6) Contradictions.**
- With mission-PROVISIONAL (see §2): the ladder, the Design Mode names, and Test 6.
- With the ledger Core Doctrine block:
  - `PS:14` "Person Mode = … (OT assessment resolves position within the Population-Mode range)"
    contradicts commitment 4 (`:62`): "that population neither bounds nor defines the person".
    The commitment follows DR-2026-07-13-person-mode-functional-capacity-not-population-range.
    The ledger RULE was never amended.
  - `PS:26` (the marker RULE: "● = … T3-clinical … ◐ = … T4, T5 … ○ … T6") contradicts the
    2026-11-14 table. Both are stale relative to tier-system §5.
- With grounds.md: the ● ◐ ○ glosses (see §3).
- With audience-priority: `:24-28` summarizes audiences, while `:30` says "it does not duplicate them".
  It does duplicate them (see 7).

**(7) Duplication (rule 5).**
- The tier ladder table (`:88-97`) is also in `governance/tier-system.md` §1, in the ledger RULE at `PS:17`,
  and in mission-PROVISIONAL (old). Its home is tier-system §1, which `PS:17` already names.
- The evidence-state machine table (`:113-118`) is also in `pre-stage-a-decisions.md:79-84` and is the
  `specifications.state` CHECK. Derive it with
  `select sql from sqlite_master where name='specifications'`, which shows
  `CHECK (state IN ('stated','provisional','pending','not_applicable')`.
- Commitments 1, 4, 5 and 7 and §Methodological boundaries are also in the ledger "Core Doctrine (locked)"
  (`PS:8-55`).
  - Commitment 5 (`:66-68`) and `PS:23` are near-verbatim: "Universal design is co-extensive with code compliance — the floor, not an aspiration".
  - §Operational reality (`:157-167`) restates `pre-stage-a-decisions.md` D-03 (`:113-135`) and
    mission-PROVISIONAL §3 (`:70-86`) almost word for word. That makes three homes.
- The audience summary (`:24-28`) is also in audience-priority, and in `governance/evidence-architecture.md:163`.

**(8) Proposed disposition. KEEP BUT TRIM AND AMEND. Owner sign-off required** (mission, CRPD posture,
evidence-tier definitions: CLAUDE.md §8).
- Point the ladder to tier-system §1 and the state machine to its one home. Point the audience summary to audience-priority.
- Apply T-120's amendments: U1, U2, U3, U5, U6, U7 and U8, the markers including ⚠, and Test 3.
- Remove the iteration narrative and the dead phase pointers.
- In the same change, append a doctrine-deltas state.
- Re-quote the atoms, and fix the line-number pointers at `PS:8776`, legal-regulatory `:5` and
  RULINGS `:119`. The ledger lines are append-only and cannot be edited, so record the drift instead.
- Keep the filename. Moving it costs context_map, doctrine-deltas, CLAUDE.md §9 and about 20 prose
  pointers, and buys nothing.

---

## 2. governance/mission-PROVISIONAL.md (177 lines)

**(1) What it is.** A superseded draft of the mission, labelled version "0.6.PROVISIONAL.20260426.r1". By type it
is a proposal that has been overtaken.

**(2) Readers.**
- No code reads it: `git grep -n -F mission-PROVISIONAL -- scripts schemas .github .claude skills tests` is empty.
- Prose readers:
  - `governance/audience-priority.md:16,24,170`, where line 170 still says "operative until iter 4 lock".
  - `governance/workplan-adoption.md:77,95,109,118,149,154`.
  - `governance/migration-survival.md:124`, which says "SUPERSEDED … Retain as audit trail".
  - `governance/pre-stage-a-decisions.md:139`.
  - `governance/retired-vocabulary.yaml:848`, an explanatory mention only, which the audit script does not match.
  - `governance/mission-and-epistemics.md:2,5,193,203`.
  - `PS:7956` lists it among frozen corpora superseded in prose.
  - `git grep -l -F mission-PROVISIONAL -- workplan | wc -l` finds 10 workplan files.
- What breaks if it moves: prose pointers only.

**(3) Status.** Stated: `:2` "PROVISIONAL". Actual: SUPERSEDED by mission-and-epistemics (that file `:2`).
**The file itself never says so.** It carries no SUPERSEDED banner and no back-pointer:
`grep -n -i superseded governance/mission-PROVISIONAL.md` finds only `:162`'s note about its own prior
revision. A reader who opens it sees "PROVISIONAL" and the full old doctrine.

**(4) Superseded passages.** All of the doctrine is superseded. The worst items:
- `:49` "Tier 3 systematic reviews establish best practice" and the ladder at `:55-62` (Tier 2 = NGO/DPO,
  Tier 3 = SR). The tier reorder ("t2>t3 this is enshrined", `PS:17`, 2026-05-25) supersedes this.
- `:49` "A best-practice claim derived solely from code consensus is in error." Superseded by Option A
  (2026-07-21), and then by U6 (2026-11-14).
- `:101-107` names the Design Modes "Universal Mode / Tier 1 / Tier 2", and `:105` says
  "OT assessment resolves position within Tier 1 range". Both are superseded by the Mode names and by
  DR-2026-07-13 (Person Mode is not bounded by the population range).
- `:92` "`stated` — best practice derived from ≥Tier 3 OR Co-1 OR Co-2". Superseded by the
  tier3-stated-threshold DR (2026-07-13), by tier-system §8, and by Option A.
- `:94` "cross-link to `gap_register.md`". That file is now `_archived/gap_register.md`; the gaps are a DB table.
- `:148` Test 6 "Does it teach professional judgment rather than substitute for it?" Core Doctrine
  `PS:54` (2026-04-26 19:25) contradicts it: "It does not teach professional judgment … supersedes any
  language elsewhere that implies institutional authority". mission-and-epistemics `:180` fixed this; this file did not.

**(5) Volatile facts.** `:167` "Adoption decision pending in Stage 0.9 (workplan adoption — committed `0d72b35b`)" is stale.

**(6) Contradictions.** With mission-and-epistemics on every item in (4), and with Core Doctrine `PS:54` on Test 6.

**(7) Duplication.**
- Operational reality (`:70-86`) is also in mission-and-epistemics §Operational reality and pre-stage-a D-03.
- Methodological boundaries (`:123-135`) are also in mission-and-epistemics `:143-153`.

**(8) Proposed disposition. ARCHIVE to `_archived/governance/`, or DELETE** and rely on git history.
- It is superseded doctrine text, not live doctrine. Removing it changes no commitment.
- Because it is doctrine-class content, ask the owner which of the two (CLAUDE.md §8).
- If archived, fix the prose pointers in audience-priority, workplan-adoption and migration-survival in the same change.

---

## 3. governance/grounds.md (184 lines)

**(1) What it is.** The plain-language public render source for the website's "Grounds" section ("How This
Project Thinks"). It is the public companion of held-tensions. Type: render source and public doctrine.

**(2) Readers.**
- No code reads it: the reader grep over scripts, schemas, .github, .claude, skills and tests is empty.
- Prose readers:
  - `governance/held-tensions.md:6,42,423`.
  - `decisions/DR-2026-07-21-held-tensions-register.md` and `decisions/RATIFICATION-RECORD-2026-07-21.md:20,108`.
  - `PS:4562`.
  - 4 workplan files.
- What breaks: prose pointers only. It is not in the doctrine_recheck inventory, because its header is `**Status: RATIFIED`.

**(3) Status.** Stated: `:3` "RATIFIED — owner directive 'Ratify all', 2026-07-21. OPERATIVE (doctrine); renders at Phase E."
The ratification is real (`decisions/RATIFICATION-RECORD-2026-07-21.md:108`). Later rulings have overtaken parts of it.

**(4) Outdated or superseded passages.**
- `:57-66`, the strength marks:
  - "● full strength — … high-quality research, or documented lived experience";
  - "◐ partial — supported, with real gaps";
  - "○ weak — … values that many building codes agree on".
  - These are superseded by the 2026-11-14 table (`tier-system.md:63-72`). ◐ is now T3 and T4 by tier,
    not "with real gaps". ○ is T5 and T6. ⚠ is a fourth state for grey, unverified or thin, and is absent here.
  - U2 also reframes codes agreeing as "most common practice", not "weak best".
- `:176` "a per-page footer question drawn from the eight standing questions" and `:180` "the eight
  standing questions seed the questions-led entry". The file's own `:103-150` lists **nine** tensions,
  each with a question. These lines were not updated when T9 was added. False now.
- `:173` "practice/possible/delta values (PMP-fed)". The PMP machinery's table `spec_value_probes` was
  dropped by `scripts/migrations/107_drop_item_layer_cluster.sql:40`. False now.
- `:181` "instantiated per item and situation". The item layer was deleted (migration
  `drop_item_layer_cluster`). `situations` was dropped by `scripts/migrations/109_drop_axes.sql:47`.
- `:5` "Phase E renders `governance/*.md`" and `:168` "renders from this file at Phase E". Phase E belongs to
  the superseded roadmap. The owner's render rulings say "the entire pipeline is dynamic rendering on
  site" and "do not rely on artifacts for rendering the site" (`PS:1657-1658`), and render surfaces are read
  from the database (CLAUDE.md §3, 2026-08-27). Whether a committed governance page may serve as a render
  source under those rulings is **[UNVERIFIED]**; no ruling found addresses it.
- `:178` "renders from `weighting_profile` rows; carer is a distinct role". `weighting_profile` holds no
  carer row: `select * from weighting_profile` shows roles designer, disabled_person, policymaker and ot only.
- Present-tense claims about features that do not exist, in a public text:
  - `:50` "every page shows its evidence";
  - `:53` "Corrections are logged, versioned, and visible";
  - `:126` "This site shows the same record differently per chair".
  - The project is pre-launch, and the first page is a DRAFT ("nothing is called published", `PS:8930` OD-104).
  - **[UNVERIFIED]** whether any correction-logging mechanism exists. None was found in this reading.

**(5) Hand-typed volatile facts.**
- `:38-41` "Most of our research so far was found and read in English, with partial coverage in German,
  Japanese, French, Chinese, Korean, and several other languages, and almost none yet in Arabic, Hindi,
  Bengali, or Swahili."
  - Measure it with `select upper(language),count(*) from search_executions group by 1 order by 2 desc`.
    On 2026-12-02 that gives EN 126, SV 16, NL 16, ES 13, FR 10, KO 7, PT 6, JA 5, NO 3, DE 2, ZH 1,
    IT 1, HR 1, FI 1, and AR, HI, BN and SW absent. Re-run; do not trust these figures.
  - German, which the sentence names, is among the thinnest. Swedish, Dutch and Spanish, which it does
    not name, are among the thickest.
  - This is a hand-typed list that has drifted. Its shape is correct, its particulars are false now.
- `:105` "We keep nine of them" is structural. It is correct today.

**(6) Contradictions.**
- Within the file:
  - The five "chairs" (`:124`: "A disabled person, an advocate, a policymaker, a designer, and a therapist")
    are not the five reading views (`:154-155`: "a designer, a disabled person or advocate, a therapist,
    a policymaker, a carer"). The first set has advocate and no carer. The second merges advocate and adds carer.
  - "eight" against nine, as above.
- With audience-priority:
  - The owner's own words (2026-10-30) are "There is an audience lens (the four audiences)" (`PS:4841`).
  - audience-priority has four audiences, with carers only "by extension" (`audience-priority.md:57`).
  - Grounds `:154` adds carer as a fifth view.
- With held-tensions: the standing questions are worded differently in the two files (see 7).
- With mission-and-epistemics: the marker glosses (both stale, in different ways).

**(7) Duplication (rule 5).**
- `:109-146` restates T1–T9 and their standing questions from `held-tensions.md` §2, **and the wording
  has diverged**:
  - T1: grounds `:111` "would this claim survive translation — does it hold at the level of the body,
    the building type, or only one culture?" against held-tensions `:107` "Which layer is this claim
    made at — body, building tradition, or culture — and would it survive translation?"
  - T4: "what would I miss without it?" (`:122`) against "what would I fail to see without it?" (`:206`).
  - T5: "what does it hide from me?" (`:127`) against "what does this chair make me unable to see?" (`:238`).
  - T9: "whose real life does this general rule get wrong — and can they overrule it?" (`:145`) against
    "Whose specific life is this general claim false of — and does the design let them override it?" (`:366`).
  - held-tensions §4 item 4 names these questions as "the questions-led entry surface's seed content",
    which makes this a data set with two divergent homes.
  - A plain-language rendering may legitimately differ from the doctrinal text. The point is that no
    single home is declared to be the seed.
- `:24-48` restates mission §Operational reality and §Methodological boundaries in plain language.
  That is acceptable for a public page, but it is a third copy of the CRPD 4.3 calibration.

**(8) Proposed disposition. KEEP BUT AMEND. Owner sign-off required**: it is the public statement of
doctrine and CRPD posture.
- Fix the markers (including ⚠), "eight" to nine, the chairs and views, and the PMP and item/situation lines.
- Replace the language sentence with a derived statement, or one stamped with a date.
- Move present-tense feature claims to the future tense or delete them.
- Declare which file holds the seed questions. Options: held-tensions holds them and grounds renders
  them; or a table holds them and both point to it.
- Moving §R's render armature into the render contract is optional.

---

## 4. governance/held-tensions.md (426 lines)

**(1) What it is.** Doctrine: a register of nine foundational tensions held deliberately, with a stance, a
cost, an instrument and a standing question for each, plus governance bindings (§4).

**(2) Readers.**
- No code reads it.
- Prose readers:
  - `governance/functional-taxonomy.md:21,61,222`, which says its own bindings are governed by this register.
  - `governance/grounds.md:7`.
  - `decisions/DR-2026-07-21-held-tensions-register.md`, `RATIFICATION-RECORD-2026-07-21.md:14,107`, and 2 other DRs.
  - 2 attestations.
  - `PS:4892`.
  - 15 workplan files.
  - The state-graph atoms (`atoms-ent.jsonl`).
- It is not in the doctrine_recheck inventory (`**Status: RATIFIED`).

**(3) Status.**
- Stated: `:3` "RATIFIED … OPERATIVE (doctrine)". This is true (`RATIFICATION-RECORD-2026-07-21.md:107`).
- **Its own headings and tables misstate it, and misstate what it cites:**
  - `:403` "## §4 Governance bindings (if ratified)". It is ratified.
  - `:22` cites the posture DR as "(PROPOSED)", and `:387` gives "Posture DR (thinking tool) | PROPOSED".
    The DR is RATIFIED (`decisions/DR-2026-07-21-product-posture-thinking-tool-not-authority.md:3`).
  - `:382` "`functional-taxonomy.md` + PR #52 | PROPOSED". functional-taxonomy says "RATIFIED … OPERATIVE"
    (`governance/functional-taxonomy.md:3`).
  - `:20` and `:380` give `population-taxonomy.md` as "CANONICAL". That file's header reads "SUPERSEDED
    (population code set)" (`governance/population-taxonomy.md:2`).
  - `:421-422` "PR #52 proposes, the owner ratifies". It was ratified.

**(4) Outdated or superseded passages.**
- **"Axes" as a layer name.** The 2026-08-24 owner ruling says "I don't want axis to be used" (`PS:810`), and
  `axes` was renamed and then dropped (`scripts/migrations/109_drop_axes.sql`). Yet:
  - `:121-122` "two content layers, functional axes and population identity";
  - `:130` "axis-entry must be proven equal";
  - `:136` "population entry ↔ axis entry";
  - `:333-345` T9, where "axes are dimensions along which specifications vary";
  - `:361` "population→axis pre-fill";
  - `:396-398` "armature §5's 20-axis candidate set vs PR #52's 17 axes … the respiratory-axis divergence".
  - The live lenses are identity, ICF and access need (CLAUDE.md §6). The medical lens was deleted on 2026-11-16 (`PS:7688`).
- **Dead machinery named as instruments.**
  - `:156-157` "the `situations` entity (PR #52 §5)", `:169` "Situations attach to items and profiles",
    `:345` and `:359`. `situations` was dropped by `109_drop_axes.sql:47`.
  - `:388` "PMP machinery (`spec_value_probes`, `pmp_*`) | OPERATIVE" and `:309-310` "`pmp_gap_signed`".
    `spec_value_probes` was dropped by `107_drop_item_layer_cluster.sql:40`, and no schema object names
    pmp: `select count(*) from sqlite_master where sql like '%pmp%'` gives 0. False now.
- **Item layer.**
  - `:278-279` "C-04 high LRV contrast for VIS vs C-05 low LRV differential for DEM" uses item codes, which
    CLAUDE.md §7 says to "Treat … as prior-version content".
  - `:312` "stated per item".
  - `:413` "instantiated per item and per situation".
- **Population codes and taxonomy.**
  - `:195` "naming `VES` or `LCOV`". `LCOV` is not in the live set: `select identity_code from base_taxonomy_identity`.
  - `:290-291` "population-taxonomy §3.5: 12 conflict domains, not 110 pairs" cites a SUPERSEDED file.
  - `:393-401` "Known divergences": (a) quotes "population-taxonomy.md (11 codes + sub-codes)", while the
    live table has 23 flat codes (`select count(*) from base_taxonomy_identity`). DR-2026-07-23 and `PS:578`
    say "Use the flat 23-code set". All of (a), (b) and (c) were resolved or overtaken by DR-2026-07-23 and the
    axes deletion. The register still presents them as open.
  - `:369-370` "population-taxonomy §3.4 (codes step aside at Tier 2)" uses the old "Tier 2" name for Person Mode.
- `:57` "Strength bands ● ◐ ○, weak-band code-consensus rule" omits ⚠, and the weak-band rule was re-cut by
  U6 and U7 (2026-11-14).
- `:307-308` "code consensus anchors only at the weak band". Superseded by U2, U6 and U7, as for mission.
- `:408-409` "A disclosure without bound, path, or question is a finding at doctrine-recheck". The doctrine
  recheck runs only the `--cross-ref` pass (see §8), so this binding has no executor.

**(5) Hand-typed volatile facts.**
- `:94` "search-language table: EN-heavy; AR/HI/BN/SW at zero". True today per the query in §3(5). It is volatile.
- `:291` "the empty `conflicts` table is the named backlog". True today (`select count(*) from conflicts` gives 0). It is volatile.
- `:101` (lang_jur_map) was already converted to "derive its size … never quote it". That is the correct shape.
- `:390-401` the 20/17-axes and 11-code figures are false now (see 4).

**(6) Contradictions.**
- With audience-priority: `:220-222` gives "five roles including **carer as a distinct role**". The owner
  says four audiences (`PS:4841`), and weighting_profile has no carer row. The T5 Poles (`:213-217`) name
  five chairs (witness, advocate, policy, designer, practitioner) that differ from the Stance's five roles,
  which include carer.
- With CLAUDE.md §6: T2's stance is a two-layer "functional axes vs population identity" model. The ruled
  lens is three columns (identity, ICF, access need).
- With grounds: the question wording (see §3(7)).

**(7) Duplication.**
- The §1 table (`:54-65`) and §3 table (`:376-391`) restate other files' statuses. Hand-copied statuses
  are what drifted (see 3).
- Standing questions: two homes (grounds).
- T6 and T7 restate mission #4 and #7 by quotation, which is acceptable as quotation.

**(8) Proposed disposition. KEEP BUT TRIM. Owner sign-off required** (doctrine).
- Delete or derive the §3 status column. A status table about other files is a curated list that drifts (rule 8).
- Rewrite the "axes", "situations", PMP and item-code instruments against the live lens model, or mark them retired.
- Close or delete the §3 "Known divergences", which are overtaken.
- Retitle §4 to drop "(if ratified)".
- Settle the carer question with the owner.
- Make held-tensions the one home of the standing questions.

---

## 5. governance/audience-priority.md (203 lines)

**(1) What it is.** Doctrine: the four audiences (primary: designers and disabled people; secondary:
occupational therapists and policymakers), the use-patterns within each audience, the rules for resolving
conflicts between them, and a content-production table. It is the target of mission Test item 8.

**(2) Readers.**
- No code reads it by path.
- Prose readers:
  - `governance/mission-and-epistemics.md:6,24,30,182`.
  - `governance/held-tensions.md:19,225,230,241,379`.
  - `governance/evidence-architecture.md:5,28,163,198`. Line 5 is a `**Doctrinal basis:**` line that
    doctrine_recheck parses.
  - `governance/co1-operational.md:186,463`.
  - `governance/armature_v4.md:126`.
  - `architecture/schema-spec.md:800`.
  - `PS:4856`.
  - 3 DRs, 1 attestation and 21 workplan files.
- What breaks: a move adds doctrine_recheck WARNINGs (evidence-architecture `:5`) and breaks about 15
  prose pointers.
- The DB table `weighting_profile` mirrors its use-pattern names, so it is a data reader of the same vocabulary
  (see 7).

**(3) Status.** Stated: `:2` "CANONICAL — locked at iter 4". Actual: alive. The owner reaffirmed "an
audience lens (the four audiences)" on 2026-10-30 (`PS:4841`). OD-104(ii) asks whether that lens may come
later. It is REFERRED BACK TO THE OWNER (`PS:8919-8930`).

**(4) Outdated or superseded passages.**
- `:86` "The 24/46/49 jurisdiction structure (per A8)". OD-04 superseded it, as the owner answered on
  2026-11-12: "OD-04: scope = P1+P2+P3 as recorded; UN: out; sub-national: counts toward its country"
  (`PS:5947`). `select count(*) from base_jurisdictions` gives 36 today, which matches none of 24, 46 or 49. False now.
- `:69` "intervening through co-design at Tier 2" uses the old name for Person Mode (DR-2026-07-13).
- `:142` "Item specifications … population codes navigable" and `:77` "the matching item specification". The
  item layer was deleted. Specifications are keyed on parameter plus lens, and `population_code` is retired.
- `:144,147` "Parts 3, 5, 7", "Volumes I and II". Volume and Part structure is prior-version content
  **[UNVERIFIED whether it is still the book's structure]**.
- `:168-175` the cross-references are stale:
  - `:169` "Mission canonical-track … (iter 1; companion to this iter 2)";
  - `:170` "`governance/mission-PROVISIONAL.md` … — operative until iter 4 lock";
  - `:175` "Audit v2 §T-05 … not in repo".
- `:184` "Does not commit citations. Iter 3 cites …" contradicts `:159` "CLOSED — iter 3".
- `:151-162` "Open questions for iteration 3+":
  - item 8 routes "defensible disabled reader" to A12, which `decision-protocol.md` never defines;
  - item 7 routes to A6;
  - B3 and iter 5 are superseded phases.

**(5) Hand-typed volatile facts.** `:86` "24/46/49", false now. The iteration timestamps are historical.

**(6) Contradictions.**
- With grounds and held-tensions on carer (four audiences against five roles).
- With CLAUDE.md §9 "centred on **disabled people**". audience-priority makes designers and disabled people
  jointly primary and declares the order "presentation only" (`:26`). This is not a logical contradiction,
  because §9 concerns the subject and audience-priority the readership. But the mission Purpose (`:14`) lists
  "designers, disabled people, …", while `PS:8` (Core Doctrine) and §9 centre disabled people.
  **Flag for the owner:** is "centred on disabled people" compatible with designers being a co-primary audience?
- With `weighting_profile`: the file defines 8 use-patterns plus advocacy-brief, which makes 9. The DB holds 5 rows
  (`select role,use_pattern from weighting_profile`). It lacks designer information-finding, disabled-person
  information-finding, OT clinical-collaboration and policymaker rationale.

**(7) Duplication.**
- The audience structure is restated in mission `:24-28` and in `evidence-architecture.md:163-165`.
- The use-patterns are mirrored in `weighting_profile`, two homes of one vocabulary (rule 8).

**(8) Proposed disposition. KEEP BUT TRIM. Owner sign-off required** (audience is doctrine, CLAUDE.md §8).
- Delete the iteration narrative, the stale cross-references and "Open questions for iteration 3+" (all closed or routed to dead phases).
- Replace "24/46/49" with a pointer to OD-04.
- Rename "Tier 2" to Person Mode.
- Decide carer.
- Decide which home, the DB table or this file, holds the use-pattern vocabulary.

---

## 6. governance/pre-stage-a-decisions.md (219 lines)

**(1) What it is.** A **decision record**: Stage 0.5 decisions T-03 (encoding tier plus evidence_type),
T-04 (behaviour under sparse evidence, the four-state machine) and D-03 (the operational role of Co-1, revised
to "pre-launch solo"). It is not doctrine prose in its own right; it records decisions.

**(2) Readers.**
- No code reads it.
- In the doctrine_recheck inventory: yes (`:2` matches `**Status:** CANONICAL`). It has no `**Doctrinal
  basis:**` line, so it contributes no pass-2.3 subject.
- Cited from other `Doctrinal basis` lines: `governance/co1-operational.md:21` and `governance/evidence-methodology.md:21`.
  Neither of those is in the CANONICAL inventory, so the check does not read these references.
- Prose readers:
  - `governance/audience-priority.md:171`, `governance/mission-PROVISIONAL.md:7`, `governance/workplan-adoption.md:78,94`.
  - `governance/co1-operational.md:79,462,463`.
  - `references/audits/process-audit_2026-04-30.md:27`.
  - `PS:489`, the RULE that supersedes the original D-03.
  - The atoms (`atoms-prc.jsonl`).
- What breaks if moved to `decisions/`: prose pointers, and the file drops out of the doctrine_recheck
  inventory. That drop is harmless, because the file contributes no references.

**(3) Status.** Stated: `:2` "CANONICAL — retroactively marked at A12 S2 finding RC-001", and `:219` "DECIDED".
Actual: D-03 is current. Its content is carried by mission §Operational reality and `PS:489`. T-03 and T-04 are
partly overtaken (see 4).

**(4) Outdated or superseded passages.**
- `:42` "`evidence_type` (one of: `clinical`, `co1`, `co2`, `sr_meta`, `standard_evidence_based`,
  `national_framework`, `code`)". The live vocabulary is the keys of `TIER_MAP` (`schemas/tier_derivation.py:55-66`):
  `clinical, co1, sr_meta, standard_eb, co2, grey, national_fw, code`.
  - Two spellings are wrong and `grey` is missing. False now.
  - This is a hand-typed vocabulary (rule 8). mission-and-epistemics `:99` was corrected on 2026-11-26 to
    point at TIER_MAP; this file was not.
- `:49,81` "`stated` … ≥Tier 2 anchoring OR Co-1 OR Co-2 (T3-alone → provisional/pending …)". Tier-system
  §8 (2026-07-20) and Option A (2026-07-21) let a T4–T6-only determination be stated and flagged (`tier-system.md:107`).
  U1 (2026-11-14) makes the tier grade the marker, not gate the claim. **[UNVERIFIED]** whether the
  tier3-stated-threshold DR still binds `state` separately from the marker. That is the auditor's question.
- `:67,94` "cross-link to `gap_register.md`". The file is now `_archived/gap_register.md`; gaps are the `gaps` table.
- `:77` "(parameter × population) intersection" and `:84` "for this population". The determination is keyed on
  parameter plus three lens columns, and `population_code` is retired (CLAUDE.md §6; migration 071).
- `:89` "B1 schema — `best_practice_status` field". The live column is `specifications.state`.
- `:8,191` "`workplan/co0007-stage-0_5-decision-package.md`" no longer exists at that path; it is at
  `workplan/_superseded/co0007-stage-0_5-decision-package.md`.
- `:143` "B6 pilot validation … declared in mission §6". The phases are superseded.

**(5) Volatile facts.** `:150` "Live state shows zero Co-1 collaborators" is still true as a statement about
operations. The rest is historical.

**(6) Contradictions.** T-04's `stated` threshold against tier-system §8 and Option A (see 4). The evidence_type list
contradicts mission `:99` and TIER_MAP.

**(7) Duplication.**
- The T-04 state machine (`:79-84`) is also in mission `:113-118`, and the two differ: "≥Tier 2 anchoring OR
  Co-1 OR Co-2" against "evidence meeting `governance/evidence-methodology.md` §2.2", and "for this population"
  against "under this lens".
- D-03 (`:113-135`) is also in mission §Operational reality and mission-PROVISIONAL §3.

**(8) Proposed disposition. MOVE to `decisions/`** (as `DR-2026-04-26-pre-stage-a-decisions.md`) **or ARCHIVE.**
- It is a decision record, not standing doctrine.
- Its live content already has homes: TIER_MAP and the `specifications.state` CHECK for T-03 and T-04, and
  mission §Operational reality plus `PS:489` for D-03.
- Fix the pointers in co1-operational, evidence-methodology and audience-priority.
- D-03 is CRPD posture. Moving the record changes no doctrine, but flag the move to the owner (CLAUDE.md §8).

---

## 7. governance/adversarial-use-framework.md (222 lines)

**(1) What it is.** A process protocol plus a catalogue (prose form): nine misuse vectors (V-01 to V-09), how each is
mitigated, a pre-release review gate (§4), a review cadence (§5) and a validator specification (§6).

**(2) Readers.**
- Code:
  - `schemas/adversarial_use.py:4` and `scripts/audit_adversarial_use.py:5` (docstrings).
  - `governance/check-registry.yaml:614` `audit_adversarial_use`, which is **BLOCKING**, `--catalog-only`, with
    `basis: unattributed`.
  - It validates `data/adversarial_use/catalog.yaml`, not this file.
  - `.claude/hooks/ensure-deps.sh:11` names the check.
- In the doctrine_recheck inventory: yes. Its `**Doctrinal basis:**` line has no `governance/` references.
- Prose readers:
  - `governance/legal-regulatory.md:5,55,103,232`. Line 5 is a doctrinal-basis reference the check parses;
    line 103 cites "§1.1 V-08", which is wrong because V-08 is §2.5.
  - `governance/held-tensions.md:390`.
  - `PS:543`.
  - 3 DRs and 9 workplan files.
- What breaks: a move adds a doctrine_recheck WARNING (legal-regulatory `:5`). The registered check does not read the file.

**(3) Status.** Stated: `:2` "CANONICAL — A10 Session 1". Actual: GAP-279 is OPEN, "Governance prose still uses the
old sense of best, most common and minimum in governance/adversarial-use-framework.md; carried by T-120"
(`select status from gaps where gap_id='GAP-279'`). T-120 item 2 says "the passages that contradict each
other inside the file both point to §0". Most of §4–§6 describes machinery that was never built (see 4).

**(4) Outdated, superseded or false passages.**
- **An internal contradiction.**
  - `:29` (L20 amended 2026-07-21, Option A): "a best_practice_synthesis derived solely from code consensus is a
    weak-band (○) 'best practice as currently known' claim".
  - Against `:85` (V-06): "Project-standards L20: a Tier 6 source cannot underpin a best_practice_synthesis."
  - `:113`, `:120` (the map) and `data/adversarial_use/catalog.yaml:15,109` carry the pre-Option-A L20:
    "no best_practice_synthesis from code-only consensus".
  - Both are now also superseded by U6 ("if the only values are from code then code determines the ideal/best").
  - `best_practice_synthesis` is a dead table name: `select count(*) from sqlite_master where name='best_practice_synthesis'` gives 0. T-120 item 3 covers it.
- **V-09 (`:99-103`) rests on a superseded premise.** It says "The guidebook proxies IntD … through DEM … and NDV".
  - The IntD proxy was SUPERSEDED by DR-2026-07-23: `PS:574` "ID (intellectual disability) is now first-class",
    and `PS:578` "Do NOT apply the retired IntD-proxy". The live code `ID` reads "First-class (supersedes the
    DEM+NDV proxy)" (`select description from base_taxonomy_identity where identity_code='ID'`).
  - The vector as written is false. Retiring a vector is DG-NON (`decision-protocol.md:83`), so this needs the owner.
- **V-02 (`:42`) cites a passage that does not exist.** "Mission-and-epistemics §Mission: accessibility is
  grounded in CRPD Art. 9 … and Art. 5". The mission has no §Mission, and neither article appears in it
  (`grep -n -E "Art\. ?(9|5)|§Mission" governance/mission-and-epistemics.md` is empty).
- **V-03 (`:51`) "The functional-axes taxonomy (per A7 expanded scope …)"**. Axes are retired (`PS:810`). `:51` and `:56-58`
  "requiring a person to declare a population code (MOB, VIS, etc.)" and "A7 §3.3 (one-slug-one-population)" cite a SUPERSEDED file.
- Old Design Mode names:
  - `:23` "citing the conditional language of Tier 1 ('range with median default')";
  - `:30` "Tier 1 specifications cite the evidence; Tier 2 specifications locate authority";
  - `:31` "Three-tier design hierarchy";
  - `:95` "Tier 2 (person-specific, OT-resolved)".
  - These are superseded by Universal/Population/Person Mode. `catalog.yaml:8,16` even says "Tier 0".
- **The release gate (§4–§6) is unbuilt.**
  - `:131` "stored under `data/adversarial_use/review_log/{version_tag}.yaml`". That directory does not exist.
  - `:187` "`data/temporal/guidebook_versions/*.yaml`" does not exist.
  - `:151` "A release that fails any of these is blocked at CI". The registered check runs `--catalog-only`,
    which by `:197` skips review coverage. No release gate runs.
  - The project is pre-launch, so the gate has no subject. But the text describes it in the present tense.
- `:171` "recorded in `governance/adversarial-use-framework.md` §6 (Status)". The Status section is §7 (`:203`).
- `:171` "The doctrine-recheck phase (A13) audits the change log against the validator behaviour".
  `scripts/doctrine_recheck.py` does nothing of the kind.
- `:163` "Stage C review (when reached)" points into the superseded roadmap.
- `:79` (V-05) "`co1_provenance` (D-0178); `db.py add-source` refuses one that does not" is current. It was not checked further.

**(5) Volatile facts.** `:210` "Catalogue version | 1 (V-01 through V-09)" is structural. It is true for catalog.yaml today
(`grep -c vector_id data/adversarial_use/catalog.yaml` gives 9).

**(6) Contradictions.**
- `:29` against `:85` within the file.
- V-09 against the ledger and DB.
- `:42` against mission.
- Name collision: "adversarial" also names the truth-instrument pass (the 2026-08-19 RULE, `PS:640`; the
  `/adversarial` command; the `antagonist` agent), which is a different thing. A reader can confuse misuse
  review with adversarial review of research.

**(7) Duplication.** Every vector's mechanism, harm and mitigation is written twice: here, and in
`data/adversarial_use/catalog.yaml` (168 lines), which is what the check validates. The two homes have already
diverged on L20 and on Tier 0/1/2 naming.

**(8) Proposed disposition. KEEP BUT TRIM, or MERGE into the catalogue.**
- Option A: make `catalog.yaml` the one home of the vectors, and reduce this file to scope, purpose and a pointer.
- Option B: the reverse, with the YAML generated.
- Either way, delete or mark as "not built" §4–§6. Fix V-02, V-03 and the Tier naming. Apply T-120 to L20.
- **Owner sign-off is required to retire or rewrite V-09** (DG-NON, `decision-protocol.md:83`).
- Consider whether a blocking gate whose basis is "unattributed", over a catalogue of prose, earns its place
  (CLAUDE.md §8). Ask what wrong thing would reach the guidebook without it.

---

## 8. governance/doctrine-recheck.md (345 lines)

**(1) What it is.** A process protocol: when doctrine rechecks run (cadence), the passes they make, the record
format, and specifications for a validator and a sampler.

**(2) Readers.**
- Code:
  - `scripts/doctrine_recheck.py:3,293`.
  - `schemas/doctrine_recheck.py:2`.
  - `schemas/enums.py:406` (`RecheckTrigger` "per governance/doctrine-recheck.md §1").
  - `governance/pipeline-contract.yaml:361-365`, criterion "Every doctrinal-basis cross-reference in a
    CANONICAL governance document resolves", references "governance/doctrine-recheck.md §2.3".
  - `governance/check-registry.yaml:652` `basis: cross_stage/doctrine-recheck`, which is a stage-qualified
    basis that selftest C7 resolves against the contract id `doctrine-recheck`.
  - **Renaming the contract id breaks selftest C7** (rule 4). The file path is not parsed.
  - `skills/doctrine-recheck_SKILL.md`.
- In the doctrine_recheck inventory: yes. Its `**Doctrinal basis:**` paragraph has no `governance/X.md`
  reference (it writes "A12 decision-protocol.md §6" without the directory).
- Prose readers:
  - `architecture/schema-spec.md:54`.
  - `references/tooling-register.md:184`.
  - `references/effort-guide.md:62`.
  - `PS:552,654,8960-8970`.
  - `governance/held-tensions.md:409`.
  - `governance/adversarial-use-framework.md:171,211`.
  - `governance/time-model.md:255`, `governance/population-taxonomy.md:173`.

**(3) Status vs reality.** Stated: `:2` "CANONICAL", and `:21-22` "Two remain". Actual:
- **§1.1, the periodic 25-session trigger, is abolished.**
  - Item B5, which the owner approved on 2026-11-26 ("approve A and B all"), reads "'every 25 sessions' was
    abolished by DR-2026-08-19 section 10 item 4" (`PS:8961`).
  - The counter was deleted (`PS:654`; `skills/session-consolidator_SKILL.md:95-97`: "RETIRED 2026-08-19 …
    `working_session_counter.yaml` is deleted").
  - OD-107 says §1.1 and its "Two remain" line "are owed a pointer to that approval" (`PS:8961`). None was added.
- **§1.2, the stage-transition trigger, was dropped** by commit 183a6d66 (PR #248), which rewrote the pipeline-contract
  criterion. That drop is REFERRED BACK TO THE OWNER as OD-107, with "Meanwhile: it stays dropped" (`PS:8960-8970`).
  The file still states it as live.
- §1.3 is correctly struck (OD-10 item 4).
- **What actually runs** is pass 2.3 only, via `--cross-ref`. That gate cannot fail (see the header note).
- Recheck records: `ls data/doctrine_recheck/` shows 2026-04-30 (two records) and 2026-07-24, with the last snapshot 2026-04-30.
- The pipeline contract was narrowed on 2026-11-26 to the cross-ref criterion. So the contract and the registry
  already treat this file as specifying one pass; the file still specifies five.

**(4) Outdated or superseded passages.**
- `:26` "the recheck triggers automatically when the count reaches a multiple of 25", and `:317` "Session-consolidator
  … maintains the working-session counter. When the counter reaches a multiple of 25 …". There is no counter. False now.
- `:28-30` §1.2 is dropped pending OD-107. `:307` §8.1 "Every stage transition triggers a stage-transition recheck".
- `:52` "A periodic recheck (§1.1) runs four passes". The table lists 2.2, 2.3, 2.4 and 2.6; §2.5 is missing.
  RULINGS R47 deleted the register pass (`workplan/pipeline-state-graph/RULINGS.md:313`), but the numbering and
  `:341` "5-pass procedure" were left.
- `:63` "A doctrinal-rule-revision recheck (§1.3) runs only passes 2.3 and 2.4". This trigger was abolished. Dead text.
- `:69` "All `governance/*.md` files where `Status: CANONICAL` appears in the front matter". The code requires the
  bold form `**Status:** CANONICAL` in the first 1000 characters, so `**Status: RATIFIED` documents (grounds,
  held-tensions, functional-taxonomy) are invisible.
- `:76` "Every CANONICAL governance doc has a `doctrinal_basis` field". False: 3 of the 11 do not (mission,
  audience-priority, pre-stage-a). Reproduce with the inventory script in the header note.
- §3 (`:112-152`) contamination resampling samples `references/bpc/`. The BPC corpus is frozen or retracted and
  superseded in its sense of best practice (`PS:7956`). The sampler was deleted (`:124`, §7).
  - The rubric (`:132`) tests against "A7 population taxonomy", which is SUPERSEDED.
  - `:143` "Stage 0.4 baseline: 78% CLEAN / 7% AMBIGUOUS / 7% STUB / 7% MERGED" is a historical figure about a dead corpus.
- `:5,116` "`workplan/co0007-contamination-sample.md`" no longer exists at that path; it is in `workplan/_superseded/`.
- `:103,187` `model_routing` "per A12 §4 notation (typically `opus/150/arbitrate`)". See §9: the schema regex
  allows `legacy` and `200`, which decision-protocol does not list.
- §4.3 (`:168-170`) "the `epistemic-defense` skill … is built in C2". The phases are superseded. No such
  skill exists (`ls skills | grep -i epistemic` is empty).
- §7 (`:264-299`) specifies a deleted tool at full length.

**(5) Volatile facts.** `:143` gives the percentages, which are historical and labelled as such. `:333-335` "first periodic
recheck at session count 25" is dead.

**(6) Contradictions.**
- With `skills/doctrine-recheck_SKILL.md`.
  - Its description says "Runs every 25 working sessions or at each major phase transition", and `:47`
    "Every 25 working sessions (count from session files)".
  - Its §1 says `scripts/doctrine_recheck.py` checks "Evidence-tier inversion", "Single-source violations" and
    "Co-1 representation". The script does none of these: `grep -n -i "inversion\|single-source" scripts/doctrine_recheck.py` is empty.
  - Its §2 queries `SELECT * FROM decisions WHERE status = 'PROVISIONAL'`, but the decisions register was retired
    (RULINGS R30; `decision-protocol.md:188`).
  - So skill, governance file, script and contract give four different accounts.
- With the pipeline contract (narrowed to cross-ref) and with the ledger (OD-107).
- With held-tensions §4.2, which relies on doctrine-recheck as an enforcer.

**(7) Duplication.** §5's record format (`:174-223`) restates `schemas/doctrine_recheck.py` (two homes of one schema).
The model_routing notation is described here and in decision-protocol §4.

**(8) Proposed disposition. TRIM HARD, toward the one pass that runs, or DELETE and fold the remaining sentence
into the pipeline contract's `doctrine-recheck` criterion.**
- Cadence is not on the DG-NON list (OD-107 says "Cadence is not on the §2.4 list"), so this is process, not
  doctrine (CLAUDE.md §8). **But OD-107's question, whether to restore the stage-transition recheck, is the
  owner's and is open.**
- Fix or retire the skill in the same change.
- Ask whether a blocking gate that only ever emits WARNINGs earns "blocking" (failure mode 5(a)). Either make
  unresolved references ERRORs, or reclassify the check as advisory.

---

## 9. governance/decision-protocol.md (192 lines)

**(1) What it is.** A process protocol: five decision categories (D-DOCT, D-METH, D-SCHEMA, D-OP, D-PRES), three
delegation levels (DG-NON, DG-REVIEW, DG-AUTO), the list of decisions that are always DG-NON (§2.4), the norms for
rationale capture, and a model-routing notation (§4).

**(2) Readers.**
- Code:
  - `scripts/db.py:7976,8256,8509,9340` cite it in refusal messages ("a declination is a recorded decision
    (governance/decision-protocol.md)"). These are path strings inside user-facing text.
  - `schemas/doctrine_recheck.py:29` cites "section 4.4". The notation is actually in §4.2.
- In the doctrine_recheck inventory: yes, with no governance references in its basis.
- Prose readers:
  - CLAUDE.md §9 table ("Decision process").
  - `architecture/schema-spec.md:53`.
  - `architecture/storage-derivation.md:3`, a `Doctrinal basis` line, but not in a governance CANONICAL doc.
  - `governance/migration-survival.md:48`, `governance/research-contract.yaml:300` (a comment),
    `governance/held-tensions.md:391`.
- **The ledger relies on §2.4 item numbers as boundaries of delegated authority.**
  - `PS:2869`: D-0188 "supersedes … `governance/decision-protocol.md` §2.4 items 2–3, as applied to the enumerated items".
  - `PS:8430`: "section 2.4 item 2: population taxonomy structure".
  - `PS:8493` and `PS:8503` (OD-79: the grant "does not reach … section 2.4 item 2, 'always DG-NON'").
  - `PS:8736` "jurisdictions are … §2.4 item 4".
  - `git grep -l -F decision-protocol -- decisions | wc -l` finds 26 DRs, plus the atoms.
- **What breaks.** Renumbering §2.4 breaks every delegation boundary the ledger has drawn. Renaming the file breaks
  4 db.py messages, CLAUDE.md §9 and about 40 prose pointers. **§2.4 must keep its item numbers, or the ledger
  pointers must be re-anchored on quoted text.**

**(3) Status.** Stated: `:2` "CANONICAL". Actual: §2 is live and load-bearing. On 2026-10-14 §5–§7 (register, CS8,
validator) were deleted (R30, R47; changelog `:188`). §4 is largely unused (see 4).

**(4) Outdated or superseded passages.**
- `:47` "DG-NON … Other agents (Sonnet, Opus, contributors) propose; the project owner decides". The practice since
  2026-11-12 differs:
  - Opus-class delegates resolve under owner grants and write `OD-NN STATUS: RESOLVED UNDER DELEGATION`, which a
    second instance checks. See the grant of 2026-11-25, "authority granted to opus to approve and ratify"
    (`PS:8488-8496`), and D-0188 on 2026-09-11 (`PS:2862-2871`).
  - The ledger bounds those grants by §2.4, but the protocol itself says nothing about delegated resolution,
    independent checks, or where DG-REVIEW reviews are recorded (now in the ledger: RULINGS R30).
  - The 2026-11-12 convention, that a task needing the owner's words opens only on `ANSWERED BY THE OWNER`, is also absent.
- `:78` "Evidence-tier definitions (1–6 + Co-1)" omits Co-2. The owner said on 2026-11-26 "Co-2 is co-primary with tier 2." (`PS:8654`).
- `:76` "Population taxonomy structure (codes, sub-codes, proxy decisions)". Sub-codes and the IntD proxy are retired
  (the flat 23-code set, `PS:578`). The live taxonomy is three lenses. The item still binds as "population taxonomy
  structure" (OD-79). Its gloss is stale.
- §4 model-routing notation:
  - `:140` allows `opus, fable, sonnet, haiku, human`, and `:141` "effort_level per `references/effort-guide.md`",
    whose scale is 50–150 (`references/effort-guide.md`, "Decision rule").
  - The code regex (`schemas/doctrine_recheck.py:30-33`) also allows `legacy` and `200`. The vocabulary has two
    homes that differ (rule 8).
  - `:156` gives `opus/150/synth` "best-practice synthesis". A determination "is computed, not written (owner,
    2026-09-09)" (CLAUDE.md §6), so "best-practice synthesis" names work no model does. T-120 item 3 rewords this
    as "judged synthesis text".
  - `:159` `sonnet/125/synth` "(high-end Sonnet load; **not** best-practice synthesis)". This is consistent with
    the floor, but `synth` under sonnet invites confusion with the floor in CLAUDE.md §6 ("Only a model at the
    Opus-class-or-above floor … authors judged synthesis text").
  - The notation is used by no skill, no `.claude` file and no live script except the doctrine_recheck schema:
    `git grep -l -E "\b(opus|sonnet|haiku|fable|human)/(50|75|100|125|150|200|none)/(synth|arbitrate|extract|format|route|none)\b" -- governance skills .claude scripts/*.py scripts/*/*.py`.
    The "phase tables" it governs (`:167`) are in the superseded workplan.
- `:5` "Doctrinal basis" cites `workplan/_superseded/…` and "CO-0008 Project Instructions update". These are historical.
- `:83` "Adversarial-use catalogue retirement (per A10 §5.4 …)". Live, and relevant to V-09 (§7).
- `:84` "Counsel-review queue resolution (per A11 §6)". Not checked further: that is legal-regulatory, another reader's file.

**(5) Volatile facts.** None hand-typed beyond the historical dates.

**(6) Contradictions.**
- With CLAUDE.md §6 on the synthesis floor's wording (§4 "best-practice synthesis" against "judged synthesis text").
  The two agree on the floor itself: `fable` is "synthesis-capable" (`:150`), matching "Fable included".
- With practice on delegation (see 4).
- **An open owner matter:** the 2026-11-26 rejection of C4 "reopened as a request for ONE order of authority"
  (`PS:8665`; ACTION (2): "Write no order-of-authority sentence … until the owner approves ONE order").
  This protocol is the natural home of such an order, and it must not be written here until the owner rules.

**(7) Duplication.**
- §4 notation: here and in the schema regex.
- The model floor: here (§4.2 note), CLAUDE.md §6, DR-2026-06-10, and `PS:606` (RULE "Model routing names a CLASS, never a version").

**(8) Proposed disposition. KEEP BUT TRIM AND UPDATE.**
- Keep §1 to §3, and keep §2.4's numbering.
- Add how delegated resolution works: the grant, the independent check, the status vocabulary, and where reviews are
  recorded. This can be a pointer to the ledger convention.
- Either delete §4 (it is used only by doctrine_recheck records) or make the schema regex its one home and point to it.
- **Owner sign-off required** for any change to §2.4's list: it defines what is the owner's (doctrine).
- Do not write the order of authority (C4) until the owner rules.

---

## Cross-file conflicts seen from this group

1. **Markers.** The 2026-11-14 table (`tier-system.md` §5; CLAUDE.md §6: ● T1/T2/Co-1/Co-2, ◐ T3/T4, ○ T5/T6, ⚠)
   is contradicted in four places:
   - mission `:136`, `:46` and `:177`;
   - grounds `:57-66`;
   - held-tensions `:57` and `:307`;
   - the ledger Core Doctrine RULE `PS:26`.
   None of these carries ⚠. T-120 item 2a owes the fix and has not run.
2. **The sense of "best".** mission #2 and Test 3, held-tensions T8, adversarial-use `:29` and `:85`, and grounds
   all predate U1, U2, U5, U6 and U8 (2026-11-14). GAP-276 and GAP-279 are OPEN.
3. **Person Mode.** mission #4 and DR-2026-07-13 ("neither bounds nor defines") contradict ledger Core Doctrine
   `PS:14` ("OT assessment resolves position within the Population-Mode range") and mission-PROVISIONAL `:105`.
   audience-priority `:69`, adversarial-use `:30` and `:95`, and held-tensions `:370` still say "Tier 1/Tier 2" for
   the Population and Person Modes.
4. **Carer and the audience roles.** There are four inconsistent sets:
   - The owner, 2026-10-30, and audience-priority: four audiences (`PS:4841`).
   - held-tensions T5 Stance and grounds `:154`: five, including carer.
   - held-tensions T5 Poles and grounds `:124`: five chairs, including advocate and excluding carer.
   - `weighting_profile`: four roles, no carer.
5. **Standing questions.** grounds and held-tensions word T1, T4, T5, T8 and T9 differently. grounds says "eight"
   while both files hold nine.
6. **Doctrine recheck.** The governance file (two triggers live, five passes), the skill (25 sessions plus phase
   transitions, checks the script lacks), the script (cross-ref only, cannot fail), the pipeline contract
   (cross-ref only) and the ledger (25-session trigger abolished, stage-transition referred back as OD-107) disagree.
   held-tensions §4.2 and adversarial-use `:171` both assign work to doctrine-recheck that nothing performs.
7. **Dead machinery cited as live instruments:**
   - `situations`, dropped by migration 109: held-tensions T3 and T9, grounds §R;
   - PMP/`spec_value_probes`, dropped by migration 107: held-tensions §3 "OPERATIVE", T8; grounds §R;
   - `axes`: held-tensions T2, T9 and §3, adversarial V-03;
   - item codes: held-tensions T7;
   - `best_practice_synthesis`: adversarial-use `:29`, `:85` and catalog.yaml.
8. **The IntD proxy.** adversarial V-09 against DR-2026-07-23 and `PS:574-578` (ID is first-class).
9. **Status labels that are wrong about other files.** held-tensions calls the posture DR PROPOSED (it is
   RATIFIED), functional-taxonomy PROPOSED (it is RATIFIED) and population-taxonomy CANONICAL (it is SUPERSEDED).
   mission-PROVISIONAL calls itself PROVISIONAL (it is SUPERSEDED). audience-priority `:170` says
   mission-PROVISIONAL is "operative until iter 4 lock".
10. **Three homes of the CRPD 4.3 "partial honouring" text:** mission §Operational reality, pre-stage-a D-03,
    mission-PROVISIONAL §3. Grounds `:29-37` is a fourth, plain-language copy.
11. **Two homes for each of the following:**
    - The evidence-state machine: mission `:113-118` and pre-stage-a `:79-84`, which differ, plus the
      `specifications.state` CHECK.
    - The tier ladder: mission `:88-97`, `tier-system.md` §1 and `PS:17`.
    - The adversarial vectors: the framework file and `data/adversarial_use/catalog.yaml`, which differ.
    - The model-routing vocabulary: decision-protocol §4 and `schemas/doctrine_recheck.py:30-33`, which differ.
    - The evidence_type vocabulary: pre-stage-a `:42` and TIER_MAP, which differ.
12. **The ledger's "Core Doctrine (locked)" block (`PS:6-55`) is a second home of the mission.** Parts of it
    (`PS:14`, `PS:20`, `PS:26`, `PS:42` IntD) are stale against later rulings. Because the ledger is
    append-only, those RULEs cannot be edited in place. A reader who meets them first gets superseded doctrine.
    This is not a group-B file, but it is the main competitor to mission-and-epistemics for "what is the doctrine".
13. **Dead pointers into the superseded A/B/C roadmap** (A5, A6, A11, A12, A13, B3, B6, C2, iter 5, Phase E,
    Stage C) appear across all nine files. CLAUDE.md §9 makes DR-2026-08-19 the instrument for "What to do now".

## Questions only the owner can answer

1. **The audience model.** Is a carer a fifth audience or role (held-tensions T5, grounds), or covered "by
   extension" under the four audiences (audience-priority; your words of 2026-10-30, "the four audiences")?
   Is "advocate" a chair of its own, or the disabled-person advocacy-brief use-pattern? Also, is designers being
   co-primary with disabled people compatible with "centred on disabled people" (CLAUDE.md §9)?
2. **OD-107.** Restore the stage-transition doctrine recheck, or keep it dropped? Given that answer, should
   doctrine-recheck exist as more than the cross-reference check? Should that check be blocking, given that it
   can only warn?
3. **mission-PROVISIONAL.** Archive it to `_archived/` or delete it, given that git history is the archive?
4. **pre-stage-a-decisions.** May it move from `governance/` to `decisions/`? Its D-03 is the CRPD 4.3
   partial-honouring posture. Moving it changes no wording.
5. **V-09, population-proxy denial.** Retire it, since the IntD proxy is superseded and ID is first-class, or
   rewrite it for a new proxy risk? Retiring a vector is DG-NON under decision-protocol §2.4 item 9.
6. **The adversarial release gate (§4–§6)** has never been built and the project is pre-launch. Keep it as the
   specification of a future gate, or delete it until a release exists?
7. **Questions-led commitment and the page.** `PS:4861` item 9(b) is unsettled. Does "the question line …
   irrelevant" leave mission commitment 6 ("Questions are first-class data") intact? Which file holds the seed
   questions: held-tensions or grounds?
8. **Order of authority (C4, reopened 2026-11-26).** Which single order should decision-protocol state between
   the ledger, the DRs, CLAUDE.md, the operative instrument and mission-and-epistemics? Nothing may be written
   until you approve one.
9. **"Co-2 is co-primary with tier 2" (2026-11-26).** Should the sweep (C1) reword mission `:93` ("parallel to
   Tier 2"), mission-PROVISIONAL and decision-protocol §2.4 item 3 (which omits Co-2)?
10. **T-120.** It amends mission commitment 2, Test 3, the marker line and the adversarial-use framework to your
    2026-11-14 words. Do you want it run as one doctrine pull request that you review, as T-120 plans? This would
    also be the moment to append a doctrine-deltas state; the manifest is three commits stale.
11. **The ledger's "Core Doctrine (locked)" block.** Should a superseding entry name its stale RULEs (`PS:14`
    Person Mode, `PS:20` best practice, `PS:26` markers, `PS:42` IntD), so a reader is pointed to
    mission-and-epistemics as the one home of doctrine?
