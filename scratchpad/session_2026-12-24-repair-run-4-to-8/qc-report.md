# Quality control of the repair session after runs 4 to 8 (2026-12-24)

Subject: commits 83b52e2 (tools) and dd18cb7 (rows). The adjudicator wrote none of it. Row changes are on the scratch copy
`/tmp/adj.db`, tool changes are in the working tree; nothing is committed.

## Verdict

**The work can stand with the repairs below, and one owner question (OD-180) stays open.** Of the critic's 13 findings, six are
sustained (the critic's numbers 5, 6, 9, 10, 11, 12), six in part (1, 3, 4, 7, 8, 13) and one is disputed (2).

- **The rule for rows is right.** A figure a source asks for is its claim; a figure it reports is a finding. Two rows of the
  seven attacked had the wrong role or origin (907, 794), two an origin nobody had read (2238, 2248), three stand (936, 365, 610).
- **The engine change is settled in part.** That a reported rule gives no direction follows from the owner's ground for counting
  findings (2026-09-16: they examine impacts), which has no tier in it. That it cannot *confirm* a rule is not settled: a study that
  tested a rule's figure may name that rule as its origin, and the owner said such a figure is upgraded (2026-09-13). That half is
  taken out again. No live row was affected by it.
- **A norm's figure that a source takes over as its own demand** is still weighed at that source's tier, as before this session.
  No ruling settles it, so nothing was changed. GAP-872 as filed asks about exactly this, so it is answered only in part.
- **The author missed one consequence:** when two rows of the review REF-01058 became findings, nothing held the figures the
  review itself puts forward in its conclusion. They are added.

## The one test, applied to REF-01126 and REF-01139

*Does the source ask for the figure itself?*

- **REF-01126, the catalogue headed "Normkriterien": yes, so its 62 claims stay claims.** Section 6.2 (PDF p. 90): "Unabdingbare
  Kriterien sind zu erfüllen, um eine bedarfsgerechte Barrierefreiheit zu erreichen" (the indispensable criteria are to be met). The authors
  chose, ranked and assigned the criteria per group (6.1, PDF pp. 88 to 89), took some from other works (PDF p. 90) and set their own figure
  where the norm gave none (1.85 m x 1.85 m, PDF p. 89). The heading says where the wording comes from; `root_ref_id` records that.
- **REF-01139, the column "Norme IES": no, so the 15 rows are findings.** The text (PDF p. 40) suggests *doubling* the amounts of that
  standard, and the note under the table (PDF p. 42) says that the next column, "Intensité suggérée", is the one set for people with a
  visual impairment.
- One fact matters for OD-180: the survey behind REF-01126 did not test the measurements. Section 3.3 (PDF p. 18) says
  participants could not be asked about dimensions; section 6.1 says it "could be assumed" that the norm's areas are felt to be enough.

## Decision on each entry of the critic's list

| No. | Subject | Decision | Reason and repair | Disposition |
|---|---|---|---|---|
| 1 | row 866, a rule through a claim | in part | The facts are right: parameter 66 rests on REF-01126 alone, whose 3 % is DIN's. The engine always worked so, and no ruling says otherwise. The OD-92 refusal went for a sound reason: its second source only reports DIN. The words "never counted twice" are gone from the skill; the question is OD-180 | PROVISIONAL-DISPUTED: right, but which grade a taken-over norm carries is the owner's (OD-180); wording corrected |
| 2 | 60 claims of REF-01126 | disputed | See the test above: the authors demand these figures | REJECTED: the source asks for them itself (6.2, PDF p. 90); the IES column it does not ask for (REF-01139, PDF p. 40) |
| 3 | `_no_rule_repeat` | in part | Direction stands at every tier. Confirmation taken out, with a test. Repeats of guides and makers still give direction: no ruling, and the critic measured no effect. Reading `echo_of` only is enough, since the skill requires it on every reported figure | PROVISIONAL-DISPUTED: answered in code (`assess_cell.py`) |
| 4 | row 1108 (C) | for the owner | Part of OD-180 | none (WITHHELD) |
| 5 | 907, 936, 365, 610, 794 | in part | 907 is the report's own demand: claim again. 794 is the approved plan's figure: origin corrected. 936 stands: the study sorts slopes by DIN's 6 % and asks for nothing. 365 stands: the review credits 0.4 s to a study, and its own conclusion says 0.4 to 0.6 s. 610 stands: the sentence tells what tactile strips do, credits another text and asks for nothing, unlike 1002 ("zu bevorzugen") | REPAIRED (907, 794; REF-01058's own figures added) |
| 6 | 2238, 2248 | in part | The sentences do not credit the standard, so "a rule's figure" was not read. They do not clearly speak for the federation either: the paragraphs describe the standard. Back to `untraced`, the state run 8 left, with the presumed standard still named | REPAIRED |
| 7 | the 0 / 16 / 3 count | sustained | The count was true only of the fields compared. Full table below | PROVISIONAL-DISPUTED: right; answered by the comparison in this report |
| 8 | finding 588 reversed unsaid | sustained | 588 rightly found that the 15 rows did not name the standard. The repair of run 5 also made them claims because the source "did not find" the amount; that is the wrong test. Each row's notes now say so and name 588 | REPAIRED |
| 9 | `amend-extraction` | in part | A blank `--value` no longer empties a cell. The rest is no weaker than `add-extraction`, which checks neither `echo_of` nor `source_section` against the text; a guard here alone would protect nothing | PROVISIONAL-DISPUTED: answered in code |
| 10 | harm flag, locator status | in part | The harm flag can only be raised now. `RESOLVED` is accepted on a reason, as at insertion | PROVISIONAL-DISPUTED: answered in code |
| 11 | old sample size lost | sustained | The old value of every other cell is now kept in the rewritten note. The old text of a rewritten note stands in the migration, as the tool says | PROVISIONAL-DISPUTED: answered in code |
| 12 | skill wording | sustained | Rewritten: guides and makers are `untraced`; look for the source's own figure in its conclusions; an adopter's norm is pointed at; its weight is open | PROVISIONAL-DISPUTED: answered in the skill |
| 13 | French lengths | sustained | Only `1m30` and `1 M 05` are read as one number, the two forms the held rows use | PROVISIONAL-DISPUTED: answered in code |
| 14 | empty battery, dead job | sustained | Battery `render` and the CI job removed; the kind of change called `render` stays. The spec of 2026-09-10 is a dated record and was left | PROVISIONAL-DISPUTED: answered in the registry and `ci.yml` |
| 15 | 668 to 671, 598, 906 | in part | 668 to 671 stay claims: the association of hard-of-hearing people asks for them ("zu berücksichtigen", "Um diese Anforderung zu erfüllen", its own table) and names the norm. 598 the same, norm now named. 906 describes how platforms are built: finding | REPAIRED (598, 906) |
| 16 to 19 | | | | none (SURVIVED) |
| 20 | | | | none (NOT-ATTACKED) |

