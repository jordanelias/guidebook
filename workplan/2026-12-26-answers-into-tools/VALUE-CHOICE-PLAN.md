# Plan: which value is shown (GAP-1137, with GAP-1138)

Written 2026-12-26 by the adjudicating model (Claude Fable 5.2) from the ledger (`references/project-standards.md`),
`governance/owner-rulings-guide.md`, the owner-message files that guide cites, the engine and its tests, and a
prototype of the change run on scratch copies of the database. Nothing in the repository other than this file was
changed and nothing was committed. Every count below is a measurement of that day on `data/guidebook.db` as merged by
pull request #343; the command that recomputes it stands beside it (`CLAUDE.md` rule 7a). Re-run, do not trust.

Quotations are the owner's typed words. Find each with
`grep -n -F "<the quoted words>" references/project-standards.md` (line numbers are not given, because they move).
A sentence marked `[reading]` is this plan's application of the record and is logged for the owner's vetting on the
rendered page (rulings guide T2); it is not put to the owner as a question.

---

## Part 1. For the owner

### The rule, in plain words

1. For each measure and each group of people, the value shown is **the most accommodating figure held**, read in the
   direction recorded for the measure (the widest door, the gentlest slope), **whatever kind of source states it**:
   a study, a guideline, a handbook or a building rule.
2. A more accommodating figure is set aside **only** where a research publication or a clinical guideline held in the
   database says that people fare worse at that figure than at the one it proposes itself. Then the next most
   accommodating figure stands, and the reader is shown both, with the finding.
3. The value carries **the mark of the source that states it**: a rule's figure shows a rule's mark (◐ or ○), never
   ●; a figure a source took from a rule shows the rule's mark unless a study confirms it; a figure whose link to the
   group is thin shows ⚠. Where several sources state the same value, it shows the strongest mark among them.
4. A figure a source gives **only for a narrower setting** (a sports building, a lift door) is shown beside the
   general answer as a conditional figure. It does not replace it.
5. Sources of a stronger grade that ask for less stay visible: the note under the value names the most accommodating
   figure of the best-graded source, and every figure stays in the comparison.

### What changes for a reader

Thirteen answers are live today (derive: `select count(*) from specifications where retired_at is null`). Under the
rule, on today's rows:

| Measure, group | Shown today | Shown under the rule | Why |
|---|---|---|---|
| Ramp slope: wheelchair users (MOB); effort (A-EFFORT); moving around with equipment (d465) | at most 5 % ● | at most 4 % ⚠ | A Danish road handbook (REF-01072) recommends 1:25 for outdoor ramps. Its link to these groups is thin, hence ⚠. The note says the best-graded figure is 5 % (REF-01025, ●). |
| Ramp slope: reach (A-REACH) | at most 5 % ● | at most 5 % ● | The 4 % figure is not recorded for this group. No change. |
| Door width: wheelchair users (MOB); reach (A-REACH); d465 | 900 mm exactly ● | at least 1200 mm ○ before the data step below; at least 1160 mm ⚠ after it | Today a drawing dimension of 900 mm is read as both the least and the most. Under the rule the widest figure held stands. The widest (1200 mm, Korea, REF-01031) is for sports wheelchairs in sports buildings, so it must first be recorded as conditional; then the Norwegian rule (1160 mm, REF-01233) stands. |
| Door width: walking (d450); blind people (BLIND, A-NOSIGHT, b210) | at least 900 mm ○; at least 1200 mm ● | the same | Already the most accommodating figures held. |
| Visual contrast: blind people (BLIND, b210) | at least 70 points ● | the same, **after** four figures are moved | Four figures in this measure are in two other measures of contrast (a 0 to 1 scale and a percentage). They cannot be ranked against points. Until they are moved to a measure of their own the engine shows no value, so these two answers are not re-computed before that. |

Counted on the thirteen: eight shown values change if all are re-computed at once (three ramp, three door, two
contrast losing their value); six change in the order this plan sets (three ramp, three door), and contrast keeps its
value. Commands: Part 5.

Two things a reader will notice more widely as further answers are computed:

- **Rules will lead many answers, at a rule's mark.** That is the ruling ("if no, code wins"; "that's why we have the
  circles"). A value in ○ or ◐ with a note naming a ● figure that asks for less will be a common sight.
- **Ideals stated by a rule will lead where one is held.** A rule that asks for no gap between platform and train
  gives "at most 0 mm". The owner's words cover it ("the gentlest value is the gentlest value"); it is named here so
  it is not a surprise.

### What only the owner can decide

One question, already numbered and still open in the ledger (`grep -n -F "OD-94 STATUS" references/project-standards.md`):

**OD-94. Whose statement of worse results can set a more accommodating value aside?**
You ruled that it takes a "research publication or clinical guidelines" (OD-58), and a research publication written
with disabled people counts (OD-93). Not yet answered: does a statement count when it comes from (a) a position
statement of a disabled people's organisation that is not a research publication, (b) a grey report, (c) an
evidence-based standard or handbook, such as those of the Norwegian and French disability organisations, (d) a
standard graded with the rules (T4)?

- Why it matters now: of the twelve statements of this kind recorded today, nine come from evidence-based standards
  (c). (Derive: Part 5, command H.)
- What the engine does until you answer: only studies, systematic reviews, clinical guidelines and research
  publications written with disabled people can set a value aside. So the more accommodating value stands more often.
- Recommended, as recorded in the ledger: (a), (b) and (c) count; (d) does not.
- No answer shown today depends on this: no recorded statement says that a more accommodating figure is worse
  (Part 5, command H).

Nothing else needs you. The readings this plan applies from your record are listed in Part 2 and will be visible on
the first rendered page.

---

## Part 2. Adjudication: the owner's statements on which value is shown

### 2.1 The statements, in order

