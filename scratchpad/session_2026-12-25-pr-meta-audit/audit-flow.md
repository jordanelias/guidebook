# Audit: PR flow, CI, git and automation mechanics

Scope: PRs #246 to #324 (2026-11-25 to 2026-12-25), `jordanelias/guidebook`, `origin/main` at `bb01f7924f`.
Sources: `data/prs.json` (79 PRs), `data/runs.json` (265 workflow runs), git history, GitHub API (GET only), CI job logs.
Paths below written `data/…` mean `/tmp/claude-0/s/499577264313/scratchpad/data/…`.

Every count carries its command. "Verified" means I ran it and read the output. "Inferred" is marked.

Base commit for "start of period": `git rev-list -1 --before=2026-11-25 origin/main` = `d32b583c4b`.

---

## Findings, worst first

### F1. Nothing on GitHub stops a red or unchecked merge; 14 of 77 merges had no completed green run, and main carried a blocking failure for about a third of the month

**Evidence (verified).**

- The only active ruleset on `main` has one rule, `deletion`. No required status checks, no pull-request rule, no force-push rule. A second ruleset that holds `non_fast_forward` is `enforcement: disabled`.
  `gh api repos/jordanelias/guidebook/rulesets/20266370 --jq '{enforcement,rules,bypass_actors}'`; same for `19136391`.
- Sessions merge their own PRs under the owner's identity with `gh api -X PUT …/pulls/N/merge`. `merged_by` is `jordanelias` on every PR sampled (#257, #269, #300, #310, #312, #324), so the API cannot tell a human merge from a session merge. The merge commands are in `scratchpad/session_2026-12-23-research-routine-plan/commands.jsonl` (#282, #284).
- 79 PRs, 0 reviews, 0 review comments, 0 issue comments.
  `python3 -c "import json;p=json.load(open('data/prs.json'));print(sum(len(x['reviews'])+len(x['review_comments'])+len(x['issue_comments']) for x in p))"` prints 0.
- Head run of each merged PR compared with its merge time (join `prs.json` `head_sha` to `runs.json`, `event == pull_request`, compare `updated_at` with `merged`):

| Outcome | Count | PRs |
|---|---|---|
| Head run complete and green before merge | 63 | |
| Merged before the head run finished, run later green | 7 | #247, #249, #254, #256, #270, #273, #275 |
| Merged before the head run finished, run later **failed** | 2 | #257, #265 |
| Merged after the head run had **failed** | 4 | #259, #260, #261, #262 |
| No run on the head at all (`[skip ci]` head) | 1 | #269 |

- #262's head run failed on 2026-12-09 (run 48227283288) and the PR was merged on 2026-12-12, three days later.
- #269 carried the database blob and six data migrations. Its last three commits, including a merge of main, have no run; the head is `[skip ci]`, which rule 9 forbids in prose.
- Push runs on main failed six times (runs 47391930030, 47743709559, 47744942886, 47746874922, 48926524220, 49209723904). The failing blocking checks, read from the job logs:
  - after #257: `research_dod_session` (job 145247815816);
  - after #259, #260, #261, #262, #265: `test_db_integrity`, the same sub-check each time, `[C04] COMPLETE rows: either have doi, or co1-verified, or NO-MATCH on record` (jobs 146380892496, 150478600363, 151386696918). #259 introduced it; four later PRs were merged red on top of it.
- Main's push-run state was `failure` for 214 of 699 hours (31%), by walking `runs.json` push runs in time order. See F2: this is a lower bound.

