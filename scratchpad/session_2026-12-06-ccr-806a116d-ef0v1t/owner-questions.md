# Owner questions from the role-question pass, session_2026-12-06-ccr-806a116d-ef0v1t (2026-12-07)

Written by an Opus-class decider under the pipeline protocol. Nothing below was executed. Each question names the
options, what each changes in the database, a recommendation, and the evidence. Decisions the protocol let a model
make are in decision-log.md beside this file.

## Q1 (GAP-119; D-01, D-04). Which way does a condition edge run between a gradient and the run or rise it is allowed over?
Codes allow a steeper ramp only over a short run or a small rise (France: up to 8 % over at most 2 m; UK Table 1:
1:12 over a 2 m going with a 166 mm rise; China: 1:10 where a flight rises at most 150 mm). The database must say
which figure is the condition of which. **Option (a), gradient conditioned on the length or rise:** the steep
gradient row carries `condition_on` to its run or rise row (the shape this session used, edges 64-72 and 76-79).
The steep gradient then reads as a branch, which is right, but the run or rise row is left with no edge and reads as
a general ceiling (a "2 m maximum run" that only applies at 8 %), unless it too is marked a condition (figure_role
`condition`) or carries a reciprocal edge. **Option (b), length or rise conditioned on the gradient:** the older
shape (edges 43-59, e.g. 131 "2 m" condition_on 26 "1:12"). The run row reads as a branch and the steep gradient
stays in the headline as if unconditional. **Option (c), both rows are marked as one constraint** (each the
condition of the other, or the gradient figure_role `condition` and the length a claim on it), so neither is read
alone. Whichever you choose, about 20 existing edges are re-pointed or added by compensating rows (rows are
immutable), the UK/IE rise rows 229-233 get their edges (the 2026-12-04 recommendation: each rise row conditioned on
the gradient of the same table row), the four Portuguese rise rows (REF-01032 items 2.5.1 and 2.5.2) can be
refiled, and two further rise rows can be written (China GB 55019-2021 2.3.1(1) 150 mm; Italy D.M. 236/1989 8.2.1
15 cm; both read this run as per-flight rises, D-04). **Recommendation: (c)**, because every one of these clauses
states a pair that holds only together; (a) and (b) each leave one half reading as a free-standing limit, which is
the defect GAP-119 was opened for. If (c) needs a writer change, (a) plus marking the length or rise row figure_role
`condition` is the nearest with today's verbs. Evidence: FR 2017 art. 2, II, 2° a) "jusqu'à 8 % sur une longueur
inférieure ou égale à 2 m" (FR17 line 94); GB 55019-2021 2.3.1(1) "当条件受限且坡段起止点的高差不大于150mm时，纵向坡度不应大于1:10"
(CN line 924); D.M. 236/1989 8.2.1 "brevi rampe di pendenza non superiore al 15% per un dislivello massimo di 15 cm"
(IT lines 1154-1156); GAP-119's own notes.

## Q2 (GAP-391; D-10). Do sloped paths count as ramps for the ramp gradient and the run between landings?
Several codes set a rest interval or a slope limit for a sloped walking route that they keep apart from their ramp
rule: Italy D.M. 236/1989 8.2.1 (a path "di norma" at most 5 %, with a rest platform every 15 m at 5 % shrinking to
10 m at 8 %; steeper slopes are sent to the ramp clause 8.1.11); Germany DIN 18040-1 4.2.1 (paths; named by GAP-391, not read in this pass); Quebec RBQ guide
3.8.3.2 4) and 3.8.3.3 2) (1500 mm rest sections every 30 m on interior paths "de niveau ou inclinés" and on
exterior walks). Parameter 3 is defined as the slope "of an accessible ramp" and parameter 12 as the run of "a
single ramp flight between landings". **Option (a), widen both parameters to any sloped accessible route** (amend
TERM-001 and TERM-091 scope notes with `amend-term`): the path figures are then extracted under 3 and 12 with "path"
in the setting; rows 239, 240, 321-330 (French "plan incliné") and 332 (Italian path slope) stand as written. This
matches your 2026-11-12 instruction to keep parameters abstract enough that clauses from different codes stay
comparable, and a wheelchair user meets the same effort on a 5 % path as on a 5 % ramp. **Option (b), keep ramps and
paths apart and mint route parameters** (route gradient, rest interval on a route) through observe-term, screening
and your approval: rows 332 and arguably 239, 240, 321-330 are then mis-filed and get compensating rows under the
new parameters. **Option (c), keep the narrow definitions and record path figures nowhere** (open pass only): least
work, but the French rows already contradict it and path evidence drops out of every determination. **Recommendation:
(a)**, because the quantity (slope a person must climb; distance before a rest) is the same physical demand, the
sources' ramp/path line falls at different gradients in each country (5 % in Italy, 6 % in Germany, "plan incliné"
of any gradient in France), and (b) would split one determination three ways. If (a), the RBQ 30 m rest sections and
the Italian 15 m/10 m interval become parameter 12 rows (each conditioned on its gradient, so Q1 applies). Evidence:
IT full text lines 1141-1147; RBQ full text lines 1290-1295 and 1318-1321; FR17 lines 92-97; GAP-391.