| Date | The owner's words | What it fixes |
|---|---|---|
| 2026-07-20 | "all evidence tiers can be used to anchor a best practice claim, but the strength of the claim is weighted by their tier" | The tier grades. It does not decide whether a figure may be the value. |
| 2026-10-29 (OR-2) | "Branches, and an empty headline when all are conditioned" | A figure that holds only under a condition is beside the headline, not in it. |
| 2026-10-29 (OR-4) | "Yes, the most accommodating value wins" | Recorded then as holding inside the research strata only. Widened on 2026-11-14 (below). |
| 2026-10-29 (OR-5) | "Co-1 figures may set a value insofar as the source is academically sound. Otherwise, they set the direction, not the number." | Unchanged. The engine's anchoring gates already apply it. |
| 2026-10-29 (OR-6) | "We will provide the T1 source as the stated value, but we will note in discussion of the item that it has been disputed by the T2 source." | The stronger tier is stated, the weaker noted. **Superseded** on 2026-11-14 for which value is shown; its second half (say that sources differ) stands. |
| 2026-10-29 (OR-6b) | "No, the spread is printed in the note" | Floors that can all be met are not a dispute. Unchanged. |
| 2026-10-30 | "best practice =/= most common or agreed upon"; "unless an academic article or some professional body improves upon germany's standard, that's identified as the best practice"; "the gentlest value is the gentlest value. the evidence is that it exists in practice"; "i don't want us to highlight the steepest slope allowed in codes read" | A rule's figure is the best practice until something more accommodating is found. |
| 2026-11-13 (OR-6c) | "Any different tiers"; "Co-1 and T1 are same value" | Tier decided between differing figures. **Superseded** the next day for which value is shown. |
| 2026-11-14 | "The most accommodating value is one that has been identified in our research ... enough if the research source itself simply asserts the value" | A figure need only be stated by a held source. |
| 2026-11-14 | "if the only values are from code then code determines the ideal/best"; "that's why we have the circles: we can say something is best practice but the empty circle makes it clear that it's not academically or clinically derived"; "no, triangle instead if the value is coming from grey or unverified"; "thin too" | The mark, not exclusion, tells the reader what the value rests on. |
| 2026-11-14 | "remember that value direction of parameter matters. the minimum in some contexts may be the highest allowable number in absolute terms" | "Most accommodating" is read by the recorded direction. |
| **2026-11-14 (last)** | **"does the research prove that the more accommodating value leads to worse results? if so, research wins. if no, code wins"** | **The rule.** Ledger ACTION: "take the most accommodating value as the best; replace it only with a recorded finding of worse results for the same lens and context, and show both with their citations". |
| 2026-11-14 (last) | "The most accommodating, then, is the one that best responds to an ICF/access need/identity within whatever context, and that means it is the ideal from what we have found" | The value belongs to a group **and a context**. |
| 2026-11-14 (OD-58) | "research publication or clinical guidelines state that a person with disability struggles more or has more difficulties or some kind of negative statement with a parameter being at a certain value compared to the one it proposes" | What "research shows worse results" requires: a source's own negative statement about a value, against the value it proposes. No measured outcome is required. Never the project's inference. |
| 2026-11-14 (OD-59, OD-64, OD-65) | "yes" (the shown value carries its own source's grade); "2 triangle for all"; "3 all code values will have a lens even if it's not explicitly stated. use contextual judgment" | Own mark; grey is ⚠ at any tier; a rule's figure reaches a group by judged context. |
| 2026-12-02 | "Why aren't we showing the best practice re most accommodating as the headliner, etc?" | The most accommodating value leads the page. |
| 2026-12-06 (OD-92, OD-99, OD-100) | "Strongest verified, non-grey"; "⚠ for UNVERIFIED, and yes"; "No: shown and listed, does not govern" | Several sources state the value: the strongest mark. Unverified: ⚠. Unretrievable: listed, sets nothing. |
| 2026-12-14 | "it's not so much a strict computation as a contextual adjudication"; "9 side by side as it's contextual/conditional"; "Code-only answer is stated. Code is acceptable and can be used to ground specifications."; "Solid circles only for high tier evidence provided." | The engine computes; context is judged and recorded; a code value is `stated`; ● only for high-tier evidence. |
| 2026-12-15 (OD-97) | "grey only answers means that the specification isn't rendered" | A grey figure does not set a rendered value. |
| 2026-12-26 (OD-180, OD-187) | "yes to all recommendations" | A figure taken from a rule carries the rule's mark unless a study confirms it; where a source says the opposite for some people, "record that the groups differ and show no single value". |
| 2026-12-26 | "what does accessible design aim to accomplish, and based on that, how does this question/conflict fit into the paradigm of how best to design accessibility for people with disabilities?" | The test for anything the above leaves unclear. |

Delegated resolutions that bear on it (not owner statements): OD-93 (a Co-1 research publication counts under OD-58);
OD-102 (the harm record was deferred because nothing read it; this plan is what reads it); OD-136 (the engine computes
the state, the marker and the most accommodating value; a contextual choice is made by pointing at recorded figures;
"No column holds such a choice today").

### 2.2 Where they pull apart, and how each is settled

| Tension | Settled by | Result |
|---|---|---|
| OR-4 as recorded (most accommodating **within** the research strata), OR-6 and OR-6c (the stronger tier is the stated value) **against** 2026-11-14 (last) ("if no, code wins") | The later and more specific statement (rule 0). The ledger's own reading of 2026-11-14 says it "resolves OR-4 and OR-6c": neither tier nor stratum decides which value is shown; the tier sets the mark. | The engine's stratum cascade for the **value** is the defect (GAP-1137). OR-6's duty to say that sources differ survives as the note in 2.3 (f). |
| OR-2 (a conditioned figure is a branch, even when it is the gentlest) **against** 2026-10-30 ("the gentlest value is the gentlest value"), recorded as open question OI-55 (9) | 2026-11-14 (last): the value is the most accommodating "within whatever context"; 2026-12-14: "side by side as it's contextual/conditional". Both are later than 2026-10-30 and name context. | OI-55 (9) is answered by the record: a figure for a narrower context is a branch beside the headline. The gentlest value **for the general case** is the headline. `[reading]` |
| 2026-11-14 ("triangle instead if the value is coming from grey") **against** 2026-12-15 (OD-97: a grey-only answer is not rendered) | The later and more specific. | A grey figure does not set a rendered value; beside other figures it is listed at ⚠. The engine already keeps grey out of the value. No change. |
| "side by side" (2026-12-14, answer 9) **against** the harm ordering as a default (OD-36) for opposed needs | Not settled between them in the record (rulings guide 5b, item 2); OD-187 (2026-12-26) is later and specific for opposed **directions**: "record that the groups differ and show no single value". | A measure where groups need opposite things is `contested` and shows no single value (as built). This plan does not touch it. |
| The engine comment "a missing comparator yields an INCOHERENT interval" (a refusal) **against** 2026-11-14 (last) | The ruling: only a finding of worse results unseats the more accommodating value. A second figure that happens to be exact is not such a finding. | GAP-1138 is the same defect as GAP-1137 seen from the other side, and is closed by the same rule (2.3 (c)). |

### 2.3 The seven cases the task names

**(a) A figure given for a different context than the general answer** (an outside door, a sports building, a public
toilet).
The value belongs "to a cell and its context"; a contextual figure is shown "side by side". So a figure its source
limits to a narrower setting is a **branch** (OR-2), recorded as the judgment it is: a `condition` row for the setting
and a `condition_on` edge from the figure to it (`db.py add-extraction --figure-role condition`,
`db.py relate-extraction --relation condition_on`). The engine already keeps such a figure out of the headline and
counts it in the note. What is "narrower" is a contextual adjudication by the session (OD-136), not something the
engine reads from the free-text `setting`. `[reading]` Where the session cannot say which figure is the general one,
it raises a `QUESTION` gate on the cell and the engine's answer stands. No engine change.

**(b) A figure that is only for a part of a group.**
Two cases. Where the part is a recorded lens (a child identity, an access need, an ICF code), it has its own cell,
and the parent's cell gathers its figures (OD-75; "to umbrella and to specific, yes"). The parent then shows the most
demanding member's figure, because a door that serves the widest chair serves the group, which is what accessible
design is for (2026-12-26). `[reading]` Where the part is not a lens (users of sports wheelchairs), it is a context,
and (a) applies. No engine change; "umbrellas are bad when they erase differences" is met by the member's own cell
and by the figure's source and setting being listed.

**(c) A value that cannot be met together with another.**
Three shapes, three answers.
- *An exact figure beside a higher floor* (a drawing says 900 mm, a rule says at least 1160 mm). In a measure with a
  recorded direction an exact figure states what is asked for on the benefit side. It is not a statement that more is
  worse. It counts as a floor (or, where less is better, a ceiling) and never as a limit on the other side. This is
  GAP-1138.
- *An explicit limit on the other side that the most accommodating figure passes* (one source: at least 1200; another:
  at most 1000). Only a finding of worse results unseats the more accommodating value. Absent one, it stands; the
  other limit is not shown as a bound, and the note names it and says both are listed. `[reading]` If the other limit
  is in truth a statement of harm, recording that finding is how it takes effect (d).
- *Groups that need opposite things.* The measure is `contested`; no single value (OD-187). Unchanged.

**(d) What "research shows worse results" requires, and how it is recorded today.**
Required (OD-58, OD-93): a held, verified research publication or clinical guideline whose own text says that
disabled people fare worse at a value than at the one it proposes; for the same group and context; never the
project's inference. Which other kinds of source count is OD-94, the owner's.
Recorded today: the column `source_value_extractions.harm_finding` (a `finding` row only) and an `insufficient` edge
from that finding to the figure it found wanting (`db.py add-extraction --figure-role finding --harm-finding
--relation insufficient --to-extraction N --stated ... --quote ...`). The engine reads neither
(`grep -c harm_finding scripts/assess/assess_cell.py` prints 0). Every such edge recorded today points at a figure
that is **less** accommodating than what its source proposes (the ordinary "this rule is not enough"), so none sets
anything aside (Part 5, command H).
This plan makes the engine read the existing record. The direction is taken from the source itself, as OD-58 words
it ("compared to the one it proposes"): the finding sets a figure aside only where that figure is **more**
accommodating than every figure the finding's own source proposes in the cell. **No schema change is needed.**
One limit follows and is stated, not hidden: a study that records worse results at a value and proposes no figure of
its own in the cell cannot unseat anything, because nothing recorded says on which side its harm lies. Such a case is
raised as a `QUESTION` gate and filed as a gap; the engine's answer stands (OD-136).

**(e) Which mark and state the shown value carries.**
- Mark: that of the figures that state the shown value (OD-59), by the table in `governance/tier-system.md` §5: a
  rule's figure ◐ (T4) or ○ (T5, T6), never ●. A figure a source takes from a rule: the rule's mark unless a study
  confirms it (OD-180, built). Grey or thin: ⚠. Several sources stating it: the strongest mark among the verified,
  non-grey, non-thin ones, and ⚠ only where none is left (OD-92; the engine applies it today only when every stating
  source holds a circle, and refuses otherwise; this plan completes it for thin and grey).
- State: unchanged by this plan. A cell with research keeps the state its research gives it; a cell on rules alone is
  `stated` (OD-96). `tier_basis` goes on naming the strongest stratum the cell holds, and the marker says what the
  shown value itself rests on. `[reading]` One oddity is left as it is and named: a cell whose only research is T3
  clinical stays `provisional` even where a rule's figure is the value shown.
- Unverified: a source that is not VERIFIED joins the value-setting figures only where it already did (a cell on
  rules alone). OD-99 and OD-100 are answered and not built; until they are, an unverified source cannot bring a more
  accommodating value into a cell that has research, and a cell whose shown value an unverified source states is
  still refused. Named in Part 6.

**(f) What the reader is told about stronger-tier figures that are less accommodating.**
"our project is radically transparent, presents all values"; the page shows "the minimum, mode, median and maximum"
(OD-63); OR-6's surviving half says the difference is noted. So: every figure stays in the comparison with its own
mark, and the answer's note carries one sentence where the shown mark is weaker than a figure held: *the shown figure
is the most accommodating one held, not the best-graded: the most accommodating figure graded ● is at least 900 mm
(REF-01156)*. The existing sentence "the figure is taken from a building rule or standard, and no study is recorded as
confirming it" stays.

**(g) What happens to determinations already written.**
They are history, never edited ("retire, never delete"). Each live answer is retired with its reason
(`db.py retire-specification`) and the cell is determined again; the engine links the old row to the new one (T-011).
This is research data, so it ships in its own pull request after the tooling one (rule 10), in the order of Part 4.
A live answer written under the earlier rule version is not flagged by `stale_determinations` after the version is
bumped (it reads rows of the current version only), so the list of answers owed a re-run is derived by the query in
Part 4, not waited for.

---
## Part 3. Implementation plan (tooling-only pull request; for a Sonnet coder)

Read first: `CLAUDE.md` (rules 4, 7a, 8, 10 and §8), `.claude/rules/python.md`, then
`scripts/assess/assess_cell.py` functions `compose_value`, `_compose_headline`, `own`, `_confirmed_bands` and
`determine` (locate by `grep -n "^def " scripts/assess/assess_cell.py`; never by line number).

Scope: one file of code (`scripts/assess/assess_cell.py`), three test files, two prose callers. **No schema change,
no new table, no new verb, no new check, no registry entry.** The change was prototyped; the prototype's diff is
Appendix A and is the reference where a step below is unclear. The diff is a prototype: tidy it, do not paste it
blind.

### 3.1 The rule as pure logic

One new pure function in `assess_cell.py`, above `_compose_headline`. No connection, no I/O, plain values in and out.

```
pick(figures, higher, harm=()) -> (best, other, stating, set_aside, crossing)

figures : (extraction_id, ref_id, lo, hi) for each headline figure, lo/hi as dbcore.bound_on_scale gives them,
          already on one scale. An exact figure has lo == hi.
higher  : True where higher is better, False where lower is better.
harm    : (extraction_id of the figure found worse, ref_id of the source that found it).

benefit side of a figure : lo where higher is better, hi where lower is better.
far side of a figure     : the other bound, counted only where lo != hi (an exact figure sets no far-side limit).

1. candidates = the figures that have a benefit-side bound.
2. proposes[ref] = the MOST accommodating benefit-side bound among that source's own candidates.
3. A harm pair (t, ref) counts only if t is a candidate, ref has a proposal, and t's bound is strictly more
   accommodating than proposes[ref].
4. If any pair counts: every candidate whose bound is at or beyond the LEAST accommodating counted bound is set aside.
5. best  = the most accommodating bound among the candidates left (None if none is left).
6. A far-side limit that best passes is "crossing": it is not shown as a bound.
7. other = among the far-side limits left, the loosest (the engine's present choice: the highest ceiling where
   higher is better, the lowest floor where lower is better).
8. stating = the candidates left whose bound is best, plus the limits left whose far bound is other.
```

### 3.2 The edits, in order

**E1. `pick`**: add it as in 3.1 (Appendix A has a 20-line version that passes the cases of 3.3).

**E2. `harm_edges(conn, parameter_id, lens, harm_refs)` and `_proves_harm(rec)`**: the thin reader of the existing
record. `harm_edges` returns `{(to_extraction_id, finding's ref_id)}` for `extraction_relations.relation =
'insufficient'` with a row referent, from a live `finding` row of this parameter with `harm_finding = 1` that reaches
the cell's lens and is publishable and usable (reuse `_live_figure`, `_publishable_clause`, `_lens_clause`,
`_usable_clause`, exactly as `_confirmed_bands` does), kept only where the finding's source is in `harm_refs`.
`_proves_harm(rec)` is the judged rule, with who judged it in its docstring (rule 8): verified, and
`evidence_type` clinical, sr_meta or co2, or co1 that is not an aggregate statement (`rec["grain"] !=
GRAIN_AGGREGATE`, the engine's existing reading of `dpo_position_statement`). Its docstring names OD-58, OD-93 and
OD-94 (open). When the owner answers OD-94, this predicate is the one line that changes.

**E3. `_compose_headline(conn, links, direction, scope="", harm=())` and `compose_value(conn, links, direction,
harm=())`**: pass `harm` through. In `_compose_headline`, replace the block from `los = [...]` to the end of the
`INCOHERENT INTERVAL` return with a call to `pick` over `zip(bound_ids, bounds)` and the links' `ref_id`s; set
`vmin, vmax = (best, other)` where higher is better, `(other, best)` otherwise; take `stating` from `pick` and delete
the old `stating = sorted(...)` expression at the end. Append to `caveat`, only when non-empty, one clause for
`set_aside` and one for `crossing`, each with the count and the sources' ref_ids (wording in Appendix A). Delete the
`INCOHERENT INTERVAL` branch: it can no longer be reached (`best` and `other` cannot cross), and §8 says dead code
goes. In the notations block, `_point` can no longer be true (a shown interval never has both ends from one exact
figure), so replace the two `_point` lines with `_lo_kind, _hi_kind = "min", "max"`: an exact figure now shows as a
minimum (or maximum) and OD-22's rounding side applies to it. Both functions still return six values; no caller's
unpacking changes (`grep -rn "compose_value(\|_compose_headline(" scripts`).

**E4. `determine`: the figures that may set the value.** Immediately after the state chain (just above the comment
`THE PROVENANCE RECORD`):

```python
if state != "pending":
    governing = sorted(set(governing) | {r["ref_id"] for r in t3c + regulatory if _verified(r)})
    supporting = [s for s in supporting if s not in governing]
has_unverified = any(not _verified(r) for r in live if r["ref_id"] in governing)
harm_refs = {r["ref_id"] for r in finding_anchors + anchoring(fb["t3c"]) if _proves_harm(r)}
```

and pass `harm_edges(conn, parameter_id, lens, harm_refs)` as the new argument of the `compose_value` call. Delete
the earlier `has_unverified = any(not _verified(r) for r in live)` line. Leave every branch of the state chain, the
convergence record, `tier_basis`, `regulatory_stratum_only` and `code_floor_only` as they are.
- Why `_verified` on the added sources: an unverified rule in the value-setting set of a cell fails the blocking
  check C10 in `scripts/tests/test_db_integrity.py` (measured: with every regulatory source added, two of the
  re-determined ramp answers failed C10 on REF-00997) and belongs to OD-99 and OD-100, which are not built.
- Why `has_unverified` moves: the blocking `scripts/validate_verification_consistency.py` holds
  "`has_unverified_sources == 1` iff a governing ref is UNVERIFIED"; the engine set the flag for any gathered source.
  This is the registered fault `engine-flags-unverified-beyond-basis`; without the one-line fix the re-determined
  ramp answers fail that check. The separate block further down (`if regulatory_stratum_only or
  rests_on_proxy_inference: has_unverified = has_unverified or ...`) is **not** touched here: it contradicts the
  same check for proxy cells, four pilot cases assert it, and it is that fault's own task.
- Update the comment above `tier_basis = "+".join(parts)` ("tier_basis describes the GOVERNING set only"): it now
  names the strongest stratum the cell's state rests on; the marker says what the shown value rests on.

**E5. `determine`: the mark where several sources state the value (OD-92, completed for thin and grey).** In the
marker block: keep the OD-99/OD-100 refusal as it is. Change the OD-92 refusal's condition from
`len(basis) > 1 and not circles and any(...)` to `unverified and len(basis) > 1 and any(...)`, and replace the final
`mark = ...` line with: the strongest circle among the stating sources' marks, or ⚠ when none holds a circle. Remove
the now-unused `circles`. Update the comment and `own`'s docstring.

**E6. `determine`: the sentence about better-graded figures (2.3 (f)).** In the block headed `WHAT THE READER IS TOLD
ABOUT THE ANSWER ITSELF`, when the direction is `higher_is_better` or `lower_is_better`: among governing figures that
are not branches, not stating, not thin, whose own mark (`own(by_ref[ref], row_band[eid])`) is a circle stronger than
the shown mark (⚠ counts as weaker than every circle), take those of the strongest such mark and name the most
accommodating benefit-side bound among them, with its sources. Appendix A has it inline; put it in one small function
(`_better_graded_note(...)`) that returns the sentence or None. This is the one separable piece: if review finds it
too much code for one sentence, drop E6 and say so in the pull request; E1 to E5 do not depend on it.

**E7. `RULE_VERSION = "pilot-12"`**, with a comment line in the style of the existing ones: the most accommodating
figure of any verified source sets the value (owner 2026-11-14, last); an exact figure counts on the benefit side
only; a recorded finding of worse results sets a figure aside (OD-58); OD-92 completed for thin and grey. The sha
payload is as pilot-11's (`sha()` and K01 in `test_db_integrity.py` are not touched; verified end to end, 3.5).

**E8. Docstrings and prose callers (rule 4, rule 7a: prose is not swept by any check).**
- `compose_value` docstring: the paragraph `OPEN OWNER QUESTION (OI-55 (9))` is answered (2.2); replace it with the
  two statements that answer it.
- `_compose_headline` docstring: the selection is over every verified source's figures; the `SCOPE` paragraph's
  "can be vetoed" is now ruled.
- `.claude/skills/run-pipeline/SKILL.md` §6 test 1: remove "is an open owner question (OI-55 (9)) ... do not rule on
  it" and state the rule of Part 1 in two sentences; §6 test 2, last sentences: evidence that is more accommodating
  replaces a code's figure as the value, and a code's figure that is the most accommodating stays the value at its
  own mark.
- `governance/tier-system.md` §5, "Sources that differ": "none grey or thin" becomes "the strongest mark among the
  verified sources that are neither grey nor thin; ⚠ only where none is left".
- Then `grep -rn -i "strongest tier\|INCOHERENT\|OI-55" governance architecture references/*.md .claude/skills
  .claude/commands scripts --include=*.md --include=*.py --include=*.yaml` and correct what restates the old rule.

### 3.3 Tests: new cases, with expected results

All in `scripts/tests/test_assess_cell_pilot.py`, in one new function called from `main()`.

**Pure cases for `pick`** (plain tuples, no database, no patching). `N` is `None`. Verified on the prototype.

| Case | figures | higher | harm | Expected `(best, other, stating, set_aside, crossing)` |
|---|---|---|---|---|
| P1 the door: study ≥860, drawing =900, rule ≥1160 | `(1,'S',860,N) (2,'D',900,900) (3,'R',1160,N)` | True | none | `(1160, None, [3], [], [])` |
| P2 the ramp: study ≤5, handbook ≤4 | `(1,'S',N,5) (2,'H',N,4)` | False | none | `(4, None, [2], [], [])` |
| P3 the harm test: S proposes ≥900 and records worse results at R's 1200; Q asks 1160 | `(1,'S',900,N) (2,'R',1200,N) (3,'Q',1160,N)` | True | `(2,'S')` | `(1160, None, [3], [2], [])` |
| P4 "not enough" is not "worse": S proposes ≥900 and finds R's 800 inadequate | `(1,'S',900,N) (2,'R',800,N) (3,'Q',1160,N)` | True | `(2,'S')` | `(1160, None, [3], [], [])` |
| P5 a finder with no figure of its own in the cell unseats nothing | `(2,'R',1200,N) (3,'Q',1160,N)` | True | `(2,'S')` | `(1200, None, [2], [], [])` |
| P6 GAP-1138: =1100 beside ≥1200 | `(1,'A',1100,1100) (2,'B',1200,N)` | True | none | `(1200, None, [2], [], [])` |
| P7 a lone exact figure is a floor | `(1,'A',900,900)` | True | none | `(900, None, [1], [], [])` |
| P8 cannot both be met: ≥1200 and ≤1000 | `(1,'A',1200,N) (2,'B',N,1000)` | True | none | `(1200, None, [1], [], [2])` |
| P9 a ceiling the value does not pass is shown | `(1,'A',1200,N) (2,'B',N,2000)` | True | none | `(1200, 2000, [1, 2], [], [])` |
| P10 lower is better: ≤8, ≤5, =6, ≥2 | `(1,'A',N,8) (2,'B',N,5) (3,'C',6,6) (4,'D',2,N)` | False | none | `(5, 2, [2, 4], [], [])` |
| P11 S proposes ≤5 and ≤8 and finds R's 6 too steep: nothing more accommodating than S's best is harmed | `(1,'S',N,5) (2,'S',N,8) (3,'R',N,6)` | False | `(3,'S')` | `(5, None, [1], [], [])` |
| P12 lower is better, harm at R's ≤3: 3 and 2 set aside, Q's 4 stands | `(1,'S',N,5) (2,'R',N,3) (3,'Q',N,4) (4,'T',N,2)` | False | `(2,'S')` | `(4, None, [3], [2, 4], [])` |
| P13 harm leaves only the finder's figure | `(1,'S',900,N) (2,'R',1200,N)` | True | `(2,'S')` | `(900, None, [1], [2], [])` |
| P14 a range 850 to 1000 beside ≥1200 | `(1,'A',850,1000) (2,'B',1200,N)` | True | none | `(1200, None, [2], [], [1])` |
| P15 only a ceiling where higher is better | `(1,'A',N,1000)` | True | none | `(None, 1000, [1], [], [])` |

**Engine cases** (through `determine` on `synth_db`, as the neighbouring cases do; for edges and findings follow the
R39 and `_proxy_cell` cases, which already build `extraction_relations` rows). Marks by `band()`: T2 ●, T4 ◐, T5
and T6 ○.

| Case | Fixture | Expected |
|---|---|---|
| V1 door | VERIFIED T2 `sr_meta` ≥860 mm; VERIFIED T6 `code` ≥1160 mm; higher is better | `stated`; `value_min` 1160, `value_max` None; marker ○; both refs in `governing_refs`; `tier_basis` "T2"; `regulatory_stratum_only` 0; note contains "graded ● is at least 860 mm" (E6) |
| V2 ramp | VERIFIED T2 ≤5 %; VERIFIED T5 `national_fw` ≤4 %; lower is better | `value_max` 4.0; marker ○; note names "at most 5 %" |
| V3 harm | V1's two sources, and the T2 source also holds a `finding` row with `harm_finding = 1` and an `insufficient` edge to the T6 figure | `value_min` 860; marker ●; note contains "set aside" and the T2 ref |
| V4 harm from a kind OD-94 leaves open | as V3 but the finder is T2 `standard_eb` | as V1 (nothing set aside) |
| V5 unverified rule | VERIFIED T2 ≥860; UNVERIFIED T6 ≥1160 | `value_min` 860; marker ●; the T6 ref not in `governing_refs`; `has_unverified_sources` 0 |
| V6 grey | VERIFIED T2 ≥860; T3 `grey` ≥1160 | `value_min` 860; marker ● |
| V7 context | V1, plus a `condition_on` edge from the T6 figure to a `condition` row | `value_min` 860; note contains "1 conditioned claim(s) are branches" |
| V8 thin beside a circle | three VERIFIED T6 sources state ≤1:12, one of them through a context link with no connection (the existing THIN fixture) | marker ○, no refusal |
| V9 exact figure | T2 = 900 mm alone; higher is better | `value_min` 900, `value_max` None: shown as a minimum, not as an exact figure |
| V10 cannot both be met | T2 ≥1200; T6 ≤1000 | `value_min` 1200, `value_max` None; note contains "limit on the other side" |
| V11 rules alone, unchanged | one UNVERIFIED T6 states the value alone | still refused naming OD-99 and OD-100 (existing T117-04 stays green) |

### 3.4 Existing assertions this change flips (measured on the prototype)

Five cases in `test_assess_cell_pilot.py` go red by design. Change each to the new expected result and say so in the
commit; do not weaken any other case. Found by running the file, with the two mends of 3.5, against the prototype:
these five were its only failures.

| Case label (grep it) | Today | Under the rule |
|---|---|---|
| `UNVERIFIED => has_unverified_sources=1` | 1 for an unverified T6 beside a T2 | 0: that source is not governing (E4); keep the case, flip the figure, and add its mirror (an unverified source that governs gives 1) |
| `THIN: one thin source beside named ones ... OD-92's refusal` | refused | no refusal; marker ○ (V8) |
| `STALE: a comparator corrected after the answer was written` | changes `<=` to `>=` on one figure and expects `value_max` to move | the fixture's change must be one the rule reads: correct a figure to a more accommodating value (or `<=` to `>=` on the figure that states the value) |
| `T030-11: a point is shown at the nearest increment on both ends` | 760 and 760 | `value_min` 762 (30 in), `value_max` None; the mm notation shows min "765", rounded up (OD-22) |
| `COMPARATOR: a missing comparator yields an INCOHERENT interval` | no value, `INCOHERENT INTERVAL` | the three figures give `value_max` 5 %; no such note. Replace with V10 or delete: the branch it tested is gone |

Other test files import the engine (`grep -rln assess_cell scripts/tests`): run each once at the end.
`test_scan_contract.py` unpacks six values from `compose_value`, which is unchanged.

### 3.5 The three advisory test files that fail now that the database holds live answers

Run on `main` at pull request #343's merge. All three are advisory (`governance/check-registry.yaml`, battery
`tests`). Each failure is a fixture that assumed no live answer, not a defect in a writer. The register entry
`tests-assume-no-live-answer` names four failing cases beside the pilot file's; the run found eight.

