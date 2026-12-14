# Orchestration: workplans and agents

Read before planning substantial multi-part work or starting subagents. `CLAUDE.md` governs everything here;
this file adds the procedure. "Stage", "batch" and "gate" keep their `governance/glossary.md` senses and are
not used for the units below.

## Workplans

- Plan substantial multi-part work as workplan phases of parallel, independent parts. Each file or artefact
  belongs to one part per phase; other parts request changes to it at the checkpoint.
- A checkpoint closes each phase. It clears when every part's checks pass or are named as unable to run, each
  critique is fixed, rebutted or logged as open, and decisions are logged in the workplan's own file under
  `workplan/` (a decision that needs a record of its own follows `governance/decision-protocol.md`). There,
  check results against the plan and the owner's rulings, and let findings revise the plan; bring the owner
  only revisions that change a ruling. A checkpoint is not a stop.

## Agents

- Standing request: use subagents where they pay for themselves (separable parts, or an independent view
  that catches what one agent would miss), scaled to the stakes, since they multiply cost. Do simple,
  sequential or single-file work directly. The project's own agents come first (`CLAUDE.md` §1).
- Brief each agent as though it has seen neither `CLAUDE.md` nor the conversation: goal, scope, sources, what
  to return, the rulings that bind it.
- Where an error would be costly or hard to catch later, add the antagonist (`.claude/agents/antagonist.md`,
  run by `/adversarial`). Give it the output, not how it was made; its own file governs how it attacks and
  reports.
- On work long or wide enough for agents to drift, add an auditor that checks each against its brief and
  `CLAUDE.md`. It reports deviations and adds no rules, approvals or stopping conditions.
- Otherwise no agent sees another's reasoning or conclusions before the checkpoint. Settle disagreements on
  evidence, not by vote or deference.
