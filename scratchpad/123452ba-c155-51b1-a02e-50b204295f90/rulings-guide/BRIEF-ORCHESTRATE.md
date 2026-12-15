# Orchestrator brief: reconcile six adjudications into the owner-rulings guide

You are the Opus-class orchestrator. Collection and adjudication are done. Your inputs, all in
`/home/user/guidebook/scratchpad/123452ba-c155-51b1-a02e-50b204295f90/rulings-guide/`:

- `REQUIREMENTS.md` (the owner's instructions for this guide and what they imply; read first)
- `BRIEF-ADJUDICATE.md` (what the six adjudicators were asked; the 14-question test set)
- `adjudicated-C1…C6-*.md` (six adjudications of the verified entries, split by topic)
- `cluster-C1…C6-*.txt` (the verified entries: the owner's exact words, dated, with `src`)
- `collect-*-notes.md` (23 collectors' notes: threads, reversals, corrections)
- Current doctrine, which the guide must be **commensurate with**: `/home/user/guidebook/CLAUDE.md`,
  `governance/glossary.md`, `governance/mission-and-epistemics.md`, `governance/tier-system.md`,
  `governance/evidence-architecture.md`, `references/project-standards.md` (tail, for the latest rulings).
  Use `grep -r`/`git grep`, not the Grep tool, for `sessions/`, `audits/` and `references/search-log`.

## The task

Write `/home/user/guidebook/governance/owner-rulings-guide.md`: a high-level reference of the owner's rulings, so that a
future session can **answer from his earlier words the kinds of question it would otherwise put to him again**, and put
to him only what the record leaves open. The owner's instructions, quoted:

> create a high-level guide of my rulings to be used as a reference going forward to help you resolve these questions of the same type you keep asking. Ensure this guide is commensurate to most current Claude.md and doctrine etc. … I expect there to be very prominent through lines and threads dating back to project start
> Remember that this will be a supplement to doctrine, Claude.md, skill text, etc. Please ensure that it will be used regularly alongside glossary for rigour.

## Required shape (≈ 5,000 to 7,500 words; dense; tables where they help; Canadian English)

0. **Head (≤ 250 words).** What the guide is; **precedence** (it supplements and never overrides `CLAUDE.md`, `governance/`,
   skill text, or a later owner statement: those win, and CLAUDE.md rule 0 means a live owner statement beats every
   ratified record); **how to use it** (before putting any question to the owner, find its type in §2; if the record
   settles it, apply it and cite it; if not, ask, numbered OD-n, framed by consequences for the book; read it with
   `governance/glossary.md`, which fixes what a word means and which this guide never redefines); the standing of each
   kind of entry (RULED, ANSWERED, INSTRUCTION; "reported" = a recorder's sentence, supporting only; recorder's reading =
   unratified); "no hand-typed counts".
1. **Through-lines.** The prominent, long-lived threads since project start (the six adjudications' lines, merged and
   ordered by prominence), each with its dated development in the owner's exact words.
2. **Rulings by question type.** The lookup table: `question type → ruled answer (owner's words, date, src) → standing →
   superseded/narrowed by → carried in (CLAUDE.md rule / glossary entry / skill)`; grouped by territory (purpose and simplicity;
   evidence, tiers, markers, co-production, verification; model, lens, determination, terms; research, language, scope;
   database and render; process and how to work with him). Order within a group by how likely a session is to ask.
3. **What keeps going wrong.** The owner's recurring corrections of assistants, as pattern → dated words → standing
   instruction. This is the section most likely to prevent the next wrong question.
4. **Worked application, 2026-12-14.** The 14 test-set questions (OD-143 to OD-156) plus OD-92, OD-99, OD-100:
   for each, which rulings settle it (cited) and what a session should do, or `OPEN` with what only the owner can
   rule. Do not decide for the owner what the record leaves open.
5. **Open and in tension.** (a) Questions the record leaves to the owner, numbered from OD-157, framed by consequences.
   (b) **Tensions between owner statements** that rule 0 cannot order (same-day, or two live rulings): name both with
   their words and dates and say which one the guide treats as the working reading and why; for example "translation runs
   before judgment" (2026-11-20) against "a foreign language can decide an answer before English exists" (2026-12-14); "only
   where there is literature" against research "in all listed jurisdiction languages"; evidence to judgment one-to-one or
   one-to-many; whether a code value's lens is set at evidence or at judgment. (c) **Where the guide differs from current
   `CLAUDE.md`, glossary, doctrine or skill prose** (stale prose, a ruling not yet carried, an owner statement still credited
   to him that he disowned): list each with both sources; do not edit those files.

## Rules

- Reconcile; do not average. Where adjudicators disagree, go to the entries in the cluster files and the sources, and
  apply rule 0. Where an entry sits in the wrong cluster (several adjudicators noted strays), use it where it belongs.
- Every ruling is anchored: `[date; src]` and, where the owner's words are quoted, **exact words copied from the cluster
  files or sources** (a script will check each quoted string against the entries and sources; a quote it cannot find is a
  defect). Quote the operative sentence; do not paraphrase inside quotation marks. For `owner-messages-*.txt`,
  `claude-md-*.txt`, `pr-corpus.txt`, `commit-messages-owner.txt` cite `scratchpad/123452ba-c155-51b1-a02e-50b204295f90/rulings-guide/<file>:<line>`.
- Never extend a ruling past its words; state the narrowest reading and mark a wider one `[reading, unratified]`. A
  `reported`-only entry never settles a question alone.
- The guide **points** to rules in CLAUDE.md and the glossary and does not restate them (rule 5: one home per fact). Where
  a ruling is already carried there, say so in one clause and cite the rule or entry.
- No hand-typed counts of anything the repository can compute; no volatile facts (database state, versions, open PRs).
- Write only the guide (and nothing else); no git operations; do not edit CLAUDE.md or any other file.
- Reply (≤ 250 words): the path, the through-lines, the tensions you found, the questions left open (with OD numbers),
  the places the guide differs from current doctrine, and any `[GAP]`, `[CONFIDENCE]`, `[ASSUMPTION]`.