| File | Failing case | Cause | Mend (verified by running a patched copy) |
|---|---|---|---|
| `test_assess_cell_pilot.py` | `T021-06` | The copy now holds a real `QUESTION` gate, so "QUESTIONED" appears in the run that should print none. | Assert on the fixture's own words: `_Qtext[:60] not in _r0.stdout` in place of `"QUESTIONED" not in _r0.stdout`. |
| `test_assess_cell_pilot.py` | `T117-11` (traceback, `idx_spec_row_identity`) | `c10()` inserts a live cell for (parameter 3, MOB), which now has one. | In `c10()`, before the INSERT, retire that cell's live row on the copy by hand: `UPDATE specifications SET retired_at = '2026-01-01 00:00', retirement_reason = 'HAND: T117-11 fixture' WHERE retired_at IS NULL AND parameter_id = ? AND identity_code = 'MOB' AND icf_code IS NULL AND needs_code IS NULL`. |
| `test_scan_contract.py` | `L02`, `C01b`, `C02` | `retire-parameter` and `merge-parameter` refuse a parameter with live answers before they reach what the case tests; `C02` fails only because `C01b`'s merge did not happen. | Directly after `shutil.copy(REPO / "data" / "guidebook.db", DB)`: retire every live answer on the copy by hand (`UPDATE specifications SET retired_at='2026-01-01 00:00', retirement_reason='HAND: fixture' WHERE retired_at IS NULL`), the idiom the refusals file already uses in its V06g case. Result: 244 assertions, exit 0, no skip added. |
| `test_run_pipeline_refusals.py` | `V06b`, `T061-18-echo_of`, `T061-18-root_ref_id`, `T093-01b` | `amend-extraction` refuses a figure in the provenance of a live answer. | The same statement directly after the same `shutil.copy` line. Result: 652 cases, exit 0, the same skipped cases as before. |
| `test_run_pipeline_refusals.py` | `T021-12` | The handshake audit is red on the real rows: answers 18 and 20 had `has_unverified_sources` emptied by hand, and the engine recomputes 1. | Goes green with the same statement. The cause in the data ends when those answers are re-determined (Part 4): E4 makes the engine and the blocking check agree. |

Each mend is a HAND change on a temporary copy; say so in a comment beside it, as the files do elsewhere. If a later
case in a file turns out to need a live answer, it seeds its own, as `L03` already does.

### 3.6 Verification, once, when the diff is ready (`CLAUDE.md` §1)

```
python3 scripts/tests/test_assess_cell_pilot.py
python3 scripts/tests/test_scan_contract.py
python3 scripts/tests/test_run_pipeline_refusals.py        # makes dozens of scratch copies of the database: run it alone, with a few GB free in /tmp
python3 scripts/tests/test_db_amend_writers.py
python3 scripts/tests/test_validate_evidence_state_2_4.py
python3 scripts/run_checks.py --selftest
scripts/preflight.sh
git diff --shortstat origin/main -- scripts schemas .github skills ':!scripts/migrations'
```

Then the effect, read-only, against Part 5's table: `python3 - scripts/assess < <the script of Appendix B>`. A
difference from that table is a finding to report, not to tune away.

The pull request text names (§8): what the added code reads (the `insufficient` edges and `harm_finding` already
written by `add-extraction`); what wrong thing reaches the guidebook without it (a less accommodating value shown as
best practice against the owner's ruling; an exact drawing dimension shown as a maximum); what it deletes (the
`INCOHERENT INTERVAL` branch, the `_point` rounding, the partial OD-92 refusal).

Do not: add a column, a relation word or a verb; read the free-text `setting`; change `sha()`, the state chain or
`validate_*`; build OD-99 or OD-100; touch the proxy block of `has_unverified`; write to `data/guidebook.db`.

---

## Part 4. Data steps (a research pull request, after the tooling one is on `main`; rule 10)

By a value session, through `db.py` on a scratch copy, emitted as one data migration. In this order, because each
later step shows a wrong value without the earlier one.

1. **Contrast: move the figures that are in another measure.** Four governing figures of parameter 8 are not in
   points (derive: `select extraction_id, ref_id, claimed_value, claimed_unit from source_value_extractions where
   parameter_id = 8 and retired_at is null and figure_role in ('claim','derived') and claimed_unit in
   ('luminanskontrast','%')`). They belong to a measure of their own (luminance contrast on a 0 to 1 scale), minted
   with `add-parameter` after term adjudication. If no verb moves a figure between parameters without re-entering
   it, enter it again under the new parameter and retire the old row with the reason; file the gap. GAP-1128 (one
   measure for four kinds of thing) is separate and stays open.
2. **Door width: record the contexts.** For each figure its source limits to a narrower setting, a `condition` row
   and a `condition_on` edge (2.3 (a)). Record these before the door answers are determined again; where a figure
   governs a live answer the verb refuses until that answer is retired (step 4's retirement, then the edge, then the
   re-run). At the least the three figures for sports wheelchairs in
   sports buildings (REF-01031: derive with `select extraction_id, setting from source_value_extractions where
   parameter_id = 9 and ref_id = 'REF-01031' and setting like '%sports%'`). Whether the Norwegian 1160 mm ("entrance
   door and doors on the ways, in a building meant for many people"), lift doors (1065 mm) and outside doors of public
   buildings (1000 mm) are the general case or contexts is the session's adjudication, recorded with its reason; the
   ladder is in Part 5.
3. **Thin links.** The Norwegian and Danish figures reach wheelchair users by context links that name no connecting
   source, so they show ⚠. Where a held source connects the group to the figure, record it; the register entry
   `no-verb-adds-connection` says the verb for this is missing, which is a tooling gap of its own.
4. **Retire and determine again**, cell by cell: `db.py retire-specification --specification-id N --reason "..."`,
   then `scripts/assess/assess_cell.py` for the cell. The answers owed a re-run are the live ones not written by the
   current rule version: `select specification_id, parameter_id, identity_code, icf_code, needs_code, rule_version
   from specifications where retired_at is null and rule_version <> '<RULE_VERSION>'`. Contrast only after step 1.
5. **The open questions on the cells** (gates 7 and 9 speak of the 900 mm and 5 % figures): resolve or re-word each
   against the new answer with `resolve-determination-gate`, and raise a `QUESTION` where the session could not tell
   the general case from a context.
6. Checks: `scripts/validate_evidence_state.py`, `scripts/validate_verification_consistency.py`,
   `scripts/audit/derivation_handshake_integrity.py`, `scripts/tests/test_db_integrity.py`. On a scratch copy with
   all thirteen answers retired and re-determined by the prototype, all four were clean (38, 79, 22 and 54 of 54
   examined or passed that day).

---

## Part 5. The effect, measured

**A. Every live answer, today's engine against the prototype** (script: Appendix B; `EXAMINED: 13 live answer(s);
changed: 8` that day; with today's engine the same script prints `changed: 0`).

| Answer | Measure | Group | Stored (state, mark, least, most, unit) | Under the rule, rows as they are |
|---|---|---|---|---|
| 18 | ramp slope | MOB | provisional ● – 5 % | provisional ⚠ – 4 % |
| 19 | ramp slope | A-REACH | provisional ● – 5 % | unchanged |
| 20 | ramp slope | A-EFFORT | provisional ● – 5 % | provisional ⚠ – 4 % |
| 21 | ramp slope | d465 | provisional ● – 5 % | provisional ⚠ – 4 % |
| 15 | visual contrast | BLIND | stated ● 70 – points | stated ○, no value: "governing claims are stated in different units ('%', 'luminanskontrast', 'points')" |
| 17 | visual contrast | b210 | stated ● 70 – points | the same as 15 |
| 22 | door width | MOB | stated ● 900 900 mm | stated ○ 1200 – mm |
| 23 | door width | A-REACH | stated ● 900 900 mm | stated ○ 1200 – mm |
| 24 | door width | d465 | stated ● 900 900 mm | stated ○ 1200 – mm |
| 25 | door width | d450 | stated ○ 900 – mm | unchanged |
| 26, 27, 28 | door width | BLIND, A-NOSIGHT, b210 | stated ● 1200 – mm | unchanged |

What states each new value: ramp 4 %: extraction 4800, REF-01072 (T5, Denmark), "1:25", "ramps outdoors on public
ways; recommended", thin. Door 1200 mm: extractions 3186, 3288, 3300, REF-01031 (T6, Korea), doors for users of
sports wheelchairs in a sports building.

**B. After the data steps of Part 4** (simulated on the prototype by leaving the named figures out of the headline):

| Measure, groups | After step 2 with the three sports figures as branches | Note |
|---|---|---|
| door width: MOB, A-REACH, d465 | stated ⚠ 1160 – mm (extraction 6008, REF-01233, T6, Norway; thin) | ○ once a connecting source is recorded (step 3) |
| visual contrast: BLIND (b210 not simulated) | stated ● 70 – points, after step 1 | stated by extractions 5467 and 5469 (REF-01223); GAP-1128 still applies |

**C. The door-width ladder for wheelchair users** (the figures a session must sort into general and contextual;
derive: `select x.extraction_id, x.ref_id, x.claimed_value, x.claimed_unit, x.comparator, x.setting from
source_value_extractions x join v_live_lens_links l using (extraction_id) where x.parameter_id = 9 and
l.identity_code = 'MOB' and x.retired_at is null`, then order by value):

| mm | Extraction, source | Setting as recorded |
|---|---|---|
| 1200 | 3186, 3288, 3300, REF-01031 (T6 KOR) | users of sports wheelchairs in a sports building (door; toilet room; toilet cubicle) |
| 1160 | 6008, REF-01233 (T6 NOR) | entrance door and doors on the ways, in a building meant for many people |
| 1065 | 2415, 2442, REF-00987 (T6 USA) | passenger lift with a centre door; platform lift |
| 1000 | 175 REF-00992 (T6 GBR); 6780, 6781 REF-01018 (T6 IRL); 6241 REF-01234 (T6 CAN); 2610 REF-01176 (T5 SWE, exact) | external doors of public buildings; outside and lobby doors, Changing Places toilet; platform lift; door in a narrow existing corridor |
| 950 | 267, REF-01044 (T6 BEL) | at least one entrance door of an accessible building, Brussels |
| 915 | 2366, 2418, REF-00987 (T6 USA) | opening more than 610 mm deep; lift with a side door |
| 900 | many, among them 7509 REF-01156 (T2 NOR, exact; the figure shown today) and 693 REF-01126 (T3 DEU, exact) | public-toilet drawing; entrance door of a building with dwellings |
| 860 | 216, REF-00468 (T2) | the study's own figure |

**D. Harm (command H: the second script of Appendix B).** That day: 12 statements of worse results point at a held
figure; by kind of source: 9 from T2 evidence-based standards, 1 T3 clinical, 1 T5, 1 T6; over 33 cells; **cells
where a figure is set aside: 0**, both with the narrow reading of OD-94 built here and with every anchoring source
counted. So the harm test changes no value today; it is exercised by the tests of 3.3 only.

**E. Beyond the live answers.** Not measured cell by cell. The 21 measures with a direction
(`select count(*) from base_parameters where accessibility_direction in ('higher_is_better','lower_is_better')`) will
take their value from rules wherever a rule is the most accommodating; three cells seen while testing show it (gap
between platform and vehicle, at most 0 mm ⚠; changes in level, at most 0 mm ⚠; lift car, at least 2100 mm ⚠).

---

## Part 6. Limits, and what was not verified

- **Prototype, not the final code.** Every "under the rule" figure comes from Appendix A applied to a copy of the
  engine. The coder's tidy version must reproduce Part 5 A.
- **The engine cases V1 to V11 were not run as written.** `pick`'s fifteen cases were; the engine behaviour behind
  V1, V2, V7, V8 and V9 was observed on real cells and on existing fixtures; V3 and V4 (harm through the database)
  were exercised only as far as "the reader returns today's twelve edges and sets nothing aside".
- **Test files other than the three named** (`test_db_amend_writers.py`, `test_validate_evidence_state_2_4.py`,
  `test_db_integrity.py` on fixtures) were not run against the prototype, except `test_db_integrity.py` on the
  re-determined scratch copy (54 of 54).
- **OD-99 and OD-100 stay unbuilt.** An unverified rule cannot yet bring a more accommodating value into a cell that
  has research, and a cell whose value an unverified source states is still refused. Eight sources are not VERIFIED
  (`select count(*) from evidence_sources where verification_status <> 'VERIFIED'`); none states a more accommodating
  value than those in Part 5 for the thirteen live cells.
- **A finding-only study cannot unseat a value** (2.3 (d)). Meeting that fully would need a recorded side for the
  harm, which is a schema change; not proposed, because no held statement needs it.
- **Which door figure is "the general answer" is not decided here.** It is the value session's recorded adjudication
  and the owner's vetting on the page.
- **The mends of 3.5 were verified on copies of the test files** run against `main`'s database, not in the tree.
- **T3-clinical-only cells stay `provisional`** when a rule's figure is the value (2.3 (e)); left as found.
- The register entry for this fault speaks of "860 mm shown" for door width; the stored answers show 900 mm, which
  is what this plan measures against. The difference was not traced.

---

## Appendix A. The prototype's diff of `scripts/assess/assess_cell.py`

Reference only. It applies to the file as of pull request #343's merge
(`git log -1 --format=%h -- scripts/assess/assess_cell.py`). The comment of `RULE_VERSION` is not yet rewritten in
it, and E6 is inline where the plan asks for a function.

```diff
--- a/scripts/assess/assess_cell.py
+++ b/scripts/assess/assess_cell.py
@@ -130,7 +130,7 @@
     ConvergenceAssessment, EvidenceStateRecord, ProvisionalConfidenceFlag,
 )
 
