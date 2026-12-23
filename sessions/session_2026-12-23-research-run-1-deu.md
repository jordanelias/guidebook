# Research run 1 of 3: Germany, in German

A research session: rows only, no code, schema or check changes. Scope and method: `workplan/2026-12-23-research-routine/PLAN.md`
(sections 2.2 and 4; on the branch of pull request 282 when this ran). Counts are not typed here; the commands that give them are at the end.

## What was admitted

- **REF-01121, schAUT handbook (2024), Co-1.** Barriers for autistic pupils in inclusive schools. Two of its eight authors, Stephanie
  Fuhrmann and Mark Benecke of White Unicorn e.V., are named in its foreword as autistic researchers and permanent members of the team.
  Its proposals by autistic respondents were recorded; those by teachers were read and left out of the autistic rows.
- **REF-01119, Deutscher Schwerhörigenbund, refeRATgeber 3 (2018), T2.** Offices for hard-of-hearing employees. Its figures restate
  DIN 4109 and DIN 18041.
- **REF-01120, ASR V3a.2 (as amended May 2025), T5.** The technical rule on accessible workplaces, in force, with its drawings.

## Judgments the owner may want to look at

- **ASR V3a.2 is filed at T5, not T6.** The rule says an employer who keeps to it may assume the workplace ordinance is met and may choose
  another solution of equal safety, so it is guidance with legal effect, not itself the ordinance.
- **Movement spaces share one parameter.** Turning, transfer, passing and door-side movement spaces all went to the parameter "turning
  circle", because the held German forms put `Bewegungsfläche` there. Each row's setting says which space it is. A determination must
  read the settings before it picks a value.
- **Autistic proposals carry no figure.** The handbook's two numbers that touch a room (60 dB, 3300 kelvin) come from other authors. The
  first is a reported finding; the second waits on a unit.
- **Two conflicts are proposed, not settled:** contrast for people with a visual impairment against calm colour for autistic people, and
  short reverberation for hard-of-hearing people against audible room cues for blind people.

## What was not done, and why

- **DIN 18040-1:2010-10 is to be withdrawn in 2027-01** and replaced by a new edition (DIN's own page). The text held (REF-01040) is the
  2010 edition, and its figures were not extracted further in this run. Filed as a gap at the highest priority.
- The hard-of-hearing association's own building guide could not be retrieved from its site, a university copy or the Internet Archive.
- DIN 18041, DIN 32975, DIN 32984 and DIN 4109 are sold and were not retrieved. The model building code was located and not retrieved.
- Nothing from the occupational therapy association or from Deaf signers' own organisation was found; both are gaps, not absences.
- No determination was computed and no page rendered. Economics was not searched or recorded.
- No cell was fixed by hand, so there is no `spot-repairs.jsonl`.

## Returns to an earlier stage

- Judgment to base: reading the three sources brought new terms and parameters, and each source's reading was then recorded again at the
  enlarged catalogue.
- Evidence to research: the handbook's reference list led to the text of the autistic self-help group Enthinderungsselbsthilfe (2008), staged.

## Next for Germany

The federal guide "Barrierefreies Bauen 2.0" (BBSR, December 2025, free) first; then the Enthinderungsselbsthilfe text; then the 2027
edition of DIN 18040-1 when it can be had.

## Where the counts are

`SELECT count(*) FROM <table> WHERE created_by_session = 'session_2026-12-23-research-run-1-deu'` for any table. Problems with the machinery:
`scratchpad/session_2026-12-23-research-run-1-deu/issues.jsonl` and `refusals.jsonl`. The working files that wrote the rows are in `work/` beside them.
