# Research run 2 of 3: two topics, in German, for Germany

A research session: rows only, no code, schema or check changes. Counts are not typed here except those of the sources themselves; the
commands that give them are at the end.

## The two topics, and how they were chosen

The query is `scratchpad/session_2026-12-23-research-run-2-topics-de/work/topic_queue.py`: every live slug that is not merged, with its
held sources, its open gaps, and its searches in German, most held sources first and then most open gaps. Read before the run's searches,
the first two slugs with no search in German were:

1. `stair-ramp-threshold-biomechanics-accessibility`
2. `accessible-design-failures-poor-performance`

Economics slugs were left out. The next in the order is `threshold-and-level-access`.

## What was admitted

- **REF-01126, Trabandt and Geißler, final report on housing needs in Saxony (Institut für Holztechnologie Dresden).** A survey of about
  2,400 disabled residents on what their homes lack and what of it impairs them, with criteria catalogues for three mobility-aid groups,
  for deaf and hard-of-hearing people, and for blind people and people with low vision. T3. The year 2017 comes from the file's metadata.
- **REF-01127, Böhmer and Simon, short study of the Institut für Bauforschung (2013).** Defects in barrier-free building as 50 building
  surveyors recalled them, with three cases. T3, grey.
- **REF-01128, Boenke and Gerlach, article in Straßenverkehrstechnik 08/2011.** Impairments in old age and street design. T3, grey: it
  measured nothing itself.

**None of the three is co-produced.** Disabled people answered the Saxon survey; they did not design it. The search for co-produced German
work on both topics came first and found leads, none of which could be admitted (GAP-675).

## Judgments the owner may want to look at

- **The Saxon report's dimensions are not disabled people's own.** Residents were asked whether a feature is there and whether its lack
  impairs them; the authors put dimensions beside the questions afterwards, mostly from DIN 18040-2. Those rows are rooted in the standard
  (REF-01040), and a gap says that they must not be shown as confirmed by residents.
- **The authors' own contribution is 1.85 m by 1.85 m** of movement space for electric wheelchairs and wheelchairs with a helper, scaled
  from the standard's 1.50 m. It is recorded as derived, not measured.
- **Deaf respondents' answers on contrast, lighting and steps are not recorded as needs of deaf people,** because the report itself puts
  such answers down to senses failing with age.
- **What people with an intellectual disability need was told by ten carers.** The rows say so.
- **One conflict is proposed, not settled:** the kerb of 3 cm, hard to get over with a rollator and only just found with a long cane.
- **A path is not a ramp.** Slope along a path and the length of a sloped section are now parameters of their own. Three rows of run 1 from
  the workplace rule belong there too; a gap asks for their refiling.

## Open question for the owner

- **OD-172.** Is a research report commissioned by a ministry, published by the institute that wrote it and not peer-reviewed, "grey"
  or ordinary T3 research? The Saxon report is filed as T3 research and the surveyors' study as grey, and the two are alike in
  how they were published. The glossary leaves the test to the owner (section 7, item 15). Until answered, both stand as filed.

## The independent critic

One critic (adversarial pass 23) read the first migration's rows against the German, and run 1's repairs with them. It sustained most of its
objections, withheld one for the owner (above) and found the rest of the rows sound. The chief ones: the slope of a path filed as the slope of
a ramp; the Saxon report named as the source that connects a group with a feature where it says nothing of the kind; deaf people credited with
needs of sight; surveyors' recollections counted as measurements; failures recorded without their harm mark; survey answers left out; an article
moved from grey to research to satisfy a gate. The repairs are in the second migration. Five small
points inside two findings (482 and 490) were not taken up: ramp width stays under corridor width, as earlier sessions filed it; "DB" is
spelled out in the report's abbreviations as passage width; the answer on the entrance's brightness stands, since the term covers enough light
as well as glare; run 1's lead on the noise rule already quotes the name as printed; and run 1's row on calm colours says in its setting that
it speaks of colour in texts and boards. The repairs were not reviewed by a second critic; the translations among them were. The next run's critic
takes them.

## What was not done, and why

- No determination was computed and no page rendered. Economics was not searched or recorded.
- The federal road institute's report V 242 (tests of kerbs), Beyen's thesis, Trescher's interviews with people with cognitive impairment, and
  a paper on kerbs by the Bremen commissioner for disabled people could not be retrieved. All are candidates, with what failed.
- Torque, luminance contrast, illuminance, load and walking speed wait on units (note on GAP-447).
- Citation mining stopped at reading the reference lists; nothing cited was retrieved.
- The large PDF of the Saxon report and one other were not committed, only the retrieval line, the text and the pages read as pictures.
- `scripts/fix_stop_hook_loop.sh` was not run: the task said that auto mode denies it.

## Returns to an earlier stage

- Judgment to base: reading the sources brought new terms and parameters, and the critic two more; the readings were then recorded again at the
  enlarged catalogue.
- Judgment to research: the kerb rows led to further candidates.

## Next

The German tests of kerbs (BASt V 242), by another network; then Trescher 2018; then `threshold-and-level-access` in German.

## Where the counts are

`SELECT count(*) FROM <table> WHERE created_by_session = 'session_2026-12-23-research-run-2-topics-de'` for any table (withdrawn figures carry
`retired_at`). Problems with the machinery: `issues.jsonl`, `refusals.jsonl` and `spot-repairs.jsonl` in
`scratchpad/session_2026-12-23-research-run-2-topics-de/`, loaded into the register (`db.py issues`). The working files that wrote the rows are
in `work/` beside them.