-RULE_VERSION = "pilot-11"  # pilot-11 (owner 2026-12-26): a figure taken from a rule carries the rule's mark where that is
+RULE_VERSION = "pilot-12"  # pilot-11 (owner 2026-12-26): a figure taken from a rule carries the rule's mark where that is
 #   weaker than its source's, unless a study confirms it (OD-180, `rule_bands`); a direction that names no source is the
 #   project's own judgment and holds only while every figure sets the limit on its side (OD-187, `dbcore.limit_side`).
 #   A recorded conflict on the parameter bars the project's judgment (`dbcore.judgment_bar`), only a study's own row
@@ -910,7 +910,7 @@
         "SELECT from_extraction_id FROM extraction_relations WHERE relation = 'condition_on'")} & gov)
 
 
-def compose_value(conn, links, direction):
+def compose_value(conn, links, direction, harm=()):
     """The determination's value from its HEADLINE claims; conditioned claims are branches (OR-2).
 
     A governing claim with an outgoing `condition_on` edge holds only under that condition
@@ -936,14 +936,63 @@
         return None, None, None, (f"piecewise only: all {len(conditioned)} governing claim(s) are "
                                   f"conditioned (condition_on); the branches are the answer"), None, []
     vmin, vmax, unit, note, notations, stating = _compose_headline(
-        conn, headline, direction, "unconditioned " if conditioned else "")
+        conn, headline, direction, "unconditioned " if conditioned else "", harm)
     if conditioned:
         note = ((note + "; ") if note else "") + (
             f"{len(conditioned)} conditioned claim(s) are branches, not the headline")
     return vmin, vmax, unit, note, notations, stating
 
 
-def _compose_headline(conn, links, direction, scope=""):
+def pick(figures, higher, harm=()):
+    """THE RULE, pure. `figures`: (extraction_id, ref_id, lo, hi) on one scale. `harm`: (extraction_id found
+    worse, ref_id of the source that found it). Returns (best, other, stating, set_aside, crossing)."""
+    ben, far = (lambda f: f[2 if higher else 3]), (lambda f: f[3 if higher else 2])
+    reaches = (lambda a, b: a >= b) if higher else (lambda a, b: a <= b)
+    most, least = (max, min) if higher else (min, max)
+    cands = {f[0]: f for f in figures if ben(f) is not None}
+    proposes = {}
+    for f in cands.values():
+        proposes[f[1]] = most(proposes.get(f[1], ben(f)), ben(f))
+    worse = [ben(cands[t]) for t, ref in harm
+             if t in cands and ref in proposes and ben(cands[t]) != proposes[ref] and reaches(ben(cands[t]), proposes[ref])]
+    set_aside = sorted(i for i, f in cands.items() if worse and reaches(ben(f), least(worse)))
+    kept = [f for i, f in cands.items() if i not in set_aside]
+    best = most(map(ben, kept)) if kept else None
+    limits = [f for f in figures if f[2] != f[3] and far(f) is not None]
+    crossing = sorted(f[0] for f in limits if best is not None and not reaches(far(f), best))
+    open_ = [f for f in limits if f[0] not in crossing]
+    other = most(map(far, open_)) if open_ else None
+    stating = sorted({f[0] for f in kept if ben(f) == best} | {f[0] for f in open_ if far(f) == other})
+    return best, other, stating, set_aside, crossing
+
+
+def _proves_harm(rec):
+    """OD-58: "research publication or clinical guidelines". A Co-1 research publication counts (OD-93). Whether a
+    Co-1 statement that is not a research publication, a grey report or an evidence-based standard counts is OD-94,
+    the owner's and open: until it is answered they do not."""
+    kind = rec["evidence_type"]
+    return _verified(rec) and (
+        kind in (EvidenceType.CLINICAL.value, EvidenceType.SR_META.value, EvidenceType.CO2.value)
+        or (kind == EvidenceType.CO1.value and rec["grain"] != GRAIN_AGGREGATE))
+
+
+def harm_edges(conn, parameter_id, lens, harm_refs):
+    """The recorded findings of worse results in this cell (OD-58): (figure found worse, the finding's source)."""
+    if not harm_refs or not _table_exists(conn, "extraction_relations") \
+            or not _has_column(conn, "source_value_extractions", "harm_finding"):
+        return set()
+    skim, skim_params = _publishable_clause(conn, "h")
+    lens_sql, lens_vals = _lens_clause(conn, lens, "h")
+    use_sql, use_vals = _usable_clause(unusable_figures(conn, parameter_id), "h")
+    return {(t, ref) for t, ref in conn.execute(
+        "SELECT r.to_extraction_id, h.ref_id FROM extraction_relations r JOIN source_value_extractions h "
+        "ON h.extraction_id = r.from_extraction_id WHERE r.relation = 'insufficient' AND r.to_extraction_id IS NOT NULL "
+        f"AND h.parameter_id = ? AND h.figure_role = 'finding' AND h.harm_finding = 1 {_live_figure(conn, 'h')} "
+        f"{skim} {lens_sql} {use_sql}", (parameter_id, *skim_params, *lens_vals, *use_vals)) if ref in harm_refs}
+
+
+
+def _compose_headline(conn, links, direction, scope="", harm=()):
     """The determination's value, selected MOST-ACCOMMODATINGLY (owner, 2026-07-21).
 
     Ratified rule, `governance/evidence-architecture.md`: a determination anchors on "the
@@ -1057,37 +1106,18 @@
                   f"claims: {len(unparsed)} state no parsable numeric bound ({_shown}) and "
                   f"contribute to the cell's STATE but not to this interval")
 
-    los = [b[0] for b, _u in bounds if b[0] is not None]
-    his = [b[1] for b, _u in bounds if b[1] is not None]
-    if direction == "higher_is_better":
-        # The widest minimum: the most demanding floor is the one that serves most people.
-        vmin = max(los) if los else None
-        vmax = max(his) if his else None
-    else:                                        # lower_is_better
-        # The gentlest maximum, the lowest ceiling.
-        vmin = min(los) if los else None
-        vmax = min(his) if his else None
-
-    # ── AN INCOHERENT INTERVAL IS A DEFECT, NOT A VALUE ───────────────────────────
-    # vmin > vmax cannot describe anything. It arises when a claim carries NO
-    # comparator: `dbcore.bound_on_scale`'s own docstring says the comparator IS the bound, and
-    # a bare number is read as a POINT, so a ceiling stored without `<=` contributes
-    # a floor as well. Before the 2026-09-17 ruling this was unreachable on parameter
-    # 3 by luck -- the offending row was written as a ratio and the engine could not
-    # read ratios, so it never reached the selection at all. Reading it exposed the
-    # row. Refusing here rather than emitting means a missing comparator surfaces as
-    # a named defect instead of a nonsense interval on a published determination.
-    if vmin is not None and vmax is not None and vmin > vmax:
-        _pointy = sorted({repr(u) for b, u in bounds
-                          if b[0] is not None and b[0] == b[1]})
-        return None, None, unit, (
-            "INCOHERENT INTERVAL: the most-accommodating selection gives a minimum "
-            "above its maximum, which describes nothing. The usual cause is a "
-            "governing claim stored with NO comparator, which is read as a point "
-            "value and so contributes a floor as well as a ceiling"
-            + (" — point-valued claims are in %s" % ", ".join(_pointy) if _pointy else "")
-            + ". Fix the comparator on the extraction (`db.py amend-extraction "
-              "--field comparator`), do not widen the interval here"), None, []
+    _ref = {l["extraction_id"]: l["ref_id"] for l in gov}
+    hib = direction == "higher_is_better"
+    best, other, stating, set_aside, crossing = pick(
+        [(i, _ref[i], b[0], b[1]) for i, (b, _u) in zip(bound_ids, bounds)], hib, harm)
+    vmin, vmax = (best, other) if hib else (other, best)
+    for ids_, words in ((set_aside, "more accommodating figure(s) set aside, because a recorded finding of worse results "
+                                    "stands against them (owner 2026-11-14); they are listed with the finding"),
+                        (crossing, "figure(s) set a limit on the other side that the shown value passes; no finding of "
+                                   "worse results is recorded, so the shown value stands and both are listed")):
+        if ids_:
+            caveat = "; ".join(filter(None, [caveat, f"{len(ids_)} {words} "
+                                                     f"({', '.join(sorted({_ref[i] for i in ids_}))})"]))
 
     # ── PRESENT BOTH ──────────────────────────────────────────────────────────────
     # Every notation the governing set states, carrying the SELECTED bound. A notation
@@ -1103,8 +1133,7 @@
         # ends. A floor and a ceiling that merely coincide are two claims: the minimum is still never shown below its
         # source and the maximum never above (OD-22: "a minimum never shows below the source, a maximum never above
         # it"), the rule is dbcore.SHOWN_STEPS.
-        _point = vmin is not None and any(b[0] == vmin and b[1] == vmin for b, _u in bounds)
-        _lo_kind, _hi_kind = (None, None) if _point else ("min", "max")
+        _lo_kind, _hi_kind = "min", "max"
 
         def _num(text):
             try:
@@ -1145,8 +1174,6 @@
                 "the headline is in %s, the canonical unit of its kind, converted from the stated %s"
                 % (unit, ", ".join(sorted(repr(u) for u in stated_notations))))
 
-    stating = sorted(i for i, (b, _u) in zip(bound_ids, bounds)
-                     if (vmin is not None and b[0] == vmin) or (vmax is not None and b[1] == vmax))
     return (float(vmin) if vmin is not None else None,
             float(vmax) if vmax is not None else None,
             unit, caveat, notations, stating)
@@ -1765,6 +1792,11 @@
         state = "pending"
         gap_needed = True
 
+    if state != "pending":
+        governing = sorted(set(governing) | {r["ref_id"] for r in t3c + regulatory if _verified(r)})
+        supporting = [s for s in supporting if s not in governing]
+    has_unverified = any(not _verified(r) for r in live if r["ref_id"] in governing)
+    harm_refs = {r["ref_id"] for r in finding_anchors + anchoring(fb["t3c"]) if _proves_harm(r)}
     # THE PROVENANCE RECORD (migration 077). Graded AFTER the state is settled, because
     # `governing` means "its source survived the anchoring gates this determination
     # applied" -- which is not knowable until those gates have run. Every extraction for
@@ -1812,7 +1844,7 @@
     if _ours and (_lapsed_why := dbcore.judgment_bar(conn, parameter_id, _direction)):
         _direction_lapsed, _direction, _ours = _direction, None, False
     value_min, value_max, value_unit, value_note, value_notations, stating_ids = \
-        compose_value(conn, links, _direction)
+        compose_value(conn, links, _direction, harm_edges(conn, parameter_id, lens, harm_refs))
     # NO DIRECTION, NO ANSWER (owner 2026-12-14, OD-144; run-pipeline section 6). When the only thing that stops a value
     # being shown is that nobody has recorded which way is better for a disabled person, the cell is `pending`, with
     # no marker, and its gap names `db.py set-parameter-direction`: a ● (or any circle) beside no number is a claim
@@ -1962,7 +1994,7 @@
             # source stating the value is verified and none is grey or thin, the marks are all circles and the value
             # takes the strongest. With an unverified, grey or thin source among them the cell is still refused below.
             circles = all(m is not None and m is not EvidenceMarker.WARNING for m in marks.values())
-            if len(basis) > 1 and not circles and any(
+            if unverified and len(basis) > 1 and any(
                     len({m or alt(g) for g, m in marks.items()}) > 1
                     for alt in (lambda g: EvidenceMarker.WARNING, lambda g: confirmed[g])):
                 blocked.append(
@@ -1975,7 +2007,8 @@
                 raise OpenQuestion(
                     f"parameter {parameter_id} ({lens_key(lens)}): the cell is refused, naming every "
                     f"question that blocks it. " + " ".join(blocked) + " Nothing written.", links)
-            mark = max(marks.values(), key=lambda m: m.ordinal) if circles else next(iter(marks.values()))
+            _c = [m for m in marks.values() if m is not EvidenceMarker.WARNING]
+            mark = max(_c, key=lambda m: m.ordinal) if _c else EvidenceMarker.WARNING
         else:
             basis = [g for g in governing if _verified(by_ref[g])]
             mark = floor_mean([confirmed[g] for g in basis] or [EvidenceMarker.WEAK])
@@ -2001,6 +2034,34 @@
                     of(l["extraction_id"]) == "rule" for l in links if l["role"] == "governing"):
                 regulatory_stratum_only = 1
                 tier_basis += "(regulatory_stratum_only)"
+        if _direction in ("higher_is_better", "lower_is_better"):
+            _hib = _direction == "higher_is_better"
+            _branch = set(conditioned_governing(conn, links))
+            _shown = 0 if mark is EvidenceMarker.WARNING else mark.ordinal
+            _strong = {}
+            for l in links:
+                e = l["extraction_id"]
+                if l["role"] != "governing" or e in _branch or e in stating_ids or e in thin:
+                    continue
+                m = own(by_ref[l["ref_id"]], row_band[e])
+                if m is not None and m is not EvidenceMarker.WARNING and m.ordinal > _shown:
+                    _strong[e] = m
+            _at = {}
+            for e, v, u, c, t in conn.execute(
+                    "SELECT extraction_id, claimed_value, claimed_unit, comparator, claim_type FROM source_value_extractions "
+                    "WHERE extraction_id IN (%s)" % ",".join("?" * len(_strong)), list(_strong)) if _strong else ():
+                bnd = bound_on_scale(conn, v, u, c, t)
+                if bnd and bnd[0 if _hib else 1] is not None and unit_kind(conn, u) == unit_kind(conn, value_unit):
+                    _at[e] = bnd[0 if _hib else 1]
+            if _at:
+                _top = max(_strong[e].ordinal for e in _at)
+                _best = (max if _hib else min)(v for e, v in _at.items() if _strong[e].ordinal == _top)
+                _who = sorted({l["ref_id"] for l in links if _at.get(l["extraction_id"]) == _best
+                               and _strong[l["extraction_id"]].ordinal == _top})
+                _glyph = next(m.value for m in _strong.values() if m.ordinal == _top)
+                said.append(f"the shown figure is the most accommodating one held, not the best-graded: the most "
+                            f"accommodating figure graded {_glyph} is {'at least' if _hib else 'at most'} "
+                            f"{float(_best):g} {value_unit} ({', '.join(_who)})")
         if any(of(e) == "unsettled" for e in stating_ids):
             said.append("a figure stating this value names another work whose kind is not yet settled")
         if _ours:
```

## Appendix B. The measuring scripts (read-only)

Both take the folder that holds the `assess_cell.py` to measure (`scripts/assess` once the change is made) and are run
from the repository root: `python3 - scripts/assess <<'PY' ... PY`.

**Every live answer, stored against recomputed (Part 5 A):**

```python
import sqlite3, sys
sys.path[:0] = [".", "scripts", sys.argv[1]]          # argv[1]: the folder holding the assess_cell.py to measure
import assess_cell as ac
con = sqlite3.connect("file:data/guidebook.db?mode=ro", uri=True)
show = ("state", "marker", "value_min", "value_max", "value_unit")
changed = examined = 0
for sid, pid, i, c, n, *stored in con.execute(
        f"SELECT specification_id, parameter_id, identity_code, icf_code, needs_code, {', '.join(show)} "
        "FROM specifications WHERE retired_at IS NULL ORDER BY parameter_id, specification_id").fetchall():
    try:
        d = ac.determine(con, pid, {"identity_code": i, "icf_code": c, "needs_code": n}, "", "measure")
        now = [d[k] for k in show]
    except ac.Refusal as exc:
        now = ["REFUSED", str(exc)[:120]]
    examined += 1
    changed += now != stored
    print(sid, pid, i or c or n, stored, "->", now, "" if now == stored else "CHANGED")
print(f"EXAMINED: {examined} live answer(s); changed: {changed}")
```

**Statements of worse results and what they set aside (Part 5 D, command H):**

```python
import sqlite3, sys
sys.path[:0] = [".", "scripts", sys.argv[1]]          # argv[1]: the folder holding the assess_cell.py to measure
import assess_cell as ac
con = sqlite3.connect("file:data/guidebook.db?mode=ro", uri=True)
edges = con.execute(
    "SELECT r.from_extraction_id, h.parameter_id, e.evidence_type, e.tier FROM extraction_relations r "
    "JOIN source_value_extractions h ON h.extraction_id = r.from_extraction_id "
    "JOIN evidence_sources e ON e.ref_id = h.ref_id "
    "WHERE r.relation = 'insufficient' AND r.to_extraction_id IS NOT NULL AND h.harm_finding = 1").fetchall()
kinds = {}
for _f, _p, kind, tier in edges:
    kinds[(kind, tier)] = kinds.get((kind, tier), 0) + 1
print("statements of worse results that point at a held figure, by kind of source and tier:", kinds)
cells = {(p, col, code) for f, p, _k, _t in edges for row in con.execute(
    "SELECT identity_code, icf_code, needs_code FROM extraction_lens_links WHERE extraction_id = ? AND retired_at IS NULL",
    (f,)) for col, code in zip(("identity_code", "icf_code", "needs_code"), row) if code}
hits = 0
for p, col, code in sorted(cells):
    lens = dict.fromkeys(("identity_code", "icf_code", "needs_code")) | {col: code}
    try:
        note = ac.determine(con, p, lens, "", "measure")["value_note"] or ""
    except ac.Refusal:
        continue
    if "set aside" in note:
        hits += 1
        print("SET ASIDE:", p, code, note[-300:])
print(f"EXAMINED: {len(edges)} statement(s) over {len(cells)} cell(s); cells where a figure is set aside: {hits}")
```

---

## Outcome (coordinating session, 2026-12-26): withdrawn, not shipped

Part 3 was built (`value-choice-withdrawn.patch` beside this file) and an Opus critic attacked it on the real rows.
It must not ship. Taking the most accommodating figure over every verified figure makes a special case the general
answer wherever the setting is not recorded as a condition, which is nearly everywhere:

| Cell | What the built rule shows | What the figure really is |
|---|---|---|
| Stair tread depth (70), mobility, walking, balance | at least 750 mm, no maximum | extraction 4264, one riser and tread pair for street stairs; six upper limits discarded |
| Sign letter height (15) | at least 300 mm, full circle | 1255, the last line of a reading-distance table (9 m); the same table asks 25 mm at 0.76 m |
| Protruding objects (78) | at most 40 mm, full circle | 1413, the lower bar of a barrier closing a stair during repairs |
| Ramp rise (12) | 40 mm and 75 mm | 3040, the height of a traffic refuge island; 2392, a US concession for steeper ramps in existing buildings |
| Ramp run (13) | at most 1.9 m | 2751, one short ramp in place of a step |
| Door width (9) | at least 1200 mm | 3186, 3288, 3300, sports wheelchairs in sports buildings |
| Threshold height (24) | at most 4 mm | 492, the upright edge at the foot of a bevel on a 20 mm threshold |

Also found: 25 cells fall to `pending` (the plan said state was unchanged); the sentence "No finding of worse results
is recorded" prints where harm findings exist; a finder that restates a rule voids its own harm finding.

The owner's ruling stands ("if no, code wins"). So does "within whatever context" (2026-11-14) and "it's not so much a
strict computation as a contextual adjudication" (2026-12-14). The reading taken from the three together: a more
accommodating figure may take the headline only once a session has judged, and recorded with a reason, that it is
about the same thing as the answer it replaces. Until then the current value stands and the figure is named beside it.

---

## Part 7. Second version: a figure takes the answer only once judged

Written 2026-12-26 on the reading recorded in the Outcome section above. Parts 1 to 6 and Appendix A are the withdrawn
first version and are kept only as the record of it. Where they disagree with this part, this part is the plan.
Every figure below was produced by the commands in 7.9 on the database at schema 181 (`PRAGMA user_version`); re-run
them, do not trust the figures.

### 7.1 The rule, in plain words

1. **Today's value stands.** The answer is worked out exactly as it is now: from the strongest sources that state a
   value, the most accommodating of their figures. Nothing in how a cell's state is reached changes, so no cell can
   fall to `pending` because of this plan.
2. **A more accommodating figure from another source is held beside the answer.** The answer's note names it: how
   many such figures are held, from which sources, and the furthest one, each as "held, not yet judged to be about the
   same thing".
3. **A held figure takes the answer only through a recorded judgment.** A session points the held figure at the
   figure that states today's answer, quotes the passage of the held figure's own source that shows what it covers,
   and writes the reason the two are about the same thing (the same element, in the same setting, for the same
   people). Then, and only then, the held figure is the answer, carrying its own mark.
4. **A figure added later is never taken up by default.** It has no judgment row, so it is held and named. A judgment
   does not outlive the answer it was made against either: if a different figure comes to state the answer, the old
   judgment points at a figure that no longer states it and does nothing.
5. **"If no, code wins" keeps its exception.** A judged figure is not shown where a finding of difficulty from
   research or a clinical guideline (OD-58, OD-93) is recorded against that same figure. Today's value stands and the
   note says why.
6. **No model types a value.** The session supplies two extraction ids, a quote the writer checks against the
   retrieved source, and a reason. The value, its unit, its mark and the note are computed.

What is given up from the first version: promotion by default, the widened set of sources, the harm test that compared
a finder's own proposals, the deletion of the refusal for figures that cannot be met together, and the sentence "No
finding of worse results is recorded".

### 7.2 Where the judgment is recorded: one schema change, stated plainly

**It needs a schema change.** The smallest one found is one new word and one new column on a table that already holds
figure-to-figure edges, `extraction_relations`:

- `relation` gains the value `same_case_as`. None of the eight existing words can carry it honestly: each records what
  the SOURCE says about another figure (`exceeds` is "the source asserts the referent's value is more than needed"),
  and this is the project's own judgment.
- a new column `judged_reason TEXT`, required on a `same_case_as` edge and refused on every other. `notes` was not
  used because a reason that the engine's behaviour depends on is a fact of its own kind and gets its own cell
  (`CLAUDE.md` §4, schema shape); `--cross-source` was not used because its reason is checked and then not stored
  (`grep -n cross_source_reason scripts/db.py`: it is never put in the INSERT).
- the edge must point at a row (`same_case_as` joins the CHECK that already lists `condition_on` and `derived_from`),
  and its `stated` is `inferred`, the existing word for "this project supplied the referent".

Migration `scripts/migrations/182_same_case_judgment.sql`, built as migration 133 was (SQLite cannot change a CHECK in
place: create, copy, drop, rename; the two indexes and `v_derived_figure_check` are recreated). The changed lines:

```sql
  relation  TEXT NOT NULL CHECK (relation IN ('tested_at', ..., 'derived_from',
                        'same_case_as')),
  ...
  notes               TEXT,
  judged_reason       TEXT,
  ...
  CHECK ((relation = 'same_case_as' AND judged_reason IS NOT NULL AND length(trim(judged_reason)) > 0
          AND stated = 'inferred')
         OR (relation <> 'same_case_as' AND judged_reason IS NULL)),
  CHECK (relation NOT IN ('condition_on', 'derived_from', 'same_case_as') OR to_extraction_id IS NOT NULL),
  ...
PRAGMA user_version = 182;
```

Appendix E is the generator that writes the whole file from the live table's own DDL, so the long commented DDL is not
retyped. Proven: applied to a copy, every existing row is byte-equal apart from the new NULL column, `foreign_key_check`
and `integrity_check` are clean, a full `migrate_db.py --rebuild` with the file in place ends at version 182 with the
same row count in every table as the live database, and the five wrong shapes (no reason, blank reason, `stated`
other than `inferred`, a reason on another relation, a label in place of a row) are refused by the CHECKs.

Why not something else:

| Considered | Why not |
|---|---|
| No schema change, reuse `exceeds` or `confirms` | Changes what an existing word means; `exceeds` edges already exist as source claims (`select relation, count(*) from extraction_relations group by 1`) |
| A reason in `notes` | A convention in a free-text cell; the engine would act on an edge whose reason nobody is made to give |
| A column on `source_value_extractions` ("general case") | A figure is not general in itself; it is the same case as one answer and a special case beside another. The judgment is a pair |
| A new table | Same columns as an edge, and a second writer, capture path and test surface |
| `determination_gates` or `specification_extraction_links` | The first holds questions about a cell, the second is written by the engine at determination; neither is a session's judgment about two figures |

**The writer** is the existing verb, with one new flag:

```
db.py relate-extraction --from <held figure> --relation same_case_as --to-extraction <figure stating the answer>
      --quote "<the held figure's source, verbatim>" --judged-reason "<why they are about the same thing>" --session <id>
```

It refuses, each proven on the prototype (7.9, "writer"): no reason; a reason on any other relation; `--stated` other
than `inferred`; a label in place of a row; two figures of different parameters or that are not both value claims; a
quote that is not byte-for-byte in the held figure's retrieved source (the existing check); a duplicate; and an edge to
a figure that states a LIVE answer ("Retire the specification first, add the edge, re-determine", the same sequence
`condition_on` already requires, so an answer never changes without being decided again).

What reads it: `assess_cell.judged_same_case`, and nothing else. What wrong thing reaches the guidebook without it:
either the special cases of the Outcome table as general answers (promotion by default), or 900 mm for ever beside a
rule that asks more (no promotion at all).

### 7.3 The engine change (`scripts/assess/assess_cell.py`; Appendix C is the whole diff)

`grep -c '^+[^+]' engine.udiff` and `grep -c '^-[^-]'` on Appendix C give the size; `_compose_headline`, the state
chain and `sha()` are not touched.

| # | Change | Why |
|---|---|---|
| E1 | `gather_extraction_links` marks a link `held` when it is a value figure whose source is not in the set that fixes the state | One home for "held"; read by E2 and E4 |
| E2 | New `judged_same_case(conn, links, stating, eligible_refs)`: the `same_case_as` edges from a held, unconditioned figure of a verified, non-grey, not-disqualified source to a figure that states the answer (or to a figure already judged, so a chain works) | The default is the empty result: no row, no promotion |
| E3 | New `harm_found_at` and `_proves_harm`: the figures an `insufficient` edge of a harm finding points at, from a source of the kinds OD-58 and OD-93 name | Rule 5 of 7.1. No comparison with the finder's own figures, so a finder that restates a rule cannot void its own finding |
| E4 | In `determine`, after the value is composed as today: the judged figures are tried in the headline with the figures they replace taken out (`compose_value` gains `replaced=()`); the answer becomes the judged figure's OWN statement (composed from the judged figures alone) only if that figure is then the most accommodating; otherwise today's value stands and the note says the judged figure is not shown and why | The answer it replaces is replaced, so an exact "= 900" is not left as a ceiling over "at least 1160". The judged figure brings only its own other bound, so no interval is joined from two objects. If the result cannot be met together with a limit another figure still sets, nothing changes |
| E5 | New `_beside_note`: the three sentences of 7.4 | The reader is told what is held and what was judged |
| E6 | OD-92 completed: where every source stating the value is verified, the mark is the strongest circle among them and a thin (⚠) source beside them no longer refuses the cell; ⚠ alone stays ⚠ | Sound and separable (critic). Needed once a judged thin figure states a value beside another. No cell is refused for this today (`grep -c REFUSED` over the sweep: 0), so it changes nothing on today's rows |
| E7 | `RULE_VERSION = "pilot-12"` | The note and the rule changed |

Not carried over from the first version: the widening of `governing` (the cause of the 25 cells falling to `pending`
and of the blocking C10 failure), the change to `has_unverified_sources` (not needed: only verified sources can be
judged in), the pure `pick` and the deletion of the INCOHERENT refusal. The R1 fix is already on `main` (`git log
--oneline -1 -- scripts/audit/research_batch_dod.py`).

Mark, state and stamps of a judged answer, as the prototype writes them: the state is unchanged; the mark is the
judged figure's own (⚠ for a thin figure, ○ for a T5 or T6 rule, ◐ for T4); `tier_basis` still names what fixed the
state; the judged figure's link is `governing` and its source joins `governing_refs`, so the derivation sha moves when
a judgment starts or stops applying and nothing new has to be hashed.

### 7.4 The note sentences (the whole wording; nothing else is printed)

- Held, not judged: "*N* figure(s) from *M* source(s) are more accommodating than this answer and are held beside it,
  not yet judged to be about the same thing (REF-…, REF-…); the furthest is *value unit* (extraction *n*)". The value
  is printed bare, never as "at least" or "at most", because an exact figure is not a floor.
- Judged and shown: "the figure shown (extraction *f*) was judged by a session to be about the same thing as the answer
  it replaces (extraction *g*); the judgment and its reason are recorded".
- Judged and not shown: "a figure judged to be about the same thing is not shown, because a finding of difficulty is
  recorded against it (extraction *f*)", or "… is not shown (extraction *f*): with it the figures held do not give one
  answer".

No sentence says that no harm finding exists. Counts in a note are computed by the engine on each run.

### 7.5 The faults found, and what becomes of each

| Fault found in the first version | In this version |
|---|---|
| Special cases became general answers (Outcome table) | None is promoted: each needs a judgment row and none exists. Each is named as held where it is more accommodating than the answer (7.6 lists them against their source words) |
| 25 cells fell to `pending` | The state chain is untouched; over every cell the state is the same before and after (7.6) |
| Exact figures read as floors | A held exact figure is named with its bare value. A judged exact figure is shown as the point it states. An exact answer that is replaced leaves the headline, so it is not a ceiling over its replacement. The existing refusal for figures that cannot be met together (sign letter height, protruding objects) is kept as it is |
| Intervals joined from unrelated objects | A judged answer is composed from the judged figures alone. On today's rows no shown interval has its two ends from different figures (checked once, by composing every cell with the other bound taken only from the figures that state the first: no cell changed; that variant is not in the appendices); two existing tests (`T030-09b`, `T030-16`) assert that a floor and a ceiling from two figures do compose, so the baseline is left alone |
| "No finding of worse results is recorded" printed beside harm findings | The sentence is gone |
| A finder restating a rule voided its own harm finding | The harm test reads only the edge at the judged figure |

### 7.6 The effect, proven on the prototype and read against the rows

Prototype: Appendix C applied to a copy of the engine, Appendix D to a copy of `db.py`, migration 182 on a copy of the
database. Sweep: every (parameter, one lens code) cell that holds a live figure, the critic's universe
(`python3 sweep.py <engine dir> <db> out.json`, then `cmp.py`; Appendix F).

**With no judgment recorded (what merges):**

- All cells: state, mark, least value, most value and unit are identical before and after in every cell
  (`cmp.py old.json new0.json` prints the cell count and `same` for all of them). Zero cells change state.
- The 13 live answers: all identical in state, mark and value. Six gain the held sentence when re-determined: door
  width for wheelchair users (MOB, A-REACH, d465) and ramp gradient (MOB, A-EFFORT, d465). The other seven have no
  held figure more accommodating than their answer.
- The note gains the held sentence in the cells below (`held.py`). Read against the source rows:

| Parameter | Cells | Answer shown | Furthest held figure, and what its source says |
|---|---|---|---|
| ramp gradient (3) | MOB, A-EFFORT, d465 | at most 5 % | 4800, REF-01072: "Anbefalet længdehældning 40‰ / 1:25", a recommended gradient beside a maximum of 1:20 |
| ramp gradient (3) | d450 | at most 6 % | 5079, REF-01070: "where space allows, a gradient of 1:20 should be achieved" |
| operating force (6) | d445; A-REACH; A-EFFORT | at most 22.2 N; 22.2 N; 50 N | 467 and 489, REF-01120: 5 N for switches and buttons; six rules at 22 N (22.2 N is 5 lbf); 153, REF-00139: 20 N for a swing door at 30 degrees |
| door width (9) | MOB, A-REACH, d465 | 900 mm | 3186, 3288, 3300, REF-01031: doors for users of competition wheelchairs in sports facilities. 6008 (1160 mm, "buildings intended for many people") is among the 14 held |
| ramp run length (12) | MOB, A-EFFORT, d465; A-REACH | at most 10 m | 2751, REF-01178: "maximum length of 1900 mm", one short ramp; 6204, REF-01234: a level area every 9 m |
| rise (13) | MOB, d465; A-EFFORT | at most 1000 mm | 3040, REF-01028: a platform up to 4 cm above the carriageway; 2392, REF-00987: 75 mm for a ramp steeper than 1:10 |
| threshold height (24) | MOB, A-REACH, d465, d450, A-STABLE | at most 15 mm | 492, REF-01120: "Schräge an einer Tür- oder Torschwelle … ≤ 4", a figure's dimension on a bevel |
| handle-side door clearance (30) | MOB, A-REACH, d465, d445 | at least 457 mm | 2603, REF-01176: "Bild 5: 1,2 och 1,3; 1,0 och 1,5; 0,7 och 1,7", one of three pairs in a drawing |
| path slope (66) | MOB, d465, A-REACH; d450 | at most 5 %; 3 % | 1983, 2005, 2074, REF-00992: 1:60, the gradient of a level landing or floor; 4273, REF-01032: 2 % at a crossing's central refuge |
| stair tread depth (70) | MOB, d450, A-STABLE | 300 to 450 mm | 4264, REF-01032: 0.75 m, one line of a riser and tread table |
| lift car dimensions (94) | MOB, A-REACH, d465 | at least 1400 mm | 5947, 5955, REF-01233: 2.1 m, the car of a building of three storeys or more |
| changes in level (112) | d450, A-STABLE | at most 5 mm | 2841, REF-01028: no projections above 4 mm in paving |

  These are the first version's wrong answers, and some new ones, now in the place the reading gives them: named,
  held, and waiting for a session to say which is the same case. Several plainly are not (the sports door, the
  bevel, the table line, the landing gradient); the remedy for those is the existing `condition_on` edge, after which
  a figure is a branch and is neither held nor named.

**With judgments recorded (simulated; no judgment was made, and none is proposed here):**

| Simulated judgment | Result, as computed |
|---|---|
| 6008 (at least 1160 mm) judged the same case as 7509 (= 900 mm) | Door width MOB, A-REACH, d465: at least 1160 mm, ⚠ (6008 is thin), state `stated` as before; note names the judgment and still holds the three sports figures. Door d450 (answer stated by 988) and the three sight cells: unchanged |
| the same, swept over every cell | Exactly those three cells change; with the ramp judgment below, exactly six. No other cell moves |
| 4800 (at most 4 %) judged the same case as 94 | Ramp MOB, A-EFFORT, d465: at most 4 %, ⚠, still `provisional`. A-REACH unchanged (4800 does not reach that lens) |
| 3186 (sports, 1200 mm) judged | It is shown, ○. The engine cannot know the judgment is wrong; the reason and the quote are on the row for whoever vets it |
| 6008 pointed at 216, which does not state the answer | Nothing changes |
| 6008 judged, then given a `condition_on` edge | Nothing changes; it is a branch |
| 6008 judged, and a clinical finding of difficulty pointed at 6008 | 900 mm stands; the note says a judged figure is not shown because a finding is recorded against it |
| 6008 judged, while another figure in the answer's own set is altered to "at most 1000 mm" | Today's value stands; the note says the judged figure is not shown because the figures do not give one answer |
| 6008 judged, its source set to UNVERIFIED | Nothing changes; it is no longer among the held figures |
| 6699 (at least 350 mm) judged against the tread answer 5429 (300 to 450 mm) | At least 350 mm with no upper limit: the replaced range's 450 is not joined to it. The note names 5429 as the answer replaced |

End to end on a copy (writer, then engine, then the blocking checks): the three door specifications retired, the edge
written through `relate-extraction`, the three cells re-determined (1160 mm, ⚠, `pilot-12`,
`has_unverified_sources` 0); then `validate_verification_consistency.py` OK, `validate_evidence_state.py` PASS,
`derivation_handshake_integrity.py` CLEAN, `test_db_integrity.py` all checks passed, and `emit_batch_sql.py` captures
the edge with its `judged_reason`. `test_assess_cell_pilot.py` against the prototype differs from `main` in one
assertion, the designed one (`THIN: … which is OD-92's refusal`); its other two failures are on `main` already
(section 3.5).

### 7.7 Work order

**Tooling pull request (rule 10), in this order.** For a Sonnet coder; the diffs in the appendices are the prototype's
and were run, but apply them by symbol, not by line number.

1. `scripts/migrations/182_same_case_judgment.sql` (7.2; Appendix E writes it). Then
   `python3 scripts/migrate_db.py --rebuild /tmp/rebuilt.db` and the canonical database through `migrate_db.py`.
2. `scripts/db.py` (Appendix D): the `--judged-reason` flag and the refusals in `_write_relation_edge`.
3. `scripts/assess/assess_cell.py` (Appendix C): E1 to E7.
4. Tests, added to `scripts/tests/test_assess_cell_pilot.py` beside the existing fixtures, each able to go red:

| Test | Fixture | Expected |
|---|---|---|
| J1 | anchor figure "= 900", a verified T5 figure ">= 1160", no edge | 900 to 900; note has "held beside it"; the T5 link is `excluded` |
| J2 | J1 plus a `same_case_as` edge | at least 1160, no upper bound; the T5 source's own mark; state unchanged; note names both extraction ids |
| J3 | J2 plus a second, larger T5 figure with no edge | still 1160; the larger figure is in the held sentence |
| J4 | J2 with the edge pointed at a governing figure that does not state the answer | as J1 |
| J5 | J2 with a `condition_on` edge from the judged figure | as J1, and the figure is not in the held sentence |
| J6 | J2 with the judged figure's source UNVERIFIED; again with it grey | as J1 |
| J7 | J2 plus an `insufficient` edge at the judged figure from a `harm_finding` row of a clinical source | 900 stands; note has "a finding of difficulty is recorded against it" |
| J8 | J7 with the finding's source an evidence-based standard | 1160 shown (OD-94 is open; such a source does not hold a figure back yet) |
| J9 | J2 plus a second anchor figure "<= 1000" | today's value stands; note has "do not give one answer" |
| J10 | anchor "300 to 450", judged ">= 350" | at least 350, upper bound NULL |
| J11 | a cell that is `pending`, with an edge | `pending`, no value |
| J12 | the sha of J1 and of J2 differ; J2 run twice is byte-identical | staleness is detectable |
| J13 | OD-92: two verified sources state the value, one thin | no refusal; the mark is the other's circle. Replaces the `THIN` assertion |
| W1 to W8 | `relate-extraction`: the eight refusals of 7.2 and one accepted edge | each refusal's sentence; one row with `judged_reason` set |
| M1 | migration 182 on a copy | row-for-row copy; the five wrong shapes refused by CHECK |

5. The three test-file mends of section 3.5 (they fail on `main` today and are independent of this rule).
6. Prose callers (rule 4; `grep -rn "most accommodating\|if no, code wins" governance/ skills/ .claude/skills/`):
   `governance/tier-system.md` and `governance/owner-rulings-guide.md` T4 gain the rule of 7.1 in two sentences each;
   the judgment step of `.claude/skills/run-pipeline/SKILL.md` gains "for each figure the answer's note names as held,
   either judge it the same case (`relate-extraction --relation same_case_as`, with the quote and the reason), or
   record the condition that makes it a special case (`--relation condition_on`), or leave it held"; and
   `governance/glossary.md` gains `held figure` and `same case`. `CLAUDE.md` §6's sentence "No column holds such a
   choice yet" becomes untrue and is corrected to name `extraction_relations.judged_reason`.
7. Gate once: `scripts/preflight.sh`, then `python3 scripts/run_checks.py --selftest` (a CHECK vocabulary changed).

**Research pull request, after the tooling one is on `main`.** Retire and re-determine the 13 live answers under
`pilot-12`: values and marks do not move, six notes gain the held sentence, and specifications 18 and 20 get the
`has_unverified_sources` the engine computes, which clears the handshake failure that is on `main` now. Then the
judgments themselves, by an Opus-class session or above (`CLAUDE.md` §6), door width and ramp gradient first because
they are published: for each held figure, read its source passage and decide same case, special case
(`condition_on`), or leave held. Gate 7 (the open question on what the 900 mm drawing measures) is part of the door
judgment.

### 7.8 For the owner, and what only the owner can decide

Nothing new needs an answer before this is built; no new OD number is opened.

- **For vetting, not for answer:** the reading itself. Until a session has judged a more accommodating figure, the
  page shows today's value and a sentence naming the figure as held. If the owner wants the more accommodating
  figure shown at once with a warning, that is the first version, and the Outcome table is what it shows.
- **OD-94 is still open** and now has one concrete consequence: until it is answered, a finding from a Co-1 statement
  that is not a research publication, from a grey report, or from an evidence-based standard does not hold a judged
  figure back; only research publications and clinical guidelines do. Of the harm findings that point at a recorded
  figure today, most come from evidence-based standards
  (`select e.evidence_type, count(*) from extraction_relations r join source_value_extractions h on h.extraction_id = r.from_extraction_id join evidence_sources e using (ref_id) where r.relation = 'insufficient' and r.to_extraction_id is not null group by 1`).
- **Grey and unverified sources** cannot be judged into an answer here. "Whatever its tier" is honoured for T3 to T6;
  a grey figure stays out because grey evidence leaves a cell `pending` everywhere else in the engine, and an
  unverified one because a blocking check refuses a published answer resting on an unretrieved source. If the owner
  reads "whatever its tier" as including grey, that is a change to `judged_same_case`'s one eligibility line.

### 7.9 Limits, and what was not verified

- **No judgment was made.** Every promoted result above is a simulation with the reason text "SIMULATED". Whether
  6008 or 4800 is the same case as today's answer is the judging session's; 6008's own sentence limits it to
  "buildings intended for many people", which a session may well read as a condition.
- **The engine cannot tell a good judgment from a bad one.** A session that judges the sports-wheelchair door the same
  case gets 1200 mm shown. The safeguards are the verbatim quote, the stored reason, the session stamp, the sentence in
  the note, and the owner's vetting of the page. No check reads the reason for sense.
- **No verb withdraws a judgment** (`grep -n "DELETE FROM extraction_relations" scripts/db.py` finds none, and the
  table has no retirement columns). A wrong one is undone by adding the `condition_on` edge that makes the figure a
  branch, where a condition figure exists, or by a logged spot repair (rule 3 as amended 2026-12-07). A verb is not
  proposed until a second wrong judgment shows the need (§8).
- **The harm hold-back is proven on a simulated edge only.** No recorded finding points at a figure more accommodating
  than a shown answer today, so no real row exercises it. It also holds a figure back when the finding says the figure
  is too little, not too much; then today's lesser value stands, which is cautious and not ideal, and the note says
  which figure is held back so the session can judge the finder's own figure instead.
- **A judgment applies in every cell where both figures reach the lens and the pointed-at figure states the answer.**
  It was not asked per lens. If the same pair is the same case for one group and not another, this cannot say so; no
  such pair was found, and none was looked for beyond the simulated ones.
- **The held sentence appears only where the answer rests on graded sources and a rule or T3 figure asks more.** In a
  cell whose answer already comes from rules alone, every rule figure is in the answer's own set and the most
  accommodating is shown, as today; the special cases of the Outcome table can be the answer there today, and this
  plan does not change those cells. That is the existing behaviour (OD-96), not examined here.
- **The Opus floor for who may judge is not enforced** by the writer; it is `CLAUDE.md` §6's rule and the reviewing
  session's to hold.
- **Not run:** `scripts/preflight.sh`, `run_checks.py --selftest`, `test_scan_contract.py` and
  `test_run_pipeline_refusals.py` against this version (the last makes dozens of database copies and the disk was
  near full). `joined_cells_census.py` was not run before and after the schema change. The prose edits of step 6 are
  described, not drafted. The Outcome table's labels for parameters 12 and 13 read the other way round from
  `base_parameters` (12 is ramp run length, 13 is rise); the extraction ids agree.
- **How the figures in 7.6 were produced** (all read-only against `data/guidebook.db`; the scratch copies are not
  kept): the prototype engine is the live file with Appendix C applied; `python3 sweep.py scripts/assess <db>
  old.json` and `python3 sweep.py <prototype dir> <db> new0.json`; `python3 cmp.py old.json new0.json`; `python3
  held.py`; `python3 mig.py 182_same_case_judgment.sql`, applied to a copy with `executescript`; `python3 scen.py` for
  the simulated judgments. Appendices C to F hold the diffs and the scripts.


## Appendix C. Second version: the prototype's diff of `scripts/assess/assess_cell.py`

```diff
--- scripts/…(live)
+++ prototype
@@ -130,7 +130,7 @@
     ConvergenceAssessment, EvidenceStateRecord, ProvisionalConfidenceFlag,
 )
 
-RULE_VERSION = "pilot-11"  # pilot-11 (owner 2026-12-26): a figure taken from a rule carries the rule's mark where that is
+RULE_VERSION = "pilot-12"  # pilot-11 (owner 2026-12-26): a figure taken from a rule carries the rule's mark where that is
 #   weaker than its source's, unless a study confirms it (OD-180, `rule_bands`); a direction that names no source is the
 #   project's own judgment and holds only while every figure sets the limit on its side (OD-187, `dbcore.limit_side`).
 #   A recorded conflict on the parameter bars the project's judgment (`dbcore.judgment_bar`), only a study's own row
@@ -672,7 +672,7 @@
     unusable = unusable_figures(conn, parameter_id)
     out = []
     for eid, ref, frole, ctype, method, repeats, superseded in rows:
-        left_out = None
+        left_out, held = None, False
         if eid not in in_lens:
             # BEFORE every other branch: a figure the cell's lens does not reach played no part in it.
             role, why = "excluded", (
@@ -701,6 +701,7 @@
                 f"figure_role={frole!r} supplies a value, but {ref} is not in the "
                 f"governing set: it was disqualified on tier, verification or "
                 f"supersession before the value was reached")
+            held = True
         elif frole is None:
             role, why = "excluded", (
                 "figure_role IS NULL -- ungraded, so nothing states whether this row "
@@ -723,7 +724,7 @@
                     why += f"; it only repeats a rule ({repeats}), so it supplies no direction"
         out.append({"extraction_id": eid, "ref_id": ref, "figure_role": frole,
                     "role": role, "exclusion_reason": why, "superseded": bool(superseded),
-                    "left_out": left_out, "in_lens": eid in in_lens})
+                    "left_out": left_out, "in_lens": eid in in_lens, "held": held})
     return out
 
 
@@ -910,7 +911,7 @@
         "SELECT from_extraction_id FROM extraction_relations WHERE relation = 'condition_on'")} & gov)
 
 
-def compose_value(conn, links, direction):
+def compose_value(conn, links, direction, replaced=()):
     """The determination's value from its HEADLINE claims; conditioned claims are branches (OR-2).
 
     A governing claim with an outgoing `condition_on` edge holds only under that condition
