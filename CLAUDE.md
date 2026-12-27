# CLAUDE.md — working guide for the Accessible Built Environments Guidebook

## Goal

The owner's goal, verbatim (2026-11-20): *"we research, we record, we verify we recorded things accurately, we
evaluate things in context with other related things, we synthesize then show"*.

**The project is simple** (owner, 2026-11-25: *"this is a simple project where we build as little machinery as possible to enact our goal"*; also *"Remember that this project is simple!!!"*). Meet the goal with the least machinery: §8's order applies to every task, and a table, verb, check or rule that the goal does not need is not built.

The project is a database that records research properly, and a pipeline that processes it; `base` is the owner's
request layer, standing where the owner would otherwise ask for a topic directly. The owner reads only English, so
three things are never to be got wrong:

1. **Fetch before you write any author, title or figure.** A bibliographic field is never written from memory.
2. **Translate before use, and keep the original beside every translated figure,** and show an English rendering
   that records who translated and who reviewed it, and when (`translations`; `db.py translations --show` prints each reviewed one beside its
   original); never English into `claimed_value` or `claimed_unit`.
3. **Co-1 co-producers are evidence and stay credited.**

Number every question put to the owner with the next `OD-n`, one continuous series, never restarting at 1, so an answer by number names one question (owner, 2026-12-14).

This file holds **process, workflow and rules only**; every volatile fact (counts, versions, CI state) is derived,
never stated. Where it disagrees with `decisions/DR-2026-08-19-research-restart-operative-instrument.md`, that
instrument wins and this file is what to correct — **unless a live owner ruling has superseded the instrument itself,
per rule 0, in which case the ruling wins over both.**

**What a word means is fixed in `governance/glossary.md`** (owner, 2026-12-07: the worked example and the statements
that follow it, `references/project-standards.md`). Read it before using or defining a term; where this file or
any other uses a word differently, the owner's statements win and the glossary names the stale sense.
**The owner's rulings are collected by question type, with their sources, in `governance/owner-rulings-guide.md`; read it with the glossary, and look a question up there before putting it to the owner.** It supplements this file and never overrides it or a later owner statement.

**Correction histories do not live here.** When a sentence in this file is found wrong, fix the
sentence and put the account of the error in the commit message; `git log -p CLAUDE.md` is the record.
This file is loaded into every turn, so every line of narrative is paid for on every turn.

---

## 1. Run these first

```
bash .claude/hooks/ensure-deps.sh                          # pydantic + jsonschema. DO THIS FIRST
python3 scripts/run_checks.py --list                       # registry + quarantine (runs nothing)
```

