# Refusals, denials and hand edits (overrides of a tool), session_2026-12-02-ccr-ca753641-j4c63c

Kept at the owner's instructions of 2026-11-28 ("log all instances of refusals and denials"; "log all instances of hand editing, ie overriding tools") and 2026-12-02 ("log all I/O/null/etc events for auditing purposes later"). Append at each occurrence. Writer refusals are also in `scratchpad/<session>/refusals.jsonl`; harness denials are in no machine record, so they are listed here. I/O events: `commands.jsonl` (every Bash, WebSearch, WebFetch, by the hook), `events-scope.log`, `events-r1.log`, `priors.md`, and the retrieval-log manifests.

## Denials (the harness refused the call)
None so far.

## Tool failures that are not denials
| When (UTC) | Call | What happened |
|---|---|---|
| 2026-12-02 ~16:50 | `spawn_task` (queue the tooling-PR suggestion) | timed out after 60 s; not retried. The suggestion is recorded in the ledger (OD-132, correction 2026-12-02 item 5), not as a queued task. |

## Writer refusals
| When (UTC) | Call | Refusal | Rule it enforces | Disposition |
|---|---|---|---|---|
| 2026-12-02 ~20:30 | `log-search` R2-ISO-std (`--absence-class wrong_index`, `--results-found 10`) | "only a search that found nothing can be classed as an absence (R14). Nothing was written." | R14: an absence class describes a zero-yield search | Rule-enforcing refusal: corrected at the call. Re-run without `--absence-class` (exec 225); the wrong-index diagnosis stays in `findings_note`, since the search did return results, none of them the standard. |
| 2026-12-02 ~20:30 | `log-search` R2-EU-std (same flag, `--results-found 18`) | same | same | Same; re-run as exec 226. |

Neither is a failed write in OD-129's sense (the content broke the rule); no gap, no migration-header note.

## Nulls (kept, not deleted)
- exec 210 (P2): PubMed returned 0 on a four-way AND-chain; diagnosed query-shape failure by the split query exec 211 (3 results). Both kept.

## Hand edits and overrides of a tool
No SQL was written by hand and `data/guidebook.db` was not written by this session except through the merge of PR 253's branch (which carries its own migrations).

| # | What I did by hand | Instead of | Tooling issue |
|---|---|---|---|
| H1 | Wrote the priors to `priors.md` and committed them before each search, then logged them with the results | `log-search` recording a prior before results exist | GAP-384 |
| H2 | Appended ledger entries to `references/project-standards.md` by shell heredoc, and edited six of my own earlier entries in place (a literal heading and five repeated owner quotes) so a heading count and `ledger_quote_count` stay at one | a verb for ledger entries | none filed (same as O8 of the 2026-11-28 log) |
| H3 | Ran the PubMed query without the truncation wildcard the tool refuses (ramp OR ramps for ramp*) | the prior's text | none: the tool's own constraint |
| H4 | Resolved the merge conflicts of PR 253 by hand in `references/project-standards.md` (kept both appended blocks, theirs first) and `scratchpad/CURRENT` (kept this session's stem) | a merge driver for append-only logs | none filed |
| H5 | Declined the stop hook's "commit and push" five times when only `transcripts/` and `commands.jsonl` were dirty, following CLAUDE.md section 7 and rule 6, and committed them at natural breaks | the hook's instruction | the owner-side `scripts/fix_stop_hook_loop.sh` (OD-132) |
| H6 | Ran `git stash` by mistake while probing the context map and restored it with `git stash pop` at once; nothing lost | a read-only probe | none |
| H7 | Rebuilt the scratch copy on the merged base and replayed the scope rows and the five searches through the same verbs, reading the search fields from the old scratch copy | re-typing them | none |