@@ -931,7 +932,7 @@
     OR-2 and does not reconcile the three."""
     conditioned = set(conditioned_governing(conn, links))
     headline = [l for l in links
-                if not (l["role"] == "governing" and l["extraction_id"] in conditioned)]
+                if not (l["role"] == "governing" and l["extraction_id"] in conditioned | set(replaced))]
     if conditioned and not any(l["role"] == "governing" for l in headline):
         return None, None, None, (f"piecewise only: all {len(conditioned)} governing claim(s) are "
                                   f"conditioned (condition_on); the branches are the answer"), None, []
@@ -943,6 +944,53 @@
     return vmin, vmax, unit, note, notations, stating
 
 
+def judged_same_case(conn, links, stating, eligible_refs):
+    """The figures a session has judged to be about the same thing as a figure that states this cell's answer, as
+    {judged figure: the figure it replaces}. The judgment is a `same_case_as` row of `extraction_relations`, written by
+    `db.py relate-extraction` with its reason. A figure with no such row is never returned, so one added later waits
+    for its own judgment; and a row pointing at a figure that no longer states the answer returns nothing, so a
+    judgment does not outlive the answer it was made against. A conditioned figure is a branch and is never judged
+    into the headline."""
+    if not stating or not _has_column(conn, "extraction_relations", "judged_reason"):
+        return {}
+    edges = conn.execute("SELECT from_extraction_id, to_extraction_id FROM extraction_relations "
+                         "WHERE relation = 'same_case_as'").fetchall()
+    conditioned = {r[0] for r in conn.execute(
+        "SELECT from_extraction_id FROM extraction_relations WHERE relation = 'condition_on'")}
+    waiting = {l["extraction_id"] for l in links if l["held"] and l["ref_id"] in eligible_refs} - conditioned
+    judged = {}
+    while True:
+        more = {f: t for f, t in edges if f in waiting and f not in judged and (t in stating or t in judged)}
+        if not more:
+            return judged
+        judged.update(more)
+
+
+def _proves_harm(rec):
+    """OD-58: "research publication or clinical guidelines". A Co-1 research publication counts (OD-93). Whether a
+    Co-1 statement that is not a research publication, a grey report or an evidence-based standard counts is OD-94,
+    the owner's and open: until it is answered they do not."""
+    kind = rec["evidence_type"]
+    return _verified(rec) and (
+        kind in (EvidenceType.CLINICAL.value, EvidenceType.SR_META.value, EvidenceType.CO2.value)
+        or (kind == EvidenceType.CO1.value and rec["grain"] != GRAIN_AGGREGATE))
+
+
+def harm_found_at(conn, parameter_id, lens, harm_refs):
+    """The figures a recorded finding of difficulty points at in this cell (OD-58), as extraction ids."""
+    if not harm_refs or not _table_exists(conn, "extraction_relations") \
+            or not _has_column(conn, "source_value_extractions", "harm_finding"):
+        return set()
+    skim, skim_params = _publishable_clause(conn, "h")
+    lens_sql, lens_vals = _lens_clause(conn, lens, "h")
+    use_sql, use_vals = _usable_clause(unusable_figures(conn, parameter_id), "h")
+    return {t for t, ref in conn.execute(
+        "SELECT r.to_extraction_id, h.ref_id FROM extraction_relations r JOIN source_value_extractions h "
+        "ON h.extraction_id = r.from_extraction_id WHERE r.relation = 'insufficient' AND r.to_extraction_id IS NOT NULL "
+        f"AND h.parameter_id = ? AND h.figure_role = 'finding' AND h.harm_finding = 1 {_live_figure(conn, 'h')} "
+        f"{skim} {lens_sql} {use_sql}", (parameter_id, *skim_params, *lens_vals, *use_vals)) if ref in harm_refs}
+
+
 def _compose_headline(conn, links, direction, scope=""):
     """The determination's value, selected MOST-ACCOMMODATINGLY (owner, 2026-07-21).
 
@@ -1464,6 +1512,52 @@
             set(confirmers))
 
 
+def _beside_note(conn, links, by_ref, direction, value_min, value_max, unit, stating, promoted, held_back, not_shown):
+    """What stands beside the answer: the figures held that ask for more and that no session has yet judged to be
+    about the same thing; a judged figure that a finding of difficulty holds back; and, where a judged figure is the
+    answer, the fact that it was judged. Sentences only; the value is never changed here."""
+    if direction not in ("higher_is_better", "lower_is_better"):
+        return []
+    hib = direction == "higher_is_better"
+    shown = value_min if hib else value_max
+    said = []
+    ex = lambda ids: ", ".join(f"extraction {e}" for e in sorted(ids))                      # noqa: E731
+    if set(stating) & set(promoted):
+        said.append(f"the figure shown ({ex(set(stating) & set(promoted))}) was judged by a session to be about the "
+                    f"same thing as the answer it replaces ({ex({promoted[e] for e in set(stating) & set(promoted)})}); "
+                    "the judgment and its reason are recorded")
+    if held_back:
+        said.append("a figure judged to be about the same thing is not shown, because a finding of difficulty is "
+                    f"recorded against it ({ex(held_back)})")
+    if not_shown:
+        said.append(f"a figure judged to be about the same thing is not shown ({ex(not_shown[0])}): with it the "
+                    "figures held do not give one answer" + (f" ({not_shown[1].split(':')[0]})" if not_shown[1] else ""))
+    if shown is None:
+        return said
+    conditioned = {r[0] for r in conn.execute(
+        "SELECT from_extraction_id FROM extraction_relations WHERE relation = 'condition_on'")} \
+        if _table_exists(conn, "extraction_relations") else set()
+    wait = {l["extraction_id"]: l["ref_id"] for l in links
+            if l["held"] and l["extraction_id"] not in conditioned and l["extraction_id"] not in held_back
+            and l["ref_id"] in by_ref and _verified(by_ref[l["ref_id"]]) and not _is_disqualified(by_ref[l["ref_id"]])
+            and by_ref[l["ref_id"]]["evidence_type"] != EvidenceType.GREY.value}
+    more = {}
+    for e, v, u, c, t in conn.execute(
+            "SELECT extraction_id, claimed_value, claimed_unit, comparator, claim_type FROM source_value_extractions "
+            "WHERE extraction_id IN (%s)" % ",".join("?" * len(wait)), list(wait)) if wait else ():
+        b = bound_on_scale(conn, v, u, c, t) if (unit_kind(conn, u) or u) == (unit_kind(conn, unit) or unit) else None
+        if b and b[0 if hib else 1] is not None and (float(b[0]) > shown if hib else float(b[1]) < shown):
+            more[e] = b[0 if hib else 1]
+    if more:
+        top = (max if hib else min)(more.values())
+        refs = sorted({wait[e] for e in more})
+        said.append(
+            f"{len(more)} figure(s) from {len(refs)} source(s) are more accommodating than this answer and are held "
+            f"beside it, not yet judged to be about the same thing ({', '.join(refs)}); the furthest is "
+            f"{float(top):g} {unit} ({ex(e for e, v in more.items() if v == top)})")
+    return said
+
+
 def determine(conn, parameter_id, lens, slug, note):
     """The pure determination function. Returns (record dicts for insert, log).
 
