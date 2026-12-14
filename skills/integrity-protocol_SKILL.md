# SKILL: integrity-protocol — a claim carries its warrant, and the author is not the one who checks it

**Status:** ACTIVE. Ratified 2026-07-13 (`decisions/DR-2026-07-13-integrity-protocol-three-modes.md`,
`decisions/RATIFICATION-RECORD-2026-07-13.md`); narrowed 2026-08-19 by
`decisions/DR-2026-08-19-research-restart-operative-instrument.md` section 7, which binds the adversarial pass to a
diff that wrote data or synthesis and forbids one on a plan, a critique, a handoff or a census.
**Applies to:** a session that writes research rows, or that touches a synthesis path (`CLAUDE.md` rule 2).
**What it is for:** the defects it was written against sat at the seam between what a document claimed and what the
artefact held, in work that had passed its author's own checks. It makes that seam visible. It does not make the
author rigorous, and it does not replace the owner's judgment.

This file orders three existing mechanisms. Each mechanism's own file is the home of its detail; nothing is restated
here that a command prints.

## Mode 1 — before writing: make the defect hard to write

1. **A number is written as the command that computes it** (`CLAUDE.md` rules 7 and 7a). Every absolute or total
   (all, none, never, only, every, first, complete, N of M) is recounted by a command run in this session, or is not
   written.
2. **A relayed claim keeps its caveat.** What was read in a report and not re-run is written as reported, with its
   source, never as verified. A value shown without its marker, flag or locator is a different claim.
3. **A check ships with the input that turns it red** (`CLAUDE.md` section 8: a test that can go red). A new check or
   validator goes into `governance/check-registry.yaml` with its selftest (the registered selftest checks:
   `grep -n -E '^- id: .*selftest' governance/check-registry.yaml`), and `python3 scripts/run_checks.py --selftest`
   passes. A check that has only ever passed is unverified.
4. **A document that proposes a rule applies the rule to itself and to its own example.**
5. **Sources are preserved before they are distilled.** An agent's report is committed with its transcript
   (`python3 scripts/preserve_transcripts.py`, `CLAUDE.md` rule 6) before anything is summarised from it.

## Mode 2 — while writing: the claims docket

`scripts/audit/claims_docket.py` is the mechanism, and its docstring is the home of the trigger classes, the docket
line format and the annotations a line may carry (read it: `python3 scripts/audit/claims_docket.py --help`, then the
docstring).

- `python3 scripts/audit/claims_docket.py generate --base origin/main` scans the prose this diff adds and appends each
  triggered claim to `working/claims-docket.md`.
- Annotate each new line with its warrant as you go, not at the end of the session: by then the author no longer
  remembers which claims were run and which were assumed.
- `python3 scripts/audit/claims_docket.py check` exits 1 while a line has no annotation. It is the registered check
  `claims_docket`, basis `definition-of-done`. Commit the docket with the work.
- Beyond the scanner: before a figure from the corpus travels, look for a retraction or an unverified mark on it
  (`evidence_sources.verification_status`, `source_value_extractions.retired_at`); when you favour a conclusion, apply
  the strictest test to that conclusion and say which test it was.
- A correction of your own earlier claim is made in the open: the corrected sentence in the file, the account of the
  error in the commit message. Touching a synthesis path needs its attestation in the same commit (`CLAUDE.md`
  rule 2). The doctrine-sha commit token was abolished 2026-08-19 (OD-10 item 4): do not add it.

## Mode 3 — before "done": the gate and the independent pass

1. **The mechanical battery** is `scripts/preflight.sh`, run once, when the diff is ready (`CLAUDE.md` section 1). It
   reads `governance/check-registry.yaml` and gates the diff against `origin/main`. Before trusting a green line,
   confirm the check had a subject (the count it prints after EXAMINED) and could have gone red on the defect in front of you. A
   check red on untouched `main` says nothing about the diff: confirm against `origin/main` before owning or
   disowning it.
2. **The adversarial pass** is `/adversarial`: the `antagonist` agent, read-only, in a context that is not the
   author's, briefed to break the claim. A pass the author runs on its own work is not a pass, and
   `record-adversarial-pass` refuses one whose reviewer and author transcripts are the same file. The lens set is
   the CHECK of `adversarial_findings.lens`; `run-pipeline` section 8 assigns each lens to accuracy, logic or
   sequence. The pass also reads what the author told the owner in chat: an overclaim made in conversation counts.
3. **Every finding is disposed**, one at a time, after you reproduce it against the artefact:
   `dispose-adversarial-finding` (its dispositions are the column's CHECK; `--help` prints them). A sustained finding
   is repaired by a migration in the same pass; a disputed one caps the cell at provisional with the dispute recorded
   (`raise-determination-gate`); a doctrine question goes to the owner. Where the pass contradicts something an
   attestation claimed, the attestation gains an entry under `deviations` (`schemas/attestation.schema.json`).
   `close-adversarial-pass` refuses a pass with a lens missing or with no `SURVIVED` row.
4. **The gate.** A research batch is finished only by `/batch-done`. No "done", and no pull request, while a finding
   is undisposed or the battery is unrun; the pull request is opened last (`CLAUDE.md` rule 9).

## What this does not do

It does not ratify anything, and it is not run on plans. The pass's output is an input to the owner's judgment, never
a substitute for it.
