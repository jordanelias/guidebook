---
name: premise-check
description: >
  Ask whether the pipeline, one stage, or the machinery a change touches does what the owner's own words say it
  does, read the way the owner and an ordinary reader would read them. The premise is examined in the abstract
  first; the machinery is then run on a scratch copy of the database and compared with it. Use when asked to
  "check the premise", "does this stage do what it says", "does the pipeline behave as I expect", or to test a
  pull request's claimed behaviour against the owner's expectation. Not an adversarial pass over work just done
  (`/adversarial`), not a run of the contract's criteria (`run_checks.py`), not an evidence verdict.
---

Status: PROPOSED (owner instruction 2026-12-14, `grep -n -F "Owner instruction 2026-12-14" references/project-standards.md`).

## Purpose

It asks whether a part of the pipeline, as coded and run, does what its premise says, in the sense the owner and an
ordinary reader would expect. The premise is the owner's own words; the verdict comes from running the machinery,
never from reading code or prose. It covers what the machinery does with data (what it writes, refuses, points at,
computes and renders), not the look or prose of a page.

It works at two levels, highest first: the premise of the **pipeline** (what the whole spine is for) and the premise
of each **stage** (what that stage is for). A mechanism inside a stage is judged against the stage's premise, and a
stage against the pipeline's.

At PIPELINE scope it adds a **design layer** before anything else: a separate Opus-class agent, given the owner's
premise and the stage order as a template and nothing of the existing machinery, designs the pipeline that premise
calls for, the returns between stages in every direction, and the list of what must be built. That design is O at the
scale of the whole pipeline. It ends with the behaviours each stage must show, which become the links the run tests.
The agent writes its design to `workplan/`; a design is a plan, and nothing is built from it until the owner says so.

**The standing design.** The design layer was run on 2026-12-14:
`workplan/2026-12-14-all-direction-pipeline-design.md`. Its "Premises" section (the pipeline premise and one card per
stage: purpose, what it receives and hands on, what it must never do, what it must conserve, the extremes, its normal
returns, testable behaviours) is O for PIPELINE and STAGE runs, and its "Premise-check questions" section is the
starting list of links. A run reuses it rather than predicting afresh, and says so. It is an agent's reading of the
owner's words, unratified: where a card and the owner's words differ, the owner's words win, and the difference is a
finding about the card. Run the design layer again when an owner statement changes the pipeline's or a stage's
premise, and file the new design beside the old one; until it is run, a dated corrections block at the head of the
design's Premises section lists each card the owner's later words change, with their ledger headings (delegated
resolution OD-141), and a run reads the cards through it.

It differs from its neighbours. `run_checks.py` tests the contract's criteria as written, and `/adversarial` attacks
the fidelity of work just done. This skill asks whether the criteria and the machinery answer the owner's premise at
all: a criterion can pass and still test the wrong thing.

## Three questions

1. **Practice.** Would someone versed in research and evidence synthesis (a systematic reviewer, a research
   librarian, the editor of a standards reference) be surprised by what the machinery does?
2. **Premise.** Is it the right actor (which stage, which model class, a session or the owner), the right standing
   (when it may act), the right subject (which rows, at which grain) and the right effect?
3. **Words.** Do the outcomes make sense of the names: stage ids, `db.py` verbs, columns, states, markers, tiers?

## Scope