@@ -1813,6 +1907,33 @@
         _direction_lapsed, _direction, _ours = _direction, None, False
     value_min, value_max, value_unit, value_note, value_notations, stating_ids = \
         compose_value(conn, links, _direction)
+    # A MORE ACCOMMODATING FIGURE TAKES THE ANSWER ONLY ONCE JUDGED (owner 2026-11-14 "within whatever context";
+    # 2026-12-14 "a contextual adjudication"; OD-136: by pointing at recorded figures, with the reason recorded).
+    promoted, held_back, not_shown = {}, set(), None
+    if state != "pending" and stating_ids:
+        _recs = {r["ref_id"]: r for r in recs}
+        judged = judged_same_case(conn, links, set(stating_ids), {
+            g for g, r in _recs.items() if _verified(r) and not _is_disqualified(r)
+            and r["evidence_type"] != EvidenceType.GREY.value})
+        held_back = set(judged) & harm_found_at(conn, parameter_id, lens, {
+            r["ref_id"] for r in list(finding_anchors) + anchoring(fb["t3c"]) if _proves_harm(r)})
+        judged = {f: t for f, t in judged.items() if f not in held_back}
+        if judged:
+            _trial = [dict(l, role="governing", exclusion_reason=None, held=False)
+                      if l["extraction_id"] in judged else l for l in links]
+            _got = compose_value(conn, _trial, _direction, set(judged.values()) - set(judged))
+            # The answer is the judged figure's OWN statement: composed from the judged figures that state it and
+            # from nothing else, so its other bound is shown only where they carry one themselves.
+            _own = compose_value(conn, [l for l in _trial if l["extraction_id"] in set(_got[5]) & set(judged)],
+                                 _direction)
+            _side = 0 if _direction == "higher_is_better" else 1
+            if _own[_side] is not None and _own[_side] == _got[_side]:
+                links, promoted = _trial, judged
+                governing = sorted(set(governing) | {l["ref_id"] for l in links if l["extraction_id"] in promoted})
+                value_min, value_max, value_unit, _, value_notations, stating_ids = _own
+                value_note = _got[3]
+            else:
+                not_shown = (sorted(judged), _got[3])
     # NO DIRECTION, NO ANSWER (owner 2026-12-14, OD-144; run-pipeline section 6). When the only thing that stops a value
     # being shown is that nobody has recorded which way is better for a disabled person, the cell is `pending`, with
     # no marker, and its gap names `db.py set-parameter-direction`: a ● (or any circle) beside no number is a claim