**Run suites rarely, and ask what they prove** (owner instruction, 2026-09-23: *"stop running suites
so frequently … interrogate their merits"*). Run the diff-scoped gate once, when the diff is ready to
open a PR — not while orienting, not after every edit:

```
scripts/preflight.sh                                       # gate your diff vs origin/main
python3 scripts/run_checks.py --changed-from origin/main --explain
python3 scripts/run_checks.py --selftest                   # AFTER ANY RENAME — see rule 4
```

Never re-run a check when nothing it reads has changed since its last run. Use `--battery <name> --kinds <kinds>`
(or `--battery <name> --changed-from origin/main`) to answer a targeted question: `--battery` alone exits 2, the form runs the
battery's checks of those kinds only (a misspelt `--battery` or `--level` name exits 2, and a selection that matches no check exits 2 as NOTHING-SELECTED; still read `selected N of M`), and `--all --battery <name>` runs the whole battery. Before trusting a green result, ask whether that check could have gone
red on the defect in front of you. A check that is red on untouched `main`, or one that examined
nothing, tells you nothing about your diff.

**Use the project's own agents and commands before general-purpose ones.** Agents in
`.claude/agents/`: `repo-sweep` for rule-4 caller sweeps and derived counts, `db-census` for row
counts and the UNWRITABLE set, `antagonist` for the adversarial pass on a data diff. Commands in
`.claude/commands/`: `/orient` to start, `/session-open` to open a batch, `/adversarial` after
substantive work, `/batch-done` as the only definition of "finished", `/research-run` for one whole research run
(what each research session runs). Before invoking a skill in
`.claude/skills/`, check that it does not presuppose the deleted item layer (see §7). Load a skill with the Skill tool, which reads it whole; a `sed` of its first lines is not a read.

**A fresh container has no `pydantic`, and without it the whole governance battery fails on
untouched `main`.** `ensure-deps.sh` exits 0 on failure by design, so check before you believe any
red result. `governance/check-registry.yaml`'s `batteries:` is the one home of the dependency
list; `ensure-deps.sh` installs it, here and in CI. PyYAML is already in the container.

**Once your change is on `main`, run `/refresh-dashboard`** (owner, 2026-12-25: the dashboard is to be
"automatically updated as things changed"). Nothing else updates it.

**A bare `run_checks.py --changed-from` does not run `--selftest`, and the selftest is where a rename
fails.** The registry encodes stage-qualified `basis: <stage>/<criterion>` refs; CI and
`scripts/preflight.sh` run the selftest first.

---

## 2. The rules that stop you

Each rule carries what enforces it. **"NOT ENFORCED" means you are the gate** — no check will catch
you, and the unenforced rules are where the defects recorded below actually occurred.

**0. A live owner statement supersedes every prior ratified record it touches, on contact.** Record
the supersession; never weigh the ruling against the paperwork it changes. A DR, a RULE, an ADOPTED
directive are what a ruling *changes* — never an argument against it. Numbered 0 because the rest of
this file tilts the other way.
*Proof: on 2026-08-18 the owner ruled `axes` a bad coined term, marked "do not relitigate", and the
next day a batch framed four of five searches on bare `axis_code`, hiding a second mechanism.*
→ **PARTLY ENFORCED** by `supersession_backpointer_audit`, for supersessions a `SUPERSEDES` line
names. Naming them is yours.

**1. Commit format.** `{skill-name}: {action} [YYYY-MM-DD HH:MM]`, timestamp last, from
`date -u '+%Y-%m-%d %H:%M'`. Use `governance` when no project skill fits.
→ Enforced by `check_commit_msg.py`, **push events only** (`ci.yml` job `commit-msg`) — skipped on every PR.

**2. Attestation on synthesis paths.** Touching `references/connection-reasoning/`,
`decisions/` or `sessions/` needs `attestations/<slug>.json`
against `schemas/attestation.schema.json`.
→ Enforced by `attestation_presence`, `attestation_schema` (both blocking). **No gate reads the free
text for meaning**, which is where attestations have actually caught deviations.

**3. Never write `data/guidebook.db` directly.** Migrations only:
`scripts/emit_data_migration.py` → `scripts/migrate_db.py`. Append-only and immutable once
committed — fix forward with a compensating migration.
**AMENDED 2026-12-07** (owner): "spot repairs can touch canonical database though? we just have to log what we spot repaired to pass on for future tool correction".
Read that ledger entry (`references/project-standards.md`) before a spot repair; its migration route is the owner's ("and then migration for the repairs", 2026-12-07); its log file is the recorder's reading, unratified.
→ Enforced by `migration_reproducibility` (blocking), **which compares row COUNTS only** — an UPDATE
is invisible to it. `migration_reproducibility_deep` compares every row and is **advisory**.

**4. A rename or removal is not done until the callers are swept.** **A VIEW IS A CALLER. So is a
skill. So is the check registry.** Grep `sqlite_master` as well as the tree, and **treat a 0-row
object as unproven, not clean.**
*Proof: migration 064 exists because 063 swept eight Python readers and six skills and missed
`v_item_provenance`; a byte-exact diff proved it clean because the view rendered 0 rows.*
→ Enforced by `schema_reference_audit` (blocking) for names that must resolve in the schema, and by
`run_checks.py --selftest` C7 for registry basis refs. **Prose callers are not covered.**

**5. Never write the same fact into a second table. Point, do not copy.** Owner ruling 2026-08-24:
*"It is better to have a table cell point to another table cell than to rewrite."* Each stage holds
only its own data; anything earlier is reached by pointer on the shared reference ID.
**A parity check is not a fix** — it makes a dual home survivable, therefore permanent. **A column a
committed data migration INSERTs can be dropped only by a schema migration the replay plan orders after every one of them**
(`migrate_db.build_plan()`; an `-- AFTER_DATA:` line places it): grep `scripts/migrations/data_*` first, then
writer-retire, reader-retire, NULL forward.
→ **PARTLY ENFORCED** by `copied_text_audit` (blocking), for text a change writes again; its docstring says what it
does not see.

**6. Commit the scratchpad AND the agent transcripts at every natural break**, not at session end.
`python3 scripts/preserve_transcripts.py` copies them out of ephemeral container storage; `--check`
says what is unpreserved. A read-only subagent writes nothing at all, so its entire workings live in
`~/.claude/projects`, which a fresh clone does not inherit. If no session directory exists, create it.
`governance: session command log [YYYY-MM-DD HH:MM]` is a complete commit message.
→ **NOT ENFORCED, deliberately.** `--check` is red for the whole life of a session — the
orchestrator's own transcript grows until it ends — and a check that is red by construction teaches
its reader to ignore it.

**7. No hand-written counts in derived documents.** Generate them, or stamp the document with its
generation date and a drift warning. Derive every volatile fact — row counts, schema version, CI
state, the active plan — from the live repo.
*Proof: this file carried three figures under a paragraph warning they were dated. All three were
false within a fortnight, and one contradicted the list beneath it.*
→ **NOT ENFORCED — you are the gate.**

**7a. A NUMBER IS WRITTEN AS THE COMMAND THAT COMPUTES IT, NOT AS ITS RESULT** (owner instruction,
2026-09-16). The stamp-and-warn branch of rule 7 is the fallback, not the default. Where a document,
a comment, a registry entry, a commit message or a criterion needs a count, it carries **the command
that regenerates it** — and where the number must also appear for the prose to be legible, the
command appears beside it and the reader is told to re-run rather than trust. **Ask of every figure
you are about to type: could this be wrong tomorrow with nothing going red?** If yes, it is
hard-coded, whatever its shape — a literal, a threshold, a `min_items`, a list, a glob, or a sentence.
*Proof, all measured 2026-09-16 — and re-derive rather than trust these, which is the rule applying to
its own proof: `no_floor` registry reasons asserted "examining 0" over subjects that were not empty,
several on BLOCKING gates. Count them with T2 in `workplan/2026-09-16-infrastructure-remediation-brief.md`
§10.1, and cross the result against `level:` in the registry. (This sentence first said "eleven … three
of them BLOCKING". The eleven traces; the three did not — it was carried over from an earlier nine-item
probe and silently dropped `citation_mining_session`, which is blocking. The true figure was four. A
hand-typed count went stale inside the rule against hand-typed counts, within an hour of being written.)
a verification test (since deleted) asserted a corpus of
`≥50`/`≥30`/`≥100` that an owner ruling deliberately cleared, and was red on main until those three
assertions were deleted (2026-10-01). And the pipeline contract records being
bitten twice in its own text — `evidence/discovery-provenance` carried "(16/640)" and
`convergence-independence` carried "8 rows on a single slug", both false after a corpus change, both
now reading "derive the counts, never quote them".*
**The third shape has no gate at all: a PROSE CALLER restating a checked fact.** Rule 4 says outright
that prose callers are not swept, so after changing any checked value, grep `governance/`,
`references/` and `architecture/` for sentences repeating it — `grep -r` and `git grep` see through
`.ignore`; the Grep tool does not. *Proof: the 2026-09-16 floor ratchet swept the registry and
regenerated the context map, both mechanically checked, and still left `evidence-architecture.md`
asserting `specifications` held 0 rows when it held 2.*
→ **PARTLY ENFORCED.** `run_checks.py` falsifies a `no_floor` reason that claims an empty subject
over a live one (`no_floor_kinds`, selftest C9). **Everywhere else you are the gate**, and prose is
where it has actually failed.

**8. DERIVE IT, OR NAME WHO JUDGED IT. Never curate a fact the machine can compute.** Rule 7
generalised from documents to everything. A vocabulary comes from the column's own CHECK; an
ordering from the live FK graph; an identifier from the union of its homes; a tier from the
ladder; the set of writable tables from the writers. None of these is ever a list maintained
alongside the thing it describes, because the list and the thing drift and only the list is
checked.

**Where judgment IS genuinely required, the script asks for it** — constraining the answer to the
live vocabulary, demanding the evidence for it, and recording the answer and its warrant in named
columns. The model fills a field. It never invents a value, never invents a vocabulary term, and
never supplies a number the schema could have computed. A flag asking an operator to retype what
`derive_tier(evidence_type, scope)` already knows is the anti-pattern in one line: a field that can
only be right or wrong, never informative.
*Proof: `dbcore.WRITABLE_TABLES` was a curated list of the tables a session may write. It went
blind EIGHT times — its own comments record seven, and the eighth was added by the author who was
reading those comments at the time. A `gap_mining` row written through the sanctioned CLI was
captured as nothing, and the session was told "no delta — nothing to emit". The 2026-08-25 fix
consolidated two copies into one constant and claimed the class was closed; four tables were
already in the failure state when that comment was written. It is now derived
(`dbcore.writable_tables(conn)`), and the burden of proof moved to the exclusions.*
→ **PARTLY ENFORCED.** `dbcore.check_values()` holds it for vocabularies, `identifier_floor_audit`
for identifiers, `dbcore.writable_tables()` for the capture set, `adjudication_integrity` for
tiers. **As a general rule you are the gate**, and the violation to look for is a typed list that duplicates a column's CHECK. **Do not
count them by grep**: `choices=` greps cannot see `dbcore.schema_choices`, `schema_range`, `check_values` or the helpers
that call them. `python3 scripts/audit/derived_not_curated_audit.py` is the judge for the shapes it covers (it reads
`scripts/db.py` and the writer modules it names); run it and read what it reports, not this sentence. A hand-typed figure in the registry's `note:`,
`floor_basis:` or `no_floor:` is a violation of the same rule in a shape no check reads: read those fields for a literal
figure (`grep -n -E '[0-9]+ (today|on disk)|prints EXAMINED [0-9]+' governance/check-registry.yaml` finds two shapes only).
**9. Do not watch PRs. Open the PR last** (owner instruction, 2026-09-23). Do not call
`subscribe_pr_activity` (either server's) and do not schedule `send_later` or `create_trigger`
check-ins: this is the owner saying the PR is not to be watched, which the harness's default-subscribe
instruction defers to. **Creating a PR subscribes the session by itself** (observed on #158: a
`subscription.created` event arrived with no subscribe call), so call `unsubscribe_pr_activity` for
it immediately after `create_pull_request`, before anything else. Open the PR once, when the diff-scoped gate (§1) is clean and the work is
finished, and push nothing afterwards except a deliberate change. A commit that only carries the
append-only logs (§7) goes in with the work, or carries `[skip ci]` before the timestamp. The final
push to a PR is never `[skip ci]`, or its head has no CI result. The owner reads CI on GitHub.
*Proof: in the 2026-09 transcripts most wake-ups on subscribed PRs were a CI run reporting green,
and each did no work but still cost a full-context turn. The batch that opened its PR at the end
used a fraction of the tokens of the batch that opened early.*
→ **PARTLY ENFORCED** once the owner adds both `subscribe_pr_activity` tools, `send_later` and
`create_trigger` to `permissions.deny` in `.claude/settings.json`: that stops explicit subscription
and polling, but not the subscription PR creation makes, so the unsubscribe step is yours. Never
deny `unsubscribe_pr_activity`. `ci.yml`'s `concurrency` block
cancels superseded runs, which saves runner time but does not stop a wake-up.

**10. Research and the tooling it uses ship apart.** A schema migration, a new `db.py` verb, a
new check — anything Layer 0/1/2 — goes in a tooling-only PR, merged to main first. A research
batch's rows go in their own PR after. A writer gap discovered mid-batch is filed as a GAP and
either left unwritten or written through verbs the CLI already has; it is never patched with hand
SQL disguised inside the batch's data migration. Batch 20 shipped `link-admission` (a tautology),
`unlink-admission` (unshippable — its own capture path refused the DELETE) and vacuous pre-write
checks alongside its rows in one PR, and "every correctness defect was found by running the code,
not by any gate." `data/guidebook.db.gz` shipping with a SCHEMA-only migration (no `data_*.sql` file
alongside) is not a violation — that is the ordinary shape of a schema bump, not research content.
→ **PARTLY ENFORCED** by `research_tooling_separation` (advisory; DR-2026-09-26-recurring-
defect-shapes-remediation.md section 6, RC6). `governance/check-registry.yaml` itself classifies
`governance`, so a registry entry landing new tooling alongside research rows is invisible to it —
named, not patched.

---

## 3. The layers, and the spine

**Owner ruling 2026-09-09** — the project is five layers:

> **Layer 0** is Claude.md and tools/scripts that ensure that Layer 1's architecture/shape/pipelines/schema etc are working
> **Layer 1** is code architecture and data shape and pipeline orchestration and schematic compliance etc — it is what guides all processes in the pipeline
> **Layer 2** is comprised of each stage in the pipeline including its tools/workflows/processes/scripts etc
> **Layer 3** is the actual data being recorded in the tables
> **Layer 4** is supplementary data

Full record: `references/project-standards.md`, 2026-09-09. `layer-N` in a frozen record is the
retired `pipeline-map.yaml`'s old table bucketing, not this.

**THE CANONICAL SPINE. This line is checked; do not hand-edit it.**

    SPINE: base -> research -> evidence -> judgment -> synthesis -> specification -> render

`governance/pipeline-contract.yaml`'s `stages:` is the single home of the stage ids; the line above
is a rendering of it. Owner's own formulation, 2026-08-27: *"you research slugs, evidence research,
judge evidence, synthesize judgments, specify syntheses, and render specifications."* `base` is the
vocabulary layer the machine gates as a stage.
→ Enforced by `claude_md_spine` (blocking). Never spell the stages out a second time in this file.

| Stage | Holds |
|---|---|
| **base** | The vocabularies and registries every other stage points into |
| **research** | What was searched, screened and mined, plus the clue store |
| **evidence** | What was admitted, its identity and its verification |
| **judgment** | What each source asserts for each parameter or provision (the extraction), whether it is sound, and how it weighs |
| **synthesis** | What the judgments say together — weighing, convergence, cross-slug findings |
| **specification** | The determination: the value shown for a parameter-by-disability-lens, its marker and its state |
| **render** | Book surfaces, read from the database when rendered (owner, 2026-08-27); no committed file is one |

**Rule 5 is unusable without this table** — you cannot tell a stage-specific fact from a copy
without knowing which stage a table is in. **Derive any table-to-stage assignment against these
seven stages**; every assignment written before 2026-08-27 predates them.

**A cross-stage view IS the pointer, and is therefore the most protected object in the schema.** A
view joining two stages on the shared reference ID is what "point" MEANS in SQL. **Before deleting
any view, ask which stages it spans** — deleting it forces the next reader back to copying.

**Re-entrancy.** A walk **re-enters** stages rather than passing through them once — digesting a
reasoning document produced research leads, a backward edge, and that is normal. That answers *write
order*; the table above answers *what a table may hold*. Both are true.

---

## 4. Writing the database

`data/guidebook.db`, SQLite. `PRAGMA user_version` is the schema version. **git holds it only packed, as
`data/guidebook.db.gz`** (owner, 2026-12-27: *"compress the database and keep it on github"*). The file every tool
reads is git-ignored and unpacked automatically (`dbcore.unpack_db`); `migrate_db.py` packs it again, after a spot
repair too. A branch that committed the raw file merges as modify/delete: `git rm -f data/guidebook.db`, then
`python3 scripts/migrate_db.py`. A direct write never packed is lost if a commit from before 2026-12-27 is checked
out or merged over it.
**There is no `sqlite3` CLI** — use Python, read-only:

```python
import sqlite3
con = sqlite3.connect('file:data/guidebook.db?mode=ro', uri=True)
```

**THE WRITE PATH IS ONE SENTENCE:** scratch copy → `scripts/db.py` subcommands →
`scripts/research/emit_batch_sql.py` → `scripts/emit_data_migration.py` → `scripts/migrate_db.py`.
`cp data/guidebook.db $SCRATCH`, then point `GUIDEBOOK_DB_PATH` at it **inline on every call** — the
harness resets env between shells. The canonical DB's sha256 must not move until the migration is
applied.

**Do not hand-write SQL against a table the CLI can reach.** If you find one it cannot, that is a
coverage bug to fix, not a licence to bypass. The capture set is derived by
`dbcore.writable_tables(conn)`; a table it misses is a defect in that derivation, fixed there.

**`db.py` refuses, and that is its whole value.** A writer that merely INSERTs is worse than hand SQL
because it looks safe. **Two refusals are deliberately absent and must stay absent:**
`add-population-match` does not enforce uniqueness on (ref_id, population) — a dissenting adversarial
grade lands as a second row and divergent grades read as a contest — and `insert_economics_entry` refuses
`--year`/`--journal` for an entry carrying a `ref_id`, because those are reached through the pointer
— **the refusal is there, not in `add-source`, and through argparse it is unreachable at all**
(`grep -n 'def insert_economics_entry' scripts/db.py`; locate by symbol, never by line number).

**Schema shape (owner, 2026-11-06): one value per cell, and each fact in the cell that names it.** A list,
a JSON array, a delimited string, a prefix that says what the rest of the cell means, or a correction appended
to a note is data joined in a cell or in the wrong one; give each kind its own column (a foreign key where a
table exists) and each repeated value its own row. More columns mean more specificity, and specificity is
what keeps later stages from parsing prose. Run `python3 scripts/audit/joined_cells_census.py` before and after a schema change; it reports the cells that hold two things.

**Vocabularies come from the schema, not a list in code.** `dbcore.check_values()` reads the column's
own CHECK. Live rows are a *sample* of a vocabulary, never the vocabulary. **Never compute a ref_id
by hand** — `dbcore.next_ref_id(conn)` is the rule, and the high-water mark is the UNION of every
table holding a ref_id.

**Schema change:** new `scripts/migrations/NNN_slug.sql`, bump `user_version`. Verify with
`migrate_db.py --rebuild /tmp/rebuilt.db`.

**A NOT NULL foreign key into an EMPTIED table makes that table unwritable.** The refusal is
`FOREIGN KEY constraint failed` at INSERT — never at migration time — so the schema looks healthy, a
rebuild reproduces it exactly, and every gate stays green over a table that cannot accept a row.
`specifications` was in this state after migration 071 re-keyed it on
`parameter_id NOT NULL REFERENCES base_parameters(parameter_id)` while `base_parameters` was empty;
minting a parameter (`db.py add-parameter`) released it. Whether a determination can be written today
is a question for the derivation below and for `specifications`' live rows, not for this file.
This is rule 4's "treat a 0-row object as
unproven, not clean" with teeth. Derive the live set before planning any write, and never quote it:

```
python3 - <<'PY'
import sqlite3; con = sqlite3.connect('file:data/guidebook.db?mode=ro', uri=True)
empty = {t for (t,) in con.execute("select name from sqlite_master where type='table'")
         if con.execute(f'select count(*) from "{t}"').fetchone()[0] == 0}
for (t,) in con.execute("select name from sqlite_master where type='table'"):
    dead = {f[3] for f in con.execute(f'PRAGMA foreign_key_list("{t}")') if f[2] in empty}
    for c in con.execute(f'PRAGMA table_info("{t}")'):
        if c[1] in dead and c[3]: print(f"UNWRITABLE  {t}.{c[1]} -> empty table")
PY
```

---

## 5. The three failure modes that are real

**(a) A gate that passes having examined nothing.** A recurring failure here. Every check must
print `EXAMINED: <n>`; `run_checks.py` reports zero-subject passes as NOTHING-IN-SCOPE and escalates
blocking-and-vacuous ones. **When a check passes, confirm it had a subject.**

**(b) Prose that contradicts the database.** See rule 7. Counts in this file, in manifests and in
audits have all drifted.

**(c) A fabricated citation passing green gates.** On 2026-08-19 all five sources in the first
research batch were stored with **invented co-authors** — including the deletion of autistic
community co-authors from a Co-1 paper whose Co-1 warrant *is* their co-authorship. Six gates passed
it, because each asked whether the author fields were *populated*, never whether they were *true*.
**Verification must leave an artefact:** `scripts/research/retrieval_log.py` logs every retrieval as a manifest line (URL, time, status, byte count, sha256); a large PDF, page or extracted text
is logged by where it was retrieved from, not committed, while an artefact a search-execution or admission gate must find is
(owner, 2026-11-06, fifth statement; the ledger reads the small-payload carve-out as unratified). `--verify-authors` diffs stored data
against the logged payload.
**Never write a bibliographic field from memory when a payload is in hand.**

---

## 6. Evidence model

`governance/tier-system.md` is operative. **T1** primary controlled research · **Co-1** lived
experience / participatory design, **co-primary with T1** under CRPD Art 4.3 · **T2** synthesis ·
**Co-2** OT professional-body CPGs · **T3** lower-control or grey primary · **T4–T6** the regulatory stratum, walled
off from full-strength anchoring.

Markers: `governance/tier-system.md` §5; **⚠** (U+26A0, no U+FE0F) replaces the circle, never sits beside it. Unmarked is an error.
States of a parameter-by-disability-lens: `stated` / `provisional` / `pending` / `not_applicable`.

**Co-1's warrant is co-production.** The disabled people who produced the work are part of the
evidence, not metadata. Erasing them while claiming the tier is the worst failure available here.

Work from the three disability-lenses (identity, ICF, access need) **with codes AND names**, never bare axis codes,
never an umbrella that erases its members' differences. **The crossing is JUDGMENT's output** (owner, 2026-08-27, overruling `DR-2026-08-24`
§2.4): harvest concepts at evidence (`db.py observe-term`, verbatim and unjudged), adjudicate at
judgment. Zero links **after judgment** is a defect. Only a model at the Opus-class-or-above floor
(DR-2026-06-10; owner 2026-07-25: Fable included) authors judged synthesis text or adjudicates a
determination's contextual choice. A determination is *"not so much a strict computation as a contextual
adjudication"* (owner, 2026-12-14; OD-136): the engine computes the state, the marker (`governance/tier-system.md`
§5) and the most accommodating value where the rule picks one (owner, 2026-09-09; OR-4, 2026-10-29); where context decides, the
choice is made by pointing at recorded figures with the reason recorded, and no model types a value, state or
marker. Such a choice is recorded as a `same_case_as` row of `extraction_relations`, with its reason in
`judged_reason` (migration 182; `db.py relate-extraction --judged-reason`); one it cannot express is filed as a gap
and the engine's answer stands. The owner vets the result on the rendered page.