**Why no PR addressed it.** Each red merge was disclosed in its own PR body as "already red on main" (#262, #280, #310). From #282 onward the convention changed: one orchestrating session waits for CI and merges, and 43 of 43 merges since then had a green head run. That is behaviour, not a gate. The ruleset is unchanged since 2026-08-03.

**Consequence.** The checks the registry calls blocking block nothing. A session that authors, self-reviews and merges under the owner's identity has CI as its only independent gate, and that gate is optional. The C04 failure meant sources marked complete without a recorded DOI outcome sat in the canonical database for eight days; that is the failure mode CLAUDE.md §5(c) exists to prevent.

### F2. Main is never checked whole, and a queued run on main is silently cancelled; a green main does not mean main is healthy

**Evidence (verified).**

- `ci.yml` classifies every run by diff, including pushes to main (`BASE="${{ github.event.before }}"`, `.github/workflows/ci.yml` "Resolve the base commit" step). There is no schedule and no full run. `ls .github/workflows` prints only `ci.yml`.
- The C04 failure was live on main from #259 (2026-12-07 03:37) until #266 recorded the missing DOI outcomes (merged 2026-12-15 00:18). In between, the push runs for #264 (2026-12-14 02:13) and #267 (2026-12-14 22:13) were green, because their diffs did not select the failing battery. *Inferred:* that #266 is what cleared C04, from its title and its commit "merge the C04 DOI-outcome row". If so the true red span is about 189 hours for C04 alone, not the 167 the run history shows.
- Three push runs on main were cancelled and never ran: after #273 (49685208351), #271 (49685234317) and #303 (51568436148). The #303 run waited 33 minutes in the queue behind #302's run and was cancelled when #304 landed. #303 was a research run with database rows; #304 was a two-file document PR, so the run that replaced it selected almost nothing.
  The comment at `.github/workflows/ci.yml:50` says "Pushes to main are never cancelled". `cancel-in-progress: false` protects a running job; a pending one in the same concurrency group is still replaced by a newer arrival.
- The same advisory checks fail on main at both ends of the month. Sampled from the push-run logs of #246 (2026-11-26), #278, #300 and #322 (2026-12-25): `skill_vocabulary_audit`, `retired_vocabulary`, `verified_scan_integrity`, `scan_debt` and `test_assess_cell_pilot` fail in all four; `author_fidelity` and `metadata_integrity_audit` in three.
  56 of 89 registered checks are advisory: `python3 -c "import yaml,collections;print(collections.Counter(c.get('level') for c in yaml.safe_load(open('governance/check-registry.yaml'))['checks'].values()))"`.
- PR bodies report the standing red set rather than act on it: #252, #253 ("10 advisory failures, all corpus-wide and pre-existing"), #280, #310 ("its two advisory failures are also red on main"), #318 ("Eleven advisory checks fail, the same number run 12 reported; they were not compared with `main` one by one").

**Why no PR addressed it.** Diff scoping was built on purpose to save runner time, and each PR sees only its own slice. No PR owns "main as a whole".

**Consequence.** CLAUDE.md §2 rule 6 says a check red by construction teaches its reader to ignore it. That is now the documented state of five advisory checks for a full month, and #318 shows the reader has stopped comparing. A new advisory failure is indistinguishable from the standing eleven.

### F3. The repository grows by about 400 MB of checkout a day under the hourly schedule, and 94% of added lines are session by-product

**Evidence (verified).**

Tracked tree size, `git ls-tree -r -l <commit> | awk '{s+=$4}'` grouped by top directory:

| Date (UTC) | Files | Total | transcripts | retrieval-log | scratchpad | database |
|---|---|---|---|---|---|---|
| 2026-11-25 | 5,131 | 1,417 MB | 1,088 | 172 | 77 | 6.0 |
| 2026-12-23 | 6,544 | 2,132 MB | 1,515 | 413 | 116 | 7.6 |
| 2026-12-24 00:00 | 6,662 | 2,190 MB | 1,550 | 427 | 118 | 11.0 |
| 2026-12-25 04:00 | 8,181 | 2,665 MB | 1,899 | 462 | 147 | 36.8 |

- The last 28 hours, the first under the hourly research schedule (14 research-run merges), added 475 MB of checkout, 1,519 files and 189 MB of packed history (133 MB of it transcripts).
  `git rev-list --objects <2026-12-24T00>..origin/main | git cat-file --batch-check='%(objecttype) %(objectsize:disk) %(rest)'`, summed.
- Pack size is 1.32 GiB (`git count-objects -vH`). GitHub reports the repository at 1.1 GB.
- Lines added by non-merge commits in the period (`git log --since=2026-11-25 origin/main --no-merges --numstat --format=`, grouped by path): scratchpad 689,766; retrieval-log 522,253; transcripts 132,456 (JSONL lines, each very long); data migrations 49,494; everything else 42,118. By-product is 94% of the total.
- `retrieval-log/` holds 137 PDFs totalling 353 MB (`git ls-tree -r -l origin/main retrieval-log`, by extension). CLAUDE.md §5(c) and `.claude/commands/research-run.md` both say a large PDF is logged by location, not committed. Since 2026-12-23, nine files over 1 MB were still committed (largest 3.6 MB). The rule is prose; nothing refuses the file.
- The `actions/checkout` step of the Governance job took 34 s on 2026-11-26 and 54 s on 2026-12-25 (run 45729150515 against 51713429358). Eleven jobs check out per run.
- The database blob grew from 7.5 MB to 36.7 MB in two days. That is real content (`source_clauses`, `extraction_lens_links`, `source_value_extractions`), and git deltas it well (148 versions cost 20 MB packed). It is not the growth problem; transcripts are.

**Why no PR addressed it.** Each PR adds its own session's records, as rules 6 and §5(c) require. #258 deleted old content once. Nothing measures the total.

**Consequence.** *Inferred, by extrapolating the last 28 hours:* the checkout passes 5 GB in about a week and the pack passes GitHub's 5 GB guidance in about three weeks. Every fresh session clone and every CI job pays for it. The repository is public, so the committed PDFs are also redistributed publisher files, which is an exposure separate from size. History cannot shrink without a rewrite, so every day of delay is permanent.

### F4. Concurrent sessions that write the database collide, the redo is done by hand, and one redo corrupted 40 pointers; the new lock covers research runs only

**Evidence (verified).**

- 44 of 77 merged PRs carry `data/guidebook.db`. The blob is marked `binary` in `.gitattributes`, so any two of them open at once conflict.
- Ten pairs of blob-carrying PRs overlapped in time (second one's first commit predates the first one's merge). Eight of the ten second PRs then needed a merge of main with a rebuild, renumber or re-write:
  - #257: "database rebuilt from main's by replaying this session's migrations".
  - #260: "renumber acoustics session rows onto it, one regenerated data migration".
  - #261: "renumber visual-aids rows", then "remap manifest ref_ids … onto main's id space".
  - #305 (2026-12-24, under the new regime, against research run #303): "merge main after research run 5; the provisional OD-176 rows are dropped".
- #266, a week after #260 and #261: "Five sessions of 2026-12-06/07 had their extraction ids renumbered on shipping and the translation pointers were not re-keyed"; 40 `translations.source_row_key` values pointed at the wrong rows and were repaired by hand.
- No tool does the renumbering. `grep -rli renumber scripts/*.py scripts/research/*.py .claude/commands .claude/skills` finds only a mention in `dbcore.py`.
- The lock added on 2026-12-24 is prose in `.claude/commands/research-run.md` step 0. It looks at open PRs with data migrations and at `claude/research-run-*` branches younger than three hours. Repair and regrade sessions do not run that command, and #305 is the proof.
- Text hot spots collide the same way: `references/project-standards.md` is touched by 36 of 79 PRs, `sessions/LATEST` by 24. Merge commits that record a hand-resolved conflict: #248, #254, #257, #265, #269, #296. #269 also records an `OD-157` number taken by two sessions at once.

**Why no PR addressed it.** Each collision was resolved inside the PR that hit it. #266 repaired the damage of one. The step-0 lock addressed research runs after the owner asked for hourly runs, not the general case.

**Consequence.** Integer ids are allocated on a private scratch copy, so two sessions always allocate the same ids. The translation pointers were wrong on main for a week with every gate green. The hourly schedule raises the collision rate with every non-research session that writes rows.

### F5. Work pushed to a branch after its PR merged never reached main, and main's ledger points at a file that exists only on such a branch

**Evidence (verified).**

- Four merged PR branches have commits main does not: `claude/awesome-carson-357pna` 28 (PRs #256, #258), `claude/awesome-maxwell-5fgbe2` 15 (#263), `ccr-ca753641-j4c63c` 1 (#257), `claude/hopeful-fermat-ot0uhm` 1 (#255).
  `git rev-list --count origin/main..origin/<branch>`; `git cherry origin/main origin/<branch>` shows all as `+`.
- `references/project-standards.md:10660` on main records an owner ruling that a plan file under `workplan/` dated 2026-12-06 "is the order of work". That file is not on main (`git ls-tree -r --name-only origin/main | grep 2026-12-06-f` is empty). It exists on `claude/awesome-carson-357pna`, with two data migrations and three skills that are also on no other ref.
- Branch count: 100 remote branches besides main, 76 already merged, 24 not; 91 are older than this period. `delete_branch_on_merge` is on and works: 41 of 47 PR branches from the period are gone.

**Why no PR addressed it.** A PR cannot see commits pushed after it closed. The session that pushed them had ended.

**Consequence.** A ruling the owner made names an order of work that no session reading main can open. The 44 stranded commits include governance decisions and migrations whose absence is invisible.

### F6. Personal data sits unmasked in 354 files on a public repository; the fix of 2026-12-23 covers new transcript copies only

**Evidence (verified; no values reproduced).**

- The repository is public (`gh api repos/jordanelias/guidebook --jq .visibility`).
- The owner's e-mail address appears in 354 files at `origin/main`: 344 under `transcripts/`, 7 under `scratchpad/`, 3 under `retrieval-log/`. 27 of them were added or changed in this period, all before 2026-12-23.
  `A=$(git log -1 --format=%ae b17becf5); git grep -I -l -F "$A" origin/main | cut -d/ -f1 | sort | uniq -c`.
  It enters through the harness context block (`userEmail`) at the top of each transcript.
- `scripts/preserve_transcripts.py` gained `masked()` on 2026-12-23; all 22 `main.jsonl` files committed since then carry asterisks. Existing files were not re-masked, `scratchpad/*/commands.jsonl` is written by a different hook with no mask, and git history keeps every old copy.
- The address is also the author of the one non-merge commit on main's first-parent line, `b17becf5`, the squash merge of #282 made through the API.
- Credential-shaped strings: none live found. Patterns run with `git grep -I -E` over `origin/main`: GitHub tokens, `sk-ant-`, Slack tokens, private-key headers, JWTs, bearer headers, proxy URLs with credentials: no hits beyond documentation placeholders. Environment dumps in `transcripts/harness_556a3270/subagents/` (two files, 2026-09-13) hold the placeholder `proxy-injected` for every token variable. Third-party values only: cloud access-key IDs inside presigned download URLs (`transcripts/harness_6a6f63cd`, `retrieval-log/session_2026-11-06-pipeline-batch-2`) and site keys inside two saved web pages (`retrieval-log/session_2026-12-23-research-run-1-deu/`, files `15bd3d5d3a771898.html` and `4c1715ce7856b331.html`).
- 13 distinct personal-mail addresses in 362 files overall; the others look like authors' contact details inside retrieved pages (not checked one by one).

**Why no PR addressed it.** #284 fixed the writer going forward. The backlog and the second writer were out of its scope.

**Consequence.** The address is public and indexable today, in bulk. Masking the files at HEAD removes the easy find; only a history rewrite removes it.

### F7. Small things that are wrong or vacuous in the automation itself

All verified unless marked.

- **The commit-message job checks nothing.** It runs on push only and exempts merge commits. 75 of 76 first-parent commits on main in the period are merges (`git log --first-parent --since=2026-11-25 origin/main --format='%P' | awk '{print NF}' | sort | uniq -c`). Meanwhile 0 of 483 non-merge commits break the format (pattern from `scripts/ci_helpers/check_commit_msg.py` applied to `git log --no-merges --format=%s`). The rule holds without the job.
- **The orchestrator watches PRs with a shell loop.** `for i in $(seq 1 38); do … commits/$h/check-runs …; sleep` appears in `scratchpad/session_2026-12-23-research-routine-plan/commands.jsonl` (2026-12-24 03:28 and later). Forty PRs since #284 merged within one minute of their run finishing. Rule 9 denies `subscribe_pr_activity`, `send_later` and `create_trigger`; the loop is the same cost by another route. No call to any of the three denied tools appears in the 466 transcript files changed in the period.
- **The deny list may not match the live tool names.** `.claude/settings.json` denies `mcp__Claude_Code_Remote__…`; the tools sessions call are spelled `mcp__claude-code-remote__…` (68 `unsubscribe_pr_activity` calls with that spelling in period transcripts). *Not verified* whether the harness matches case-insensitively.
- **Stale warnings are injected into every session.** The SessionStart contract in `.claude/settings.json` (R10) warns of "the scheduled url-verification cron … it pushes a DB blob to main". That workflow was deleted on 2026-10-14 (`ea8b9635`). `scripts/ci_helpers/check_commit_msg.py` still documents the same scheduled workflows.
- **Workflow hygiene, low risk.** Actions are pinned by tag (`@v4`, `@v5`), not by commit. There is no `permissions:` block. No secrets are used, and fork PRs run with a read-only token.

---

## Proposed changes

Ordered by what they remove. Two are GitHub settings only the owner can change.

### C1 (for F1, F7). Require the CI jobs on main, and let GitHub do the merge. **Owner setting. No code.**

- **Mechanism.** In ruleset 20266370 add "Require status checks to pass" naming `Classify change (work kinds → batteries)` and the nine battery jobs, with "require branches to be up to date". Add "Block force pushes". Delete the disabled ruleset 19136391. A job skipped by its `if:` counts as passed, so diff scoping keeps working. Do not require `Commit message format`; it is skipped on every PR.
- **Then** the orchestrator replaces its wait loop with one call, `gh pr merge N --auto --merge` (`allow_auto_merge` is already on), and ends. Edit `.claude/commands/research-run.md` step 9 to say so.
- **Replaces.** The shell polling loop; the sentence "that session checks the tests and merges"; rule 9's unenforced clause that the final push is never `[skip ci]` (a `[skip ci]` head leaves required checks pending, so it cannot merge).
- **Size.** Zero lines of code; two or three lines of prose changed.
- **How it could fail.** Renaming a job in `ci.yml` leaves a required check that never reports, and every merge stalls until the ruleset is edited. A red PR now stays open, and research-run step 0 then stops every later run: a stall the owner must notice, instead of a bad merge. When main is already red for an inherited reason, every PR that selects that battery is blocked until the fix lands, which is the intent but will feel abrupt.
- **Historical instances.** Would have blocked all 14: #257, #259 to #262, #265 (red), the seven merged early, and #269 (no run).

### C2 (for F2). Check main whole on every push, and stop losing queued runs. **`ci.yml` only.**

- **Mechanism.** In the classify job, when `github.event_name == 'push'`, compute the plan with `--all` instead of `--changed-from` (`python3 scripts/run_checks.py --all --print-plan` already prints every battery; verified locally). The battery jobs then need `--all --battery <name>` on push instead of `--kinds`; pass the scope as one classify output. Change the concurrency group to `ci-${{ github.event.pull_request.number || github.sha }}` so two pushes to main never share a group.
- **Replaces.** The false comment at `ci.yml:50`. Makes the base-commit fallback logic unnecessary for push events.
- **Size.** About 12 changed lines in `ci.yml`. No new workflow, check or script.
- **How it could fail.** A full run per merge costs runner minutes: at about 30 merges a day, roughly 30 full runs. If the Tests battery is slow (one run took 72 minutes), runs overlap; they no longer cancel each other, so they queue. A full run on main will be red from day one unless C3 is done first.
- **Historical instances.** The C04 failure would have shown red on #264's and #267's push runs. #303's run would not have been cancelled.

### C3 (for F2). Quarantine or delete the five advisory checks that were red all month. **Registry only.**

- **Mechanism.** `governance/check-registry.yaml` already has a `quarantine:` list that `run_checks.py` never selects. Move `skill_vocabulary_audit`, `retired_vocabulary`, `verified_scan_integrity`, `scan_debt` and `test_assess_cell_pilot` there, or delete each whose output no one can name a reader for (§8: deletion needs evidence, not permission; a month of ignored red is the evidence).
- **Replaces.** The "advisory failures, pre-existing" paragraph each PR body writes.
- **Size.** Five registry entries moved or removed. Net deletion.
- **How it could fail.** One of the five may guard something real (`verified_scan_integrity` reads as if it does); quarantining it hides a true debt. The alternative for that one is to fix its subject and promote it to blocking. This needs a per-check decision that the checks-lens auditor is better placed to make.
- **Historical instances.** Would have made #318's "eleven fail, not compared" impossible: a new advisory failure would be the only one.

### C4 (for F3). Stop the three growth sources at the writer.

1. **Retrieved binaries.** Add `retrieval-log/**/*.pdf` to `.gitignore`; the manifest line already records URL, byte count and sha256. One line. *Could fail:* `retrieval_log.py --verify-authors` or an admission gate may read the PDF from disk in CI; check its readers before adding the line, and keep extracted text (`*-full-text.txt`) tracked. Would have kept 353 MB out of the tree.
2. **Transcripts.** They are 71% of the tree and 70% of new pack bytes. The only script that reads them is `scripts/preserve_transcripts.py` (`grep -rln 'transcripts/' scripts .claude/hooks .claude/commands .claude/agents`), though data migrations store transcript paths as text. Smallest change: have `preserve_transcripts.py` write `main.jsonl.gz` (it already rewrites content to mask addresses, so `--check` is already not a byte comparison). About ten lines. JSONL compresses roughly eight to one here (2,197 MB raw to 265 MB packed for this period's blobs). *Could fail:* stored paths in migrations and `.ignore` globs name `.jsonl`; a compressed blob re-committed as it grows no longer deltas, so commit each transcript once, at close. **Needs the owner:** rule 6 is the owner's instruction, and whether transcripts belong in the public tree at all is the owner's call.
3. **CI checkout.** Independent of the above: give `actions/checkout` a `sparse-checkout` that omits `transcripts/` in the jobs whose batteries do not read it. Two lines per job. *Could fail:* a check that globs the tree passes having examined less; `--selftest` would not notice.

- **Historical instances.** These do not shrink history. Only a rewrite does, which this harness blocks and which needs the owner.

### C5 (for F4). Move the "may this run start" test from prose into the writer that every data session already calls.

- **Mechanism.** `scripts/emit_data_migration.py` refuses when `origin/main` holds a `scripts/migrations/data_*` file that the scratch database's `data_migrations` ledger does not list (the scratch copy is stale), and when an open PR other than the current branch carries a data migration (the test step 0 already runs). Delete the shell block from `research-run.md` step 0 and point at the refusal.
- **Replaces.** About ten lines of command prose; the hand renumbering, by making the collision surface before a migration is emitted, when the redo is "copy main's database again and replay".
- **Size.** About 30 lines in one script, minus the prose.
- **How it could fail.** It needs `git fetch` and `gh` at emit time; with no network it must refuse, not pass. Two sessions that both emit before either opens a PR still collide; C1's "branch up to date" rule and the binary-blob conflict catch that at merge. It does not automate the replay.
- **Historical instances.** #305 and #257 would have been refused at emit (*inferred* from their timestamps: main had moved before they emitted). #260 and #261 emitted before #259 merged, so only the open-PR half would have caught them. The 40 stale pointers of #266 came from hand renumbering, which this makes unnecessary.
- **Cheaper companion.** One line in `.gitattributes`, `references/project-standards.md merge=union`, makes local merges of the append-only ledger resolve themselves. *Could fail:* GitHub's own mergeability test may ignore it (not verified), and union keeps both sides of a mid-file correction.

### C6 (for F5). List stranded branches where sessions already orient; decide the four by hand once.

- **Mechanism.** Add one derived line to `.claude/commands/orient.md`: remote branches with commits ahead of main and no open PR (`git for-each-ref refs/remotes/origin --format='%(refname:short)' | while read b; do n=$(git rev-list --count origin/main..$b); [ "$n" -gt 0 ] && echo "$n $b"; done`).
- **One-off, needs the owner's go-ahead:** open PRs for, or discard, the 28, 15, 1 and 1 stranded commits; restore or re-point the plan file named at `project-standards.md:10660`; delete the 76 merged branches.
- **Size.** One line. **How it could fail:** it is a listing, not a refusal, so it depends on being read. The 20 old unmerged branches make the list noisy until the one-off is done.
- **Historical instances.** Would have shown all four on the next session's orient.

### C7 (for F6). Mask the backlog with the function that exists. **Then an owner decision on history.**

- **Mechanism.** Run `preserve_transcripts.masked()` once over the 354 tracked files that hold the address, and call it from `.claude/hooks/record-command.py` before each append. In the account settings, turn on "keep my email address private" so API squash merges stop stamping it (**owner setting**).
- **Size.** A one-off commit; about three lines in the hook.
- **How it could fail.** Masking changes file bytes, so any stored sha256 of a transcript breaks. History still holds every old copy; removing it needs a rewrite and a request to GitHub to drop cached views, which only the owner can do.
- **Historical instances.** Removes all 354 from HEAD.

### C8 (for F7). Deletions.

- Delete the `commit-msg` job from `ci.yml` and `scripts/ci_helpers/check_commit_msg.py`: 75 of 76 subjects exempt, 0 of 483 violations. Update rule 1's enforcement line. Net deletion of about 150 lines.
- Delete the "scheduled url-verification cron" sentence from the SessionStart contract and from `governance/research-contract.yaml` (run `--selftest` after; `research_contract_sync` compares the two).
- Add the live spellings `mcp__claude-code-remote__subscribe_pr_activity`, `…__send_later`, `…__create_trigger` to `permissions.deny`. Three lines. **Needs the owner**, since no agent message can authorise a permission change.

---

## What I did not examine

- Branch protection proper (the classic API returned 403); I read rulesets only. Actions permissions, secrets and Pages settings were refused by the proxy. A Pages deployment from July exists; whether it still serves content is unknown.
- Whether the harness matches deny-list names case-insensitively.
- Job logs beyond the six failed push runs and four sampled green ones. The 25 failed PR runs were counted, not read.
- Runner minutes billed; I measured wall time only.
- The content of the 44 stranded commits beyond file names.
- The 12 other personal-mail addresses, the 10 files with phone-number shapes, and binary files (PDFs, images) for embedded personal data.
- Whether any gate reads committed PDFs from disk (bears on C4.1), and how long a full database rebuild takes.
- Semantic quality of in-session review (critic passes, attestations); another auditor's lens.
- Anything before 2026-11-25 except where a branch or file from then is still live.