| Scope | When | Premise comes from | Chain covers |
|---|---|---|---|
| **PR** (default) | A pull request or diff is the subject | What the PR claims, in plain words, held against the premise of each stage it touches | The mechanism end to end, including links the diff did not touch |
| **STAGE** | Only when the user names a stage | The owner's words for that stage | The stage's boundary: its entry (what the stage before hands over), its exit (what the stage after reads), and its returns (the contract's re-entry lists) |
| **PIPELINE** | Only when the user names the pipeline | The owner's goal and spine sentences | One parameter carried from base to render, every boundary crossed |

It never widens a PR run to a stage, or a stage run to the pipeline, on its own.

## Where the premises are

The premise is the owner's quoted words, never the project's account of them. Read each entry where it stands; the
latest owner statement wins (`CLAUDE.md` rule 0). Search for both halves of any question, and search `sessions/` with
`grep -r` or `git grep` (`.ignore` hides it from the Grep tool).

- **Pipeline.** The goal sentence (`grep -n -F "we research, we record, we verify" references/project-standards.md`),
  the spine sentence of 2026-08-27 (`grep -n -F "you research slugs" references/project-standards.md`), and the
  simplicity statement (`grep -n -F "simple project where we build" references/project-standards.md`), and the
  statement of what the project is (`grep -n -F "Owner statement 2026-12-14 (second)" references/project-standards.md`). The goal's
  verbs do not map one to one onto the stages; where the mapping matters, it is a question for the owner, not an
  assumption.
- **Each stage.** Its clause of the spine sentence, then the owner's later words on it: base
  (`grep -n -F "base is a stage insofar" references/project-standards.md`); evidence and judgment (the owner
  statements of 2026-11-28, fifth and sixth); specification (the owner's definition of determination, quoted in the
  glossary entry **specification and determination**); render (`CLAUDE.md` §3, owner 2026-08-27, and OW-1,
  `grep -n -F "OW-1." references/project-standards.md`). Then the tail of the ledger and `sessions/` for anything later.
- **Words.** Read the `governance/glossary.md` entry for every word of the premise. A word marked OWNER DECISION
  NEEDED makes every link it carries AMBIGUOUS from the start. Read `governance/owner-rulings-guide.md` §2 for the
  question types the premise touches; it points to the ledger entries that carry each ruling.

## Three accounts

| Account | What it is | Standing |
|---|---|---|
| **O**, ordinary | What the premise leads the owner, and an ordinary reader, to expect | The standard the run is judged against |
| **N**, the project's account | Everything written about the premise: the contract's anchors, entries and criteria, decision records, delegated resolutions, the recorder's readings beside a ruling, skills, `db.py --help`, docstrings, migration headers, glossary readings | Claims, not evidence. It tells you what was meant, and so which side to change |
| **C**, the code, run | What the machinery does on a scratch copy | The thing judged |

| Pattern | Reading |
|---|---|
| O = C, N differs | The project's account is stale: fix N. |
| O = N, C differs | The machinery is wrong. |
| N = C, O differs | The machinery does what the project says, but not what the owner's words lead one to expect: a question for the owner, never a silent fix. |
| All three differ | Layered readings disagree with each other and with the machinery: list each with its source and date, the owner's latest words first. |

The verdict is always C against O.

## Method

| Step | What happens |
|---|---|
| **0 Frame** | Write the premise verbatim with its source (ledger heading or `file:line`), the scope, and the head of the mechanism (the stage id, or the verb or engine function the PR names). Read names only, not N or code. |
| **1 Decompose** | Split each premise into numbered links: nouns become rows, columns and states; verbs become acts (a writer verb, a computation, a render); quantifiers and prepositions become scope (every source, each parameter, at least one disability-lens). Five to ten links is normal; never merge links. At PIPELINE scope, one link per boundary plus each verb of the goal sentence. Mark dependencies provisionally. |
| **2 Predict (O)** | Before opening N or code, fill the expectation table below. At PIPELINE and STAGE scope, take it from the standing design's premise cards and add only what the cards leave out. At PR scope, a blind predictor agent is the default (brief below). |
| **2b Account (N)** | Gather the project's account. Where N and the owner's words disagree, the owner's words win; record the disagreement. |
| **3 Locate** | Name the owner of each link by file and symbol (never by line number alone), or write NO OWNER. Read the call site, not the declaration: the verb's dispatch and the function it runs, the place that refuses. A view is an owner too (rule 4). A check that tests a link does not own it. |
| **4 Run** | Build the smallest world and run it with the controls below. |
| **5 Compare** | Classify each link by verdict and cause, then rank. |
| **6 Play back** | Narrate the positive control's run in three to six plain English sentences, as the owner would read it: no table names, verbs or codes. A term you cannot avoid is a feedback finding. |
| **7 Output** | The first sentence is the verdict. Then the link table per level (pipeline, then stage), the play-back, the fixes that are the maintainer's (listed, not built), and the questions that are the owner's, framed by their consequences for the book. |

### Expectation table (step 2)

| Class | Question |
|---|---|
| standing | Who may perform the act, and when: which stage, which model class, a session or the owner only? |
| act | What is done? |
| scope | Which rows, at which grain; every, each, at least one? |
| effect | What row, pointer or state results? |
| refusal | What must be refused, and with what reason, in English? |
| order | What must exist first (write order), and which returns to an earlier stage are normal? |
| reversal | How is it undone: retired, superseded, a compensating migration; never a silent edit? |
| conservation | What must survive the step: the original beside a translation, Co-1 co-producers' credit, a figure's locator, one home per fact (point, do not copy)? |
| bounds | What happens at the extremes: no source, one source, sources that contradict, a non-English source, a grey-only basis, a parameter with no recorded direction? |
| feedback | What can the owner see, in English: a refusal, a status line, a rendered page? |
| neighbours | What does the stage before hand over, and what does the stage after read? |
| practice sins | What would a reviewer call malpractice: one study counted twice, a citation written from memory, back-translation, a prior written after the results, tier inflation, a determination typed rather than computed, a gate passing on nothing? |

**Predictor brief.** Give the agent the premise verbatim with its source, the glossary entries for its words, the
decomposed links and this table; nothing else (not `CLAUDE.md`, the contract, the skills or the code). It returns the
filled table. With no agent-launching tool, fill it yourself before reading N or code and say the prediction was not
blind.

### Depths of "it happens"

| Depth | Meaning |
|---|---|
| **EXECUTES** | A hand-built call on a scratch copy, given the right rows, produces the effect. |
| **FORMS** | The workflow offers the act where it is due: `run-pipeline`, a stage's skill, a command, or a writer's refusal steers the operator to it. |
| **FIRES** | It appears in the committed record (rows in `data/guidebook.db`, committed data migrations, session records), written in a real batch through the writers. |

An act that EXECUTES but never FORMS is half-true: record it as INERT at FORMS. Zero occurrences at FIRES over few
batches is NOT OBSERVED, not INERT. A row that reached the record by a hand fix shows the act did not FORM.

### Controls (step 4)

- **The world.** A scratch copy of `data/guidebook.db` in the scratchpad, with `GUIDEBOOK_DB_PATH` set inline on every
  call (`CLAUDE.md` §4), or a replay by `scripts/migrate_db.py --rebuild` to a scratch path. Add only the rows the links
  need, through `db.py` verbs. State which world: the sha256 of the copy's origin and its `PRAGMA user_version`. The
  canonical database's sha256 must not move; check it before and after. Rows built for a run are fixtures: they never
  leave the scratch copy, and nothing from a run is emitted as a migration.
- **P, positive.** Every condition holds, so the act must succeed and leave its effect.
- **N, negative.** One condition fails at a time; each must be refused with a reason the owner could read.
- **C, counterfactual pair.** The same copy with and without the act. The difference downstream must travel by
  pointer (a foreign key, a cross-stage view), never by a copied value.
- **M, mirror.** Where several inputs are weighed (convergence, a determination): reordering the inputs or renumbering
  them changes nothing; two disability-lenses given identical evidence come out identical; moving the stronger tier to
  the other side moves the result with it.
- **Repeat.** Run the same sequence on two fresh copies and compare the rows the act wrote, timestamps aside (or the
  engine's `derivation_sha`). They must match.
- **Subject.** Confirm the run had something to act on: count the rows before and after. A run that touched nothing is
  not a result (`CLAUDE.md` §5(a)).
- **Sweep.** Push every ordered word across both extremes: the tiers T1 to T6, the markers, the states.

## Verdicts and causes

| Verdict | Meaning |
|---|---|
| **FOLLOWS** | The machinery does what O expects. |
| **DEPARTS** | It does something else. |
| **INVERTED** | A departure that does the opposite of its words. Ranked first. |
| **INERT** | It can run but nothing makes it run where it is due. |
| **ASSERTED** | No code owns it; only prose says it happens. |
| **UNREACHED** | A link it depends on broke, so it was not tested. |
| **AMBIGUOUS** | The premise does not fix what to expect (often a word the glossary leaves to the owner). |

| Cause | Remedy lies in |
|---|---|
| **WORD** | A name that misleads: rename at the owner of the link. |
| **BEHAVIOUR** | The code: change it. |
| **EDGE** | Absurd only at a reachable extreme. |
| **COMPOSITION** | Each link sound, the chain absurd. |
| **STALE-PROSE** | The project's account was superseded: fix N. |
| **DELIBERATE** | Documented, with a safeguard and an owner ruling or decision behind it. |

**Rank, worst first:**
1. INVERTED, then DEPARTS on the ordinary path.
2. EDGE and COMPOSITION failures at a reachable extreme.
3. INERT.
4. WORD defects and AMBIGUOUS links.
5. ASSERTED links: a defect only where the PR or the owner's words claim the mechanism exists.

## Guardrails

- Premise first, prediction second, the project's account third, code fourth.
- Report the first break on each chain and on each independent branch.
- A hand-built act is evidence of EXECUTES only.
- Absence is a claim: state it only after the search that would find it.
- It is not an evidence verdict. Whether a figure, source, tier or determination is right is the stages' work and the
  antagonist's; values and doctrine are the owner's.
- It does not build the missing mechanism (`CLAUDE.md` §8). It says what is missing and what wrong thing reaches the
  book without it.
- A scratch copy is not the canonical database: say which world the run used.
- It adds no table, check, registry entry or audit directory, and runs no second round. The report goes in the reply.
  A measured defect is filed as a `gaps` row (`add-gap`, through the ordinary write path) only when the owner asks or
  at a batch close; a question of premise goes to the owner.
