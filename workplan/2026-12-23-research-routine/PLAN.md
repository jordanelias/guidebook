# A research routine, an issue register and logged hand fixes

Proposed 2026-12-23. **Built:** steps 1 and 2 of section 6 (migration 180 and its rows), step 3 (`python3 scripts/db.py next-run`), step 4
(rehearsed 2026-12-24; section 5 says what each path showed) and the standing instructions of a run (`.claude/commands/research-run.md`). Step 5's three runs
are done. **Not built:** the schedule (step 6), which is the owner's to create. Section 1 describes 2026-12-23. Figures were read on the day they
were written; re-run the command beside one before relying on it.
The owner's words this answers: `references/project-standards.md`, "Owner statement 2026-12-23".

**Economics is out** (owner, 2026-12-23: "Ignore all economic findings at this time."). The routine does not search the
economics topics, records no economic finding, and repairs nothing that exists only to hold one.

## 1. Where things stand

**The research tools exist; the walk through all topics does not.**

- The work list (`python3 scripts/db.py worklist`) walks 21 parameters across 46 language and jurisdiction pairs: 966
  units. 942 have no attested word for the parameter in that language, 14 are unsearched, 10 are open, none is finished.
- It does not walk topics. There are 103 live topics (slugs); 9 have any logged search
  (`select count(distinct slug) from search_executions`). A topic that has produced no parameter is never offered.
- Three trial runs on one parameter in English each took roughly one to one and a half hours. None finished a unit.
  They recorded no figures, by design: extraction was outside the trial.

**Problems are recorded, but scattered and not counted.**

- Tool refusals: 607 lines across 21 sessions, 456 with no recorded outcome. The commonest one occurred 38 times in
  five sessions (`python3 scripts/audit/refusal_register.py classes`).
- Hand fixes: logged in four different file shapes under `scratchpad/`.
- The gap table holds 178 open software entries among its other gaps.

**Failing now** (run 2026-12-23):

- The research gate over all data (`research_batch_dod.py --all`), on its economics rule only: two searches carry
  economic findings in prose and there is one economics row. The finding is left alone; the rule is switched off in
  step 2 so that the gate can pass.
- Merging two duplicate parameters is refused when either has gaps; two of 238 tests fail on it
  (`scripts/tests/test_scan_contract.py`).
- The author check over all sessions fails: 7 sources have a stored name or title not found in what was fetched
  (`retrieval_log.py --verify-authors --all-sessions`).
- The research protocol audit fails (`research_protocol_audit.py`); the cause has not been read.

## 2. The routine

### 2.1 Three kinds of work: cover once, then deepen

| Work | One item | Count | What it yields |
|---|---|---|---|
| **Jurisdiction** | One jurisdiction: its disabled people's organisations and occupational therapy bodies first, then its standards and codes, each read once against every parameter | `next-run`, "left" | Current instruments, their figures, and the local words for each concept, which unlocks the 942 units that have none |
| **Topic** | One topic in one language: lived experience and co-production, reviews, standards evidence, professional guidance, controlled research | `next-run`, "left" | Sources, new concepts, new parameters |
| **Parameter** | One parameter in one language and jurisdiction, searched until it stops finding anything new (the rule already built) | 966, growing with each new parameter | A defensible statement that research is exhausted there |

Coverage comes first (owner, 2026-12-23): runs alternate a jurisdiction with topics in its language or languages
until every jurisdiction and every topic-language item has been done once. Parameter work to exhaustion starts after that.
The topic count leaves out the 7 economics topics of the 103.
As built, a jurisdiction is done once in each of its primary languages (Canada in English and in French), so there are more jurisdiction items than
jurisdictions, and one more topic is left out because it is about grants. `db.py next-run` prints what is left of each.
Jurisdiction work goes first because it needs no earlier find.

