# Adjudicator brief: the owner's rulings, one topic cluster

You are an Opus-class adjudicator. Twenty-three collectors extracted the owner's own words from the repository's
ledger, sessions, decisions, audits, workplan, PR text, commit messages, CLAUDE.md history and his typed messages
(September to December 2026). A script confirmed that each collected quote is an exact substring of its source. The
entries are split by their first tag into six clusters. You adjudicate **one cluster**. A final orchestrator will
reconcile the six of you, so write for that reader and stay inside your cluster, noting cross-cluster dependencies.

## Why this exists (the owner's instruction, quoted)

> Please fan out across previous audits and PRs to create a high-level guide of my rulings to be used as a reference going forward to help you resolve these questions of the same type you keep asking. Ensure this guide is commensurate to most current Claude.md and doctrine etc. Opus to adjudicate, reconcile and orchestrate after collecting of rulings.
> I expect there to be very prominent through lines and threads dating back to project start
> Remember that this will be a supplement to doctrine, Claude.md, skill text, etc. Please ensure that it will be used regularly alongside glossary for rigour.

So the guide helps a future session **answer, from the owner's earlier words, the kinds of question it would otherwise put to
him again**; it is a supplement to `CLAUDE.md` / `governance/` / skills, never above them; where it differs from them or
from a later owner statement, those win.

## Your inputs (read all)

1. Your cluster file `cluster-<id>.txt` in `/home/user/guidebook/scratchpad/123452ba-c155-51b1-a02e-50b204295f90/rulings-guide/`
   (entries sorted by date: `[date] (kind; tags; id; unit; src) Q: <owner's words> CTX: <what it answers>`).
   `kind=reported` means the surviving record is a recorder's sentence about the owner, not his words; treat it as
   supporting only, never as a ruling by itself, and say so.
2. `collect-*-notes.md` in the same folder (23 short files: recurring threads, reversals and narrowings the collectors saw,
   corrections of assistants). Read them all.
3. `/home/user/guidebook/CLAUDE.md` in full (current rules; rule 0: a live owner statement supersedes every prior ratified
   record it touches; a DR, RULE or ADOPTED directive is what a ruling changes, never an argument against it), and the
   parts of `/home/user/guidebook/governance/glossary.md` that define the words your cluster uses (a word marked
   OWNER DECISION NEEDED is open by the owner's own record). Use `grep -r`, not the Grep tool, for anything under
   `sessions/`, `audits/`, `references/search-log`: `.ignore` hides them.
4. If you must see a quote in context, open its `src` (path:line, relative to `/home/user/guidebook` or to the
   rulings-guide folder for `owner-messages-*`, `pr-corpus.txt`, `claude-md-*`, `commit-messages-owner.txt`). Do not
   search outside the sources for more rulings; collection is closed. Note anything you suspect was missed.
   `rejected.jsonl` holds 49 entries whose quote the script could not locate; ignore them unless you can locate the words.

## What to produce: `adjudicated-<id>.md` in that folder (≤ 3,500 words; dense; tables where they help)

**A. Through-lines.** The prominent, long-lived threads of the cluster, each as: a one-line statement of the principle;
its first appearance and later statements, **dated, in the owner's exact words** (copy from the Q fields, with `[date, src]`);
what it governs in practice. Order by prominence (how often and how emphatically he returned to it).

**B. Rulings by question type.** The kinds of question a session might be tempted to put to the owner in your cluster's
territory, each answered from the record: `Question type → the ruled answer (his words, date, src) → standing
(RULED, ANSWERED, INSTRUCTION, or recorder's reading) → what supersedes or narrows it → the rule or glossary entry that
already carries it`. Where two owner statements pull apart, **apply rule 0** (the later statement wins; a
narrowing is not a reversal; an owner statement later qualified by his own "not mine to decide" is open). Where the
record does not decide, write `OPEN: <what it would take>`, and never fill a gap with your own judgment.

**C. Test set.** The following questions were put to the owner this session; he replied (2026-12-14) that "every thing
you have asked for my decisions are covered by previous rulings and context", and gave four direct answers (the solid
circle is for high tier evidence provided; English not prioritised, research in all listed jurisdiction languages while
the book is in English; co-researchers as per academia; determination works from syntheses). For each question that
falls in your cluster's territory, state which rulings in the record settle it (cite), or say they do not:
 - OD-143 the 17 countries named in the language map but absent from the jurisdiction list (AR AT CL CO CR CY EC ET GH GT MA MX PE PH TH TZ UY): admit as scoped-out, name them? Tanzania's name form?
 - OD-144 where no direction of benefit is recorded, show the answer at ● with no number, hold it as a gap, or show the graded range?
 - OD-145 may a foreign-language figure decide an answer before an English rendering exists; show an unreviewed machine translation labelled?
 - OD-146 must co-researchers be named as credited people; may REF-01084 keep ● ?
 - OD-147 does the determination read recorded conflicts and connections?
 - OD-148 do two papers by one research team count as one basis?
 - OD-149 must a translation's reviewer be a separate session or instance from its translator?
 - OD-150 refuse a controlled-research search until lived-experience, synthesis and OT-guideline searches exist for the topic and language?
 - OD-151 what makes research on a topic "done"?
 - OD-152 show empty searches on the rendered page; list a parameter's searches only, or all under its topic?
 - OD-153 a single code value as the only source: shown at ◐/○ marked single-source, or hidden until two jurisdictions agree? code-only answer "provisional" or "stated" at ○?
 - OD-154 a spread of code values (e.g. 5 to 12 per cent): dissent shown side by side, or the normal set?
 - OD-155 a pair scoped out carries its reason on the record? next-work ordered by his P1, P2, P3?
 - OD-156 when a source is withdrawn or folded into another, do its claims show stale and hold the page back?
 - Also open and blocking: OD-92, OD-99, OD-100 (ramp gradient for mobility).

**D. What keeps going wrong.** The owner's corrections of assistants within your cluster: the pattern, the dated
instances in his words, and the standing instruction that follows from it. These are the entries that most help a future session.

**E. Hand-offs.** Entries that belong to another cluster (with src), rulings your cluster depends on, and any entry you
judged not to be the owner's words.

## Rules

- Every claim is anchored to an entry (date + src). Copy the owner's words exactly; never paraphrase inside quotation
  marks. Your own sentences are marked as yours by not being in quotation marks.
- Do not invent a ruling, merge two rulings into one that neither says, or extend a ruling past its words. State the
  narrowest reading, then mark a wider one `[reading, unratified]`.
- No hand-typed counts of entries (rule 7a); describe prominence in words.
- Canadian English. Write only `adjudicated-<id>.md`; change nothing else in the repository; no git operations.
- Reply (≤ 200 words): the file path, the five through-lines, which test-set questions your cluster settles and which it
  does not, and any `[GAP]`, `[CONFIDENCE]` or `[ASSUMPTION]` the orchestrator must know.
