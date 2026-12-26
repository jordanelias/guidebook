# Quality control of research run 23 (visual contrast and listening systems), 2026-12-26

By an Opus instance that wrote none of the run's rows. All work was done on a scratch copy of the database; the real one is unchanged.

## Verdict

The run can go forward with the corrections below, once another instance has read the rows in `work/qc_rows.json`.

The gravest fault was the critic's first point. Two findings from tests on sighted people in goggles stood as this study's own measurements on people with low vision. One of them says that contrast matters more than lighting; the study itself found no significant effect of contrast for people with low vision. A reader could have taken the first for the experience of disabled people.

Of the critic's ten findings, six are accepted and mended, two accepted in part and mended, one accepted and not mended, one rejected.

## Decisions

The critic's own point is in brackets.

| Finding | Decision | What was done |
|---|---|---|
| 1045 Rows 7643 and 7654 (1) | Accepted | Origin now untraced and not measured here, as for the run's other borrowed figures. Links to blind people and to the need to do without sight withdrawn; the link to seeing stays, since blurred sight is what was tried. |
| 1046 The study of 2010 counted twice (1) | Accepted | Mended by the same change. |
| 1047 Journal, volume, issue (2) | Accepted | Entered from the saved records. The record misspells the journal of REF-01244 ("Opthalmology"); put right by hand from the article and logged. |
| 1048 The Canadian item (3) | Accepted | Now candidate 883. GAP-1168 says that it was listed and not opened. |
| 1049 Scale of the contrast (4) | In part | 7642 and 7643 stay under contrast, where a designer who weighs contrast should meet them. GAP-1169 now says that 0.25 and 0.82 must not be set beside figures in points. |
| 1050 Run 22's hand repair (5) | Rejected | The cells are right: no source that governs answers 29 to 39 is unverified. That the software will set the mark again is GAP-1144. |
| 1051 Relations of withdrawn rows (6) | Accepted, not mended | No verb withdraws a relation (GAP-1076). |
| 1052 Search 643 (7) | Accepted | The American article is candidate 884; a dated line on the search says which paper is which. |
| 1053 Table 1 of REF-01243 (8) | Accepted | New row 7682 holds the scores with the hearing aid's own microphone: 24.84 percent of single words in noise, against 78.70 with the loop. |
| 1054 Hour of the look-up (9) | In part | The look-up was made and saved at 09:32; only the hour in the note was wrong. |
| (10) Names of terms, row 7661 | No change | The broader names are typed as broader. 7661 says what noise does to people, so it may stand under background noise. |
| (11) REF-01242 "national" | No change | The word only selects tier 2 in this field; it does not say where the federation works. |

## Grades

The rule is in `governance/tier-system.md`, section 1, and `schemas/tier_derivation.py`: tier 1 is a study that controls the thing under design. Neither the number of people nor a missing hearing test is part of it. The small laboratory studies held already (REF-01036, 01049, 01059, 01061) were graded that way.

- **REF-01243 stays tier 1.** The authors call it cross-sectional, but they switched the same people between loop and microphone, in quiet and in noise, in random order. The note on its people now adds that their hearing was not measured and that 7 of the 12 came back.
- **REF-01244 stays tier 1.** Contrast, light, distance and walking were set by the authors. Its limits are in the note already.

## The condition rows (`work/cond.py`)

All 20 new rows and all 25 ties were read against the saved texts. Each condition is in the source, and each tie runs from the figure to its condition. The translations from Korean, French, Portuguese, Spanish and German are right.

- **Three figures of the same passages were left out** and are tied now: the slope and width of the Australian short ramp (2749, 2750), and the 12 percent slope at a raised Spanish refuge island (3039).
- **American slopes of 1:8 and 1:10** (2390, 2391) hang on their rises, and through these on the lack of space. That is enough.
- **The Swedish depths beside a door** (2604, 2606, 2608) stand without a condition, though each belongs to one width. The tool refuses a tie in both directions. Their settings name the width, and no answer is worked out for that quantity.

## What I read of point 3

| Migration | Read | Holds? |
|---|---|---|
| Run 22, `091041` | Whole, long cells cut short | Yes |
| Run 22, `091017` | Sampled: the text cells, cut short, not the lists of figures behind each answer nor every change of a group link | Yes, where read |
| Value session 1, `080237`, `081213` | Sampled: the text cells and most of the answers, not the lists behind them | Yes, where read |
| Value session 1, `080350`, `080612`, `082306` | Whole, a few long cells cut short | Yes |

- Run 22's `qc-report.md`, `answers_compared.txt` and `spot-repairs.jsonl` were read whole.
- **Finnish ramp figures:** the ties to the conditions were compared with the words of the decree stored in the rows. They are right.
- **Door width of 900 mm:** the Norwegian drawing was opened. It measures from the frame to the open leaf, as row 7509 says.
- **Answers 29 to 39** show the values that `answers_compared.txt` gives.
- Two unverified sources (REF-01002, REF-01019) stand among the conditions of answer 29, on ramp slope. They do not govern it.

## Rows read against their texts

- All live rows of REF-01242, REF-01243 and REF-01244 were read beside the saved texts, 32 in number. No fault but those above.
- A script found the quote of every live row of the run, and of every condition row, in its saved text.

## Not checked

- The answers were not worked out again. The new ties touch figures that the answers on ramp slope and door width set aside, so no shown value should move.
- No test suites were run. The foreign keys hold on the scratch copy, and the check of relations is clean.

## In numbers

- Rows added: 1. Withdrawn: none. Leads added: 2. Ties added: 4. Cells changed by hand: 1.
- `work/qc_apply.py` ran again with no failures.

## Still open

- The rows in `work/qc_rows.json` must be read by another instance, and the translations of the condition rows reviewed.
- **For the owner, not urgent:** the critic held back whether a statement by an organisation of hard of hearing people is direct or indirect evidence about them. REF-01242 is graded indirect (PROXY) meanwhile.