**Order of jurisdictions** (the owner's groups, 2026-12-15): first USA, GBR, AUS, CAN, DEU, NOR, SWE, ISO, EU; then
FRA, CHE, NLD, DNK, FIN, BEL, IRL, ESP, ITA, PRT; then JPN, SGP, NZL, KOR, CHN; then UN and TWN (their place is a
delegated choice). Topics: those already holding sources or open gaps first.

### 2.2 One run

A run is one session, one branch and one pull request.

1. Stop if an earlier research pull request is still unmerged (two at once would mint the same source numbers).
2. Open the session on a scratch copy of the database. Read the open register entries for the tools the run will use,
   with their earlier fixes, so a known problem is not rediscovered.
3. Take the next item from a queue computed from the database. No hand-kept list.
4. Search. Write the expectation first, log every search, keep the empty ones.
5. Admit only what was retrieved. Read each source whole, against every parameter, not only the one searched for.
6. Judge everything admitted in this run: record each figure and provision with its identity, ICF and access-need
   lenses; adjudicate each new term; translate, with review by a second instance; grade how well the people studied
   match the people served.
7. Sort: link dependent figures, record conflicts, file gaps, send new leads back to the queue.
8. One independent critic. Repair what it sustains, or record the dispute.
9. Load the run's problems and fixes into the register, run the checks, open the pull request, and report by stage,
   table and row.

The run stops at judged, linked evidence. Determinations and page rendering belong to later curation sessions.
`[ASSUMPTION: "everything judged and sorted out" means this — determinations are not computed until the specification stage, ruling of 2026-12-04]`

**Size.** One jurisdiction, or a fixed number of topics or parameter units. Start small and set the number from the
first three runs.

**One blocked item never stops a run.** It is logged, set aside and the next item is taken. A question only the owner
can answer is handled by the more cautious reversible choice, tagged, and listed in the report.

**Model.** Opus for the whole run, at least in the first cycle. Lens judgments and hand fixes need it anyway, and a
cheaper searcher would mean a second reading of its judgments.

## 3. The issue register

**Reuse the gap table as the register** (the ruling of 2026-11-20 already files open issues there), and add two tables.

| Table | One row is | Holds |
|---|---|---|
| `gaps`, software category (exists) | One distinct problem | Description, priority, open or closed, what resolved it |
| `gap_occurrences` (new) | One time it happened | Register row, session, time, the exact message, the command, what was held back |
| `gap_handfixes` (new) | One cell changed by hand | Register row, occurrence, session, model, table, row, column, value before, value after, statement run, reason, result of the recheck |

A view shows one line per problem with the **count** of occurrences, the sessions, and the first and last date. The
count is computed from the rows, so it cannot drift.

- **Same problem again.** The refusal tool already reduces a message to its shape (numbers and identifiers removed).
  A message with a known shape is filed under the same register row. Opus closes two rows that are one fault as
  duplicate and original; nothing is deleted and both counts are kept.
- **Capture.** Each problem is written to a file in the session folder the moment it happens, so an abandoned run
  still leaves it. At the end of the run the file is loaded into the tables; loading twice adds nothing. Writer
  refusals and crashes are already captured. To add: the five scripts that keep nothing today (migration, migration
  capture, retrieval, full text, page image), failing checks, blocked retrievals, denied or unavailable tools, and
  faults the critic finds in a tool.
- **Not every entry is a fault.** A correct refusal is closed as such. If it keeps recurring, the count shows a tool
  or instruction that invites the mistake.
- **Backfill once** from the 607 refusal lines and the hand-fix logs. Sort the 178 open software gaps: those that are
  machinery problems stay as register rows; the rest are left as they are.

## 4. Hand fixes by Opus

When something fails, the run hands an Opus instance the register row, earlier fixes for it, the failing command and
message, and the saved source. It does one of three things:

1. The call was wrong: correct the call. No hand fix.
2. The content is right and the tool cannot take it (no field, no verb, or a faulty check): fix it by hand on the
   scratch copy, and log every cell before and after. It reaches the real database only by migration.
3. Unsure: set it aside, log it, move on.

The critic rereads every hand fix in that run.

**Never by hand:** getting past a rule that is correctly enforced; a source's tier; a new identifier or category
value; an adversarial finding; any author, title or figure not present in something fetched; a committed migration;
the database directly. These are the standing rulings on failed writes (2026-12-02, 2026-12-07).
`[ASSUMPTION: "errors/issues/blocks" is read within those rulings, not as widening them]`

**Code is not fixed during a research run.** Separate repair sessions take the register's highest counts, with tooling
merged before further rows (the existing rule). Suggested rhythm: after every five research runs.

## 5. Working in every direction

| What turns up | Goes back to | The next step that reads it (rehearsed on a scratch copy, 2026-12-24) |
|---|---|---|
| A new word in a source | Vocabulary, by adjudication | `next-run`: a phrase no one has adjudicated is listed until it is |
| A word in a standard's definitions | Vocabulary, with its address | `worklist`: an attested form gives the unit a word to search with |
| A source's reference list, or who cites it | Search | `next-run`: a lead is listed with the topic it was sent to, `REHOME` included |
| A gap, or a thinly supported figure | Search, naming the gap | `worklist` names the gap and drops it once a counted search has named it. A gap with no parameter is listed only beside its topic or jurisdiction while that is owed: **open problem** |
| "Absent" with no tested value | Search, by follow-up | `next-run`: listed until resolved |
| A figure only skimmed | Full reading | `next-run`: listed by source until its method is amended, which now needs a full reading on record |
| Figures that depend on or contradict each other | Links and conflicts | `cell-status`, at synthesis |

## 6. Order of building

| Step | What | Done when |
|---|---|---|
| 1 | Register: two tables, a view, a loader, capture in the five silent scripts, backfill | A known repeated refusal shows one line with its true count |
| 2 | Repair the failing items in section 1, switch off the economics rule of the gate, and write the owner's priority groups into the database (no jurisdiction holds one yet) | The gate and tests pass, so a new failure means something |
| 3 | Queue: add jurisdiction items and topic-by-language items; show sources awaiting judgment, skimmed figures and follow-ups | One command says what is next, for all three kinds of work |
| 4 | Rehearse every path (section 5) | Each row written is read by the next step |
| 5 | Three supervised runs started by hand, one of each kind, the jurisdiction one in a language other than English | Run size, time and register contents are known |
| 6 | Schedule it | |

Steps 1 to 3 are code, in pull requests separate from any research rows.

**Scheduling.** Claude Code calls these scheduled tasks (formerly routines), in research preview
([docs](https://code.claude.com/docs/en/routines)). The owner creates one at claude.ai/code/routines; sessions here
are set to refuse creating one. Each run is a new session on a fresh clone, on a `claude/` branch, at most hourly, with
the model chosen on the task. It should use the "Research" environment, which has unrestricted network access; the
Default environment would block most publishers and standards bodies. A run can stall waiting for approval if its
safety check blocks repeatedly. That the project's own subagents work inside a scheduled run is assumed, and step 5
should confirm it with a manually triggered run of the task.

## 7. Scale

There are 26 jurisdictions, some in more than one language, over 1,300 topic items (`next-run` prints both) and at least 966 parameter units, and a finished unit needs about
eight counted searches at the least. At one unit per run, as in the trials, the whole is well over a thousand runs.
Runs must therefore carry many items each, and the pace is set by how often pull requests are merged, since only one
research pull request is open at a time.

## 8. Decided

- **OD-161** (owner, 2026-12-23): three runs by hand, then daily. Sessions may be spawned for those runs.
  `[ASSUMPTION: the owner merges each run's pull request before the next starts — the question of who merges was not answered]`
- **OD-171** (owner, 2026-12-23): cover everything once first.
- **OD-173** (owner, 2026-12-24): one run an hour.
- **OD-174** (owner, 2026-12-24): a run's pull request is merged once its tests pass, after an Opus adjudication and
  quality-control pass whose fixes are filed under their register rows.
- **Orchestration** (owner, 2026-12-24, after OD-174): the orchestrating session starts the runs and does all merging. No
  scheduled task is needed; this replaces step 6 of section 6 and the assumption under OD-161 above.

The three runs by hand start before steps 1 to 4 are built. What they meet is kept in the session files that the
register will be loaded from, so nothing is lost by the order.
