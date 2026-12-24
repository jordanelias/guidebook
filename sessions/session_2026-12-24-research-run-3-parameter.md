# Research run 3 of 3: ramp slope, in German, for Germany

A research session: rows only, no code, schema or check changes. This run was to size the work of taking one parameter in one language and
one jurisdiction to its end under the stopping rule already built. **It did not reach its end.** Counts of rows are given by the commands at
the end; the figures of the sizing below were read when the run closed.

## The unit, and how it was chosen

`python3 scripts/db.py worklist --limit 40`. Its first unit met every condition set for the run: parameter 3 (ramp gradient), German,
Germany; never searched under the rule, one attested German word ("Gefälle"), the owner's first priority group, and a parameter that already
holds figures.

## What it took

- **Time:** from 01:01 UTC on 2026-12-24 to the pull request, just under an hour; under ten minutes of it was searching and
  retrieving, thirteen the critic, and the rest judging, writing and repairing.
- **Searches:** 25 logged. 17 were answered; 8 were refused by web engines or answered with unrelated pages. Ten of the 17 count towards the
  stopping rule, the critic's among them. Of the other seven, three left no list that can be saved, three found nothing in an index or with a
  query that could not have shown it, and one followed the citations of a source.
- **Where the unit stands:** `open`. Every kind of source was searched, the word was fired, and the last three searches had found nothing new.
  Then the critic named one more search, and it found new German reports.

## What stopped it

1. **It is not exhausted.** The critic's one search brought up reports by the transport research society STUVA and others that no search of the
   run had shown. A run of "nothing new" in a scholarly index had only shown that the index was the wrong place.
2. **A run admits few sources, and the rule wants every lead settled.** Three sources were admitted, as this run was told. Leads found
   beyond them stay unread, and one unread lead is enough to keep a unit open. A unit needs either several runs or no such limit.
3. **Web searches cannot be counted.** The rule counts a search only if its list of results is saved. The search tool saves none; of the
   web engines, Brave answered two queries and refused six (the first refusals came of requests sent too close together), Bing answered with
   unrelated pages and Startpage refused. Five of the six kinds of source therefore rest on OpenAlex.
4. **One word carries every search.** The rule asks for "Gefälle"; the rules and papers read say Neigung, Längsneigung and Steigung.

For a unit of this kind, one hour yields about ten counted searches and three sources read whole. By that measure a unit with a rich
literature needs two or three runs, and most of the time goes to judging what is found, not to searching.

## What was admitted

- **REF-01133, Scheidegger with an annex by Muser (2022), for the Swiss Federal Office of Transport.** Forces to push a wheelchair on
  station platforms sloping 6 to 18 percent: calculated, with one trial on a street. It is the report that GAP-676 named. The office commissioned
  it; Muser wrote the annexed measurements. The columns held cannot say either.
- **REF-01134, Scheidegger (2023), addendum.** The author answers objections of two unnamed organisations. Annexed are a memorandum of a trial
  in 2017 and, as a picture, a statement of Inclusion Handicap, the umbrella association of Swiss disabled people's organisations, with the
  Swiss centre for barrier-free building.
- **REF-01135, Kelm, Beyel, Müller and Klein (2017), Hochschule Bochum.** A peer-reviewed paper that maps street slopes as barriers. It tested
  nothing with people.

**None is co-produced as filed.** Two of the three are Swiss, in German: they came from a lead this unit held, and they are not evidence about
Germany.

## Judgments the owner may want to look at

- **The rows are about platforms, paths and streets more than ramps.** A platform is not built as a ramp, so its figures stand under path slope.
  Ramp slope itself gained only what the Swiss office quotes of SIA 500 and the report's sentence that steep platforms are to be treated as ramps.
- **"Every percent less is a gain"** (Swiss centre for barrier-free building) gives path slope its direction: lower is better. The gap between
  platform and train has one too, from the same statement.
- **The disagreement is kept.** Inclusion Handicap finds 5 percent over a whole platform very hard for people who propel their own wheelchair;
  the federal office's trial, with two testers who were not practised wheelchair users, found 6 percent no problem.
- **Four directions of runs 1 and 2 were taken away** (turning circle, door width, movement space, parapet height): their own text called them
  inferences, and no source states them.
- **The workplace rule's 6 percent, 3 percent and 10 m were refiled** from ramp to path, as asked. The critic objects that the rule itself says
  "Schrägrampen". Both readings are set out in a gap for whoever curates the two parameters.
- **OD-172** (when a commissioned report is grey) was not decided. REF-01133 is a third case of it, beside its own addendum, which is filed as grey.

## The independent critic

One critic (adversarial pass 24) read this run and run 2's repairs. Most of its objections were sustained and repaired in the second migration:
one surface under two parameters, speakers not told apart, a conflict that was none, a calculated force called measured, failures without
their harm mark, statements left out. Three stand as disputed: the refiling above, the type of the Bochum paper, and whether the annexed
statement should be a source of its own (it should, in a later run). Of run 2 it found the five points left alone rightly left, and most repairs
sound. These repairs were not read by a second critic; their translations were reviewed. The next run's critic takes them.

## What was not done, and why

- No determination was computed and no page rendered. Economics was not searched or recorded.
- The German leads: GAP-711 lists them in the order to read.
- DIN 18040-3, the Swiss SN 640 075 and the European rule TSI PRM are quoted by the sources and were not read (GAP-713).
- The force curves of the Swiss trial are printed without a table, and no figure was read off them.
- PDFs of works looked into and not admitted were not committed; the retrieval log says where each came from.
- `scripts/fix_stop_hook_loop.sh` was not run, as instructed.

## Returns to an earlier stage

- Judgment to base: the sources brought three terms, one of them a parameter (the gap between platform and vehicle).
- Critic to research: its counter-search and the leads it found.
- The scratch copy was rebuilt once, before the first migration, so that the searches are entered before the admissions, as they had happened.
  Five searches were run a second time, alone, because they had first been fired in the same command as their plan.

## Next

"Campus für ALLE?" (Wismar 2010: interviews with disabled students, a ramp of 13 percent), then STUVA's report on Kiel's buses and the report
for Bremen and Lower Saxony, then the kerb report V 242 at its new address, which run 2 could not reach.

## Where the counts are

`SELECT count(*) FROM <table> WHERE created_by_session = 'session_2026-12-24-research-run-3-parameter'` for any table (withdrawn figures carry
`retired_at`). The unit: `python3 scripts/db.py worklist --parameter 3`. Problems and hand fixes: `issues.jsonl`, `refusals.jsonl` and
`spot-repairs.jsonl` in `scratchpad/session_2026-12-24-research-run-3-parameter/`, loaded into the register (`db.py issues`). One problem met
after the last load, `emitted-update-order-breaks-unique`, stands in `issues.jsonl` only. A migration that could not apply for that reason was
committed locally, never applied or pushed, and removed in the next commit.