**Both halves of the determination's key are RULED.**

- **Lens.** Owner ruling 2026-08-28 (`references/project-standards.md`): any table attaching a
  determination to a group of disabled people takes **three disability-lens columns (identity, ICF, access need), one CHECK, real FKs, and
  `population_code` is retired in favour of them**. The ruling named four; the owner deleted the fourth, the medical
  lens, on 2026-11-16 (ledger entry of that date; migration 138). D-0182 relaxed that CHECK from "exactly one"
  to **at least one** (`COALESCE(...) IS NOT NULL`), which migration 065 built.
- **Subject.** Owner ruling **2026-08-26** (`grep -n 'judgment object is the'
  references/project-standards.md`): *"The judgment object is the **canonical parameter**, and
  `items` is the render rollup the entity model already calls it."* The determination is keyed on
  **the design parameter under determination**; `items` is a Part-4 render aggregate **derived from**
  specifications, not a key. That ruling carries a five-clause ACTION — read it before touching any
  of this.
- Migration 071 (the P1.0 migration) dropped both `population_code` and `item_code` from
  `specifications`. Verify with `PRAGMA table_info(specifications)`, not with this sentence.

A ruling can be in the repository, in the file §9 sends you to, and still fail to bind if the search
stops at the first answer it finds: search for **both** halves of any question before calling either
open. Do not read `slug × population` as any part of the answer: `base_taxonomy_identity` IS the identity lens, so that key reintroduces the traversal D-0184 measured and rejected.

