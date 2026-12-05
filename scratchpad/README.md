# scratchpad/ — one folder per session, named for its session stem

**Owner, 2026-12-05 ("Owner answers 2026-12-05 — repository cleanup decisions", `references/project-standards.md`):
the folder is named by the session stem, identical to `scratchpad/CURRENT`.** This replaces the 2026-09-02
`pr-<n>-<slug>` directive and its "open the PR first"; the PR is opened last (CLAUDE.md rule 9).

    scratchpad/session_YYYY-MM-DD-<slug>/     <- the session stem (the DB's `created_by_session`, without `.md`)
    scratchpad/CURRENT                        <- names that folder; untracked; `/session-open` is its only writer

## What reads `CURRENT`

`.claude/hooks/record-command.py` appends one JSON line per Bash, WebSearch or WebFetch call to
`<the CURRENT folder>/commands.jsonl`. It honours `CURRENT` only when `scratchpad/<its content>` is a real directory;
otherwise it follows the harness session id, and then files under `scratchpad/<harness sid>/`, a visibly foreign
folder, never a guessed one. `CURRENT` is untracked, so a fresh clone or branch starts with none; run `/session-open`
before the first Bash call of a batch, and change the folder and `CURRENT` in one action (CLAUDE.md §7).

## Older folders

The folders named `pr-<n>-…` or otherwise not `session_*` predate this rule. They are frozen records; do not rename
them. List them with `ls scratchpad | grep -v '^session_'`.
