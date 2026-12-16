---
description: Open a session correctly — set CURRENT before the first Bash call, or the command log lands in someone else's record
argument-hint: "[short-slug, defaults to the branch name]"
---

Do this before the first Bash call of a batch (CLAUDE.md §1); `/orient` is how any session starts. `scratchpad/CURRENT` moves at OPEN, and the
`PostToolUse` hook writes every Bash, WebSearch, WebFetch and search-connector call to whatever it
names (the ledger `search_log_completeness` reads). Leave it stale and
this session's commands append to a merged PR's record — measured twice in this
repository, most recently 2026-09-18.

**`scratchpad/CURRENT` holds the DB SESSION STEM** (`session_YYYY-MM-DD-<slug>`), not a bare
branch slug. Batches 11–15 wrote branch slugs and their rows were stamped
`session_2026-09-18-research-batch-15-...` — a mismatch that scopes any check reading
`scratchpad/CURRENT` (e.g. `adversarial_pass_recorded`, RC4) to zero rows while reporting green.

**THE FOLDER NAME AND `scratchpad/CURRENT`'S CONTENT MUST BE IDENTICAL, not just similar.**
`.claude/hooks/record-command.py` only honours `scratchpad/CURRENT` when
`scratchpad/<its content>` is a real directory; otherwise it falls back to a
same-harness-sid guess that can misfile the whole command log into an unrelated past
session's folder (measured 2026-09-27, ~30 minutes of commands lost into a stale
directory after a session changed `scratchpad/CURRENT` to the stem without renaming its folder to
match). Create the folder AS the stem from the start — never a bare slug — so there is
no window where they disagree:

```
SLUG="${1:-$(git branch --show-current | sed 's|.*/||')}"
STEM="session_$(date -u +%Y-%m-%d)-${SLUG}"
mkdir -p "scratchpad/$STEM"
echo "$STEM" > scratchpad/CURRENT
cat scratchpad/CURRENT
```

Never rename the folder or change `scratchpad/CURRENT` on its own: change both in one action
(CLAUDE.md section 7), so the hook never meets a `scratchpad/CURRENT` that names no folder.

**Record the session kind (RC6).** Say, in your first status update, whether this is a
**research session** (writes rows only — evidence, judgment, synthesis) or a **tooling
session** (schema, scripts, checks, governance prose — no research rows). This
determines whether `research_tooling_separation` should ever see both kinds of path in
one changeset from this session: it shouldn't, by construction, for either kind. A
session that finds it needs both mid-way is the RC6 trap (DR-2026-08-19 §12.2's AMENDED
callout): file the writer gap as a GAP and either leave the rows unwritten or write them
through verbs the CLI already has; the tooling fix ships in its own PR, merged to main
first, and the batch branch takes it with `git merge origin/main`.

Then confirm the previous session closed cleanly:

```
python3 scripts/preserve_transcripts.py --check
```

`--check` is red for the whole life of a live session by construction — the
orchestrator's own transcript is still growing. Read it for what is unpreserved
from BEFORE this session, not as a gate on this one.
