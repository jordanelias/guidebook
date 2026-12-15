# Build brief: the reconciled research design, §6.1 (a tooling-only PR)

The owner (2026-12-15): "we should build the fable proposal from earlier". You build ONE rank of `DESIGN.md` §6.1 (the
reconciled v2: Fable-class design, Opus interrogation, Fable response, Opus reconciliation; a delegated proposal, not the
owner's words), as an Opus-class implementer. Read, in order: `/home/user/guidebook/CLAUDE.md` (binds you; §8 minimal code and
'what wrong thing reaches the guidebook'; rules 3, 4, 5, 7a, 8, 10), `workplan/2026-12-14-premise-check-remediation/IMPLEMENTER.md`
(the rules for an implementer: scratch copies, red-then-green tests, schema migrations applied with `migrate_db.py` after a
`--rebuild` comparison, no commits, no data rows), then `DESIGN.md` §1 to §6 and its reconciliation log (the parts your rank
touches), `CRITIQUE-1.md` and `RESPONSE-1.md` for the challenges that shaped it, and `governance/owner-rulings-guide.md` §2d
and §4 (the owner's rulings the design must not contradict: R1 order is an order, not a refusal (OD-150); research in every
listed language; a pair not yet searched is not evidence of absence; the priority set is P1 to P3 plus UN and ISO).

The design is a model's work and is unbuilt: **verify each claim it makes about the code against the tree before you build on
it** (the figures are commands: re-run them). Where the design is wrong or unbuildable as written, build the smallest correct
thing and say so; do not build what it withdrew (§6.1 'Not built'). Another implementer may be editing other files at the same
time (the orchestrator says which); `git status` first. You write no research rows and no data migration; a schema migration is
numbered after the last numbered one (`ls scripts/migrations`) and applied to `data/guidebook.db`.

Reply (≤ 300 words): built / refused (why); files changed; each test red-then-green; every caller swept; what the design
got wrong; what you could not verify.
