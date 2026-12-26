# Brief for the critic

Subject commit: b302a0d42651ea17f771264eb0ec3f139842a3a8 on branch claude/directions-from-sources-20261226. A data session: rows only, it searched nothing and admitted nothing.

## Part 1. The ten directions

Migration data_20261226022242 sets `base_parameters.accessibility_direction` on parameters 4, 7 (contested), 9, 15, 30, 107 (higher), 26, 78, 99, 109 (lower), and closes GAP-990 by commit 0057e8c2. A direction cannot be changed by a verb once set, so a wrong one is grave. Nothing here is merged yet.

For each: read the quoted sentences in the saved source (files are named in the packets), then ask
- does the source state it for this parameter as defined, for every live row filed under it, or only for a special case?
- does any other live row, on a parameter or a provision (`source_value_extractions`, `provision_term_id`), say the opposite for some group? The author looked by keyword and by the parameter's own rows only.
- is every quote, translation, page, extraction number and group in `direction_rationale` right?
- would the engine choose a harmful value by it?
Weakest, by the readers' own account: 9 (REF-01105 on extra-wide doors), 15, 26. Not asked of any reader: the wording of the rationales, and 109's rationale, which joins three tables of measurements.
Papers in scratchpad/session_2026-12-26-directions-from-sources/: directions.json, reader-brief.md, packet-directions-1.json and -2.json with their answers.

Then the other way: did the session leave a parameter unset although a recorded sentence states its direction? 31 proposals were refused by the readers; about 90 parameters were never proposed (author's judgement alone). Sample both.

Also: `engine-trial.json` says door width for people with mobility impairments would become at least 1200 mm. It rests on extraction 5411 (REF-01223, a door for a blind person with a guide dog or helper), linked to MOB by context. Is that link warranted by the passage?

Entry 94 (lift car size), set by run 17 from extraction 5518, was read again and held.

## Part 2. Hand repairs no critic has read

Migrations, with the folder of each session under scratchpad/ (spot-repairs.jsonl holds each cell changed by hand, before and after):
- data_20261223232423 (session_2026-12-23-repair-1-register): register rows and 24 jurisdiction cells
- data_20261224030453 (session_2026-12-24-repair-2-queue)
- data_20261224063648 and data_20261224065321 (session_2026-12-24-qc-adjudication): 76 cells by hand, 91 new figures, 387 group links, 100 translations. The largest body here: start with the hand cells.
- data_20261225003232 (session_2026-12-25-repair-run-9-to-13): 194 figures updated, 5 cells by hand
- data_20261225021904, data_20261225021907, data_20261225022637 (session_2026-12-25-research-run-14-eu-fr, after its critic): 5 cells by hand
- data_20261226013126 and data_20261226013154 (session_2026-12-26-research-run-17-low-vision-and-failures): 21 cells by hand
Judge the cells as they stand now in data/guidebook.db: a later migration may have mended one. Read each sampled cell against its saved source. A cell changed by hand must differ from no rule that a verb enforces (a tier, a new code or number, a critic's finding, an unfetched author, title or figure are never changed by hand).
Say how many cells of each session you read, and which you did not.

Do not write to the database or change a file. Type no e-mail address and do not search for one.
