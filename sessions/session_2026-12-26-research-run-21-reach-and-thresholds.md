# Research run 21: the data steps of the owner's answers, a Scottish study of kerbs, and first searches on reach and on level access

A research session: rows only, no code, schema or check changes.
Counts of rows are given by the command at the end; the figures here describe a source or the run's own checks.

## The data steps, done first (their own migration)

- **The slope of a ramp has its direction from a source again.** The American standard says: "To accommodate the widest range of users, provide ramps with the least possible running slope", and asks for stairs beside the ramp for people whom distance troubles more than steps. A second reader confirmed the sentence. Computed on a copy, the answer for wheelchair users gives a value again.
- **Five figures now say that they come from a rule.** Two are of the American standard, as a study repeats them (22.2 N to open a door, 457 mm beside the latch of a recessed door). Three are of the building code of Québec, as a guide for people who see badly repeats them (threshold 13 mm, 38 N, 600 mm beside a door). Computed on a copy, the threshold's mark for blind people falls from ● to ○, and that of the space beside a door for wheelchair users falls from ● to ○. No value changes.
- **914 statements on what a building must provide are marked verified**, each by a report of runs 17 to 20 that found it right as it stands. Three are left, because a reader faults them.
- The nine points at the end of the plan stand in the issue register.

## What was read

- **REF-01237, "Inclusive Kerbs Study Phase 3"** (Mott MacDonald with Edinburgh Napier University, for Transport Scotland; grey, tier 3): 89 pages, whole. Ten disabled people were interviewed and five of them went to three streets in Edinburgh. In this PDF no line of text is a picture; only the labels inside charts and maps are.
- **REF-01239, a review of 34 studies** of pushing a wheelchair up slopes, along cross slopes, over kerbs and on floors (Rouvier and others, 2022; tier 2).
- **REF-01238, a conference paper** on powered wheelchairs driven over door thresholds with a dummy (Pajon and others, 2022; grey, tier 3).
- **REF-01034, which the queue named first, could not be read whole.** The journal's repository and a second one answer with a browser check. It is marked so; its three figures stay skimmed.

## What was searched

Ten web searches in English, five on reach and controls, five on thresholds and level access, each for another kind of source. One wording each; no work by a disabled people's organisation or by occupational therapists that could be read was found by its title (GAP-1098). An eleventh looked for the text of REF-01034.

## Judgments the owner may want to look at

- **The same kerb that a blind person needs stops a person in a wheelchair, and nobody has yet found the height that serves both.** The Scottish study says so and recommends no height. Its next phase tests kerbs on a rig; that report is listed for 2025 and was not read. It is the first to read on kerbs.
- **A figure that a study calls acceptable is not one the study confirmed.** The study of doors tried 406 and 800 mm and concluded that the rule's 457 mm is acceptable. This run first recorded that as a confirmation. The critic objected, the adjudicator agreed, and the mark fell to ○.
- **Cross slope:** some blind people keep their direction by the slope of the footway towards the road; wheelchair users say that it tips them. No direction is set.
- **Year of the kerb study:** 2023 by its cover; the final issue is of December 2024 and the publisher's page of July 2025. A note says so.

## Questions for the owner

None from this run.

## The second reading, the critic and the adjudication

**No figure or statement was marked verified before another instance had read it as it stands and said that it is right.** The first reading, by three instances, found 19 of 77 rows wrong in some cell, nearly all settings that left out a condition or claimed more than the source. The next read 58 corrected or added rows and faulted three for one word. All live rows of the run are verified.

One critic of another model (adversarial pass 47) read the migrations and run 20's repairs, which hold. It left ten findings to decide. A further Opus instance, which had written none of the rows, accepted eight and one in part, and rejected one. It added that two of the studies in the review are held as sources too, so that they must not count twice (GAP-1118). Its report is `qc-report.md` in the folder of this session. Another instance then read the six rows it had changed and faulted one, which was mended and read again.

**The repairs were not read by a second critic**: the next run's critic takes the migrations of this session after its second.

## What was not done, and why

- The rows of REF-01139 with the same mark of the Québec code, beyond the first five, still show their guide's mark; the plan orders them for later runs.
- The numbers of the reviewed studies stand in a supplement of REF-01239 that was not read. Kerbs and slopes going down, and door thresholds in a manual wheelchair, are studied in none of the 34 (GAP-1096).
- Of the statements in the kerb study, the noise of streets, crossings at road works, low sun on signals and floating bus stops have no quantity or term (GAP-1097).
- No determination was written and no page rendered. Economics was not searched or recorded.

## Problems with the machinery

In the register (`python3 scripts/db.py issues --open`). To be mended between runs, beside the nine points of the plan (GAP-1107 to GAP-1115):

- no verb corrects the DOI of an old lead, and at least three still carry the DOI of another work, so that a new source is taken for a duplicate (GAP-1120);
- a lead that is retired cannot say why (GAP-1117);
- a row of a review can name one other work only (GAP-1121);
- no verb withdraws a relation, or corrects its quote; the row must be withdrawn and written again;
- GAP-1054, that a statement cannot be marked verified, is mended by pull request 339, as the 914 marks show; it is still open in the register, because a run closes no software row.

**Slips of this session.** The author retired the lead REF-00037 as a duplicate, though it names another work; the adjudicator set it back. One call to OpenAlex was made with a number that the author had guessed; nothing was taken from it. One helper was started with nothing to do.

**Three cells were changed by hand, after the adjudication.** The gate refused the run, because the lead REF-00037, live again, still held the DOI of the review admitted here. No verb corrects a lead, so its DOI, its ISSN and the note that the DOI was resolved were emptied on the scratch copy, on the evidence of the record fetched from Crossref, and logged in `spot-repairs.jsonl`. No other instance has read this change; the next critic takes it.

## Returns to an earlier stage

- Judgment to base: words of the sources for terms held (crossfall, curb height, crossing timing and others). No new term.
- Judgment to research: twenty leads, among them phases 2 and 4 of the kerb study.

## Next

The next run is a reading run (run 22, OD-188). The queue names REF-00979 to clear first, then the international standards body ISO, in English.

## Where the counts are

`SELECT count(*) FROM <table> WHERE created_by_session = 'session_2026-12-26-research-run-21-reach-and-thresholds'` for any table (withdrawn figures carry `retired_at`).
