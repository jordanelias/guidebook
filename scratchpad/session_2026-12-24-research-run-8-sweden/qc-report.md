# Quality control of research run 8 (Sweden), 2026-12-24

By an Opus instance that wrote none of the run's rows. All work was done on a scratch copy of the database; the real one is unchanged.

## Verdict

The run can go forward with the corrections below. No value, unit, quote or English text read was wrong. The main faults: figures that a source only repeats from a standard counted as that source's own; harms and favourable findings were left out; and the notes on drawings pointed at the wrong pages. Of the critic's 16 confirmed findings, 13 led to changes in rows, three of them accepted only in part, and three (657, 658, 665) are true but concern documents, not rows.

## What was checked

- REF-01172 and REF-01173: the whole texts, and every row against them. All 90 English texts of the run, against the Swedish.
- REF-00992: sections 1 to 5 of the text (PDF pages 18 to 62), and every row this run wrote from it, comparator and direction included. The 22 older rows it amended were not checked again; the critic did.
- All drawings with figures: Diagrams 2, 4, 7, 9 to 11 and 16 to 26, on page renders.
- The search tool's written answers for the eleven searches, against the notes on candidates and searches.
- Every cell that differs from the copy taken before this work: each was changed by a verb or has a line in the log of hand fixes.

## The rule for repeated figures (650, 651, 652)

What a source gives as the content of another named document (a standard, a building rule, an inquiry, another study) is reported by it, not claimed. Such a row is a finding, with the document in `echo_of`. What the source demands itself has a claim row of its own. The rule was applied to 20 rows of this run and 10 of run 7.

A check with the engine: parameter 92 for people with a mobility impairment has no governing source now, and REF-01161 no longer governs parameter 5. REF-01156 (run 6) still does there; its row 1797 repeats the Norwegian building rule.

Earlier runs were not changed. This query counts their rows that claim a repeated figure and name the work (52 when it was run):

    select e.created_by_session, count(*) from source_value_extractions e
    where e.retired_at is null and e.figure_role in ('claim','derived') and e.echo_of is not null group by 1

With `echo_of is null and root_type = 'untraced'` it counts claims of unknown origin that name no work (85). They need the same look, row by row. GAP-864 holds both.

## The findings

| Finding | Decision | What was done |
|---|---|---|
| 650 standard's figures as the federation's | accepted | Right. 2210, 2211, 2212, 2220, 2221, 2223, 2226, 2233 to 2237, 2248 to 2250, 2254 and 2180 repeat a named standard or rule; all are findings now, and so are 2238, 2240 and 2241, presumed to repeat the standard. The engine names no governing source for parameter 92 any more. Rows of earlier runs: GAP-864. |
| 651 helper space | accepted | Right. 2210 to 2212 are reported figures now; the federation's own (2213, 2214, 2216) stay its claims. |
| 652 building rules under REF-01161 | accepted | Right. 1856, 1870, 1899, 1925, 1927, 1928, 1929, 1968, 1969 and 1978 are findings; REF-01161 no longer governs parameter 5. The least corridor width in the same sentence stays out for the reason given in GAP-846. |
| 653 renders | accepted | Right about the trail; the figures are true. The five missing pages were rendered and looked at, the drawing rows name the render of their own page, and scan 200 lists all renders. |
| 654 figures without a row | accepted in part | Accepted in part. Rows added: 2267 to 2273, 2286 to 2293, 2294 to 2299. Not added: the rib of 6 mm, because parameter 19 is by its definition of a directional surface and this one warns; the mirror and the table space, which no parameter holds. GAP-863 and the note of scan 199 say so. |
| 655 roots, places, parameters | accepted but for row 2058 | Accepted but for one point. 2185, 2201, 2238, 2240, 2241, 2246, 2193, 2195, 2204 and observation 700 corrected; 2159 and 2160 written again as 2307 and 2308 under a new parameter, washbasin rim height. 2058 stays: more than 100 mm is not allowed without a guard rail, which is a limit, and its setting says the rest. |
| 656 harms | accepted | Right. Harm rows 2274, 2275, 2276, 2278, 2280 to 2285 added, and claims 2277 and 2279; the flags of searches 481 and 482 and of candidates 553, 554, 563, 567 and 585 raised. |
| 657 session record | true, not a fault of rows | True on the day, and no fault of a row: the session record and its attestation are written when the run is closed, after the adjudication. The author must write them before the pull request. |
| 658 OD-179 | true, already settled | True on this branch. Pull request 308 entered OD-179 in the ledger and was merged at 14:43 UTC on 2026-12-24; no row to repair. |
| 659 favourable findings | accepted | Right. Rows 2286, 2287, 2291 to 2293 and 2300 to 2305 added. The verdicts on tables have no row, because no term holds them; the note of scan 199 says so. |
| 660 authors, titles, dates | accepted | Right in the main. The fourth author of REF-01172 is spelt as in the byline, with the other spelling in the notes; the two signatories of REF-01173 are contributors; titles of candidates 563 and 584 corrected. The dates of 571, 574 and 577 are true to the search tool's written answers, and the notes say so. |
| 661 notes without a saved ground | accepted | Right that the saved lists do not bear the notes out; the search tool's written answers in the transcript do. The notes say where the words come from; five documents passed over are staged (587 to 591). |
| 662 terms | accepted in part | Accepted in part. Four definitions reworded. The names stay: a name first met in English must be a piece of the phrase the source uses (OR-17). TERM-360 stays beside TERM-261, which is one kind of it. Width and length in one parameter: GAP-865, to be split before any direction is set. |
| 663 CON-0036 | accepted | Right. CON-0036 says now what rows 2205 and 2206 say. |
| 664 chosen conditions | accepted | Right. The links to MS and PAIN are withdrawn; so is the like link to SCI on row 2144, for which the function of touch now stands. |
| 665 run 7's count | true, document only | True: 52 log lines, not 49. A closed record of another run; the figure is corrected in this run's quality-control report and no row depends on it. |

