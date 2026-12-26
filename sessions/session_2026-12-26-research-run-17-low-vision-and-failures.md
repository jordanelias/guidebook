# Research run 17: people who are blind or see badly, design that fails, and one paragraph of the Norwegian building rule

A research session: rows only, no code, schema or check changes. The queue (`python3 scripts/db.py next-run`) gave two topics in English and REF-01083 to clear first.
Counts of rows are given by the command at the end; the figures here describe the sources or the run's own checks.

## What was admitted or read

The limit is three sources read whole, the one to clear first included.

- **REF-01083 (cleared first): paragraph 12-6 of the Norwegian building regulation, on the ways through a building.** Read whole, the part on dwellings included. The five figures skimmed before were right; one setting lacked the kind of building. The rest of chapter 12 stands on the same saved page and was not read: it is one lead, Norway's national rule on ramps, stairs, doors, lifts, glass, signs and bathrooms.
- **REF-01223: "Building Sight", the handbook of the British institute of blind people (RNIB), edition of 2023.** 96 pages, read whole with its drawings. Streets, entrances, stairs, light, contrast, signs, sound, lifts, controls. Tier 2.
- **REF-01224: submission of Vision Australia on the draft access standards, 2009.** 15 pages, read whole. What an organisation for blind people finds missing in a rule about to be made. Tier 2, by the reading of OD-176.

## What was searched

Eight web searches in English, each planned before it was fired: for blind and low-vision people one each for guidance of institutes, occupational therapy and trials; for design that fails one for reviews in English, two for disabled people's organisations, one for occupational therapy, one for accidents. One lead list, the saved Norwegian page.

- **Reviews in English on design that fails exist** (four were listed): the search recorded before had covered German papers only. None was read whole: two archives did not serve them (GAP-1022).
- **Trials with people who see badly exist**: the group at Minnesota on seeing ramps and steps. One paper is retrieved and is the first to read.
- **Occupational therapists on buildings for blind people:** an American guideline, not read, and nothing British (GAP-1019).

## Judgments the owner may want to look at

- **Glass taken for a doorway has injured people with low vision, some of them for good**, says Vision Australia; it gives no number (GAP-1021). It wants all frameless glass marked, not only glass on an accessible way.
- **Accessible toilets that blind people cannot use:** lights that show that the door is locked, buttons to lock it, flushing by sensor (GAP-1023).
- **RNIB's handbook takes its paving measures from the British guidance** and does not say so beside them. Six rows now name that origin, so that one source is not counted as two.
- **RNIB disagrees with itself in four places**, among them how much more light blind people need: twice as much, or a quarter to a half more (GAP-1020).
- **A larger lift car is better**: this direction was set from RNIB's own sentence. For doors no direction was set: the sentence that a person with a guide dog needs more width than a wheelchair user does not say that wider is always better.

## Questions for the owner

None new. OD-177 to OD-182 and OD-186 to OD-191 are unanswered; no grade of the sources they concern was touched.

## The second reading, the critic and the adjudication

**No figure was marked verified before another instance had read it as it stands and said that it is right.** The first reading, by four instances of the `second-reader` agent, found 31 of 252 rows wrong in some cell; none in the value of a figure. The gravest: 400 mm before a stair is the bare floor and not the depth of the warning surface, as the drawing shows. They named 69 statements that no row held; 49 rows were written from them and the others are listed by page in gaps. Corrected and added rows were read again, in three more rounds. The scope of four Norwegian rows was put right three times before it held.

One critic of another model (adversarial pass 42) read the first migration and run 16's repairs (`data_20261225043219`, `data_20261225043221`), which hold. A further Opus instance, which had written none of the rows, decided the ten findings: **six accepted, two in part, two disputed.** The gravest is a fault of this session: **the loading script had written one and the same answer on all 64 statements that something falls short**, though the instruction of 25 December forbids it. Each was then judged by itself and twelve were changed: ten of them criticise the Australian draft of 2009 and had not said so. The 25 rows the adjudicator wrote or changed were read by another instance; all are right. Its report is `scratchpad/session_2026-12-26-research-run-17-low-vision-and-failures/qc-report.md`.

**The repairs were not read by a second critic**: the next run's critic takes the migrations `data_20261226013126` and `data_20261226013154`, with the 21 cells in `spot-repairs.jsonl`. Statements on provisions stay marked preliminary, since no verb can mark them otherwise; each was read and found right.

## What was not done, and why

- **Leads in English that remain:** the limit of three sources read whole does not let a run settle every lead. Settled: RNIB and Vision Australia admitted; Guide Dogs NSW/ACT (an offer of services) and the page of a Canadian charity (gone) set aside. Retrieved but not judged, in the order to read: the Canadian guidelines "Clearing Our Path", found at last on about forty web pages; Blind Citizens Australia 2004, on buildings approved though they shut blind people out; two papers of the Pocklington trust on the entrances of homes; the Ontario human rights commission of 2002; RNIB on streets; a brief of the AODA Alliance of 41,000 words. One paper on a device for toilets stays shut behind payment.
- Leads in other languages were left for the runs in their language, as instructed.
- The critic did not reach the links to groups; the adjudicator read those of every group but blind people, of whose rows it read a part.
- The list of clauses kept with each reading of the two long sources is a list of pages.
- No determination was computed and no page rendered. Economics was not searched or recorded.
- PDFs and saved web pages are not committed; the retrieval log says where they came from. The texts read are.

## Problems with the machinery

In the register (`python3 scripts/db.py issues --open`). New: no verb corrects the `stated` or the quote of a relation, nor the source class of a word; a lead taken from a page saved in an earlier session cannot be logged with a plan before it.

**Slips of this session.** A trial call of the loading script wrote in place of testing: 18 Norwegian rows were taken out of the scratch copy again before anything was emitted, and the others were refused, which is why the register counts so many refusals. The page note on chapter 12 said at first that it ends at paragraph 12-12; it ends at 12-18, and the note was put right.

## Returns to an earlier stage

- Judgment to base: two new terms (the underside of stairs; an opening in a floor), and words of the three sources for terms held.
- Judgment to research: four leads from the sources, fifteen candidates from the searches.

## Next

Both topics are gone from the queue, and REF-01083 with them. `next-run` names the European Union in English next and REF-01033 to clear first; if that is blocked, Britain in English.

## Where the counts are

`SELECT count(*) FROM <table> WHERE created_by_session = 'session_2026-12-26-research-run-17-low-vision-and-failures'` for any table (withdrawn figures carry `retired_at`).