## Q3 (D-03, D-07, D-08, D-13). Should any of these quantities become parameters?
Reading the held codes this run turned up figures that fit none of the eleven live parameters and so are recorded
nowhere in the database: (i) the slope of a small bevel at a door threshold or kerb lip (China GB 55019-2021 2.5.3:
at most 1:10 over a level difference of at most 15 mm; France 2017 and 2014: a "ressaut" up to 4 cm only if its
slope is at most 33 %); (ii) the floor slope of a step-free entrance that is not a ramp (China 2.4.1: at most 1:20);
(iii) the height band in which objects may not protrude into a route (China 2.1.2: projections over 100 mm with an
underside below 2.00 m must come down to 600 mm); (iv) the force needed to stop a powered door (Quebec RBQ guide
3.8.3.6 6)b)ii): at most 65 N); (v) landing and rest-area sizes (many codes; e.g. RBQ 1500 x 1500 mm rest sections).
**Option (a), approve some as parameters:** each goes through observe-term, term adjudication, `add-term` and
`add-parameter` with your approval reference; the figures above are then extracted. **Option (b), fold some into
existing parameters by widening them** (e.g. (i) and (ii) into ramp gradient if Q2 is answered "(a), any sloped
route"; (iii) into headroom): an `amend-term` of the scope note, then extraction. **Option (c), none now:** they stay
in the gaps and the session logs. **Recommendation:** (b) for (ii) if you choose Q2 (a), since a 1:20 entrance floor
is the same walking-surface slope; (a) for (i), because a lip bevel's slope and height are a distinct hazard (wheel
and cane catch) that several codes regulate and none of the eleven holds; (c) for (iii)-(v) until more sources show
them, since one source each is thin. Evidence: CN full text lines 916-918, 954-957, 962-963; FR17 lines 99-105; FR14
lines 104-110; RBQ full text lines 1959-1968, 1290-1292.

## Q4 (GAP-070; D-14). Please confirm your 2026-10-30 approval of landing spacing as a headline parameter.
The database says (parameter 12's notes and GAP-070) that on 2026-10-30 you approved making the spacing of rest
landings a headline parameter (your hypothesis that the problem on a ramp is the lack of a rest landing), recorded as
decision D18 and row E7 in workplan/2026-10-30-ramp-spec-pages/RENDER-DECISIONS-AND-PIPELINE.md, but it was never
entered in the rules ledger, and a model may not write an owner-approval reference itself. **Option (a), confirm:**
your words are recorded in references/project-standards.md and parameter 12 rests on a recorded approval. **Option
(b), withdraw or change:** parameter 12 stays as a promoted base term without a headline status, and the render
pilot's ordering is revisited. **Recommendation: (a)**, since parameter 12 and parameter 13 have been built on it
and every session since has treated it as approved. Evidence: base_parameters row 12 notes ("E7 asks that the
approval be confirmed, and it is not yet in references/project-standards.md"); GAP-070's first paragraph.

