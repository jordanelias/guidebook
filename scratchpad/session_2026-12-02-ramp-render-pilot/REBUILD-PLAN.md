# Ramp page rebuild plan (2026-12-02)

Unifies four inputs: the Opus design adjudication (findings A1–A10), the governance readings (doctrine D1–D9), the two
adversarial passes on the data (X1–X6), and the 2026-10-29/30 precedent (R1–R16; tenets 1–10). Each change names its source.

## Constraints that bind every change (doctrine)
- D1 Best practice is the most accommodating identified value in the recorded direction; the evidence sets its marker.
  The phrase stays (owner 2026-11-19). The Opus rename proposal is declined for that reason.
- D2 One tuple per cell, everywhere (I1). The page does not recompute a determination (CLAUDE.md rules 5 and 8): the
  headline is the computed determination. Code-only values carry the weak flag and "convergence is not evidence" (I3).
  Marker words come from one table (I4). The code floor and any anchored value are shown together (I2, T8).
- D3 Describe and attribute; no "should" or "must" of the page's own; "documents", not "confirms" (Co-1 spec §5).
- D4 Misuse vectors: V-01 label code figures as floors; V-04 show convergence status and counter-evidence beside a
  figure; V-08 say pending/provisional describes the synthesis, not entitlement.
- D5 Audiences: designers (look-up, fast) and disabled readers (plain words, representation-checking, citable delta).
- D6 Questions are data: the standing questions of held tensions T7, T8 and T9 appear verbatim.
- D7 Precedent counts documents, evidence counts roots: the code spread (OD-63) carries that caveat.
- D8 Precedent layout: R1 order, one sans in four sizes, white ground, heavy numbered rules, sticky nav, popups,
  accordions, unit and lens controls, APA evidence with "cited on", about section; length budget by collapsing.

## Changes
| # | Change | Source |
|---|---|---|
| 1 | Hero = the live determination per parameter (figure, one marker, flags, who it is for, convergence line, counter-evidence line). No page-computed "best". A parameter with no determination says so and why. | A1, D1, D2, X2 |
| 2 | Schematic ramp section/plan under the hero, labelled with the three determinations in the chosen units. | A10 |
| 3 | Design rules by jurisdiction: gradient, going and rise grouped by the sources' own condition edges into one rule per row; instrument, edition, verification beneath. Country names derived (Intl.DisplayNames; UK read as GB). Only code and standards in the table; studies and first readings move behind "Readings not in this table". | A2, A4, A3 |
| 4 | Data rules: a reading counts only if its quantity matches the parameter, it has a placeable figure, it is not skim-graded, not an echo, not from a superseded source, and has no setting other than the element itself; the row's jurisdiction falls back to its source's; meta codes (INT, ISO, EU) are not counted as jurisdictions. | A3, A4, X5 |
| 5 | Scratch data repairs: Spain 12 % setting (row 98); Singapore last band recorded as a condition (row 119); the six unsafe determinations stay retired. | A3, X2 |
| 6 | Counter-evidence under the hero and first in section 3: findings that report a figure insufficient, matched to the figure shown by value. | A5, D4 |
| 7 | Disclaimer: one-line banner on the first screen, full provisional notice (legal-regulatory §3.3) in About, V-08 sentence in section 1. | D4, A9 |
| 8 | Floor caveat and I3 caveat on every code-only figure and under the code spread. | D2, D7 |
| 9 | Controls in the sticky bar as native selects (length, slope, words) and a filter button; filter effect stated; plain names for lenses; hero is not filter-dependent. | A6, A7 |
| 10 | Words control: Technical or Plain. Plain text only where the register map has a row (provisional with regulatory stratum only; pending); elsewhere the page says the plain wording is not yet written. | D5, I4 |
| 11 | Questions block (T7, T8, T9 verbatim). | D6 |
| 12 | Accessibility: focus kept (controls are not re-rendered; pills restore focus), `lang` on originals, headings for parameters, `scroll-padding-top`, table roles kept when stacked, no monospace, tag text not underlined. | A8 |
| 13 | Length and clarity: evidence list and findings collapsed; internal material (pipeline ledger, retired determinations, tooling and decision gaps, hashes, event log) moves to a second page, `build-report.html`, linked from About. Reader gaps are evidence gaps only. | A6 |
| 14 | Exactness: "≈" only where rounding occurs; ratio conversion exact when it is. | A9 |

## Declined or deferred
- Rename to "gentlest figure found": declined (D1).
- Jurisdiction and building-type picker with a typed answer: not built (no building-type data).
- Dark scheme: not built (owner tenet: white ground); noted in About.
- Landings, handrails and width: no parameters exist; said in About.
- Plain-language marker translations (armature §4.7): file not read; marker words stay as tier-system §5 states them.

## Superseded by live owner statements (2026-12-02; CLAUDE.md rule 0)
- Tenet "white ground, heavy rules, black text" (D8) is superseded: the owner said the page must not be "a harsh black and white thing" and that "this amount of visual contrast is painful". The page now uses a cool grey-blue ground, slate ink (about 9:1 against the ground, down from 21:1), 3 px slate-blue heavy rules and white-grey surfaces. Every text node measured at or above WCAG AA (4.5:1, 3:1 large); control borders at or above 3:1. No ochre or cream tokens.
- Tier chips follow the `.tier` mechanism of `guidebook.css` with colours mapped to the current tier-system.md tiers (the old file's tier numbering is the prior version's).
- Curation (owner: "we have to CURATE what we show"): the first screen is the drawing and three figures; every other section is a closed accordion with its explanatory prose removed.

## Round 2 (2026-12-02): changes made in answer to the second Opus UI critique
Role selector now changes order, open sections and the role box only; Scale and Words are set by the reader (buttons in the role box offer the therapist handoff and plain words). Phone tables carry a label on every cell and explicit table roles. Original-language text always shows "No reviewed English rendering yet" when no reviewed English exists; instrument names carry `lang` and link to their source. Hero numbers are labelled ("Best practice found · maximum"; "Most accommodating found (codes only)" where the basis is regulatory only: an assumption pending an owner ruling), carry their basis line in every mode, and use one unit mode with the tables ("1:20 or gentler"). "Population range" is now "Codes range". Counts follow the filter and name their denominators. Sections reorder in the DOM. First screen: Reading as and Scale only, other controls under "Filters and units" with a summary; drawing beside the tiles, truthful slope exaggeration caption, halo labels. State is in the URL; section links push history; print opens every section. One short live message. Bands get a 1 px outline.
Not done: copy-citation button, compare mode, per-fact checks of the agent-filed connections, a real screen-reader and touch pass, Notice wording (owner).