@@ -1962,7 +2083,7 @@
             # source stating the value is verified and none is grey or thin, the marks are all circles and the value
             # takes the strongest. With an unverified, grey or thin source among them the cell is still refused below.
             circles = all(m is not None and m is not EvidenceMarker.WARNING for m in marks.values())
-            if len(basis) > 1 and not circles and any(
+            if unverified and len(basis) > 1 and any(
                     len({m or alt(g) for g, m in marks.items()}) > 1
                     for alt in (lambda g: EvidenceMarker.WARNING, lambda g: confirmed[g])):
                 blocked.append(
@@ -1975,7 +2096,8 @@
                 raise OpenQuestion(
                     f"parameter {parameter_id} ({lens_key(lens)}): the cell is refused, naming every "
                     f"question that blocks it. " + " ".join(blocked) + " Nothing written.", links)
-            mark = max(marks.values(), key=lambda m: m.ordinal) if circles else next(iter(marks.values()))
+            _c = [m for m in marks.values() if m is not EvidenceMarker.WARNING]
+            mark = max(_c, key=lambda m: m.ordinal) if _c else EvidenceMarker.WARNING
         else:
             basis = [g for g in governing if _verified(by_ref[g])]
             mark = floor_mean([confirmed[g] for g in basis] or [EvidenceMarker.WEAK])
@@ -2001,6 +2123,8 @@
                     of(l["extraction_id"]) == "rule" for l in links if l["role"] == "governing"):
                 regulatory_stratum_only = 1
                 tier_basis += "(regulatory_stratum_only)"
+        said += _beside_note(conn, links, by_ref, _direction, value_min, value_max, value_unit, stating_ids,
+                             promoted, held_back, not_shown)
         if any(of(e) == "unsettled" for e in stating_ids):
             said.append("a figure stating this value names another work whose kind is not yet settled")
         if _ours:
```

## Appendix D. Second version: the prototype's diff of `scripts/db.py`

```diff
--- scripts/…(live)
+++ prototype
@@ -4116,6 +4116,10 @@
                       help="A reason, required when --relation is condition_on/"
                            "derived_from and --to-extraction was extracted from a "
                            "DIFFERENT ref_id than --from")
+    p_rx.add_argument("--judged-reason", dest="judged_reason",
+                      help="Required iff --relation is same_case_as: why the --from figure is about the same "
+                           "thing as the --to-extraction figure, which states a cell's answer. The reason is "
+                           "stored on the edge; a more accommodating figure takes an answer only through one")
     p_rx.add_argument("--notes")
     p_rx.add_argument("--repoint", action="store_true",
                       help="Given an existing --from/--relation LABEL edge, NULL "
@@ -5399,7 +5403,8 @@
                 ("--to-label", args.to_label), ("--to-kind", args.to_kind),
                 ("--stated", args.stated), ("--quote", args.quote),
                 ("--input-role", args.input_role), ("--notes", args.notes),
-                ("--cross-source", args.cross_source_reason)) if v]
+                ("--cross-source", args.cross_source_reason),
+                ("--judged-reason", args.judged_reason)) if v]
             if _ignored:
                 raise Refusal(
                     f"relate-extraction --repoint does not accept "
@@ -5417,7 +5422,7 @@
                 dry_run=args.dry_run, to_extraction=args.to_extraction,
                 to_label=args.to_label, to_kind=args.to_kind, stated=args.stated,
                 quote=args.quote, input_role=args.input_role, notes=args.notes,
-                cross_source_reason=args.cross_source_reason))
+                cross_source_reason=args.cross_source_reason, judged_reason=args.judged_reason))
 
     elif args.command == "amend-extraction":
         _emit(amend_extraction(args.extraction_id, args.field, args.value,
@@ -13005,7 +13010,7 @@
                          to_extraction: int = None, to_label: str = None,
                          to_kind: str = None, stated: str = None, quote: str = None,
                          input_role: str = None, notes: str = None,
-                         cross_source_reason: str = None,
+                         cross_source_reason: str = None, judged_reason: str = None,
                          verbatim_exempt: str = None) -> int:
     """Validate and INSERT one `extraction_relations` row. The one place every
     refusal in this junction's CHECK constraints is restated as a sentence — shared
@@ -13025,6 +13030,20 @@
             _refuse_retired_figure(conn, end, context)
     dbcore.check_declared(conn, "extraction_relations", "relation", relation, context)
 
+    # A SESSION'S JUDGMENT THAT TWO FIGURES ARE ABOUT THE SAME THING (migration 182). The reason is the edge: without
+    # one nothing is written, and on any other relation it is refused, never dropped.
+    if (relation == "same_case_as") != bool((judged_reason or "").strip()):
+        raise Refusal(
+            f"{context}: --judged-reason is required with --relation same_case_as and accepted with no other "
+            f"relation. It says why the --from figure is about the same thing as the --to-extraction figure "
+            f"(the same element, in the same setting, for the same people). Nothing was written.")
+    if relation == "same_case_as":
+        if stated not in (None, "inferred"):
+            raise Refusal(f"{context}: a same_case_as edge is this project's judgment, never the source's own claim, "
+                          f"so it is --stated inferred (or omit --stated). Nothing was written.")
+        stated = "inferred"
+        cross_source_reason = cross_source_reason or judged_reason
+
     has_row = to_extraction is not None
     has_label = to_label is not None
     if has_row and has_label:
@@ -13069,6 +13088,21 @@
                 f"from a different document than the one asserting the figure), "
                 f"not a plain pointer. Pass --cross-source with a reason to make "
                 f"that explicit, or point at a same-source row.")
+        if relation == "same_case_as":
+            mine = conn.execute("SELECT parameter_id FROM source_value_extractions WHERE extraction_id=?",
+                                (from_id,)).fetchone()
+            if mine["parameter_id"] != target["parameter_id"] or "claim" not in (from_figure_role, target["figure_role"]) \
+                    or from_figure_role != target["figure_role"]:
+                raise Refusal(
+                    f"{context}: a same_case_as edge joins two figures that each state a value (figure_role "
+                    f"'claim') for ONE parameter; {from_id} is {from_figure_role!r} for parameter "
+                    f"{mine['parameter_id']} and {to_extraction} is {target['figure_role']!r} for parameter "
+                    f"{target['parameter_id']}. Nothing was written.")
+            if dbcore.live_determinations_linked(conn, to_extraction, governing_only=True):
+                raise Refusal(
+                    f"{context}: extraction {to_extraction} states a live determination; a same_case_as edge to it "
+                    f"would change that answer without re-deciding it. Retire the specification first (db.py "
+                    f"retire-specification), add the edge, re-determine. Nothing was written.")
         if relation == "confirms":
             _refuse_live_confirmation(conn, context, to_extraction)
         if relation == "condition_on":
@@ -13207,7 +13241,7 @@
     edge = {"from_extraction_id": from_id, "relation": relation,
             "to_extraction_id": to_extraction, "to_label": to_label,
             "to_kind": to_kind, "stated": stated, "input_role": input_role,
-            "quote": quote, "notes": notes}
+            "quote": quote, "notes": notes, "judged_reason": (judged_reason or "").strip() or None}
     edge = {k: v for k, v in edge.items() if v is not None}
     edge.update(dbcore.stamp_for(conn, "extraction_relations", session))
     cur = conn.execute(
@@ -14324,7 +14358,7 @@
                       dry_run: bool = False, to_extraction: int = None,
                       to_label: str = None, to_kind: str = None, stated: str = None,
                       quote: str = None, input_role: str = None, notes: str = None,
-                      cross_source_reason: str = None):
+                      cross_source_reason: str = None, judged_reason: str = None):
     """Add ONE comparator edge to an EXISTING extraction row (migration 075).
 
     The companion to `insert_extraction`'s own `relations=` for a figure that was
@@ -14346,7 +14380,7 @@
             from_figure_role=row["figure_role"], from_comparator=row["comparator"],
             relation=relation, to_extraction=to_extraction, to_label=to_label,
             to_kind=to_kind, stated=stated, quote=quote, input_role=input_role,
-            notes=notes, cross_source_reason=cross_source_reason,
+            notes=notes, cross_source_reason=cross_source_reason, judged_reason=judged_reason,
             session=session, context="relate-extraction")
         if row["figure_role"] == "derived" and relation == "derived_from":
             _refuse_derived_mismatch(conn, from_extraction, "relate-extraction")