Smaller items of finding 13 without an entry: T061-20 now records a skip, and new test numbers that repeated older ones were
renumbered. Row 736 keeps its column name (1200 stands under two columns). The plan recogniser is left: no other verb takes both flags.

## Rows changed (`work/adjudication_rows.py`, all through `db.py`; no hand SQL)

| Rows | Change | Why |
|---|---|---|
| 907 | finding to claim | own demand, no name given |
| 906 | claim to finding | describes practice |
| 794 | origin: the case's approved plan; pointer to DIN 18040-2 emptied; root `untraced` | "gemäß freigegebener Planung" |
| 2238, 2248 | root `committee_assertion` to `untraced` | not credited in the sentence |
| 688, 852 | `echo_of` emptied | the pointer to DIN 18040-2 already says it, as on the sibling rows |
| 598 | `echo_of` DIN 4109 | PDF p. 8 of the guide |
| 1286 to 1314, even numbers | role confirmed, reason in the notes | answers finding 588 |
| 2309, 2310 (new) | REF-01058's own 30 to 35 dB (A-weighted) and 0.4 to 0.6 s, claims, DEAF | conclusion, PDF p. 7 |

To write 2309 and 2310, REF-01058's held text had to be registered under its own number (one line added to
`retrieval-log/session_2026-12-06-acoustics-research/manifest.jsonl`): it was logged as REF-01053. Seven more sources of that session
have the same fault; it is filed in `issues.jsonl`, not repaired.

## Determinations before and after

605 cells of one parameter and one group or need. "Before" is origin/main with its rows; "after" is the final engine with the final rows. Compared: state,
marker, value, tier basis, governing sources, proxy flag, regulatory-only flag, finding sources. All stored determinations are
retired, so no published answer moves.