---

## 7. Traps

- **A publisher block (403, a Cloudflare/Bunny-Shield JS challenge, a paywall on a page that used to
  be free) is not terminal — try the Internet Archive before giving up (R10).** `curl -sS
  "http://archive.org/wayback/available?url=<host+path, no scheme>"` finds a snapshot; fetch it as
  `https://web.archive.org/web/<timestamp>if_/<original URL>` — the `if_` suffix serves the raw
  file with no Wayback toolbar injected, and (measured 2026-09-28) is also the form that clears an
  otherwise-blocked plain `/web/<ts>/` request through this environment's egress proxy. A large file
  can still fail with a bare connection reset on one or both forms; retry once, and try the other
  form, before concluding the snapshot itself is unreachable. Persist whatever comes back through
  `retrieval_log.fetch()` as usual — a Wayback snapshot is a real retrieval, not an exemption from
  R10's persistence requirement. Succeeded for a SciELO article blocked by a Bunny Shield challenge
  (batch 21). **Failed for a Canadian standards PDF (CSA B651) blocked by a 403** (batch 22): every
  attempt across multiple snapshots and both URL forms returned a proxy-level connection reset, not
  a Wayback-side 404 — confirmed session-level (a known-good control URL also failed) via
  `/__agentproxy/status`'s `recentRelayFailures`. Recorded here as a genuine limit of this technique.
