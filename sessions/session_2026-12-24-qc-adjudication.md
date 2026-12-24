# Opus adjudication and quality control of the research routine's first runs

Asked for by the owner on 2026-12-24 (OD-174). Subject: what pull requests 283 to 290 and 295 merged: research runs 1, 2 and 3, the repairs between them and the
regrade of commissioned reports. Rows only here; faults in the code are on branch `claude/qc-adjudication-code`. Nothing was searched for and no source was admitted.

**Verdict: the figures are sound; what surrounded them was less so.** No live figure, unit or limit was found to differ from its source. What was wrong lay in what a
figure was filed under, which people it was linked to, whether an example read as a rule, where a quote was cut, and what had been left without a row.
**Not every repair the runs reported had been finished.**

## How it was read

Seven Opus readers took the nine sources, one the repair code, one the register. Each opened the source at every row. The session's own instance decided each finding from their
evidence, settled the regrade itself, made every correction on a scratch copy, and had the rows and translations it wrote read by one more Opus instance, which found four faults; they were
corrected before anything was stored. All nine are of the same model class as the author of the runs, so this is a second instance, not a second kind of model.

**In full:** every live figure and provision of the nine sources with its quote, place, value, qualifier, links and translation; their terms and word forms; every survey percentage used, against
the pictures of the tables; population grades; runs' searches, gaps, conflicts and connections; every line of the register files and every logged hand fix against the database; every source's tier under the rulings of 2026-12-24.
**By sample:** run 3's 175 staged leads (36 drawn at random, seed 7, and those the critics name; the 169 with a saved list were matched to it by title); the handbook's clauses that no row uses (every one of autistic respondents' proposals, part of the literature chapters).
**Not reached:** result counts of web searches, of which no list was kept; chapter 10 and the reference list of the autism handbook; the files behind leads, which are not kept; whether every German word form run 1 retyped by hand is typed well; the live hook that saves
web searches (tried on a recorded answer only). The regrade's engine comparison was read, not run again.

## Findings of the critics: which were not settled, and are now

All 99 findings of passes 22 to 25 were adjudicated; the reasons are in `scratchpad/session_2026-12-24-qc-adjudication/reports/` (`findings_adjudicated`) and, for pass 25, below. A stored disposition cannot be changed, so what follows is the record.

| Finding | Decision |
|---|---|
| 494 (disputed): is the workplace rule's *Schrägrampe* a ramp or a path? | **A ramp.** It joins levels, stands in for stairs and has landings and wheel guards; the rule's note sets apart only the DIN 18040-1 structure. Refiled under ramp gradient, ramp run length and landing length; GAP-715 closed |
| 506 (disputed): the type of the Bochum paper | **No change.** It is marked "reviewed paper" and is not a commissioned report |
| 493 (disputed): the statement of Inclusion Handicap inside REF-01134 | **Stays open.** A later run owes it an admission of its own, under its own authors, and a judgment whether it is Co-1 (GAP-712) |
| 503: the direction of the gap between platform and train | The critic let it pass; it was wrong. The sentence it rested on is about joints in the platform's surface. The direction holds on another sentence of the same statement |
| 459, 492: German Deaf people's own material on alarms | The critic let the absence pass; it was false. The association's page lists statements on smoke alarms with light or vibration. They are unread (GAP-450) |
| 440, 441, 469, 473, 474, 475, 477, 482, 489, 491, 496, 500, 509, 516 | The objection was right and the repair had left some rows behind; finished |
| 468, 507, 536 (held for the owner) | Closed on the owner's words of 2026-12-24, with a verb that the code branch adds |
| 520, 522 to 525, 527, 528 | Right, and repaired in the record rather than in a row. They are stored as "disputed" because no other value fits (in the register) |
| 521, 526 | Repaired and right |
| 529 to 535, and the other findings that found nothing | Rightly found nothing |

## What was corrected

- **Groups.** People with an upper-limb disability, people using walking aids, people of short stature and blind people were added where the clause names them; blind people were taken off a light signal for the doorbell; warrants that quoted another group's words were replaced.
- **Examples read as rules.** Sixteen settings now say that the rule gives the figure as an example.
- **A space of 1.20 m** stood three times as a turning circle. It is the strip in front of the furniture; the drawing's circle is 1.50 m, now recorded.
- **Quotes cut short** were completed: one read as a drawback of fine gratings where the rule names people whom they help. One sentence runs over a page and the tool takes no such quote; its English is completed in brackets.
- **Three survey translations** read as the opposite ("can be reached without steps. 21.8 %").
- **The direction for operating force** (less is better) cited a rule that only sets a cap; it now cites the Spanish order that says "little effort".
- **Rows that were owed:** survey questions without a row, among them the second-highest (refuse containers) and all contrast questions; the deaf catalogue's own criteria; autistic respondents on cold light, mirrors, asymmetry and floors; two organisations' objection that the European tolerances do not allow access without help.
- **Small errors:** the buses in GAP-711 are Kassel's, not Kiel's as run 3's record says; pages, word types, roots, notes on searches and leads.

`SELECT count(*) FROM source_value_extractions WHERE created_by_session = 'session_2026-12-24-qc-adjudication'` counts the rows written; with `retired_by_session` in its place, those withdrawn.

## The issue register

Every problem and refusal the runs logged was in it. Five that they had met and not logged were added; nineteen rows that repeated an earlier one were joined to it; fifteen that were right refusals or wrong calls were closed as such; three hand fixes and one
occurrence were moved to the problem they belong to. One occurrence (913) never happened and no verb withdraws it. Every cell changed by hand in this session is a line of `spot-repairs.jsonl` under its problem, with the solution as its reason
(`python3 scripts/db.py issues --gap-id GAP-528` shows the largest group). **Two hand fixes of the runs went past the plan's limits:** run 1 gave a word form a type the tools refuse (corrected here), and run 2 cleared a grey mark so that a check passed (reversed by run 2 itself).
Older rows that were closed with one shared sentence, or with a merge commit only, do not say what solved them; they were left.

## Still open

- **GAP-755:** the height step between platform and train is filed as kerb height, whose direction is contested because a cane must find a kerb. It needs a parameter of its own.
- **GAP-753:** the Saxon report lists contrast and lighting for deaf people and explains their answers by age. They stay out of those rows, as the critic asked; a source that asks deaf people themselves is owed.
- **GAP-754:** two provisions of REF-01128 have no term yet. **GAP-712** and **GAP-450**, above.
- **OD-176** (letters and statements of disability organisations: tier 2 or grey) is with the owner. REF-01022, REF-01025, REF-01029 and REF-01052 were left as they are.
- The owner's answer that made reports of disability institutes tier 2 (OD-175) is not in `references/project-standards.md`; this session was told not to edit it.
- The rows of the code faults stay open until the code branch is merged.

## Checks

A batch that searches and admits nothing fails rules R1, R9a and R9b of the research gate by construction (OD-84), and no other. `sessions/LATEST-RESEARCH` is not moved. The adversarial-pass check, advisory, fails: this is itself the check of a pass, and a
pass on a pass is not made (2026-08-19); the next run's critic takes this migration.
