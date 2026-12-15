---
name: stage-efficiency-review
description: >
  Efficiency pass over the project's own apparatus (scripts, schema, checks, skills, hooks), taken one pipeline
  stage at a time in spine order: as little machinery as possible for the same behaviour and the same data
  integrity, each fact in one home, nothing typed that the schema or code can compute, each stage holding only
  its own data. It owns no test of its own beyond a clarity read: it sequences CLAUDE.md section 8's removal
  ladder, rules 4, 5, 7a and 8, the Python style rules and the standard /simplify, holds every repair to a
  no-regression acceptance rule, and records what it reviewed so an unchanged subject returns NOTHING TO DO.
  Use for: "efficiency pass", "efficiency review", "can we get the same behaviour with less code", "is this
  stage minimal and centralised", "what machinery can go", "why does this keep finding something new". Not for
  research rows or doctrine (owner's), a diff just written (/adversarial), a premise (premise-check), a
  contract run (run_checks.py), or run time.
---

Status: PROPOSED (requested 2026-12-15; unratified). Invocation: `/stage-efficiency-review [stage ...]`. Naming stages
limits the run; naming none runs every stage and the closing pass.

## The standard, and who owns each part of it

The owner's words, which fix the vocabulary (`governance/owner-rulings-guide.md` T1): *"as little code as possible
without sacrificing data integrity"* (2026-08-18); *"the minimum code possible to perform the action correctly"*
(2026-11-06); *"a simple project where we build as little machinery as possible to enact our goal"* (2026-11-25);
*"the more exceptions we have the more complexity we guard against which is the more we spiral"* (2026-11-20).
Data integrity outranks minimality: a writer that refuses what it should, a typed column in place of a convention
and a test that can go red are not waste (`CLAUDE.md` section 8).

**This skill owns the SEQUENCE, the ACCEPTANCE rule, the END POINT and the clarity read.** Every other rule is read
at its owner, at the row, each run. Never copy a rule, count or threshold into this file. For Python, which is most
of the subject, the owner is `.claude/rules/python.md`: it is the test of how the code is written, and the stage
passes below are the order in which it, and the project rules beside it, are applied.

| property | the question | owner of the test |
|---|---|---|
| MINIMAL | is there a smaller way to the same behaviour? | `CLAUDE.md` section 8: the burden of proof and the ladder (do nothing and say why; change a rule or convention; reuse; delete the cause; only then add the smallest code); the standard /simplify for the inside of a file |
| CENTRALISED | does each fact live in one cell, named by the stage that owns it? | `CLAUDE.md` rule 5 (point, do not copy), section 4's one-value-per-cell rule; `joined_cells_census.py` |
| DERIVED | is anything typed that the schema, the code or the registry can compute? | `CLAUDE.md` rules 7, 7a and 8; `derived_not_curated_audit.py` and its stated limits |
| MODULAR | does a stage hold only its own data and reach earlier ones by pointer? is the code core-and-edge? | `CLAUDE.md` section 3 (what each stage holds; a cross-stage view is the pointer and is protected); `.claude/rules/python.md` |
| CLEAR | can a newcomer find what a unit does and where its inputs come from? | this skill (L4) |

Other owners it calls and never restates: caller sweeps (rule 4; the `repo-sweep` agent); counts (the `db-census`
agent; rule 7a); what makes a check vacuous (section 5a); the check inventory (`governance/check-registry.yaml`,
`run_checks.py`); research and tooling ship apart (rule 10); when suites run (section 1); an independent critic
(`/adversarial`, the `antagonist` agent); how work is divided (`governance/orchestration.md`); what only the owner
rules (section 8, T2, T14 of the rulings guide).

[ASSUMPTION: CLEAR is a property here because the Python style rules and "agile and lean" (2026-11-06) ask for
legible code; no ruling names it. Where CLEAR and MINIMAL conflict, CLEAR wins. Basis: the source skill's reading
and `.claude/rules/python.md`.]

## The subject

Layers 0 to 2 of `CLAUDE.md` section 3: `scripts/`, `schemas/`, `.github/`, `skills/`, `.claude/`, and
`governance/check-registry.yaml`; and the schema the migrations define. **Never the subject:** rows and anything that
carries them (Layer 3 and 4: `scripts/migrations/data_*`, `references/`, `decisions/`, `sessions/`); doctrine and
process text (`CLAUDE.md`, the glossary, the contract's prose) beyond a proposed correction, which goes to the
owner as the next OD-n; and a committed migration, which is immutable (rule 3), so a schema repair is a new
migration and ships in a tooling-only PR (rule 10). The standard is not applied to this skill in the run that uses it.

**A unit's stage is judged, never stored.** The contract has no table-to-stage map (`scripts/dbcore.py` says so);
a list of one would be rule 8's anti-pattern. Derive what can be derived and name the judge for the rest:

- a check: its registry `basis` (a stage id, cross_stage, `hygiene` or none);
- a table, view or column: the section 3 table's "Holds" column, against the live schema (`sqlite_master`);
- a verb or script: the stage of the tables it writes, read from the code;
- a unit with no single stage (shared writers, the runner, migration tooling, hooks, skills spanning stages): the
  **closing pass**.

```
python3 - <<'PY'
import yaml, collections
g = collections.defaultdict(list)
for c in yaml.safe_load(open('governance/check-registry.yaml'))['checks']:
    for b in ([c['basis']] if isinstance(c.get('basis'), str) else c.get('basis') or ['unattributed']):
        g[b.split('/')[0]].append(c['id'])
for s, ids in g.items(): print(s, ids)
PY
```

The stage ids are those of `governance/pipeline-contract.yaml`; its "re-entry" carriers are in use by ruling and are
never a copy (a backward edge is normal, section 3).

## The sequence

| step | does |
|---|---|
| **0 FRAME** | name the subject; install deps (section 1); compute the scope (END POINT); empty means **NOTHING TO DO**: stop before reading code. Work on a scratch DB (section 4) |
| **1 to 7: one pass per stage, spine order** | the stage pass below, for each stage the scope reaches |
| **8 CLOSING PASS** | the same pass over units no stage owns, last, because stage passes delete callers and what they delete makes shared code dead |
| **9 CLOSE** | the diff-scoped gate once (section 1), `--selftest` after any rename or removal; a red re-runs the failing check only; a repair the red traces to is reverted and becomes a residual |
| **10 RECORD** | the reply, and the trailer line in the last commit |

**Why spine order.** Base is what every other stage points into: a base unit that goes forces a sweep of every
later one, so base is settled first. Thereafter the rule 5 question ("does this stage hold a fact an earlier stage
already holds?") has its answer ready, because the earlier stages are settled and their homes are known.

**The stage pass.** Findings are frozen at the start of the pass, so a pass never re-reads its own repairs and a
later stage reads the tree as the earlier ones left it. Within a pass:

1. **INVENTORY** (read-only, derived, never stored): the stage's tables and views, the verbs that write them, the
   readers, its registry checks, the skills, commands and agents that name them. Hand mechanical sweeps and counts
   to `repo-sweep` and `db-census`. Parallelism is inside a stage (one finder per group of units), never across
   stages: a later stage's findings are stale until the earlier repairs land.
2. **FIND**, by the tests below, over the scoped units. A finding names the unit, the test, and the evidence.
3. **REPAIR by the ladder**, one attempt per finding; the standard /simplify after the ladder, over the stage's
   scoped files (the ladder removes whole units first, so /simplify never polishes what is about to go). Its edits
   are judged by ACCEPTANCE like any other: it does not know rules 4, 5 and 8, and a "reuse" that imports across
   stages, or a fold that removes a refusal, is reverted.

| test | a finding is |
|---|---|
| **M1 earned** | a unit nothing reads, or whose absence reaches nothing in the guidebook (section 8: state what wrong thing reaches the book without it); a check that examined nothing after a real batch. A 0-row object or a zero-subject pass is unproven, not clean, in both directions (rule 4, section 5a) |
| **M2 second home** | a column or table copying an earlier stage's fact; a typed list beside a CHECK, an ordering, an identifier or a derived set (rule 8); a joined cell (section 4). A parity check beside a copy is not a repair |
| **M3 typed that can be computed** | a literal, threshold, list, glob or sentence that could be wrong tomorrow with nothing going red (rule 7a), including a figure in a registry `note:` or `no_floor:` |
| **M4 reuse** | two units doing one thing where a second use already exists; otherwise left to /simplify |
| **M5 python.md** | any rule of `.claude/rules/python.md` broken by a scoped Python file: see the next section |

**Python: `.claude/rules/python.md` is the test, and this skill adds only the order, the stage, the acceptance rule
and the record.** Read the file at the start of each run and test each of its rules by name; a finding quotes the rule
it breaks. Each rule falls under a test already above, so it takes that test's repair:

| rule of python.md | falls under | repaired when |
|---|---|---|
| a path or setting that has a home is read from it | M2, M3 | always: it is a retyped fact, not a restructure |
| a registry only where two implementations exist, never beside one that lists the same things | M1, M2 | always: delete or merge into `governance/check-registry.yaml` or the existing home |
| a class hierarchy or a base class where a dict of callables serves; an abstraction without a second use; a dependency the standard library covers | M1, M4 | always, by deletion or inlining, if H1 holds |
| a test that cannot go red, or one that patches where a fake passed as an argument would do | M1 | the first always; the second when the file is otherwise changed |
| core pure, I/O at the edge; dependencies passed as arguments; no globals, singletons, module-level mutable state or import-time effects | M5 only | **only in code the pass already changes.** The file is no warrant to restructure a script that works, so elsewhere the finding is a residual, recorded and not repaired |

What `.claude/rules/python.md` left out of the owner's 2026-12-14 draft (a dataset catalogue, a config folder, a
bootstrap module, numbered data folders) is never a finding (OD-157, delegated 2026-12-15). For the count, a residual M5 finding stays in the M5
column and is not owed by anyone (E1).

**L4 · the clarity read** (the one rule this skill owns). Open a scoped file cold and try to answer: *what does it do,
and where do its inputs come from?* A finding quotes the lookup, says where the reader looked and why it failed;
"this feels unclear" is dropped. Rank files by cyclomatic complexity from a throwaway `ast` probe, to decide where to
look first and nothing more. It runs last in each pass, on scoped files the pass did not edit.

## Deleting, and what proves it

- **Code, checks, scripts, dead tables and views: delete on evidence; no owner gate** (section 8; T1). Record the
  evidence in the commit.
- **The evidence is the sweep, and it has a subject.** `grep -r` or `git grep`, not the Grep tool, which cannot see
  `.ignore`d paths; `sqlite_master`; the skills, commands, agents and the registry (rule 4). A caller written in
  skill prose is invisible to a call graph; sweep prose. Name the sweep that could have found a caller and did not.
- **A file that holds data is diffed against the table that replaced it before it goes** (ledger 2026-08-23): a
  referent scan proves only that no code reads it, never that nothing is in it.
- **A view that spans stages** is the pointer; ask which stages it spans before any deletion (section 3).
- **A column a committed data migration inserts** is dropped only by the ordered route in rule 5; grep
  `scripts/migrations/data_*` first.
- **Content and doctrine** (tiers, taxonomy, jurisdiction, mission, the book's text) are the owner's. Propose; never
  edit.

## ACCEPTANCE

**H1 · same behaviour and the same data integrity** (a hard constraint, never traded against a count).
The control, run on a scratch copy: the canonical DB's sha256 does not move; every writer refusal the repair could
reach still fires (the two refusals deliberately absent stay absent, section 4); the stage's registry checks give the
same verdict **and examined something** (section 5a). For a deletion, the control is shown able to see the unit: ask
whether the check that stays green could have gone red on the defect in front of you, and plant one in a scratch
worktree if it could not say. For a schema repair, `migrate_db.py --rebuild` reproduces it. Row-count checks do not
see an UPDATE (rule 3): compare rows where rows are the behaviour.

**H2 · nothing newly typed.** The repair turns no value its code reads from its home into a literal. Read the diff;
a passing audit accepts what it was built to accept.

**The reduction test.** A change offered as a reduction deletes more than it adds (the section 8 measure), and the
number of places a reader opens to predict the behaviour does not rise (relocation is not reduction). A placement or
conformance fix is not held to the line count, and there is no net-negative requirement on a PR (section 8).

**Accepted** only if no property's count rises and at least one falls (for L4, the named lookup becomes answerable).
Counts are per property, componentwise: never summed, weighted or reported as a grade. A repair that fixes one and
worsens another becomes a residual with its reason. A repair that adds a check, table, verb or script is not accepted
from inside this pass; if the answer to "what reaches the book without it" is about the apparatus, it is not built.

## THE END POINT

**E1 · Scope comes from recorded tree hashes, never a remembered verdict.** A run that commits repairs and covered
every stage puts one line in the body of its last commit (the subject keeps rule 1's form), read from the index just
before committing:

```
T=$(git write-tree)
echo "Efficiency-Reviewed: scripts=$(git rev-parse $T:scripts) schemas=$(git rev-parse $T:schemas) \
skills=$(git rev-parse $T:skills) claude=$(git rev-parse $T:.claude) \
registry=$(git rev-parse $T:governance/check-registry.yaml) \
std=$(git rev-parse :skills/stage-efficiency-review_SKILL.md)"
```

The next run reads the newest line (`git log -n1 --grep='^Efficiency-Reviewed:' --format=%B`). It survives a squash,
because it records trees; it does not deepen a shallow clone, so a missing line means the whole subject, once. A
**partial run writes no line**, since the line would claim stages it did not read. **NOTHING TO DO** when each path's
`git rev-parse HEAD:<path>` equals the record and `std` matches. Otherwise the scope is, per directory:

```
git diff --name-only <recorded-tree> HEAD:scripts -- . ':!migrations/data_*'
```

A recorded tree this clone lacks, or a changed `std`, widens that path (or the subject) to the whole, once. A finding
is in scope if it sits in a scoped file, has an endpoint in one (a caller, a duplicate pair, a second owner), or
concerns a name on a line the same diff removed. A violation outside scope is not owed by anyone, so the pass never
becomes a standing queue. It cannot see a violation that arises from a change outside the subject (a doctrine
change, a vocabulary in the database); ask for a whole-subject run.

**E2 · One attempt per finding; one round** (the request is the scope). Re-measuring after a repair (the cheap
instruments on what it touched) is not re-reviewing; judgment findings are not re-read. The pass terminates because
every accepted repair lowers one count and raises none.

**E3 · No rule growth from inside.** An observation that breaks no rule is a candidate rule: look it up in the rulings
guide first; if it survives, one numbered OD-n (T14: spend his attention sparingly), and never again once asked.

**Why it cannot run indefinitely.** Over an unchanged subject the runs are any number of no-ops, then at most one
repairing run, then NOTHING TO DO. A run that commits nothing changes nothing.

**The honest limit.** Whether a shorter program with the same behaviour exists cannot be computed. The end point is
never "the code is minimal"; it is *every frozen finding in scope got one attempt, every accepted change preserved
behaviour, and the post-repair trees are recorded.*

## THE REPLY, AND WHAT THE PASS MAY NOT PRODUCE

The reply is the deliverable: per stage, per property, the count before and after; residuals with reasons; the
control shown for each deletion; candidate rules routed; assumptions and what was not reached, tagged. **No new
document, check, audit, table, verb, script, threshold or score; no edit to doctrine to make a repair fit; no skipped
or weakened test; no PR watching or scheduled check-in (rule 9).** Research and tooling ship apart: a pass that
touches the schema opens a tooling PR and carries no rows.

## What would show the pass did not run

| the claim | shown false by |
|---|---|
| "NOTHING TO DO" | a source file was opened, or a recorded tree was compared with anything but `HEAD:<path>` |
| "the scope is the delta" | scope taken from a commit range or a remembered verdict |
| "a repair was accepted" | a count rose, none fell, or H1 or H2 fails |
| "same behaviour" | the control was not shown able to see the unit, or its checks examined nothing |
| "nothing depends on it" | the sweep missed `.ignore`d paths, `sqlite_master`, skill prose or the registry |
| "clear" | no failed lookup was quoted, or the repaired file was re-read for new findings |
| "nothing found" | no named failed test, only an absent finding |

If this skill conflicts with `CLAUDE.md`, the owner-rulings guide, the contract or the owners named above, they
win; correct the skill.
