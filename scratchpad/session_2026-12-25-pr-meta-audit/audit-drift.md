# Strategic-drift audit: PRs #246 to #324 (2026-11-25 to 2026-12-25)

Read-only. Baselines: month start `d32b583c` (last main commit before #246), run-start `d940775a` (main before #282),
now `origin/main` = `bb01f792`. Database blobs were copied to this scratchpad (`old.db`, `mid.db`, `new.db`) and opened
read-only. Every figure carries its command; re-run rather than trust. "Verified" means I ran the command and read the
output. "Inferred" means it rests on a PR body or on reasoning.

## Verdict

**The month moved the first three words of the goal and none of the last two.** Research, recording and (partly)
verification grew about tenfold. "Synthesize then show" did not move: no determination is in force, none has been written
since 2026-09-18, and nothing is rendered. Intake is now on an hourly loop that by its own instructions stops at judgment,
while three things that would let work flow onward were lost or left undone: the owner's answers that unblock the first
determination, the owner-adopted order of work, and a distilled glossary. All three sit on branches that never reached main.

Share of the 77 merged PRs (by title, my classification): 24 research intake, 8 repairs of the project's own rows, 10 tooling
repairs after runs, 5 new tooling, 26 governance or ledger recording, 3 cleanup, 1 render pilot that wrote nothing.
Share of added lines: 3.1 % are data migrations (the research content); 94 % are session exhaust
(scratchpad 47.2 %, retrieved files 38.4 %, transcripts 8.7 %). Command: `python3 cls.py` in this scratchpad
(classifies `files[]` of every merged PR in `data/prs.json` by path).

### The funnel, month start to now (verified)

Command: `python3 funnel.py` in this scratchpad (row counts per table, grouped by `governance/stage-map.yaml`).

| Stage | Rows at start | Rows before the runs (12-23) | Rows now | What happened |
|---|---|---|---|---|
| base | 3018 | 3163 | 5040 | parameters 10 to 146, terms 94 to 536 |
| research | 1563 | 1993 | 3056 | searches 203 to 573; leads awaiting retrieval 117 to 471 |
| evidence | 387 | 875 | 4943 | sources 59 to 136; clauses 0 to 2618 |
| judgment | 638 | 1687 | 24607 | figures 214 to 5044; lens links 216 to 17475 |
| synthesis | 74 | 74 | 596 | 68 connections (67 `PENDING`), 8 conflicts; convergence rows unchanged (5, last 2026-09-18) |
| specification | 198 | 198 | 198 | 8 determinations, **all retired**; last written 2026-09-18 |
| render | 5 | 5 | 5 | one unread weights table |

`select count(*) from specifications where retired_at is null` gives 0 at all three points.

---

## Findings, worst first

### 1. Owner answers and owner-ordered work are stranded on branches pushed after their PR merged (verified)

**Evidence.**
- Branch `origin/claude/awesome-carson-357pna` is 28 commits ahead of main, last commit 2026-12-06
  (`git rev-list --count origin/main..origin/claude/awesome-carson-357pna`). It holds 29 owner answers of 2026-12-05 and
  2026-12-06, including the answers to OD-92, OD-99 and OD-100 and "Adopt" for an order-of-work plan. PR #323 (2026-12-25)
  copied the ledger text to main 19 days later and says of it: "Nothing they list as an action has been carried out by this entry"
  (`references/project-standards.md:10620`).
- Still unexecuted on main (`ls` each path on `origin/main`): `skills/multilingual-research_SKILL.md`,
  `skills/functional-deficit-researcher_SKILL.md`, `skills/session-consolidator_SKILL.md` (owner: "Retire both", "Yes, retire");
  `references/fdr/` (38 files, "Delete with the skill"); `references/standards-supersession-tracker.md`; `scripts/bootstrap.sh`
  ("Yes, retired"); `scripts/generate/owner_browser_build.py` and `governance/owner-browser.yaml` ("No, delete it");
  `doctrine_recheck` is still `level: blocking` (`governance/check-registry.yaml:571-580`; owner: "Demote now, then delete");
  CODEOWNERS lacks `/.claude/` and `/skills/` ("Add both"). The adopted plan file itself is absent from main
  (`ls workplan/2026-12-06*` fails).
- The engine still refuses cells by naming those three questions as open: `scripts/assess/assess_cell.py:1858` and `:1867`
  ("OD-92 (referred to the owner)"). PR #254 (2026-12-02) recorded parameter 3 by mobility "refused by the engine on OD-92,
  OD-99 and OD-100 (owner's open questions)". The owner answered them four days later.
- The status lines were not updated: the last `OD-n STATUS:` line for 92, 99, 100 and 107 still reads `REFERRED BACK TO THE OWNER`
  (python snippet under finding 5). `governance/glossary.md:1025` still recommends "answer OD-99".
- **A second branch, not registered anywhere:** `origin/claude/awesome-maxwell-5fgbe2` is 20 commits ahead, last commit
  2026-12-14 03:52. PR #263 merged its head `1e74dd67` at 03:47; commits `7a23af1d` onward are not ancestors of main
  (`git merge-base --is-ancestor 7a23af1d origin/main` fails). They hold an owner statement of 2026-12-14 in five items
  (`git log origin/main -S'Scratchpad is exempt. It is a surface'` finds nothing), the deletion of two skills and the folding of two
  more, and commit `14505ab9` "distil the glossary": 401 lines and 51 KB on the branch against 1067 lines and 177 KB on main
  (`git show <ref>:governance/glossary.md | wc -lc`). The owner's words on that branch: "distil and refine it as much as possible
  so that it is lightweight, concise and definitive". PR #263's title on main says "distil"; main is not distilled.
  That branch also numbers its own "OD-136 to OD-139", which collide with a different OD-136 to OD-141 on main.

**Why no PR addressed it.** Each PR is judged on its own diff; nothing looks at what a merged branch received afterwards.
#323 restored one branch's text only, executed nothing, and did not look for a second case.

**Consequence for the guidebook.** The first shown answer has been held behind questions the owner already answered. Research
runs are told to use a skill the owner retired (`.claude/commands/research-run.md:36`). Every session is told to read a glossary
3.4 times the size the owner asked for. Four answered questions read as open and will be asked again.

**Change.**
- *Automated, about 8 lines added to the existing `/orient` command (no new file):* list every remote branch that is not an
  ancestor of main and carries changes outside `transcripts/` and `scratchpad/`, with its commit count and last date. The loop I
  ran is the mechanism: `for b in $(git for-each-ref --format='%(refname:short)' refs/remotes/origin); do git merge-base
  --is-ancestor $b origin/main || echo "$b $(git rev-list --count origin/main..$b) $(git log -1 --format=%cs $b)"; done`.
  Today it prints 24 branches; two matter.
- *Stop doing:* after a merge, a session takes a new branch before committing anything (one sentence in `/batch-done`).
- *One-off, not automatable:* a session executes the 2026-12-05/06 answers and lands the stranded commits of the second branch
  (glossary, skills, the owner statement), then deletes the 24 stale branches. Mostly deletions.
- *How it could fail:* a squash merge makes every merged branch look ahead (this repository uses merge commits, so not today);
  multiple merge bases give noisy counts; the list is ignored once it is always non-empty, so the stale branches must be deleted first.

### 2. The loop feeds judgment and nothing drains it: zero determinations in force, by an untested assumption (verified)

**Evidence.**
- Funnel table above. All 8 determinations are retired; `select max(created_at) from specifications` is 2026-09-18 at all three points.
- The routine stops at judgment on a recorder's reading, not on the owner's words: `workplan/2026-12-23-research-routine/PLAN.md`
  ("The run stops at judged, linked evidence… `[ASSUMPTION: …]`"); `.claude/commands/research-run.md:59`
  ("No determination, no rendered page, no economics"). The owner's "cover everything once first" (OD-171) was asked about
  jurisdictions and topics against parameter depth, not about determinations.
- What is left of that first pass: `GUIDEBOOK_DB_PATH=<scratch copy> python3 scripts/db.py next-run` prints
  `"jurisdictions": "25 of 32", "topics": "1315 of 1330"`, with a run size of one jurisdiction or two topics. Inferred: about 680
  more runs before the routine's own plan reaches anything after judgment.
- Meanwhile the engine is tuned against answers nobody can see: PR #310 "changes 2 of 605 cells; no determination is in force";
  #311 "change 18 of 605 cells; every stored determination is retired"; OD-180 "changes … 44 of 605 cells".
- 142 active parameters have live figures (`select count(distinct parameter_id) from source_value_extractions where retired_at is null`);
  0 have a live determination.
- 1956 of 4773 live figures are qualitative statements with no parameter
  (`select claim_type, sum(parameter_id is null) … group by 1`); the determination is keyed on the parameter (`CLAUDE.md` §6), so
  as built these cannot reach one. Whether provisions get determinations another way I did not establish.

**Why no PR addressed it.** Every research PR states "no determination" as scope, so it reads as compliance, not as a gap.
The one plan that scheduled the first live determination is the stranded one of finding 1.

**Consequence.** The owner "vets the result on the rendered page" (`CLAUDE.md` §6) and has had no page to vet for over three
months. Faults that only show at determination (finding 3: a third of "verified" figures had a setting that was too wide)
are being multiplied by the hour before the first determination tests one.

**Change.**
- *Ruling for the owner, by consequence:* "Should determinations wait until every jurisdiction and topic has been covered once?
  If yes, the first answer you can read comes after roughly 680 more runs. If no, every fifth run computes and writes
  determinations for parameters whose figures have been second-read, and you see pages while research continues."
- *If "no", automated with no new code:* the orchestrating session already alternates run kinds from `next-run`; its brief gains one
  line that every fifth run is a determination run using the existing engine (`scripts/assess/assess_cell.py`) and the
  write path. It replaces the scratch-only "N of 605 cells" computations.
- *How it could fail:* the engine refuses on the three stale questions until finding 1 is executed; early determinations will
  churn (the eight retired ones each fell to new evidence within a day), which is the engine's design, not a defect.

### 3. Intake outruns verification, the lead queue, the register and the repository itself (verified, projection inferred)

**Evidence** (`python3 q.py "<sql>"` in this scratchpad runs one query on all three blobs).

| Backlog | Start | 12-23 | Now | Query |
|---|---|---|---|---|
| Figures never second-read (`preliminary`) | 167 | 370 | 2224 | `select extraction_status,count(*) from source_value_extractions where retired_at is null group by 1` |
| Leads found, not retrieved | 117 | 147 | 471 | `select disposition,count(*) from search_candidates group by 1` |
| Open gaps, all kinds | 364 | 426 | 641 | `select status,count(*) from gaps group by 1` |
| Open tool problems | 154 | 178 | 291 | `… where category='SW' and status='OPEN'` |
| Critic findings left disputed | 28 | 105 | 143 | `select disposition,count(*) from adversarial_findings group by 1` |

- Since 2026-12-23: 36 leads admitted, 327 added as pending (`select disposition,count(*) from search_candidates where created_at>='2026-12-23' group by 1`).
- 15 research PRs needed 13 repair or quality-control PRs (#284-286, 289, 290, 295, 298, 299, 305, 310, 311, 320, 321) and
  10 single-entry ledger PRs. Open tool problems rose by 113 (178 to 291) although 124 were closed as fixed in the same days
  (`select status,count(*) from gaps where category='SW' and status<>'OPEN' and updated_at>='2026-12-23' group by 1`).
- Second reading found faults at a high rate: PR #321, 318 figures marked verified, "About a third had a fault, nearly always a
  condition or exception left out of the setting". Runs 9 and 10 "stamped every figure" verified "in a loading script copied
  from the last run" (PR #320).
- 847 cells were changed by hand in 20 sessions (`select count(*), count(distinct fixed_in_session) from gap_handfixes`);
  one problem alone 126 times (GAP-528).
- Repository weight: tracked bytes 1.42 GB at start, 2.13 GB on 12-23, 2.67 GB now
  (`git ls-tree -r -l <ref> | awk '{s+=$4} END{print s}'`); pack 1.32 GiB (`git count-objects -vH`). Two days of hourly runs
  added 533 MB, 384 MB of it transcripts. Inferred: 680 more runs at that rate is on the order of 20 GB.
- **A ruling restated and still not followed.** Owner, 2026-11-06 (fifth): "we don't need to actually commit these large PDFs"
  (`references/project-standards.md:5118`). Restated 2026-12-14 (`:9869`, "a large retrieved file is not newly committed to
  this repository, which is public") and in `.claude/commands/research-run.md` (last line). Committed in the month anyway:
  92 PDFs, 223 MB; 24 of them after the restatement; 23 inside research-run sessions
  (`git diff --diff-filter=A --name-only d32b583c origin/main -- retrieval-log | grep -c '\.pdf$'`). The cause is the carve-out
  in `CLAUDE.md` §5(c): a check must find the artefact, so the file stays. `.gitignore:51-55` covers one session's folder only.
- The owner's answer on weight was "Nothing now" (2026-12-05, answer 11), given before hourly runs existed.

**Why no PR addressed it.** Each run finishes its own rows and reports its own debt lines; the totals belong to no PR.

**Consequence.** Unread figures and unretrieved leads accumulate faster than any session clears them, so "we verify we recorded
things accurately" falls further behind each hour. The repository approaches a size at which cloning and pushing fail, which stops everything.

**Change.**
- *Automated, a change to an existing derivation (no new file):* `next-run` already prints `backlog` and `run_size`. Make the run
  size depend on the backlog: while pending leads or unread figures exceed a figure the owner names, `next-run` offers only
  `clear_first` work and no new search. It replaces the fixed `backlog_sources: 1`.
- *Automated, deletion:* stop tracking retrieved PDFs, pages and extracted text: three `.gitignore` lines for
  `retrieval-log/**/*.pdf`, `*.html`, `*-full-text.txt`, with the manifest kept, and `retrieval_log.check_artefact_link` accepting
  the manifest line's sha256 when the file is absent (the 2026-12-14 delegated decision already says the manifest is the pointer).
  A few lines changed in one function; removes about 250 MB a month.
- *Ruling for the owner, by consequence:* "Transcripts are 1.9 GB of the 2.7 GB. At hourly runs the repository grows about a
  quarter of a gigabyte a day. Keep committing every transcript (the repository will need to be split or will stop accepting
  pushes within weeks), or commit only the critic's and adjudicator's transcripts that a database row points to?" Only the
  second set has a reader in code (`scripts/db.py:6886-6894`). The owner called the scratchpad a provenance surface on 2026-12-14, so
  this is his to decide.
- *How it could fail:* a fresh clone can no longer re-run author verification without re-fetching; a threshold on the backlog can
  stall the queue if an item can never be cleared (the queue's `given_up` list exists for that).

### 4. What is being recorded leans to building codes; disabled people's own evidence is 2 % of figures (verified; the reading is mine)

**Evidence.**
- Live figures created since 11-25, by the tier of their source: tier 6 (codes) 2168, tier 5 521, tier 3 594, tier 2 1194,
  tier 1 97 (`select s.tier,count(*) from source_value_extractions e join evidence_sources s using(ref_id) where e.retired_at
  is null and e.created_at>='2026-11-25' group by 1`). 59 % are from the stratum `CLAUDE.md` §6 calls "walled off from
  full-strength anchoring".
- By evidence type, all live: code 2283, co-produced (`co1`) 95; 7 co-produced sources in total, 3 added in the month.
- One code alone holds 524 rows (REF-00139); five of the eight largest sources are codes.
- Lens links by group: mobility 3286, blind 1355, deaf 354; fourteen groups have four or fewer
  (`select identity_code,count(*) from extraction_lens_links where retired_at is null group by 1`). PR #317's own coverage read:
  "no figure at all for SCI, DEM, NDV, MH, PAIN, MS, EPI, DEAFBLIND, BRAIN, COM, MOVE, VES, TALL and BAR".
- Mechanism: a run reads at most three sources whole "against every parameter" (`research-run.md` step 4), one slot goes to the
  backlog source, and a jurisdiction run ends with its codes. A code yields hundreds of rows; a lived-experience report yields few.

**Why no PR addressed it.** Each run prints the coverage read and names the next queue item. The queue orders by jurisdiction
and topic, not by which groups have nothing.

**Consequence.** If determinations were computed today, most cells would be regulatory-only or empty for most groups, in a book
whose stated centre is disabled people and whose Co-1 tier is co-primary.

**Change.**
- *Ruling for the owner, by consequence (content):* "Should a run keep transcribing every clause of a building code (hundreds of
  rows per code, most of what the database now holds), or record from a code only the figures for parameters that already have
  non-code evidence, and spend the saved slots on disabled people's organisations' work?"
- *If changed, automated in the existing queue:* `next-run` orders `unread_leads` so that a `co1` or `co2` lead is taken before a
  code. One sort key; replaces nothing.
- *How it could fail:* codes are where the local words come from (the plan's reason for jurisdiction-first), so starving them
  slows vocabulary for unsearched languages.

### 5. The owner's decision load: 104 question numbers in 30 days, most not needing him, some answered and lost (verified)

**Evidence.**
- Highest number at month start 78, now 182 (`git grep -hoE 'OD-[0-9]+' <ref> -- references/project-standards.md governance
  workplan sessions | sort -t- -k2 -n | tail -1`).
- Last status per number 79 to 182: 49 resolved under delegation, 21 answered by the owner, 15 referred back, 1 in part; 18 carry
  no status line at all. Command: `python3 -c "import re,collections;t=open('references/project-standards.md').read();
  l={int(a):b.strip() for a,b in re.findall(r'OD-(\d+) STATUS: ([A-Z ]+)',t)};
  print(collections.Counter(v for k,v in l.items() if k>=79))"`.
- Of the 15 open, four were answered on 2026-12-06 (finding 1) and six (OD-177 to OD-182) are one question asked six times:
  what tier a kind of document takes. With OD-172, 175 and 176 that is nine tier questions in two days, each raised by one source.
- The owner on 2026-12-14: "I believe every thing you have asked for my decisions are covered by previous rulings and context"
  (`references/project-standards.md`, "Owner answers 2026-12-14 (fourth)").
- The file meant to prevent re-asking, `governance/owner-rulings-guide.md`, was last changed 2026-12-15
  (`git log -1 --format=%cs origin/main -- governance/owner-rulings-guide.md`); 20 ledger entries, 10 of them owner entries, are
  dated after that (`grep -cE '^## (Owner|Delegated|Supersession|Registration).*2026-12-(1[6-9]|2[0-9])' references/project-standards.md`).
  `governance/tier-system.md` has no mention of OD-172 to OD-176 (`grep -c 'OD-17[2-6]'` gives 0). The three tier answers live
  only in the 1.27 MB ledger and in two sentences of `research-run.md`.
- Each question got its own pull request: #301, #304, #308, #312, #316, #319 register one question each; #294, #296, #297, #302
  record one answer each; #296 "carries #294". Ten PRs and ten CI runs for ten paragraphs.

**Why no PR addressed it.** Each question is correctly escalated under the rules for its case; the pattern only shows across runs.

**Consequence.** The owner is asked for a grade per document at the pace of the runs, and grades held "meanwhile" (eight sources
in PR #317) sit in the database at a provisional tier that decides markers.

**Change.**
- *Ruling for the owner (doctrine), by consequence:* "Answer the open tier questions once as a table (who published it, by who
  reviewed it, gives the tier) so runs stop asking per document. Without it, expect about one such question every two runs."
  The table goes in `governance/tier-system.md`; `derive_tier` then computes it (rule 8) and the two sentences in `research-run.md` are deleted.
- *Stop doing:* no pull request for a single question or answer. The run's own PR already lists open questions; the orchestrating
  session appends ledger entries in the next repair PR. Deletes about ten PRs per 15 runs.
- *Automated, 3 lines in `/orient`:* print the open list from the status lines (the snippet above), so a stale "referred back" is
  seen at session start. Replaces nothing; needs the four stale lines fixed first.
- *How it could fail:* a table invites forcing a new document kind into the nearest row; keep "unsure: hold as grey and ask".

### 6. A standing set of red checks that every PR explains away (inferred from PR bodies; not re-run)

**Evidence.**
- 51 of 79 PR bodies report advisory failures, almost always as "the same ones red on main": two at the low end, 14 at the high
  end (#278); "Eleven advisory checks fail" in #309, #313, #314, #315, #317, #318. Command: regex `advisory…(fail|red)` over
  `body` in `data/prs.json`. `retired_vocabulary` and `skill_vocabulary_audit` are named red from #248 to #307.
- Sessions spend work proving the reds are old: #276 "compared by running each in a clean worktree"; #318 "they were not
  compared with `main` one by one".
- Six PRs merged with a failing blocking job on their head: #257, #259, #260, #261, #262, #265 (`head_checks` in `data/prs.json`);
  main's own push runs failed six times between 2026-12-04 and 2026-12-14 (`runs.json`, `head_branch=main`, `conclusion=failure`).
- The registry holds 89 checks, 56 advisory (`grep -c '^- id:'`, `grep -c 'level: advisory'`), the same as at month start.

**Why no PR addressed it.** A research PR may not touch checks (rule 10), and each repair PR fixed the check that bit it.

**Consequence.** A new advisory failure caused by a run is one more line among eleven; `CLAUDE.md` rule 6 gives the argument itself
("a check that is red by construction teaches its reader to ignore it").

**Change.**
- *Deletion, under `CLAUDE.md` §8:* run each advisory check once on untouched main; delete from the registry every one that has been red
  all month and that no PR acted on, or fix its subject. Executing the owner's skill retirements (finding 1) removes most of
  `skill_vocabulary_audit`'s subject by itself.
- *Automated, existing tool:* `scripts/preflight.sh` already compares against `origin/main`; it should print only advisory results
  that differ from main (a filter on output it already has). Replaces the per-PR hand comparison.
- *How it could fail:* a deleted check may have been the only reader of a real debt (reading debt, mining backlog); those two
  are queue inputs already (`next-run` prints them), which is the better home.

### 7. Four orders of work in a month, and the one `CLAUDE.md` names is none of them (verified)

**Evidence.**
- `CLAUDE.md` §9: "What to do now | `decisions/DR-2026-08-19-research-restart-operative-instrument.md`" (1063 lines, last changed
  2026-11-18). Since then the owner set the order three times: the remediation plan "with the DR's rules" (2026-12-05), an audit plan
  superseding it (2026-12-06, file not on main), and the research routine (2026-12-23), which is what actually runs and is not
  named in `CLAUDE.md` (`git grep -n 'research-routine/PLAN' origin/main -- CLAUDE.md` is empty).
- Reading a session is told to do before work: `CLAUDE.md` 42 KB, glossary 177 KB ("Read it before using or defining a term"),
  rulings guide 61 KB, `run-pipeline` 73 KB, `research-run.md` 11 KB; the last four are new or grew this month (glossary and guide
  did not exist at `d32b583c`). The ledger grew from 965 KB to 1271 KB.
- `CLAUDE.md` itself grew only 20 lines. The growth moved into files it points to.
- Planning documents that changed nothing in the database: #248 (10,283 lines), #267 (77,426), #273 (37,178, "proposal, no DB change").

**Consequence.** A session that follows `CLAUDE.md` literally starts from a superseded instrument; the cost of orientation is paid
by every hourly run.

**Change.**
- *Deletion:* replace the §9 row with the command that derives the next work (`python3 scripts/db.py next-run`), per rule 7a.
  One line. Land the distilled glossary (finding 1): minus 126 KB of required reading.
- *Not automatable:* which of the four plans still binds is the owner's; ask once, by consequence ("sessions will stop reading
  the August instrument and the November remediation plan").

### 8. Each run rewrites its own loader; the unreviewed copy carries faults forward (verified for the files; effect inferred)

**Evidence.** 327 Python files, 2.6 MB, sit in research-run scratchpads on main
(`git ls-tree -r -l origin/main -- scratchpad | grep research-run | grep -c '\.py$'`); run 12 alone has 31 files and 1046 lines
in `scratchpad/session_2026-12-24-research-run-12-eu-de/work/`, including `load_rows.py`, `lib.py` and `hand.py`. PR #320 traces
two runs' wrongly verified figures to "a loading script copied from the last run". `row_ids.json` in #324 is 25,317 lines.
No code reads `scratchpad/*/work/` (`git grep -nE "['\"/]work['\"/]" origin/main -- scripts .claude .github` is empty).

**Why no PR addressed it.** Rule 10 keeps code out of research PRs, so the code went to the scratchpad, where no gate reads it.

**Change.** *Smallest addition that deletes more than it adds:* one reviewed loader under `scripts/research/` that reads a rows file
and calls the existing verbs (the runs' own `lib.py` and `load_rows.py`, about 150 lines), and a `.gitignore` line for
`scratchpad/*/work/*_ids.json`. It replaces about 20 files per run. *How it could fail:* it becomes a second write path;
it must call `db.py` verbs only, as the copies do. If the owner prefers no new file, the lesser change is to have the critic's
brief name the loader as a subject.

### 9. Unread surface (verified; mostly already decided "leave it")

Seven tables were empty at all three points (`term_relations`, `gap_mining`, `case_studies`, `external_root_registry`,
`reading_deferrals`, `reasoning_doc_citations`, `supersession_check`); 121 of 999 columns in non-empty tables hold nothing
(loop over `pragma table_info` in `new.db`). The audit plan the owner adopted on 2026-12-06 defers dropping them, so this is settled.
Two things are not: the month's two new tables (`gap_handfixes`, `gap_occurrences`) are missing from `governance/stage-map.yaml`,
whose header requires them, and that file's only code reader is the owner browser the owner ordered deleted
(`git grep -l 'stage-map.yaml' origin/main -- scripts`). *Change:* delete the browser as ordered; then either delete
`stage-map.yaml` or give it the reader its header promises. Skills that write to always-empty tables (`gap-driven-mining`,
`supersession-audit`) are deletion candidates under §8.

---

## Already registered, so not counted as new

- Tool refusals and hand fixes: the issue register (#282, #284, #286) counts them. It does not hold any of findings 1 to 7
  (keyword queries on `gaps.description`: "repository size", "large PDF", "rulings guide", "lens coverage" return 0 rows).
- Repository weight: owner answered "Nothing now" on 2026-12-05, before hourly runs.
- Dead tables and columns: deferred by the adopted plan of 2026-12-06.
- The first live determination: scheduled as step S1 of that same plan, which never reached main.

## What I did not examine

- Whether any individual figure, translation or tier in the database is right. I counted; I did not read sources.
- The checks themselves: I ran no suite, so "red on main" in finding 6 rests on PR bodies.
- Transcripts' content (1.9 GB) and token cost per run; only sizes.
- Whether the 24 PDFs committed after 2026-12-14 are each required by an admission check or are plain non-compliance.
- Open review threads on GitHub beyond what `prs.json` holds (it shows no reviews or comments on any of the 79).
- Which of the 26 governance PRs' prose contradicts other prose; I checked only the pointers named in finding 7.
- The 22 older stale branches (before 2026-11-25) beyond listing them.
- Whether qualitative statements without a parameter have another route to a determination.
- My classification of PRs into kinds is by title and is a judgment.