**Withheld for the owner; no grade was changed.**

- 666 (REF-01161 at tier 2): covered by the answer to OD-175 as recorded, by which an institute whose subject is accessibility or inclusive design counts as a disability institute; REF-00468, also of a university's centre, was graded so. Proposed: REJECTED, no new question. The reading is the recorder's and unratified; if the owner narrows it, REF-01161, REF-00468 and REF-01060 move together.
- 667 (REF-01172, tier 2 or co-produced): the grade is right under the recorded reading of OD-176, by which an organisation's own work is tier 2 and co-production must be named and proven. The report does not say who of its makers is visually impaired, though the form it sent out speaks of "us with a visual impairment" (PDF p. 12). Whether such work can be tier 1 is what OD-178 asks. Proposed: REJECTED, held at tier 2 until OD-178 is answered; REF-01172 to be named beside REF-01147 there.

## Found besides

- Approved Document M says that no tactile warning surface is known for use inside that is sure not to trip people (3.50). This limits every rule that asks for one; it had no row (2278).
- Three more harms: patterned walls and light behind a speaker for those who follow signing (2280), induction loops that overlap between rooms (2282), and toilet seats of standard height (2284, 2285).
- The second handrail at 600 mm holds only where there is full-height guarding; the setting of row 2033 says so now.
- What blind people ask where there can be no signal was said to be recorded and was not (2289). People undressed on the way to a shared bathroom had no row (2306).
- The federation's quoted proposal gives a turning radius of 1.3 m where the standard has a diameter; kept in the source's words, with a remark (2299).
- Two retrieved letters of disabled people's organisations had been staged nowhere (590, 591).
- The first try of this work renamed nine terms by hand. The rule on names forbids it, so the whole was undone and run again from the copy; nothing of it remains.

## Counts

Rows 2267 to 2308 were written (42) and two withdrawn (2159, 2160). 63 cells were changed by hand, one log line each. New: one term and parameter (TERM-365, parameter 98, washbasin rim height), GAP-864, GAP-865, five candidates. Regenerate: `select count(*) from source_value_extractions where extraction_id > 2266`; `wc -l spot-repairs.jsonl`. Run 7's report gives 49 log lines for its own hand fixes; the file has 52.

## Checks

The batch check says COMPLIANT. Relations, tiers, hand-off shape, observations and aliases pass. No refusal is open. No migration was made.

## Left, and why

- 21 new English texts need a second reader: `work/translations_for_review_qc.json`.
- GAP-864 (repeated figures of earlier runs) and GAP-865 (width and length in one parameter; two older washbasin rows, 753 and 1806, under work surface height).
- The session record and attestation (657) are the author's to write.
- `main` holds OD-179; this branch does not until it is merged in.

## For the owner

No new question. OD-177, OD-178 and OD-179 are open, and REF-01140, REF-01147, REF-01155, REF-01156 and REF-01162 were left at their grades. The answer to OD-178 will settle REF-01172 too.