```

## Appendix E. The generator of migration 182 (`mig.py`)

```python
"""Generates 182_same_case_judgment.sql from the live table's own CREATE (so the comment-laden DDL is not retyped)."""
import sqlite3,re,sys
con=sqlite3.connect('file:/home/user/guidebook/data/guidebook.db?mode=ro',uri=True)
ddl=con.execute("select sql from sqlite_master where name='extraction_relations'").fetchone()[0]
cols=[r[1] for r in con.execute("pragma table_info(extraction_relations)")]
m=re.search(r"relation\s+TEXT NOT NULL CHECK \(relation IN \(([^)]*)\)\)",ddl); assert m, 'relation CHECK'
new=ddl.replace(m.group(1), m.group(1).rstrip()+",\n                        'same_case_as'",1)
old2="CHECK (relation NOT IN ('condition_on', 'derived_from') OR to_extraction_id IS NOT NULL)"; assert old2 in new
new=new.replace(old2,"CHECK (relation NOT IN ('condition_on', 'derived_from', 'same_case_as') OR to_extraction_id IS NOT NULL)")
old3="  notes               TEXT,\n"; assert old3 in new
new=new.replace(old3,old3+"""
  -- THE REASON A SESSION JUDGED THIS FIGURE TO BE ABOUT THE SAME THING AS THE FIGURE IT POINTS AT (migration 182).
  -- Set on a same_case_as edge and on no other. The edge is this project's judgment, never the source's claim, so
  -- `stated` is 'inferred' on it; `quote` is the passage of the judged figure's own source that shows what it covers.
  judged_reason       TEXT,
""",1)
tail="""
  CHECK ((relation = 'same_case_as' AND judged_reason IS NOT NULL AND length(trim(judged_reason)) > 0 AND stated = 'inferred')
         OR (relation <> 'same_case_as' AND judged_reason IS NULL)),
"""
i=new.index("  -- An edge cannot compare a figure to itself."); new=new[:i]+tail.lstrip("\n")+"\n"+new[i:]
new=re.sub(r'CREATE TABLE "?extraction_relations"?','CREATE TABLE "_182_new_extraction_relations"',new,1)
c=", ".join(cols)
idx=[r[0] for r in con.execute("select sql from sqlite_master where tbl_name='extraction_relations' and type='index' and sql is not null")]
view=con.execute("select sql from sqlite_master where name='v_derived_figure_check'").fetchone()[0]
out=f"""-- 182: a session's judgment that one figure is about the same thing as another (`same_case_as`), with its reason.
-- SQLite cannot change a CHECK in place: create, copy, drop, rename (as 133). Every existing row is copied as it stands.
CREATE TEMP TABLE _182_seq AS SELECT name, seq FROM sqlite_sequence WHERE name = 'extraction_relations';
DROP VIEW v_derived_figure_check;
{new};
INSERT INTO "_182_new_extraction_relations" ({c}) SELECT {c} FROM extraction_relations;
DROP TABLE extraction_relations;
ALTER TABLE "_182_new_extraction_relations" RENAME TO extraction_relations;
DELETE FROM sqlite_sequence WHERE name = 'extraction_relations';
INSERT INTO sqlite_sequence (name, seq) SELECT name, seq FROM _182_seq;
DROP TABLE _182_seq;
{';\n'.join(idx)};
{view};
PRAGMA user_version = 182;
"""
open(sys.argv[1],'w').write(out)
```

## Appendix F. The measuring scripts of Part 7 (read-only)

`sweep.py`:

```python
import sys,sqlite3,json,os
eng,db,out=sys.argv[1:4]
sys.path[:0]=["/home/user/guidebook","/home/user/guidebook/scripts",eng]
import assess_cell as ac
con=sqlite3.connect(f"file:{db}?mode=ro",uri=True)
cap={}
orig=ac.compose_value
def cv(*a,**k):
    r=orig(*a,**k);cap["s"]=r[5];return r
ac.compose_value=cv
cells=set()
for p,i,c,n in con.execute("select distinct x.parameter_id,l.identity_code,l.icf_code,l.needs_code from source_value_extractions x join v_live_lens_links l using(extraction_id) where x.retired_at is null"):
    for col,v in(("identity_code",i),("icf_code",c),("needs_code",n)):
        if v and p: cells.add((p,col,v))
for p,i,c,n in con.execute("select parameter_id,identity_code,icf_code,needs_code from specifications where retired_at is null"):
    pass
res={}
for p,col,v in sorted(cells):
    lens=dict.fromkeys(("identity_code","icf_code","needs_code"))|{col:v}
    cap.clear()
    try:
        d=ac.determine(con,p,lens,"","m")
        r={k:d.get(k) for k in("state","marker","value_min","value_max","value_unit","value_note","tier_basis","has_unverified_sources","regulatory_stratum_only","governing_refs")}
        r["stating"]=cap.get("s")
    except ac.Refusal as e: r={"state":"REFUSED:"+type(e).__name__,"value_note":str(e)}
    res[f"{p}|{v}"]=r
json.dump(res,open(out,"w"),default=str)
print(ac.RULE_VERSION,len(res))
```

`cmp.py`:

```python
import json,sys,collections
o=json.load(open(sys.argv[1]));n=json.load(open(sys.argv[2]))
f=lambda r:(r["state"][:22],r.get("marker"),r.get("value_min"),r.get("value_max"),r.get("value_unit"))
C=collections.Counter();ch=[]
for k in o:
    a,b=f(o[k]),f(n[k])
    kind="same" if a==b else ("state" if a[0]!=b[0] else ("value" if a[2:]!=b[2:] else "mark"))
    C[kind]+=1
    if a!=b: ch.append((int(k.split("|")[0]),k,a,b))
print(len(o),dict(C)); print("notes changed:",sum(1 for k in o if (o[k].get("value_note") or "")!=(n[k].get("value_note") or "")))
for p,k,a,b in sorted(ch): print(k,a,"->",b)
```

`cell.py`:

```python
import sys,sqlite3
sys.path[:0]=["/home/user/guidebook","/home/user/guidebook/scripts","$SCRATCH/eng"]
import assess_cell as ac
cap={}
_o=ac.compose_value
def _cv(*a,**k):
    r=_o(*a,**k);cap["s"]=r[5];return r
ac.compose_value=_cv
COL={"MOB":"identity_code","BLIND":"identity_code"}
def lensof(code):
    col="identity_code" if code.isupper() and not code.startswith("A-") else ("needs_code" if code.startswith("A-") else "icf_code")
    return dict.fromkeys(("identity_code","icf_code","needs_code"))|{col:code}
def run(con,p,code,show=True):
    try:
        d=ac.determine(con,p,lensof(code),"","m")
    except ac.Refusal as e:
        print(f"  {p}|{code}: REFUSED {str(e)[:300]}"); return None
    held=sorted(l["extraction_id"] for l in d["links"] if l.get("held")) if "links" in d else None
    if show:
        print(f"  {p}|{code}: {d['state']} {d['marker']} min={d['value_min']} max={d['value_max']} {d['value_unit']} stating={cap.get('s')} unverified={d.get('has_unverified_sources')} basis={d.get('tier_basis')}")
        vn=d['value_note'] or ''; i=min([vn.find(w) for w in ('the figure shown (','a figure judged') if w in vn]+[vn.find(' figure(s) from')-3 if ' figure(s) from' in vn else 10**9]); tail=[vn[max(i,0):]] if i<10**9 else []
        for t in tail: print("     note:",t)
    return d
def edge(con,f,t,reason="SIMULATED judgment for the prototype; not a judgment made"):
    con.execute("insert into extraction_relations(from_extraction_id,relation,to_extraction_id,stated,quote,judged_reason,created_at,created_by_session) values(?,?,?,'inferred','(simulated)',?,'2026-12-26 00:00','SIMULATION')",(f,'same_case_as',t,reason))
```

`scen.py`:

```python
import sqlite3,sys
sys.path.insert(0,'$SCRATCH')
from cell import *
con=sqlite3.connect('$SCRATCH/sim.db')
def S(title,edges,cells,extra=()):
    print("==",title)
    for f,t in edges: edge(con,f,t)
    for sql in extra: con.execute(sql)
    for p,c in cells: run(con,p,c)
    con.rollback()
door=[(9,c) for c in ('MOB','A-REACH','d465','d450','BLIND')]
ramp=[(3,c) for c in ('MOB','A-REACH','A-EFFORT','d465')]
S("S0 no judgment recorded (today's rows)",[],door+ramp)
S("S1 door: 6008 judged the same case as 7509",[(6008,7509)],door)
S("S2 then a sports figure 3186 is ALSO in the table, unjudged (it is today): see S1 notes; now judged against 6008 (chain)",[(6008,7509),(3186,6008)],door[:1])
S("S3 3186 judged against 7509 only, 6008 not judged",[(3186,7509)],door[:1])
S("S4 judgment pointing at a figure that does not state the answer (216)",[(6008,216)],door[:1])
S("S5 ramp: 4800 judged the same case as 94",[(4800,94)],ramp)
S("S6 ramp: 4800 judged against both 94 and 1464",[(4800,94),(4800,1464)],ramp)
S("S7 a conditioned figure judged: 6008 given a condition_on edge",[(6008,7509)],door[:1],
  ["insert into extraction_relations(from_extraction_id,relation,to_extraction_id,stated,quote,created_at,created_by_session) values(6008,'condition_on',216,'inferred','(simulated)','t','SIMULATION')"])
print("######## second set")
S("S8 6008 judged, and a clinical finding of difficulty (3102, REF-01186) is recorded against 6008",[(6008,7509)],door[:1],
  ["insert into extraction_relations(from_extraction_id,relation,to_extraction_id,stated,quote,created_at,created_by_session) values(3102,'insufficient',6008,'inferred','(simulated)','t','SIMULATION')"])
S("S9 6008 judged, while another governing figure (216, altered here to '<= 1000') sets a limit it passes",[(6008,7509)],door[:1],
  ["update source_value_extractions set comparator='<=', claimed_value='1000' where extraction_id=216"])
S("S10 tread depth: 6699 (>=350) judged against 5429 (300 to 450)",[(6699,5429)],[(70,'MOB')])
S("S11 a figure from an UNVERIFIED source judged",[],[])
S("S11 6008 judged, its source made UNVERIFIED here",[(6008,7509)],door[:1],["update evidence_sources set verification_status='UNVERIFIED' where ref_id='REF-01233'"])
S("S12 a pending cell with a judged figure: every anchor of door d450's kind removed is not constructible here; instead judge into a cell whose answer is another figure (d450, stating 988)",[(6008,7509)],[(9,'d450')])
```

`held.py`:

```python
import json,re,sqlite3,collections
n=json.load(open('new0.json'))
con=sqlite3.connect('file:/home/user/guidebook/data/guidebook.db?mode=ro',uri=True)
cols=[r[1] for r in con.execute("pragma table_info(source_value_extractions)")]
name=dict(con.execute("select parameter_id,name from base_parameters")) if 'name' in [r[1] for r in con.execute("pragma table_info(base_parameters)")] else {}
g=collections.defaultdict(list)
for k,r in n.items():
    vn=r.get('value_note') or ''
    m=re.search(r"(\d+) figure\(s\) from (\d+) source\(s\) are more accommodating.*?the furthest is ([^(]*)\(([^)]*)\)",vn)
    if m: g[(int(k.split('|')[0]),r['state'],r['marker'],r['value_min'],r['value_max'],r['value_unit'],m.group(1),m.group(3).strip(),m.group(4))].append(k.split('|')[1])
print(len(g),sum(len(v) for v in g.values()))
for key in sorted(g):
    p,st,mk,a,b,u,cnt,top,ids=key
    print(f"\nparam {p} {name.get(p,'')!r} cells {g[key]}: shown {st} {mk} {a}..{b} {u}; held {cnt}; furthest {top}")
    for e in re.findall(r"\d+",ids):
        r=con.execute("select x.ref_id,e.tier,e.evidence_type,x.claimed_value,x.comparator,x.claimed_unit,substr(replace(x.claim_text,char(10),' '),1,170) from source_value_extractions x join evidence_sources e using(ref_id) where extraction_id=?",(e,)).fetchone()
        print("   ",e,r)
```

## Part 7 after the critic (coordinating session, 2026-12-26): what was built differs from Part 7 above

A read-only Opus pass attacked the first build of Part 7. What shipped differs as follows; the code is the record.

| Critic's finding | What was done |
|---|---|
| The harm hold read an `insufficient` edge ("not enough") as a reason to show less, and a twin figure passed it | The hold is removed. The session judging looks for a finding of worse results and records no judgment where there is one |
| A limit another source states vanished from a judged answer | The limit stays; a figure that cannot meet it does not take the answer, and the note says why |
| One bad judgment blocked a good one | Judged figures are filtered one at a time |
| The version bump turned the red handshake check green | Every live row is compared, whatever its rule version |
| A stale "held" sentence went unnoticed | Current-version notes are compared too |
| No way to withdraw a judgment; empty and wrong-way judgments accepted | `relate-extraction --withdraw`; the writer refuses them |

Not mended: no recorded word means "more is worse", so the engine cannot apply the harm test itself; a judgment made
on figures recorded for several groups applies to each of them; the replaced figure stays linked as governing; cells
with no number name no held figure; the writer reads the stored direction column, so it can accept an edge the engine
ignores where a direction of ours has lapsed.