- **`.ignore` hides frozen records from ripgrep and the Grep tool** — `_archived/`, `audits/`,
  `sessions/`, `references/search-log/`, `references/bpc/`, `versions/`, `workplan/_superseded/`, and the JSONL under
  `transcripts/`. **Owner rulings live overwhelmingly in `sessions/`.** A `glob` that names the directory
  (`references/**`, `sessions/**`) overrides `.ignore` and returns them. "No matches" ≠ absent:
  `grep -r` and `git grep` ignore `.ignore` and find them instantly. **Never report a ruling absent
  from a search that could not have seen it.**
- **`scratchpad/CURRENT` is the anchor for the running session, and it moves at OPEN. It is untracked
  (`.gitignore`), so a fresh clone or branch starts with none and no session inherits another's; `/session-open` is its only writer.**
  `sessions/LATEST` and `LATEST-RESEARCH` move at CLOSE, so **both name the PREVIOUS session for the
  whole life of the current one.** Anything needing "the session running now" reads `CURRENT`. Set it
  when you create the batch folder. **It also goes stale when your PR merges mid-session** — the
  folder it names is then a merged PR's, and your command log appends to someone else's record until
  you move it, with the folder, in one action. **`CURRENT` holds the DB SESSION STEM**
  (`session_YYYY-MM-DD-<slug>`), not a bare branch slug — batches 11–15 wrote branch slugs while
  their rows were stamped `session_...`, and any check reading `CURRENT` (e.g.
  `adversarial_pass_recorded`, RC4) scopes to zero rows on the mismatch and reports green.
  **THE SCRATCHPAD FOLDER MUST BE NAMED IDENTICALLY TO `CURRENT`'S CONTENT, not just similarly** —
  `.claude/hooks/record-command.py`'s `open_session()` requires `(scratchpad/<CURRENT content>).is_dir()`
  to be literally true, or it falls through to the sid anchor and then to `scratchpad/<harness sid>/`: a
  visibly foreign folder, never a guessed one (the newest-open-folder guess misfiled the log on 2026-09-27
  and 2026-12-02, and was deleted). Changing `CURRENT`'s content without renaming the folder to match breaks routing
  immediately, silently, and the misrouted lines have to be found by `session_id` and moved by hand
  afterward — rename the folder in the SAME action that changes `CURRENT`.
