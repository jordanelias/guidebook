# Research run 4: Canada, in French

A research session: rows only, no code, schema or check changes. The queue (`python3 scripts/db.py next-run`) gave the item: Canada in French, which owed the work of
disabled people's own organisations, of occupational therapy bodies, and the standards and codes. Counts of rows are given by the commands at the end; the figures
here describe the sources or the run's own checks and were read when it closed.

## What was cleared first

- Eight phrases that earlier runs had recorded and never judged: five name terms already held, three are not names of anything.
- REF-00570, a review of speech in classrooms, could not be had. The publisher refuses automated requests, two indexes list it as closed, and fetching an archived
  copy was denied by the permission system. It is marked `paywalled` and leaves the list; whether an archived copy may be fetched is open (GAP-794).
- The eight register rows whose repairs came with pull request 298 (GAP-684, 751, 768, 769, 770, 772, 773, 774) were each tried or read in the merged code, then closed.
  Two leave a remainder, now in the register: a sign written straight before a letter still swallows text, and a source retyped grey is only warned about, not refused.

## What was searched

Fourteen web searches, one at a time, each planned before it was fired; and three searches of an index for works that cite the admitted sources, which found nothing
and can hardly find such works. All kinds the queue asked for were covered. **Nothing by Quebec's deaf people on buildings was found** in two searches in different words:
thin, not proven absent (GAP-776).

## What was admitted

- **REF-01139, Ratelle, Lemay and Kreis (2003): criteria for people with a visual impairment.** By the Institut Nazareth et Louis-Braille and Société Logique, at the
  initiative of Montreal's association of blind and partially sighted people, whose representative reviewed them. Routes, doors, stairs, lifts, signs, light and contrast
  inside public buildings, each as a minimum or a recommendation, for new buildings and for renovation. Tier 2. **Not co-produced as filed:** two specialists and a consultant
  wrote it from the literature; one users' representative was consulted. All are credited.
- **REF-01140, Nader and St-Jean (2025): homes of autistic adults.** Interviews with 42 autistic adults, by a team of which two autistic people were members. It gives no
  level of sound, light or temperature. **Grey, tier 3, until the owner answers OD-177.** This run first filed it as co-produced evidence.
- **REF-01141, the Canadian association of occupational therapists (2024): assessing and modifying the home.** Two pages; it lists what therapists do and gives no dimension.
  The first source held of its kind (co-2).

## Judgments the owner may want to look at

- **OD-177.** Is a research report paid for by a government office, with no outside review stated, disabled people's own evidence (tier 1) because two autistic people were
  on its team of eight, or grey literature (tier 3)? The rulings require that co-production be named and proven, which it is here, and do not say that this is enough;
  OD-172 makes such a report grey, and OD-175 lifts only disability institutes. The more cautious choice stands meanwhile. One call undoes it.
- **Wider is not always better.** The criteria say that a very wide area of movement can hinder orientation. "Wider is better" for corridors had been set by an earlier run as
  an inference; it was unset by hand, as run 3 did for four other parameters.
- **Light pulls two ways.** The criteria for people with a visual impairment ask for twice the usual light and recommend fluorescent lamps; autistic adults speak of
  discomfort at fluorescent lamps and ask for dimmers. Recorded as a connection. Both ask for dimmers and praise natural light.
- **A contrast of 70 percent** is a ratio in this source, not a difference of reflectance points, and the source words it three ways. It is kept in words, so that nothing
  compares it with the figures of other countries (GAP-780).
- **Amounts of light** are recorded one to a row, in words, until a unit and a kind of quantity exist for them (GAP-447).
- The criteria are of 2003 and lean on the Quebec code of 2000. Figures that they take from it are marked and not counted as the authors' own.

## The independent critic, and the adjudication

One critic of another model (adversarial pass 26) read this run's rows, run 3's repairs and the corrections of the quality control of the same day. It found no figure and no level
that differs from the French in what was written first, and sustained eighteen objections. The chief ones: ten letter heights for signs read by sight filed as raised letters; many statements
with no row; amounts of light crowded into one cell; general French words typed as synonyms of narrow terms; a population called exact that is a part; harm without its mark.

A further Opus instance, which had written none of the rows, decided each: **fifteen accepted and repaired, three disputed, one the owner's.** It read REF-01139 whole again
and every row of the other two, wrote 180 rows (new ones and replacements) and withdrew 32. The disputed: that sources were staged as candidates after they were admitted (true, no row is wrong for it);
that the title at the head of a page does not belong in a figure's place; and where four corrections stand (they stand; the brief named the wrong file). Its report is
`scratchpad/session_2026-12-24-research-run-4-can-fr/qc-report.md`. Its English texts were read by two more instances.

**The four corrections that nobody had read again** (from the quality control): the critic found all four in place and right. Two rows of run 3 that should have carried the mark for harm were written again.

The adjudicator and the author are the same class of model; the critic is not. The repairs were not read by a second critic: the next run's critic takes them.

## What was not done, and why

- **No code or standard was read.** They were searched for, as the queue asks, and located. The Quebec building authority published a new guide on 30 March 2026, which overtakes REF-01048; it is
  the first thing to read, then the decree it explains, the federal standard on dwellings of 2025 and the national code of 2025 (GAP-775, GAP-404).
- No determination was computed and no page rendered. Economics was not searched or recorded.
- Statements of REF-01140 on neighbourhoods, services and money have no row, except the few on places. Its review of 40 studies was read and left to those studies.
- The slides of 2026 on streets without kerbs, by co-design in Montreal, are the first lead to read for disabled people's own work; so is the 2024 survey led by autistic people.
- Whether a later edition of REF-01139 exists was not looked into.
- The large PDFs are not committed; the retrieval log says where they came from. The texts read are.
- `scripts/fix_stop_hook_loop.sh` was not run, as instructed.

## Problems with the machinery

In the register (`python3 scripts/db.py issues --open`). A heading warrant was refused some 145 times because the loader named the group's heading outside the figure's place; that was this run's
mistake, made once and repeated by a script. Seven cells were changed by hand, each in `spot-repairs.jsonl` with its reason.

## Returns to an earlier stage

- Judgment to base: the sources brought new terms and parameters, and the adjudication four more terms; the readings of REF-01139 were recorded at the enlarged catalogue.
- Adjudication to evidence: REF-01140 changed type, and the two index lookups on REF-00570 were made again so that they are saved.

## Next

Canada in French is gone from the queue. `next-run` names two topics in French next, `accessible-circulation-geometry` and `acoustics-speech-intelligibility-disability`, and REF-01104 to clear first.
What is still owed for Canada is reading, not searching: the leads above.

## Where the counts are

`SELECT count(*) FROM <table> WHERE created_by_session = 'session_2026-12-24-research-run-4-can-fr'` for any table (withdrawn figures carry `retired_at`).
