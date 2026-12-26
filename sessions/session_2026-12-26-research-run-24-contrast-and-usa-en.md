# Research run 24: how much contrast people with low vision want, wheelchairs on slopes, and the United States in English

A research session: rows only, no code, schema or check changes. Counts of rows are given by the command at the end; the figures here describe a source or the run's own checks.

## What was read

- **REF-00530, how much contrast people with a vision impairment want (2022)**, whole. Thirteen people with vision impairment and fifteen sighted people rated drawn door frames, door handles, light switches and stair edges on a tablet. Its text was held already and its figures stood in no row (GAP-418).
- **REF-00985, the risk to the arms of wheelchair users on slopes (2023)**, whole. Seventeen people with spinal cord injury on a treadmill. The queue's first source; its two rows rested on the abstract only.
- **REF-01247, DeafSpace Design Guidelines, volume 1 (2010)**, 85 pages, whole. Newly admitted as disabled people's own work: a hearing architect wrote it down, and it names deaf and hard of hearing people as its true authors. They are credited. It is a working draft; many of its measures were never filled in.

## Judgments the owner may want to look at

- **30 percent contrast, which most standards ask for, is not enough.** For people with severe vision impairment it leaves things only poorly visible. Door handles, switches and stair edges needed about 60 to 80 percent to be easily visible, door frames about 40 to 60. The authors could find no basis for the 30 percent.
- **These percentages cannot be set beside the 70 points a reader is shown.** The scale is another one, and the article mostly does not name it. The study asks for "some increase" on 30 percent and sets no figure of its own.
- **The study now stands at tier 1.** It stood at tier 3, two below a study of the same kind; the critic objected and the adjudicator agreed.
- **Deaf people ask for wide ways:** main corridors of at least 8 feet (2.4 m), other corridors 6 feet (1.8 m), outdoor paths 10 feet (3 m), so that people can sign as they walk.
- **Deaf people's wishes can cut against others'.** No kerbs, because people who sign trip on them, against blind people who find the kerb with a cane (CONF-0011). Chairs without arms, against people who push themselves up on the arms (a gap, since conflicts are kept on quantities only).
- **A slope loads the arms from the gentlest one tried (2.7 degrees).** Between the three slopes the authors found little further rise.
- **Quieter rooms are better:** the direction of indoor noise is set from the DeafSpace guide, which says it for people with hearing aids and implants. No recorded sentence says the opposite for anyone.

## The answers worked out again

New figures on slope and contrast would have failed a blocking check (K02), so the six answers were worked out again, twice: once with the new figures, once after the grade of REF-00530 changed. **No shown value, mark or state differs**: at most 5 percent for a ramp, provisional; at least 70 points of contrast, stated; solid circle for both.

**One thing does differ: the basis of the two contrast answers now reads tier 1 and tier 2, where it read tier 2.** That can mislead. The study enters through three sentences without a figure and does not test the 70 points. GAP-418 says so, and the software fault is registered (GAP-1212).

The comparisons are `answers_compared.txt` and `answers_compared_2.txt` in the `work` folder of this session. The questions recorded on the answers stand untouched; they live on the quantity and its groups. The marker that a source is unverified was emptied by hand again on the ramp answers for people with reduced mobility and for effort (GAP-1144), as on the answers before.

## The second reading, the critic and the adjudication

Every row marked verified was read by an instance that had not written it. The first reading faulted 27 of 103 rows, no number among them; the last left none.

One critic of another model (adversarial pass 51) left ten findings to decide. A further Opus instance, which had written none of the rows, mended five, rejected four and accepted one without mending it: two older conditions on the ramp answers (figures 44 and 83) were never read by a second reader. Their sources are unverified, so they cannot be marked. The reports are `critic-report.md` and `qc-report.md` in the folder of this session.

**Earlier work no critic had read.** Run 23's condition rows hold, but two ties claimed that their quote names the condition, and it does not; both are mended, with two like them from run 22. The critic did not reach run 22's repairs. The adjudicator read one of its two migrations whole and sampled the other: they hold where read.

## What was searched

Eight searches of the web in English for the United States: four for disabled people's own work, two for occupational therapists', two for standards, in that order; and one look at what cites REF-00530. The leads are staged. First to read: the federal guidelines for streets of 2023, the notes of the Autistic Self Advocacy Network on access, and the Access Board's research on toilets and baths for people who are helped.

## What was not done, and why

- **No American occupational therapists' document and no American code was read.** The run reads three sources, and two were held already.
- Five measures of the DeafSpace guide stand in a gap, because no quantity fits them.
- Which way is better for the width of a stair is not set: deaf people prefer wider, British and Irish guides limit the width between handrails (gap).
- Slopes given in degrees stand in words, because degrees are no unit of the list (GAP-261).
- No page was rendered. Economics was not searched or recorded.

## Problems with the machinery

In the register (`python3 scripts/db.py issues --open`). New: two answers worked out at the same moment collide (GAP-1210); a label can be changed on a figure that a live answer rests on, where every other change is refused (GAP-1211); sentences without a number lift the basis shown for a number (GAP-1212).

## Questions for the owner

None.

## Returns to an earlier stage

- Judgment to base: three new terms (conversation nodes, visual connection, casual seating), and two definitions widened.
- Judgment to research: the staged leads.
- Specification to judgment: the grade of REF-00530, after which its answers were worked out again.

## Next

The queue names REF-00990 to clear first, then the topics of sound for deaf people and of buildings for people with reduced mobility, in English. The next reading run is run 25.

## Where the counts are

`SELECT count(*) FROM <table> WHERE created_by_session = 'session_2026-12-26-research-run-24-contrast-and-usa-en'` for any table (withdrawn figures carry `retired_at`).