- **`git rebase` and `git checkout -B` are blocked in this harness** as history-rewriting. When a
  merged PR leaves unmerged commits on your branch, `git merge origin/main` reaches the same state
  without rewriting anything — the branch carries a merge commit rather than a replay.
- **THE ITEM LAYER IS GONE FROM THE DATABASE AND STILL LIVE ON THE READING SURFACE.** Its tables
  were dropped by migration `drop_item_layer_cluster` and a rebuild does not restore them (migration 121 dropped `conflicts.item_code`; `add-conflict` takes `--parameter-id`) — but the prior version's corpus still publishes the
  codes and their names across `references/` and `working/`, which `.ignore` does **not** hide except under
  `references/bpc/` and `references/search-log/`. (`versions/` and `_archived/` carry them too and **are** hidden.)
  So a session that greps for a topic still meets **`E-08 Corridor Clear Width
  (≥1200 mm Minimum on All Primary Routes)`** — a container whose name states its answer, which is
  the whole reason the owner deleted the layer: *if E-08 already exists then the work is predisposed
  to filing into a container that already exists, and that biases every finding.* **Treat every
  `[A-Z]-NN` code you meet as prior-version content, never as a container to file into.** **The prefixes run wider than any range you would guess** —
  derive them, and note the archived index is now their only home:
  `grep -rhoE '\b[A-Z]-[0-9]{2}\b' _archived/references/part04-item-index.md | cut -c1 | sort -u`.
  Then derive the LIVE surface before framing anything — the two are different questions and only
  the second one bounds what a grep will hand you:
  `grep -rEl '\b[A-Z]-[0-9]{2}\b' references/ working/`
