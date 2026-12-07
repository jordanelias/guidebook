# Spot repair of the visual-aids and wayfinding batches (Opus-class review)

**Session:** `session_2026-12-07-visual-aids-wayfinding-spot-repair`. A repair session: no searches and no admissions, so the research definition-of-done rules R1, R9a and R9b have nothing to examine here.
**Why:** the owner asked that all of the session's work go to an Opus-class instance for spot repair, with every repair logged for provenance, and ruled afterwards that spot repairs may reach the canonical database provided what was repaired is logged for later tool correction (`references/project-standards.md`, owner statement 2026-12-07).

## What was done

- An Opus-class agent that did not write the batches reviewed all four batch stems against the saved source files and repaired what the sanctioned writers allow on a scratch copy of the database. Its transcript is `transcripts/harness_11cd44b5/subagents/*_other_aed78b19.jsonl`.
- **The ledger of record is `scratchpad/session_2026-12-07-visual-aids-wayfinding-spot-repair/spot-repairs.jsonl`** (one line per repair or attempted repair: subject, defect, evidence, rule, exact command, result, rows affected, outcome) with a plain summary in `SPOT-REPAIRS.md` beside it. Derive counts from the ledger; none is quoted here.
- SR-060 is the parent session's own repair, made by hand SQL on the scratch copy under the owner's ruling: the batch-4 adversarial pass had been stored with a subject-commit hash the parent typed wrongly; no verb edits `adversarial_passes`; GAP-407 asks for the writer to resolve the hash in git.
- The Opus agent's closing findings block for batch 4 is recorded as the batch's adversarial pass (the reviewer transcript above); its repairs reach the canonical database through the data migration of this session, not by editing the database file.

## Not repaired, and why

Items the writers refuse (author roles on REF-01051, the TEK17 corporate author, observation locators, REF-01066's mined status, typed `results_found` on four searches) are in GAP-403 to GAP-406 and the ledger. Judgment questions were left alone by instruction: DPO restatements as Co-1, T2 or T5; parameter grain; alias grain; lens basis of tier-1 rows (GAP-405). Committed records (session records, attestations, manifest labels, scan fields) are immutable and were not edited; their errors are in the ledger.

## Renumbering onto main (merge of PR #261 with main after PRs #259 and #260)

Main gained the acoustics batches while this branch ran, and both wrote ids in the same tables. The branch's twelve data migrations were therefore replaced by one regenerated migration (`data_20261207035237_2026-12-07-visual-aids-wayfinding-spot-repair.sql`) that inserts this branch's rows renumbered onto main's id space, following the method and script of the acoustics session (`scratchpad/session_2026-12-06-acoustics-research/remap.py`, extended here with term, parameter, alias-form, pass, finding and lead id spaces and with `adversarial_findings.subject_key`; the extended script is `scratchpad/session_2026-12-07-visual-aids-wayfinding-spot-repair/remap_mine.py`). The shifts per id space are in `id-shifts.json` beside it (`[shift, base maximum]`: an id above the base maximum moved up by the shift).

**Every id written in the batch session records, attestations, the spot-repair ledger, scratch notes and commit messages of this branch predates the renumbering** and is not edited (those files are immutable); read them through `id-shifts.json`. For sources: REF-01050 to REF-01052 are now REF-01068 to REF-01070, REF-01053 is REF-01071, REF-01054 is REF-01072, REF-01065 to REF-01067 are REF-01083 to REF-01085; REF-00522 and REF-00530 are unchanged. Prose references inside the database rows (notes, findings) were remapped by pattern; bare numbers in free text may still carry old ids. The adversarial passes are now 15 to 17 (old 14 to 16) and parameters 14 to 22 are now 15 to 23.
