# Research run 5: two topics in French

A research session: rows only, no code, schema or check changes. The queue (`python3 scripts/db.py next-run`) gave the items: `accessible-circulation-geometry` and
`acoustics-speech-intelligibility-disability`, both in French. Counts of rows are given by the command at the end; the figures here describe the sources or the run's own checks.

## What was admitted or read

The limit is three sources read whole, the one to clear first included.

- **REF-01104 (cleared first): a review of light and colour for autistic people.** Read whole at last. It calls fluorescent light the only trouble named clearly and consistently; dimmers and daylight are
  preferred. None of its seven studies measured the light, so it gives no level, and most of those asked were parents and teachers.
- **REF-01060, Carleton University's accessibility institute (2023): acoustics of buildings.** Held since 6 December but only skimmed; the writer refused a second admission, and it was read whole instead.
  It joins a review, a survey of 212 disabled students, and stories made with 25 people with lived experience. Tier 2, as the owner ruled for institutes (OD-175).
- **REF-01147, APF France handicap in Haute-Garonne (2023): building a house for a person with reduced mobility. The one new admission.** Corridors, doors, garage, bedroom, bathroom, toilet.
  Tier 2 until the owner answers OD-178.

## What was searched

Eleven web searches, one at a time, each planned before it was fired, and one look for works that cite REF-01060 (none in that index). Every kind of work the queue asked for was searched for in both topics.
**In French, no study with wheelchair users on the space to turn, pass a door or use a corridor was found, and no review** (GAP-805). Nor was any survey by an association of hard-of-hearing people on the
acoustics of buildings. Both are thin, not proven absent: two or three web searches, and no index of studies was asked in French.

## Judgments the owner may want to look at

- **OD-178.** A local group of a disabled people's association wrote its own guide to building a house. Some figures repeat the French rules, others go further. Is such a guide disabled people's own evidence
  (tier 1) or an organisation's guidance (tier 2)? The answer of 2026-12-07 makes a restated norm tier 2; it does not speak of a guide that goes further. The guide does not say who the members of the group are.
  The more cautious choice, tier 2, stands meanwhile, and is what the adjudicator recommends. One call changes it.
- **The association finds the rule too small in two places.** A corridor of 90 cm, "said to be enough", is better made wider; a recess to roll under should be 50 cm deep and 80 cm wide, where the rule asks for 30 and 60.
- **Most of its other figures are the French rules again.** Twenty-two rows name the rule as their root, so that they do not count as a second voice.
- **Noise need not be loud to shut people out.** Disabled students had trouble in rooms at levels that the report calls in line with an international standard; the standard's levels rest on studies of people who hear well.
- **Sound serves some and hinders others.** Blind people find doors and counters by echoes and small sounds; others need less noise and less echo. The report answers with rooms of different kinds in one building. Recorded as a connection.

## The independent critic, and the adjudication

One critic of another model (adversarial pass 27) read this run's first migration and the repairs of run 4, which nobody had read since they were made. No quotation and no value differed from its source.
It sustained sixteen objections and held one back for the owner. The chief ones: general French words filed as synonyms of narrow terms ("largeur" for the width of a garage); figures of the French rules credited to the
association; a lead said to be held that was not; marks for harm set unevenly.

A further Opus instance, which had written none of the rows, decided each: **fourteen accepted, some in part, and repaired; two rejected; one the owner's (OD-178).** It withdrew 18 rows and wrote 32, among them four old
rows of run 3 and run 4 that lacked their mark for harm. The rejected: that eleven lengths written the French way ("1m40") should not have been entered by hand; and that figures of REF-01139 have no row, since a gap
of run 4 already lists them all. Its report is `scratchpad/session_2026-12-24-research-run-5-topics-fr/qc-report.md`. Every English text was read by a second instance.

**Run 4's repairs:** lighting amounts, letter heights, levels and all seven cells changed by hand were found right. Fifteen amounts of the lighting society are now marked as that society's, and one French word was translated again.

The adjudicator and the author are the same class of model; the critic is not. The repairs were not read by a second critic: the next run's critic takes them.

## What was not done, and why

- **The Lorient specification of January 2026 was not admitted**, because the limit was reached. It is the first thing to read on circulation: made for social housing with occupational therapists and users'
  representatives, with door widths, turning spaces and forces that go beyond the rules. It was read nearly to its end to choose between the two finds, which cost time that the limit is meant to save.
- Of some seventy older leads of the circulation topic, four were set aside; the rest were not taken up.
- No determination was computed and no page rendered. Economics was not searched or recorded; the chapters on money in REF-01147 were left out.
- The French rule for private houses is not held, so some figures of the memento may repeat it unseen.
- The PDFs are not committed; the retrieval log says where they came from. The texts read are.
- `scripts/fix_stop_hook_loop.sh` was not run, as instructed.

## Problems with the machinery

In the register (`python3 scripts/db.py issues --open`). New: lengths such as "3m30" are read as two numbers (GAP-815), so eleven rows were written with the reading corrected for that call alone. The check on
translations read them the same way and went red; the English of those rows now says "3 m 30", as the French does, and the check passes (fourth migration). Besides, several cells have no verb
that corrects them. Every cell changed by hand is in `spot-repairs.jsonl` with its reason, most of them only naming who is restated.

## Returns to an earlier stage

- Judgment to base: the sources brought new terms and six parameters, and the readings were recorded at the enlarged catalogue.
- Research to evidence: a report found by search proved to be held, and was read whole there.

## Next

Both topics are gone from the queue. `next-run` names Norway in Norwegian next, and REF-01105 to clear first.

## Where the counts are

`SELECT count(*) FROM <table> WHERE created_by_session = 'session_2026-12-24-research-run-5-topics-fr'` for any table (withdrawn figures carry `retired_at`).