- **Session ids: bare stem in the DB, `.md` in pointers and `emit_data_migration --session`.** Wrong
  form scopes a gate to nothing and it passes green.
- **If you add a `SessionStart` hook, APPEND it — never insert at index 0.**
  `research_contract_hook.py` reads `SessionStart[0]["hooks"][0]["command"]` by hardcoded index; an
  insert turns the blocking `research_contract_sync` red with a diff that reads as contract drift.
- **PI versioning is intentional** — the numerically highest `governance/project-instructions-v*.md`
  (`ls governance/project-instructions-v*.md | sort -V | tail -1`; plain `sort` picks the wrong one) is live
  and legitimately lags doctrine. Prefer `references/project-standards.md` and recent DRs.
- **Don't run `scripts/bootstrap.sh`** — PAT-gated, for the claude.ai surface.
- **TWO TRACKED FILES APPEND ON EVERY TURN, so any "is the tree clean?" gate is
  unsatisfiable while a session is live.** `transcripts/harness_*/main.jsonl` grows
  whenever the agent writes anything and `scratchpad/<session>/commands.jsonl` grows
  on every Bash call, so the tree is dirty again the instant the gate is answered.
  A stop hook enforcing it produces a commit-and-push per turn forever, and each
  push wakes any session subscribed to the PR's CI — together the two largest
  token costs in the 2026-09 transcripts. Do not answer the hook with a commit when
  only these two paths are dirty; commit them at a natural break (rule 6). **That is rule 6's own argument** (a check red by
  construction teaches its reader to ignore it) arriving as a fresh imperative each
  turn, which is why it beats a remembered rule. Scope the question instead:
  `git diff --quiet -- :/ ':(exclude)transcripts/' ':(exclude)*commands.jsonl'`.
