# Python style rule and orchestration procedure adopted from two owner drafts

**Session id:** `session_2026-12-14-python-and-orchestration-rules`
**Branch:** `claude/magical-shannon-rpxiv9`. **Session kind:** tooling (governance prose only); no research row, script, schema or check change.
**Pointers:** `sessions/LATEST` moves to this session; `sessions/LATEST-RESEARCH` does not.

## 1. What the owner asked

The owner supplied two drafts, `python.md` and `orchestration.md`, asked how well they fit the project, then instructed: adjudicate the best choices, implement fully, close the session.

## 2. What was written

- `.claude/rules/python.md`, loaded only when a file matching `scripts/**/*.py` is read or written.
- `governance/orchestration.md`, reached through one new row in `CLAUDE.md` §9's table.

## 3. Adjudications (the owner's drafts were changed; each change is reversible by the owner)

Python draft:
- Removed: the dataset catalogue (`conf/catalogue.toml`), `conf/*.toml` config, the single bootstrap module and the numbered data folders. Reason: the data is one SQLite file reached through `GUIDEBOOK_DB_PATH`, config lives in `governance/*.yaml`, stage order lives in `governance/pipeline-contract.yaml`, and each script is its own entry point; a second home for any of these breaks `CLAUDE.md` rules 5 and 8 and §8.
- Removed: "every Python job has this shape from its first file". Replaced by: the rule applies to code added or changed and is no warrant to restructure.
- Removed the Cosmic Python and Kedro references with the parts they stood for.
- Narrowed `paths` from `**/*.py` to `scripts/**/*.py`, so the harness hooks under `.claude/hooks/` are not held to it.
- Kept: pure core, I/O at the edges, dependencies as arguments, no import-time side effects, explicit dict registries only at two implementations, functions over hierarchies, standard library first, tests with plain values and fakes.

Orchestration draft:
- "Stage", "batch" and "gate" are fixed in `governance/glossary.md` to other senses. Replaced by "workplan phase" (a live sense the glossary lists), "part" and "checkpoint" (the draft's own gloss of its gate).
- "The working agreement" replaced by `CLAUDE.md`. [ASSUMPTION: the owner's phrase names the standing instructions; in this repository that is `CLAUDE.md`.]
- The antagonist paragraph now points at `.claude/agents/antagonist.md` and `/adversarial`. Dropped from the draft: "states the work's strongest form", which the agent file's "do not summarize the work back" contradicts, and "reports what it confirmed as well as what it broke", which the agent's SURVIVED rows already require.
- "Decisions are logged" given a home: the workplan's own file, or `governance/decision-protocol.md` for a decision needing its own record.
- First person ("my rulings", "bring me") rendered as "the owner".

## 4. Not done

- No adversarial pass: governance prose of two short files, judged below the stakes `governance/orchestration.md` itself sets for one.
- Whether path-scoped rules load in cloud sessions is not stated in the Claude Code memory documentation (read 2026-12-14); it was not tested.
- No existing script was changed to meet the Python rule.