| Cell | Before | After | Cause |
|---|---|---|---|
| 5, A-SELFCARE and d530 | pending, proxy | pending, regulatory only | reported rules gave the direction (engine) |
| 5, d450 | pending, REF-01126 | pending, REF-01120, regulatory only | Table 1 column of another guide |
| 7, A-NOSOUND and DEAF; 7, d350 | pending, REF-01060 among the sources | pending, without REF-01060 (d350: no source) | a building's specification, only told |
| 14, A-STIMULUS | pending | stated, ●, co-produced, no number, REF-01121 | reported ISO levels left |
| 14, DEAF | stated, ●, tier 2, **no value** | pending, REF-01058 and REF-01119 | the old state came from two spellings of one unit (dB, dBA); now both read, and no direction of benefit is recorded |
| 14, d160 and d350 | pending, REF-01060 | pending, no source | the same ISO levels |
| 28, A-REACH, MOB, d465 | pending | stated, ⚠, tier 2, no number, REF-01156 | quoted Norwegian rule left; the booklet's own wording remains |
| 66, A-EFFORT | provisional, ⚠, 3 % | pending | REF-01135 only reports DIN |
| 66, A-REACH, MOB, d450, d465 | refused (OD-92) | provisional, ◐, 3 %, REF-01126 | one of the two sources only reports DIN; see OD-180 |

That is 18 cells. The engine change alone, on the old rows, changes none; on the final rows it changes two (parameter 5, A-SELFCARE and d530). Besides
these, some cells lose a finding source without any other change: 28 cells lose or change finding sources in all, and six keep none
(5 A-SELFCARE, 5 d530, 13 MOB, 13 d465, 13 A-EFFORT, 91 d530). The four of parameters 13 and 91 stay `stated`, ●, on their claims.
Against the author's version three cells differ: 7 DEAF and 14 DEAF gain REF-01058, and 89 d465 is a proxy again (row 2248).

## Owner question, draft

**OD-180: when a source takes a figure from a building rule or standard and asks for it as its own, which grade does the figure show: the
source's or the rule's?**

Example: an institute for blind people asks for a door threshold of at most 13 mm and marks it as taken from the Quebec building
code. Today it shows ●, the full circle, because the institute is tier 2. The same 13 mm read in the code itself would
show the code's weaker mark. You answered on 2026-12-07 that a disability organisation's publication restating a norm is tier 2; that
graded the publication, and left open whether the norm is the origin of the figure. It did not speak of studies, such as the
Saxon housing survey, whose catalogue takes most measurements from the German standard and did not ask residents about them.

- **(a) The source's grade** (as now). Simple, and it credits the organisation's judgement. But a rule's figure can show a full circle with
  no research behind it, because someone respected repeated it.
- **(b) The rule's grade, unless a study confirms the figure.** The full circle then always means more than a rule. Figures an organisation
  sets itself keep its grade. On today's rows the state, marker or value of 44 of the 605 cells would change: for example the thresholds for blind people
  (parameters 6 and 24) would lose ●, and path slope for wheelchair users would no longer rest on the Saxon survey.
- **(c) The source's grade for disability organisations and institutes, the rule's for everyone else.** Keeps your answer of 2026-12-07 at its widest;
  the threshold example keeps ●.

Recommendation: (b). You said the empty circle shows that a figure is "not academically or clinically derived", and that full circles are
for high-tier evidence. The publication keeps its tier; only the figure it took over shows where it came from.

Until answered: (a) stands, nothing is changed, and every such figure names its norm in the row (about 110 live claims), so any answer can
be applied without reading the sources again. The grades of the sources themselves are not part of this question.

## Checked by the adjudicator beyond the critic

- Held text read around these re-roled rows: 64, 362, 368, 905, 917, 1469, 1539, 1629, 1660, 1676, 1804, 1823. All twelve stand. Also six of the rows that
  only got a rule as root (1856, 1927, 1968, 2180, 2254, 2299): all stand. 1469 tells the reader to adapt the norm's figure, so it reports it.
- Every changed scratch row was compared with the committed database: 23 rows changed, 2 rows and 2 group links added, nothing else.
  Foreign keys and integrity are clean.

## Tests

- `test_assess_cell_pilot.py`: pass, 306 cases. `test_issue_register.py`: pass, 34 of 34. `test_search_log_completeness.py`: pass, 47 of 47.
- `test_run_pipeline_refusals.py`, once, at the end: pass, 637 cases, 4 skipped for want of a fixture.
- `run_checks.py --selftest`: pass, with the empty battery gone.

## Not checked

- The rest of the 78 and 38 rows, and the live claims with no named origin (`untraced`, no `echo_of`) that GAP-864's second query returns.
- Whether DIN 18040-2 really gives each figure that REF-01126's rows point at.
- The seven other sources whose held text is logged under a wrong number.
- The full diff-scoped gate, the migration and the rebuild: they come after the rows are emitted.