- **`run_checks.py --all` over `--changed-from origin/main` is the expensive
  default.** `--all` runs every battery and prints every subject; §1's gate is the
  diff-scoped form, and `--battery <name> --kinds <kinds>` answers a targeted question (§1 says what it selects). Reach for
  `--all` when the question really is corpus-wide, not to re-confirm a result the
  scoped run already gave.

---

## 8. Deleting is as cheap as adding

**Adding apparatus carries the burden of proof; removing it does not.**

- **Code, checks, scripts, dead tables and views: delete them.** No owner gate. You need *evidence* —
  unreferenced, vacuous after a real batch, or superseded — not permission. Record it in the commit.
- **Git history is the archive for CODE.** Do not copy scripts to `_archived/` to "preserve" them.
  `_archived/` is the right home for retired reader-facing *content*, not executable surface.
- **Owner sign-off is required for content and doctrine only** — mission, audience, CRPD posture,
  population taxonomy, evidence-tier definitions, jurisdiction, licensing, trajectory. Code is not.
- **Before adding a check, script or table, state what wrong thing reaches the *guidebook* if it does
  not exist.** If the answer is about the apparatus rather than the book, do not add it.
- **Nothing is added without naming what reads it.** An unread field, an uncalled script and an
  unregistered check are the same defect.
- **Minimise code** (owner, 2026-10-12: as little code as possible; 2026-11-06: the bare essentials, written
  as efficiently as possible, the minimum that performs the action correctly, to stay agile and lean, with data
  centralised so errors, breaks and detritus are minimised). There is no net-negative requirement — its extreme is no
  code. A PR touching `scripts/`, `schemas/`, `.github/` or `skills/` names what the added code reads, what
  wrong thing reaches the guidebook without it, and any existing code it replaces or makes deletable; it need
  not shrink the total. A writer that refuses what it should, a typed column in place of a convention, and a
  test that can go red are not waste. Try, in order: do nothing and say why; change a rule or convention; reuse what exists;
  delete the cause; only then add the smallest code that closes the defect.
  Measure (one line): `git diff --shortstat origin/main -- scripts schemas .github skills ':!scripts/migrations'`.
  Enforced by review, not by a check.
- **A specific, ratified authorisation beats a blanket caution.** Blanket removal-friction winning
  ties against specific removal-permission is how this file became a ratchet.

Adding a check means editing `governance/check-registry.yaml` — never a workflow. It is the single
inventory; `run_checks.py` is the only thing that invokes a check.

---

## 9. What this project is

A reference on architecture, accessibility and built-environment standards centred on **disabled
people**. Fixed doctrine: a **thinking tool and advocacy project, not an authority** — *"the purpose
of this guidebook is to get people to ask the right questions."* Not a prescription manual, not a
legal authority, not a substitute for professional judgment. "Inclusive / accessible / universal"
here always means *inclusion of persons with disabilities*.

**When confused, or facing a presumed conflict** (owner, 2026-12-26), ask first: *"what does accessible design aim to
accomplish, and based on that, how does this question/conflict fit into the paradigm of how best to design accessibility
for people with disabilities?"* Settle it from that answer before putting anything to the owner.

Pre-launch, single author (`@jordanelias`). The governance and tooling are elaborate; **the content
is barely started.** Query the DB for the real state.

| Question | Read |
|---|---|
| What to do now | `decisions/DR-2026-08-19-research-restart-operative-instrument.md` |
| Latest rulings | the tail of `references/project-standards.md` |
| What a word means | `governance/glossary.md` |
| Doctrine | `governance/mission-and-epistemics.md` |
| Tiers, markers, weighting | `governance/tier-system.md`, `governance/evidence-architecture.md` |
| Decision process | `governance/decision-protocol.md` + recent `decisions/DR-*` |
| Planning multi-part work, starting subagents | `governance/orchestration.md` |
| Architecture | `architecture/project-architecture-guidebook-v2.3.md` |
| Rendering a topic page | `.claude/skills/run-pipeline/SKILL.md` §7, then `workplan/2026-10-30-ramp-spec-pages/reference-pages/README.md` |
