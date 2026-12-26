# Dossier: the three answers of 2026-12-26 that are not yet in the tools (OD-180, OD-187, OD-191)

For the planner. Facts and where they are; no design. Where two records disagree they are set side by side and left.

## 0. Read first

### 0.1 State, abbreviations, how to re-run a count

- Collected at commit `40ff63ba` (2026-12-26 03:18 UTC); schema `PRAGMA user_version` = 181
  (`q "pragma user_version"`). Research runs were ordered hourly (`PS:10860`), so data counts move. Run each command again.
- `PS` = `references/project-standards.md` (the owner's ledger). `AC` = `scripts/assess/assess_cell.py`.
  `RR` = `.claude/commands/research-run.md`. `SK` = `skills/run-pipeline_SKILL.md`. Paths are repository-relative.
- Counts use this helper, from the repository root (read-only):

```bash
q() { python3 -c 'import sqlite3,sys;print(sqlite3.connect("file:data/guidebook.db?mode=ro",uri=True).execute(sys.argv[1]).fetchall())' "$1"; }
```

### 0.2 What governs a reconciliation

1. `CLAUDE.md` section 2 rule 0: a live owner statement supersedes every prior ratified record it touches; record the
   supersession.
2. **A ruling made after this task was written**, `PS:10876-10886` (commit `40ff63ba`), also in `CLAUDE.md` section 9:
   > "when confused or dealing with presumed conflicts, interrogate the issue upon the lens of \"what does accessible design aim to accomplish, and based on that, how does this question/conflict fit into the paradigm of how best to design accessibility for people with disabilities?\"
   > that should be enough to orient and clarify"

   Recorded ACTION (`PS:10885`): "put the owner's question to it first and answer from that; say how the answer follows.
   It comes before putting a question to the owner." It applies to every contradiction listed below.
3. The three answers' own ACTION, `PS:10857`: "apply the answers; carry OD-180, OD-187 and OD-191 into the tools before a
   value is written."
4. `CLAUDE.md` rule 10: tooling ships in its own pull request, apart from research rows. Rule 3: the database changes by
   migration only; spot repairs are allowed and logged cell by cell (2026-12-07).

### 0.3 The ruling itself

`PS:10814-10858`, "Owner rulings 2026-12-26". The owner's words, `PS:10818`: **"yes to all recommendations"**.
`PS:10820`: "Each answer below is the recommendation registered under that number, as it stood."
So the registration text is part of each ruling; both are quoted under each heading. `PS:10837` marks the readings at
10838-10839 as the recorder's and unratified; 10838: "[ASSUMPTION: OD-186 counts five runs already made, so a first values
session is due once the directions held sources state are recorded and the engine reads OD-180 and OD-187; then one after
every five runs.]"

---

## 1. OD-180: a figure taken from a rule carries the rule's grade

### 1.1 The answer and its registration

- Ruling, `PS:10825`: "OD-180: option (b). A figure a source takes from a rule or standard carries the rule's grade unless
  a study confirms the figure. This replaces the default (a) that runs were told to follow, and changes computed answers
  once the engine reads it."
- Registration, `PS:10602`: "**OD-180: the source's grade or the rule's?** Example: an institute for blind people asks for a
  door threshold of at most 13 mm and marks it as taken from the Quebec building code. It shows the institute's full circle;
  read in the code itself it would show the code's weaker mark. The 2026-12-07 answer ("T2") graded such publications and
  did not say where their figures originate. Options: (a) the source's grade, as now; (b) the rule's grade unless a study
  confirms the figure; (c) the source's grade for disability organisations and institutes, the rule's for everyone else.
  The repair session's computation on a scratch copy: (b) changes the state, marker or value of 44 of 605 cells.
  Recommendation of the adjudicator and the recorder: (b). Until answered, (a) stands, and each such row names its rule so
  that any answer can be applied without rereading the sources. Full draft:
  `scratchpad/session_2026-12-24-repair-run-4-to-8/qc-report.md`."
- The draft (that file, lines 100-125; written by the repair session's adjudicator) adds: under (b), "for example the
  thresholds for blind people (parameters 6 and 24) would lose ●, and path slope for wheelchair users would no longer rest
  on the Saxon survey"; "every such figure names its norm in the row (about 110 live claims)"; and that the 2026-12-07
  answer "Did not speak of studies, such as the Saxon housing survey, whose catalogue takes most measurements from the
  German standard and did not ask residents about them." Read the whole draft before relying on its wording.

### 1.2 Earlier rulings and governance text, in date order

| Date | Where | Words | Relation to OD-180 |
|---|---|---|---|
| 2026-09-13 | PS:3126-3129 | "Sometimes code standards come from T1. If a code standard is being confirmed as genuine best practice according to studies, then the code/regulatory input can be upgraded." / "It is when a code/regulatory input does not have research backing that it gets the empty circle." | the "unless a study confirms" half |
| 2026-09-13 | PS:3162-3173 | "a `confirms` edge from a finding row to the code figure it confirms is the upgrade trigger; `tested_at` is not"; ACTION "Record the confirming relation on the row rather than asserting the upgrade in prose." (3162-3166 also says the engine rule is not built: stale, R39 is built) | mechanism of confirmation |
| 2026-09-13 | PS:3261 | "If T3-grey is the same value as T6, I think T3-grey is not T3 but T6" | re-tiering of grey that repeats a code |
| 2026-09-13 | PS:3287-3299 | a "rebuttable presumption of echo" shape; "The rebuttable-presumption shape is a proposal, not the ruling." | |
| 2026-10-21 | PS:4475 | "4. Is one confirmed clause enough to confirm a whole code? — \"no\"" | confirmation is per figure |
| 2026-10-21 | PS:4521-4523 | an absence found at the tested value confirms it | an `absent` finding row can confirm |
| 2026-10-29 | PS:4717, reading 4754 | OR-19: "Yes, presume an echo". Reading (prompt's recommended option): "a grey (T3) source that repeats a code's value is presumed to echo the code, **without being re-tiered**, and the presumption can be rebutted." | not built: register GAP-118 (no task for the engine's presumed-echo line) |
| 2026-10-29 | PS:4719 | OR-20: "No — We don't need to mine backwards for T4 to T6--whatever is given to us by them is what we accept as a matter of fiat. We are not interested in their history itself." | |
| 2026-10-29 | PS:4723 | OR-22: a study's absence of prescribed change "is simply a confirmation of the validity of those parameters/values." | |
| 2026-11-14 | PS:6909 | "that's why we have the circles: we can say something is best practice but the empty circle makes it clear that it's not academically or clinically derived" | ground the recommendation cited |
| 2026-11-14 | PS:7274, 7334 | OD-59, "does the showcased value carry the grade of its own source, or the floor of the mean of all governing sources? Recommended: its own" — answer "OD-59: yes" | "own source's" marker |
| 2026-12-06 | PS:10653 | OD-92: "Strongest verified, non-grey". (Registered as answered, not built: AC refuses such cells.) | which mark when several state one value |
| 2026-12-07 | PS:9512-9516 | "T2" — on whether a disability organisation's publication restating a norm is Co-1, T2 or T5. "[ASSUMPTION: read as the whole answer to that question and nothing wider...]" ACTION (2): the rows "keep their roots as stored; whether the norm each names ... is the root of those figures is not settled by this answer" | grades the publication, not its figures |
| 2026-12-14 | PS:9776 | answer 5: "that's tier 4/5/6, so just a weaker grade figure" | |
| 2026-12-14 | PS:9958 | "Solid circles only for high tier evidence provided." | |
| 2026-12-26 | PS:10825 | OD-180 (b) | latest; replaces default (a) |

Governance and doctrine text now:
- `governance/tier-system.md` §5: "`●` | T1, T2, Co-1, Co-2"; "`◐` | T3, T4"; "`○` | T5, T6"; "**Sources that differ:** the value
  shown carries the marker of its own source, with `⚠` only where that value's own basis is grey, unverified or thin
  (OD-59)." and "A floor claim that a verified, retrieved study confirms by absence takes that study's marker (OR-22b)."
  It has no sentence on a figure taken from a rule.
- `governance/evidence-architecture.md:90` (G1): "a T4/T5 source is assigned `GRAIN_AGGREGATE` ... **only** when its
  evidence basis is documented as traceable to T1/T2 evidence". `:102`: "**precedent counts documents; evidence counts
  roots.**" `:104`: each extracted value carries `root_id`, `root_type`, `root_ref_id`, `echo_of`.
- `governance/glossary.md:636-640` **regulatory stratum** quotes the 2026-09-13 grey ruling; `:642-644` **root**: "an
  in-corpus root is `root_ref_id` ... `root_id` points only into `external_root_registry`".
- `governance/owner-rulings-guide.md` section 2: "DPO restating a norm? | "T2" (2026-12-07, PS:9513) | ANSWERED"; "Grey that
  repeats a code value? | "Yes, presume an echo" (2026-10-29, PS:4717) | RULED". No row for OD-180 yet.

### 1.3 Records set side by side (not resolved)

- **C1. Publication grade and figure grade.** 2026-12-07 "T2" for a disability organisation's restatement of a norm
  (also `governance/glossary.md` **T2**) / 2026-12-26 (b): a figure taken from a rule carries the rule's grade. The
  registration says the first "did not say where their figures originate", and option (c) (exempting disability
  organisations) was not taken.
- **C2. Re-tiering.** "not T3 but T6" (2026-09-13) / "without being re-tiered" (OR-19 reading, unratified option text) /
  OD-180 speaks of the *figure's* grade, not the source's tier.
- **C3. Own source.** OD-59 and tier-system §5 "the marker of its own source" / (b) "the rule's grade".
- **C4. What "a figure a source takes from a rule" covers.** `_no_rule_repeat`'s docstring (AC:461-468) and `SK:409-411`
  keep a norm's figure that a source "puts forward as its own guidance" as a **claim** naming the norm; the ruling says
  "takes from a rule or standard" and does not say whether an adopted demand is taken. The register entry GAP-872 and the
  draft treat it as taken.
- **C5. The three origin cells disagree in meaning** (1.5): `echo_of` is free text with no tier and also holds study
  names; `root_ref_id` is often the source itself; `root_type='committee_assertion'` marks both a repeated rule and a
  source's own demand (for example extraction 5396, REF-01223: claim, `committee_assertion`, root = itself, no echo).
- **C6. "Unless a study confirms"** is built as a `confirms` edge with a row referent (R39); no live edge has one (1.5).
  A study named as the origin (Bartenbach 2022 on extraction 1002) is not a "rule or standard".
- **C7. Docs saying the old thing:** `SK:411` "The engine weighs it at the source's own tier; whether it should is an open
  owner question (OD-180)." and the AC:461-468 docstring / `RR:119-122` "it carries the rule's grade unless a study
  confirms it".

### 1.4 How it is handled today, from entry to display

Entry
- `RR:119-122`: "a figure a source takes from a rule or standard is recorded with the rule named in the row (`echo_of`, the
  root cells), because it carries the rule's grade unless a study confirms it". `RR:89-93`: `--figure-role`, `--root-type`,
  `--root-ref-id`, `--echo-of` are judged per row by whoever read the passage.
- `SK:403-411`: a reported figure is `finding` with `--echo-of`, `--root-ref-id` when held, `--root-type
  committee_assertion` for a rule; an adopted norm is a `claim` naming the norm in `--root-ref-id` or `--echo-of`. Nothing
  requires either cell on an adopted norm.
- `.claude/agents/second-reader.md` check 5: verifies `role` and `echo_of`; "**Do not fault `root_type` or `root_ref_id`**".
- `scripts/db.py:3912-3917` `add-extraction --root-type/--root-ref-id/--echo-of`; `db.py:13456` `insert_extraction`
  writes them; `db.py:3691` `register-root` (external roots; registry empty).
- `scripts/db.py:14630` `amend_extraction`; `_CLEARABLE_SVE = ("echo_of","root_id","root_ref_id")` (`db.py:14433`).
- `scripts/dbcore.py:550-551` `ENGINE_EXTRACTION_COLUMNS` (`figure_role, claim_type, extraction_method, claimed_value,
  claimed_unit, comparator, echo_of, root_type`): refused from change under a live determination. `root_ref_id` is not in
  the list.

Schema and views
- `source_value_extractions.root_type` CHECK (`measurement_primary`, `participatory_finding`, `committee_assertion`,
  `derived_calculation`, `untraced`); `root_ref_id` FK to `evidence_sources`; `echo_of TEXT`; `root_id` FK to
  `external_root_registry`. No column says "this figure's grade", or names the rule's tier for a rule not held.
- Views reading these: `v_value_independence` (root counts; excludes `committee_assertion`), `v_unregistered_roots`,
  `v_root_id_conflicts`. Trigger `trg_sve_retired_row_frozen` freezes retired rows. Find:
  `q "select name from sqlite_master where sql like '%echo_of%' or sql like '%root_ref_id%' or sql like '%root_type%'"`.
- `specifications` CHECKs: `marker` in ● ◐ ○ ⚠; `regulatory_stratum_only = 0 OR marker <> '●'`; a live stated or
  provisional row has a marker.

Engine (`AC`, `RULE_VERSION = "pilot-10"` at AC:133; `schemas/tier_derivation.py` `derive_tier`:77, `band`:94,
`floor_mean`:111)
- `gather_sources` AC:312: value-supplying rows (`claim`, `derived`); takes no account of `echo_of` or root on a claim.
- `_no_rule_repeat` AC:461-477: leaves out a **finding** with `echo_of` and `root_type='committee_assertion'` (no value, no
  direction). `echo_of` and `root_type` are the only origin cells the engine reads; it does not read `root_ref_id`.
- `gather_findings` AC:489, `gather_confirmers` AC:529 (direction and confirmation).
- `own(rec, confirmed_band)` AC:1309: grey → ⚠; unverified → None; else confirmed band or `band(source tier, type)`.
- `_confirmed_bands` AC:1345-1388: a confirmed row takes the floor of the mean of its confirmers' bands, and **a source
  takes the floor of the mean of its governing rows' bands** (so a per-row band already enters the source's mark).
- `determine` AC:1391: **state, `tier_basis` and `regulatory_stratum_only` come from the governing sources' tiers**
  (anchors → `stated`; code-only branch AC:~1550-1640; the proxy branch). The marker is computed per source at AC:1800-1890:
  `bands = {g: band(by_ref[g]["tier"], ...)}`, then `_confirmed_bands`, then for a shown value `own` over the stating
  sources, thin → ⚠, OD-99 and OD-92 refusals; for no value, floor mean of verified governing bands.
- The stored marker "IS A CACHE" (AC comment above the marker block): `derivation_sha` does not hash grades.

Tests
- `scripts/tests/test_assess_cell_pilot.py:1143-1211` (R39 confirmation), `:1257-1273` (REPEAT cases; "REPEAT: a study that
  confirms the rule it names still confirms it"). No case grades a claim by its named rule.

Display
- `scripts/generate/coverage_dashboard_build.py` reads none of `echo_of`, `root_ref_id`, `root_type` directly; its
  "independent origins" measure reads `v_value_independence` (`grep -n v_value_independence` in that file).
- No rendered page exists; live determinations: `q "select count(*) from specifications where retired_at is null"` → 0.

### 1.5 What the live data holds that the change would touch

Base set: live parameter rows with `figure_role` claim or derived, from a source at tier 3 or better.

```bash
B="from source_value_extractions x join evidence_sources e on e.ref_id=x.ref_id where x.retired_at is null and x.parameter_id is not null and x.figure_role in ('claim','derived') and e.tier<=3"
N="(x.echo_of is not null or (x.root_ref_id is not null and x.root_ref_id<>x.ref_id))"
```

| What | Command | Result (rows, sources, parameters) |
|---|---|---|
| base set | `q "select count(*), count(distinct x.ref_id), count(distinct x.parameter_id) $B"` | 500, 34, 92 |
| names an origin | `q "select count(*), count(distinct x.ref_id), count(distinct x.parameter_id) $B and $N"` | 120, 14, 52 |
| of those, `root_ref_id` is a held T4-T6 source | `q "select count(*), count(distinct x.ref_id), count(distinct x.parameter_id) $B and x.root_ref_id<>x.ref_id and (select tier from evidence_sources r where r.ref_id=x.root_ref_id)>=4"` | 82, 3, 41 |
| `root_type` of the 120 | `q "select x.root_type, count(*) $B and $N group by 1"` | committee_assertion 94, untraced 21, measurement_primary 5 |
| `root_type` of the other 380 | `q "select x.root_type, count(*) $B and not coalesce($N,0) group by 1"` | committee_assertion 274, measurement_primary 62, untraced 26, derived_calculation 13, participatory_finding 5 |
| `confirms` edges by referent kind | `q "select to_kind, count(*) from extraction_relations where relation='confirms' group by 1"` | prior_source 1, standard 5 |
| `confirms` edges with a row referent (the only kind that counts) | `q "select count(*) from extraction_relations where relation='confirms' and to_extraction_id is not null"` | 0 |
| external roots | `q "select count(*) from external_root_registry"` | 0 |

The named origins (command: `q "select x.ref_id, e.tier, x.echo_of, x.root_type, x.root_ref_id, count(*) $B and (x.echo_of is not null or $N) group by 1,3,4,5"`; this also
lists rows with `echo_of` set and root = self). By row count: DIN 18040 (REF-01040, T5) 55 on REF-01126; REF-01037 (T6) 17
on REF-01147; 'CEN/TR 17621:2021' 9 on REF-01203; 'Code de construction du Québec...' 9 on REF-01139; tactile paving
guidance (REF-01070, T5) 6 on REF-01223; 'ADA-ABA Accessibility Guidelines' 5 on REF-00468 (`measurement_primary`, root =
itself); DIN 4109 3 and DIN 18041 2 on REF-01119; REF-01030 (T5) 2 and REF-01038 (T6) 2 on REF-01147; SINTEF 879.201 2,
NS 11001-1 1, TEK10 §12-9 1 on REF-01156; Arrêté 2007 1; studies or own instruments: Bartenbach et al. 2022 1 (REF-01121,
T1 Co-1), 'Kanakri 2014; ...' 1 (REF-01215), 'Orden VIV/561/2010' 1 (REF-01029, root = itself), 'SIA 500' 1 (REF-01069,
root = itself), 'TSI PRM' 1.

Example rows (`q "select extraction_id,ref_id,parameter_id,comparator,claimed_value,claimed_unit,echo_of,root_type,root_ref_id from source_value_extractions where extraction_id in (1108,866,101,403,1002,4144)"`):

| id | source (tier) | param | figure | echo_of | root_type | root_ref_id | what it shows |
|---|---|---|---|---|---|---|---|
| 1108 | REF-01139 (T2) | 24 threshold | <= 13 mm | Quebec construction code | untraced | none | rule named, not held: no tier to read |
| 866 | REF-01126 (T3) | 66 path slope | <= 3 % | none | committee_assertion | REF-01040 (T5) | rule held: tier readable through `root_ref_id` |
| 101 | REF-01029 (T2) | 3 ramp | <= 8% | Orden VIV/561/2010 | untraced | itself | a rule named, root points at the repeater |
| 403 | REF-01069 (T2) | 15 | = 30 mm per m | SIA 500 | committee_assertion | itself | same |
| 1002 | REF-01121 (T1) | 10 | < 3300 K | Bartenbach... 2022 | untraced | none | the origin is a study, not a rule |
| 4144 | REF-00468 (T2) | 6 | lowest force possible | none | measurement_primary | itself | own measurement |

Claims naming no origin whose quote or setting names a standard: 5 of the 380, by a regular expression over standard
designations (REF-01069 three, REF-01068, REF-01207). This is a floor, not a reading of the rows.
Run-17 critic: six tactile figures taken from British guidance had been stored as the source's own with no origin named,
and only one of 68 REF-01223 numerical rows had `echo_of` before repair (transcripts/harness_4e06140e). Some rows name the
standard only in `setting` (rows 3917, 3947, 3954, 3987, REF-01192, a T6 source).

Engine on a scratch copy today (not a simulation of (b)): parameter 24, BLIND → `stated`, **●**, max 13 mm, governing rows
1108 and 5421 (REF-01223), direction `lower_is_better` from REF-01120. This is OD-180's own example, unchanged.

### 1.6 Earlier computations, proposals and objections

- **The "44 of 605 cells" did not simulate regrading.** The command (`scratchpad/session_2026-12-24-repair-run-4-to-8/commands.jsonl`,
  2026-12-24T16:22-16:26Z; subagent transcript `transcripts/harness_1a8664df/subagents/2026-12-24T16-13-59_other_a78933f7.jsonl`)
  took claim/derived rows of tier <= 3 sources with `echo_of` set or a foreign `root_ref_id` and **changed them into
  `finding` rows with `echo_of='x'` and `root_type='committee_assertion'`**, so that they supplied no value and no
  direction. No confirmation carve-out; rows whose named origin is a study were included. 144 of 605 cells differed on all
  listed fields, 44 on state, marker, value_min or value_max. Examples from the output: cell 6/BLIND `stated` ● 38 →
  `pending` with no value (not only "lose ●"); 24/BLIND `stated` ● 13 → `pending`; 3/A-REACH ● → ○; 66/MOB ◐ 3.0 → ⚠ 1.67.
  No computation of "keep the value, show the rule's grade" was found.
- Same session's critic (transcript a78933f7), objections: the rule-repeat exclusion still governs through the claim path
  (rows 866, 688); 60 claims of REF-01126 with root REF-01040 were left claims; the 2026-12-07 "T2" covers only a disability
  organisation's publication; OR-19 and the 2026-09-13 ruling concern grey T3 only; the engine reads `echo_of`, not
  `root_ref_id`; the per-row judgements were inconsistent. Its adjudicator drafted the three options and recommended (b).
  That session's `work/` folder holds `repair_repeats.py`, `adjudication_rows.py`, `cells.py`, `brief-notes.md`.
- Run 13 row 218 and run 9 row 2637 were left claims while OD-180 was open (`scratchpad/` work files of those runs).
- `workplan/2026-12-25-run-audit/passes/bottomup_findings.json:536`: "engine's reading of echo_of and root_ref_id follows
  from that answer".

### 1.7 Register

- GAP-872 (SW, P3, OPEN): a claim that adopts a rule's figure is weighed at the source's tier; partly answered (findings),
  the rest waited on OD-180. The only hit of `python3 scripts/db.py issues --match "OD-180"`.
- GAP-118 (OPEN): the engine's "presumed echo" report line (OR-19) has no task.
- GAP-398 (AUDT, P2): REF-00078 rows 264, 265, 271 restate SIA 500 with no root recorded.
- GAP-821 (EG, P2): two of three T2 ramp-slope figures cannot be read by the engine (rows 94, 101).
- GAP-208, GAP-209 (root registry and `v_value_independence` can contradict or ignore `root_id`), GAP-048 (view counts
  absences as roots), GAP-300 (retired-row filter of `confirms` readers unproven), GAP-403, GAP-404 (echo edges not recorded).

---

## 2. OD-187: the project may say which way is better

### 2.1 The answer and its registration

- Ruling, `PS:10831`: "OD-187: where no source says which way is better, it may be said by the project: only where every rule
  found sets the limit on the same side and no source says the opposite, with the reason written and marked as our judgment.
  Where a source says the opposite for some people, record that the groups differ and show no single value."
- Registration, `PS:10794`: "**OD-187. Where no source says which way is better, may we say it ourselves?** Rules give "a door at
  least 85 cm wide" and do not say that wider is better, and until a direction is recorded no value can be shown.
  Recommendation: yes, where every rule found sets the limit on the same side and no source says the opposite, with the reason
  written and marked as our judgment; where a source says the opposite for some people, record that the groups differ and show
  no single value. Default: only from a source."
- Drafted at `workplan/2026-12-25-resume/PLAN.md` section 6 (lines 227-230), same substance, adding "however many sources
  there are" and the example "as for very wide corridors and blind people".

### 2.2 Earlier rulings and governance text, in date order

| Date | Where | Words |
|---|---|---|
| 2026-07-21 | `decisions/DR-2026-07-21-evidence-architecture-option-a-execution.md:61-69` | "**Contested-direction safeguard (author-added 2026-07-21 after adversarial review; owner may veto).** Where a parameter's accessibility direction is population-contested ... most-accommodating selection is inapplicable: no single value is anchored, the conflict is recorded via the conflicts machinery, and the jurisdiction spread is rendered with each population's direction stated." |
| 2026-07-21 | `governance/evidence-architecture.md:122` | "anchors on the **most accommodating available value, read per the parameter's accessibility direction**"; then the same contested rule |
| 2026-09-16 | PS:3592-3598 | findings may reason a range "AS A PROXY" |
| 2026-10-29 | PS:4721, reading 4756 | OR-21: "Yes, when it first arises". Reading: "when a direction is contested, a direction is recorded for each lens, once the case first arises. The query that finds the case returns nothing today, so nothing is built now." |
| 2026-10-29 | PS:4616, 4626 | OR-2 "Branches, and an empty headline when all are conditioned"; OR-6 "Stated and divergent, with a synthesis approach — We make the dispute transparent. ..." |
| 2026-10-30 | PS:4853, ACTION PS:4866 | best practice is the most accommodating value "in the direction recorded for the parameter"; ACTION (6): "Mint rest-landing spacing as a parameter ..." (the clause "with its direction recorded from an admitted source and not hand-set", as `governance/pipeline-contract.yaml` cites it, sits in this ACTION item, about that one parameter) |
| 2026-11-14 | PS:6889 | "remember that value direction of parameter matters. the minimum in some contexts may be the highest allowable number in absolute terms" |
| 2026-11 | PS:8020 | OD-71 answered: "`direction_ref_id` and `term_aliases.observation_id` become provenance only or are dropped" |
| 2026-12-14 | PS:9780 | answer 9: "side by side as it's contextual/conditional" (recorder's reading, PS:9792: opposed needs are shown side by side; "no shared-space value is computed") |
| 2026-12-14 | `governance/owner-rulings-guide.md` §4, row OD-144 (reading, unratified) | no direction → "the headline is empty and carries no ●"; "recording the direction is owed judgment work" |
| 2026-12-26 | PS:10831 | OD-187 (latest) |

Governance, instruction and code text now:
- `governance/pipeline-contract.yaml:84-95` `base-direction-from-source`: "A parameter's accessibility direction is recorded
  from an admitted source that holds an extraction for the parameter (base_parameters.direction_ref_id, migration 122),
  never hand-set." `check: null`; held by the writer.
- `RR:79-84`: "A parameter's direction is set only from a source that states it (`set-parameter-direction --ref-id`), never
  from an inference; if none does, it stays empty. ... A rule that only sets a least or a most value does not state one. A
  direction cannot be changed once set: use `--dry-run`, and have the second reader confirm the sentence first. If another
  source says the opposite for some group, record `contested`, with both groups and both sources in the reason."
- `SK:114-119`: "a direction with no source is refused"; directions set before that rule carry none, and "whether it is
  backfilled, and whether `contested` takes a source, are open owner question 7 of the 2026-11-06 round-3 adjudication"
  (the question: `workplan/2026-11-06-run-pipeline-round-2-adjudication.md:96-107`, restated in round 3).
- `SK:482-486`: no direction and a value either way would give → `pending`, no marker (OD-144); a NULL `direction_ref_id`
  is history.

### 2.3 Records set side by side (not resolved)

- **C8. Source or project.** OD-187 "it may be said by the project" / `pipeline-contract.yaml:88` "never hand-set", `db.py`
  refusing a direction without `--ref-id`, `RR:79-80` "never from an inference", `SK:115-116`.
- **C9. A least-or-most rule.** OD-187 lets one-sided rules ground a judgment / `RR:82-83` "A rule that only sets a least or a
  most value does not state one" (true of a *source* stating; the judgment path is not mentioned anywhere in RR or SK).
- **C10. "Every rule found sets the limit on the same side."** The data also holds `=`, `between`, `approx` and no comparator
  on rule rows (2.5). The ruling does not say what counts as a rule (tiers 4-6 only, or any tier), as "found" (held rows
  only, or after a search), or how `=` and ranges count.
- **C11. "No source says the opposite."** No cell records that a sentence opposes a direction; it is read from prose.
- **C12. "Record that the groups differ."** `base_parameters.accessibility_direction='contested'` is one value per parameter /
  OR-21 reading: "a direction is recorded for each lens" (not built) / the `conflicts` table (keyed parameter and two
  groups; `db.py add-conflict`) is the DR's "conflicts machinery"; the engine does not read it
  (`grep -c conflicts scripts/assess/assess_cell.py`).
- **C13. "Show no single value."** Engine: `contested` gives no value for **every** lens of the parameter (AC:980), not only
  for the groups that differ; `governance/evidence-architecture.md:122` wants the spread shown "with each population's
  direction stated" (no column holds one).
- **C14. Irreversible.** A direction cannot be changed by any verb (`db.py:9755` docstring) / a project judgment made "where
  no source says" can later meet a source that says otherwise (GAP-640, GAP-1037, GAP-125). Five earlier inference
  directions were unset by hand on 2026-12-24, and two sources re-pointed by hand today (2.6).
- **C15. Marked as our judgment.** No column says whose a direction is. `direction_ref_id` NULL already means "history
  before the source rule" (`SK:116-118`, `pipeline-contract.yaml:92-94`); the dashboard counts only directions with a ref.
- **C16. Planned redesign.** `workplan/2026-11-12-bidirectional-pipeline/tasks/T-136-base-grounding-absorbed.md:60-72`
  (planned, not built; `REMEDIATION-WORKPLAN.md:183` marks it tooling, not for Sonnet): quote and locator columns for a
  direction, `direction_ref_id` demoted to provenance (OD-71), the `--ref-id` refusals removed. GAP-259 carries the FK.

### 2.4 How it is handled today, from entry to display

Entry
- `scripts/db.py:3272-3289` CLI `set-parameter-direction` (choices from the schema CHECK).
- `db.py:9755-9842` `set_parameter_direction`: refuses no rationale; refuses no `--ref-id` ("recorded FROM an admitted source
  (ledger 2026-10-30, ACTION 6), never hand-set"); the source must be admitted and hold a live extraction for the parameter
  (any role); refuses a second statement; `contested` is stored with one ref.
- `RR:79-84` (above). `scratchpad/session_2026-12-26-directions-from-sources/reader-brief.md`: the second reader's test used
  today ("It does not state it when it only sets a least or a most value, even with a reason...").
- `db.py:2500-2560` `insert_conflict` / CLI `db.py:4540` `add-conflict` (parameter, two sides each in the three lenses,
  status, evidence; one per parameter and pair).

Schema
- `base_parameters.accessibility_direction` CHECK (`higher_is_better`, `lower_is_better`, `contested`), requires
  `direction_rationale` (migration 078); `direction_ref_id` FK `evidence_sources` (migration 122). Nullable. No per-lens
  direction, no "who judged". No view or trigger reads either column
  (`q "select name from sqlite_master where type in ('view','trigger') and sql like '%accessibility_direction%'"` → none).

Engine
- AC:1705-1735 reads direction and ref from `base_parameters`; `compose_value` AC:846, direction at ~AC:970-990: `None` →
  no value, note names `set-parameter-direction`; `contested` → no value; higher → the largest floors; lower → the smallest.
- AC:1736-1750 `pending_for_direction` (OD-144): state `pending`, no marker.
- AC:1912-1913 report carries `accessibility_direction`, `direction_ref_id`; `gap_account` AC:2009-2045, 2124-2132 writes the
  remedy ("...from an admitted source that holds a finding for the parameter: db.py set-parameter-direction ... --ref-id").
  These gap texts would also be callers of a changed rule.

Tests
- `scripts/tests/test_run_pipeline_refusals.py:668-680` section A6 (D01 refuses with no `--ref-id`; D02 refuses a source with
  no row; D03 stores the ref), `:2426-2539` section C (E01, E03). `test_assess_cell_pilot.py:60,1149` use `contested` fixtures.
- `test_run_pipeline_refusals.py:365-392`: fixtures look for or make direction-less parameters.

Display
- `scripts/generate/coverage_dashboard_build.py:114-116` "Parameters whose accommodating direction comes from a source":
  `accessibility_direction IS NOT NULL AND direction_ref_id IS NOT NULL`; text "taken from an admitted source".


### 2.5 What the live data holds

| What | Command | Result |
|---|---|---|
| active parameters by direction and whether a source is pointed at | `q "select accessibility_direction, direction_ref_id is null, count(*) from base_parameters where status='active' group by 1,2"` | none 122; contested with ref 3; higher with ref 5; lower with ref 12; lower without ref 2 (parameters 3 and 12, history) |
| direction-less parameters that hold a verified figure | `q "select count(*) from base_parameters where status='active' and accessibility_direction is null and parameter_id in (select parameter_id from source_value_extractions where retired_at is null and extraction_status='verified')"` | 121 |
| rationales left as "No direction is set..." | `q "select parameter_id from base_parameters where direction_rationale like 'No direction is set%'"` | 5, 48, 63 (direction NULL; the text is an inference) |
| the three contested | `q "select parameter_id, direction_ref_id, direction_rationale from base_parameters where accessibility_direction='contested'"` | 4 corridor width (REF-01147), 7 reverberation time (REF-01060), 49 kerb height (REF-01128) |
| conflict records on them | `q "select conflict_id, parameter_id, status from conflicts where parameter_id in (4,7,8,49)"` | 7: CONF-0002 PROPOSED; 49: CONF-0003 PROPOSED; 4: only CONF-0004, RETIRED, about a different matter; 8: RETIRED |

Which side the numeric claim rows of direction-less parameters set (by comparator only; a floor on how mixed it is, since it
ignores what the rows say):

```bash
q "select s, count(*) from (select parameter_id, group_concat(distinct coalesce(comparator,'none')) s from source_value_extractions x join evidence_sources e using(ref_id) join base_parameters p using(parameter_id) where x.retired_at is null and p.status='active' and p.accessibility_direction is null and x.figure_role in ('claim','derived') and x.claim_type in ('numerical','range') and e.superseded_by_ref_id is null and e.tier>=4 group by parameter_id) group by 1 order by 2 desc"
```

With rows of tiers 4-6 only: 108 parameters have such rows; 19 only `>=`, 15 only `<=`; the other 74 hold `=`, `between`,
`approx`, `>`, `<` or both sides (13 of them hold both `>=` and `<=`, with or without others). Over all tiers (drop
`and e.tier>=4`): 119, of which 22 only `>=`, 14 only `<=`.

Examples:
- Parameter 9 door width now has a direction (`higher_is_better`, REF-00468, extraction 4152, a `finding`: "A wider clear
  opening than current ADA-ABA standards 815 mm (32 in.) would improve usability."). On a scratch copy: 9/MOB `stated` ●, min
  860 mm.
- Parameters refused by today's readers because sentences only set a least or most value or say one size is too small
  (`sessions/session_2026-12-26-directions-from-sources.md:35`): "contrast (8), distance of a control from a corner (89),
  cross slope (34), sound of a hand dryer (85), reflectance of walls and ceilings (79)". Of these, 89 has `=`, `>=` rows; 34
  has `<=`; 8 has `>`, `>=`, `=` and none; 79 has `>=`, `between` and none; 85 has no claim or derived row
  (`q "select comparator, count(*) from source_value_extractions where retired_at is null and parameter_id=89 and figure_role in ('claim','derived') group by 1"`).
  The session's reader and critic also gave other grounds: noise (14) a definition covering all sound, contrast (8) rows on
  different scales, reach height (25) a band (a reader called it contested).
- Contested: extraction 1599 (REF-01147) "il vaut mieux prévoir un passage utile plus large" / extraction 1265 (REF-01139)
  "Une zone de déplacement très large peut nuire à l’orientation."
- Parameters that hold width and length, or other unlike quantities, as one: GAP-865 (91, 94, 95 and others);
  `workplan/2026-12-25-resume/PLAN.md` step 4: corridor width with a direction set on a copy still gave no value because
  straight corridors, turns and passing places are one quantity.

### 2.6 Today's session and earlier proposals, objections

- `scratchpad/session_2026-12-26-directions-from-sources/` (README.md, critic-report.md, qc-report.md, directions.json,
  engine-trial.json, three packets and answers, spot-repairs.jsonl, issues.jsonl). Ten directions recorded (parameters 9, 30,
  107, 15, 78, 26, 99, 109 higher or lower; 4 and 7 contested). Reader verdicts over 45 entries: 31 "does not state", 11
  "states", 3 "contested" (ids 4, 7, 25). About 90 parameters were never proposed. Critic findings 900-910. Engine on the
  corrected copy, 25 cells: 9/MOB >= 860 mm, 9/BLIND 1200; 4 and 7 no value (contested); 6/MOB takes a 9 N pinch value;
  68/MOB shows 0 mm without its tolerance; 9/BLIND shows 1200 as an upper bound because extraction 1107 has `=`; 15/BLIND and
  78/BLIND have lower above upper → no value.
- Hand repairs that day (`spot-repairs.jsonl`): parameter 9 higher → contested → higher again (on a second reading "no source
  says that a wider clear opening is worse for a group"); `direction_ref_id` of 6 and 68 re-pointed.
- Earlier unsetting: the repair of 2026-12-24 removed inference directions on parameters 4, 5, 9, 48, 63 by hand
  (`scratchpad/session_2026-12-24-research-run-3-parameter/spot-repairs.jsonl`, `...-run-4-can-fr/`), reason: "the rationale
  says 'Inference, not a statement of the source', and a direction is set only from a source that states it".
- Attestation of run 12: a first direction reason "presented the run's own conclusion as the words of the Singapore code".
- The critic of the pre-ruling `RR` edit (transcript `transcripts/harness_88a30a3a/subagents/2026-12-26T00-00-52_other_aaaeb9e3.jsonl`)
  objected that the run instruction would have let a contested parameter be set one way; fixed to "record `contested`".
- `workplan/2026-12-25-run-audit/PLAN.md:789` "A-16 | Replace a parameter's direction or its kind's warrant" listed as not done.

### 2.7 Register

GAP-640 (OPEN, P3: `set-parameter-direction` refuses restating; five sessions, hand fixes), GAP-1037 (OPEN: no verb changes a
direction or its source), GAP-125 (OPEN: warrant checked for form only; write-once), GAP-097 (EG, P1: parameters 4-11 had no
direction), GAP-389 (OPEN: no verb corrects `direction_rationale`), GAP-067 (notes on parameters 4-12 false), GAP-259
(`direction_ref_id` FK against OD-71), GAP-674 and GAP-755 (kerb figures; contested kerb direction), GAP-865, GAP-957 (no
access need for intelligible sound; reverberation figures filed under A-NOSOUND), GAP-103 (cited in AC comments on parameter 4).

---

## 3. OD-191: a statement on a provision may be marked verified

### 3.1 The answer and its registration

- Ruling, `PS:10835`: "OD-191: a statement on a provision may be marked verified, once the second reader is shown the
  statement's words and the provision it is filed under."
- Registration, `PS:10810`: "**OD-191. May a statement about what a building must provide be marked verified, as a figure can?**
  Today none can: every such statement stays preliminary even where its source was read whole and a second reader checked it,
  so a source holding only such statements never counts as covered. Recommendation: yes, once the second reader is shown the
  statement's words and the provision it is filed under (today the check compares neither). Default: they stay preliminary."

### 3.2 Earlier rulings and records, in date order

| Date | Where | Words |
|---|---|---|
| 2026-10-29 | PS "Owner rulings 2026-10-29 (second)" OR-11a (as cited by `db.py:12438` and `pipeline-contract.yaml:250`) | "Yes, require a full-scope scan" |
| 2026-10-30 | PS:4832 | "...covered means that the source that has been listed in the database has been read and had information extracted from it then verified" (before provision rows existed) |
| 2026-12-07 (sixth) | PS:9598-9608 | "you can reserve the term parameter for quantitative so long as we ensure that the term provision is being used for qualitative/spatial?" |
| 2026-12-09 | PS:9721 | "...it's evidence? just add a column if need be?" Reading 1 (recorder's, unratified), PS:9724: a statement is "an extraction, with its locator, quotation, verification status and translation pairing" |
| 2026-12-25 | findings 697, 716 (`governance/glossary.md:684` **verified**) | "An extraction's `extraction_status = 'verified'`: the figure was checked against a recorded full-scope reading, by a second reader who did not write it" |
| 2026-12-25 | `workplan/2026-12-25-run-audit/PLAN.md:790`, `:842-844` | "A-18 \| Verified for statements about provisions \| The owner's (OD-187)." with "*Default:* they stay preliminary." (that number was never registered; the question became OD-191) |
| 2026-12-26 | PS:10835 | OD-191 (latest) |

### 3.3 Records set side by side (not resolved)

- **C17.** OD-191 allows the mark / `SK:365-366` "the row is not marked `verified` until a reading's coverage of a provision can
  be recorded" / `db.py:12437-12447`, `db.py:13488-13491`, `verified_scan_integrity.py` docstring and SQL, and the test
  oracle's comment (`test_run_pipeline_refusals.py:2782`) all say never.
- **C18. Coverage.** The present refusal's ground is that no reading can be recorded as covering a provision (`record-scan`
  records parameters only) / the ruling states only one condition, the second reader's view / `_covering_scan`
  (`db.py:12409-12423`) already treats any catalogue reading of the source as covering a provision row, with no
  `catalogue_version` bound.
- **C19. "Shown" and "compared".** "the second reader is shown the statement's words and the provision it is filed under"; the
  registration adds "(today the check compares neither)". The gate compares six cells and neither `claim_text` nor
  `provision_term_id` (3.4). Whether "shown" requires the gate to compare them is not said.
- **C20. Word.** Glossary **verified** says "the figure"; `second-reader.md` speaks of figures throughout.

### 3.4 How it is handled today, from entry to display

Entry
- `db.py:13456` `insert_extraction` (`--provision-term-id`; refusals in its docstring: term must exist, `claim_type`
  qualitative/framework/absent, no unit or comparator, catalogue reading required); refuses `verified` at insert
  (`db.py:13705-13708`). `_refuse_figure_on_provision` `db.py:12426-12434`. Schema CHECKs: parameter XOR provision term;
  provision rows only qualitative, framework, absent. `provision_term_id` takes any `terms` row (glossary §7 item 58 open).
- `claim_text` and `provision_term_id` cannot be amended in place (`_NOT_AMENDABLE_SVE`, `db.py:14411`): a wrong one is
  retired and rewritten (`RR:115-116`).
- `record-scan` (`db.py:11020`): catalogue (no provision dimension) or targeted at a parameter.
- `RR:94-99` groupless figures **and statements** get groups before the second reading; `RR:123-133`: rows are written
  preliminary; "Mark verified the figures found right" (figures only).

The second read
- `.claude/agents/second-reader.md` (model opus): 10 checks written for figures (quote; value/unit/comparator; "the subject is
  what the figure measures"; setting; role and `echo_of`; English; groups; harm; measurement). Packet: "one object per figure"
  with `id`, the six cells, "and beside them the quote, its place, the subject, the English, the group links ... relations,
  `echo_of`, `root_type`, `root_ref_id`, `measurement_paradigm`, `device_class` and `harm_finding`". No field for a provision;
  answer fields list none. The word "provision" does not occur (`grep -c -i provision .claude/agents/second-reader.md` → 0).
- In practice run 17's packets carry `subject` and `definition` (the term's name and definition) with the quote for statement
  rows (e.g. row 5365, subject "firm and even path surface"; `scratchpad/session_2026-12-26-research-run-17-low-vision-and-failures/work/again_1.json`).

The gate
- `db.py:14579` `_READ_CELLS = {"claimed_value","claimed_unit","value_as_written","comparator","figure_role","setting"}`.
  `_unread` `db.py:14582-14586`: changing one of them puts a verified row back to preliminary.
  `_read_as_right` `db.py:14589-~14628`: the report under `scratchpad/` says `{"id":N,"ok":true}` and names a packet whose six
  cells equal the row. On a live provision row `claimed_unit`, `value_as_written`, `comparator` are NULL.
- `amend_extraction` `db.py:14705-14712`: `verified` calls `_require_full_scan_for_verified` then `_read_as_right`.
- `db.py:12437-12463` `_require_full_scan_for_verified`: `parameter_id` NULL → refused. For figures it checks
  `text_scope='full'` only, not `method` (a `pre-screen` full reading passes).

Readers
- `scripts/audit/verified_scan_integrity.py:~55-70`: any verified provision row is VERIFIED-WITHOUT-FULL-READING
  (`x.parameter_id IS NULL OR NOT ...`). Registry rule: `pipeline-contract.yaml:240-251` `verified-reading` (speaks of
  "covers its parameter").
- `coverage_dashboard_build.py:93` FULL = `text_scope='full' AND method='full-read'`; `:100-101` COVERED (every live row of
  the source verified or absent-confirmed, **statements included**); `:155-156` "Extractions verified"; `:174`
  "Extractions about provisions, which cannot go further than synthesis".
- `AC:399-412` reads only `contradicted`; `specifications` takes parameters only, so no determination is affected.
- No view or trigger reads `extraction_status`
  (`q "select name from sqlite_master where type in ('view','trigger') and sql like '%extraction_status%'"` → only
  `trg_sve_retired_row_frozen`, which lists columns).
- `SK:537-541`: "covered" means read, extracted and verified.

Tests
- `test_run_pipeline_refusals.py:551-617` V01-V06c (the verified gate, figures only; no case covers a statement row);
  `:2779-2793` oracle "A provision row ... is never `verified`" and the
  `CLASSES` SQL with `x.parameter_id IS NULL OR NOT`.

### 3.5 What the live data holds

```bash
P="from source_value_extractions x where x.retired_at is null and x.provision_term_id is not null"
```

| What | Command | Result |
|---|---|---|
| statement rows by status and kind | `q "select extraction_status, claim_type, count(*) $P group by 1,2"` | preliminary, qualitative: 2,365 (none verified) |
| retired statement rows | `q "select count(*) from source_value_extractions where provision_term_id is not null and retired_at is not null"` | 98 |
| sources, terms | `q "select count(distinct ref_id), count(distinct provision_term_id) $P"` | 50, 356 |
| roles | `q "select figure_role, count(*) $P group by 1"` | claim 1,719, finding 636, condition 10 |
| harm-marked | `q "select harm_finding, count(*) $P group by 1"` | 343 marked |
| with value and setting; unit, comparator | `q "select count(claimed_value), count(claimed_unit), count(comparator), count(setting), count(*) $P"` | 2365, 0, 0, 2365, 2365 |
| on a source with a full catalogue reading that is a full read | `q "select count(*) $P and x.ref_id in (select ref_id from source_scans where mode='catalogue' and text_scope='full' and method='full-read')"` | 2,365 (all) |
| on a source not VERIFIED | `q "select e.verification_status, count(*) from source_value_extractions x join evidence_sources e using(ref_id) where x.retired_at is null and x.provision_term_id is not null group by 1"` | none |
| with no group link | `q "select count(*) $P and not exists (select 1 from v_live_lens_links k where k.extraction_id=x.extraction_id)"` | 1 |
| sources holding only statements | `q "select count(*) from (select ref_id from source_value_extractions where retired_at is null group by ref_id having count(parameter_id)=0)"` | 4 |
| sources read in full, all figures verified, held out of "covered" only by statements | `q "select count(*) from evidence_sources where superseded_by_ref_id is null and ref_id in (select ref_id from source_scans where text_scope='full' and method='full-read') and ref_id in (select ref_id from source_value_extractions where retired_at is null and provision_term_id is not null and extraction_status not in ('verified','absent-confirmed')) and ref_id not in (select ref_id from source_value_extractions where retired_at is null and parameter_id is not null and extraction_status not in ('verified','absent-confirmed'))"` | 41 |
| sources covered today | `q "select count(*) from evidence_sources where superseded_by_ref_id is null and ref_id in (select ref_id from source_scans where text_scope='full' and method='full-read') and ref_id in (select ref_id from source_value_extractions where retired_at is null) and ref_id not in (select ref_id from source_value_extractions where retired_at is null and extraction_status not in ('verified','absent-confirmed'))"` | 3 |

Answers already on file: a walk over `scratchpad/*/**/*.json` files with a top-level `rows` list finds 855 live statement ids
answered `"ok": true` at least once, 216 of them in an answer naming a packet. These were given before the ruling; whether each
reader was shown the term, and whether the row has changed since, was not checked. Re-run:

```bash
python3 - <<'P'
import json,glob,sqlite3
c=sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True)
p={r[0] for r in c.execute("select extraction_id from source_value_extractions where retired_at is null and provision_term_id is not null")}
a,b=set(),set()
for f in glob.glob('scratchpad/*/**/*.json',recursive=True):
    try: d=json.load(open(f))
    except Exception: continue
    if isinstance(d,dict) and isinstance(d.get('rows'),list):
        ok={r['id'] for r in d['rows'] if isinstance(r,dict) and r.get('ok') is True and r.get('id') in p}
        a|=ok
        if d.get('packet'): b|=ok
print(len(a),len(b))
P
```

Examples (`q "select extraction_id, ref_id, provision_term_id, claimed_value, setting from source_value_extractions where extraction_id in (567,568,4701)"`):
567 (REF-01120, TERM-128 two-senses principle): "Alarmierung von Beschäftigten mit Seh- oder Hörbehinderungen";
568 (REF-01120, TERM-026 vibrotactile alert); 4701 (REF-01072, TERM-048 circulation route): "Ingen niveauspring, trapper, eller trin".

### 3.6 Earlier patch and the objections to it

- `workplan/2026-12-25-resume/PLAN.md` step 2a (lines ~100-106) and appendix (from line 253): a diff that (i) removes the
  always-fail for provision rows in `verified_scan_integrity.py`, (ii) removes the refusal in
  `_require_full_scan_for_verified` and adds an "its provisions" message, (iii) edits the `insert_extraction` docstring,
  (iv) rewrites the test oracle. Its ground: the 2026-10-30 "covered" quote, on an `[ASSUMPTION]` that it covers statements.
- Lines 6-10 of the same file: not applied, because "the audit of 25 December had classed the verified mark for provision
  statements as the owner's question, and the mark's check compares neither a statement's words nor its provision. It is now
  OD-191".
- The critic (transcript `...aaaeb9e3.jsonl`, final report; a subagent, scratch copies) read a working diff with the change
  applied:
  - finding 2: the question was never asked and the default was the opposite; the quote relied on predates provision rows;
    the only text giving a statement a "verification status" is the recorder's unratified reading. Withheld for the owner
    (now answered).
  - finding 3 (sustained, medium): row 567 was marked verified on scratch with a packet holding only `id` and the six cells
    and a self-written answer; three of the six are NULL on every statement row; `claim_text` and `provision_term_id` are
    never compared; `second-reader.md` names no provision. "This is the figure rule's existing weakness, now extended to
    every live provision row on a source read whole." What would reach the book: dashboard "Extractions verified" and
    covered measures; no determination or page.
  - finding 5 (low): a `pre-screen` reading at `text_scope='full'` warrants `verified`; for a statement no version bound
    applies. No live verified row rested on one (`PLAN.md:9-10`, "Found and left for the next tooling pass").
    Sources with only a pre-screen full catalogue reading:
    `q "select count(distinct ref_id) from source_scans s where mode='catalogue' and text_scope='full' and method='pre-screen' and not exists (select 1 from source_scans f where f.ref_id=s.ref_id and f.text_scope='full' and f.method='full-read')"`.
  - finding 6 (low): that diff's new test cases V07/V07b switch themselves off once no unverified statement row remains.
    They are not in the file today (`grep -c V07 scripts/tests/test_run_pipeline_refusals.py` → 0) nor in the appendix patch.
  - also found: nothing else reads the mark (no view or trigger); a verified row changed afterwards returns to preliminary;
    `add-extraction` still refuses `verified` at insert.

### 3.7 Register

GAP-602 (SW, P3, OPEN: verified refused for provision rows; `sessions/session_2026-12-26-directions-from-sources.md:43`: "it
waits on OD-191"). GAP-990 (CLOSED-FIXED, commit 0057e8c2: verified only against the packet the reader was given). GAP-968
(rows a second reader found filed under a subject they do not state, set back to preliminary). GAP-099 (`v_scan_ledger` counts
a pre-screen as a full reading).

---

## 4. What the three share

- **Order.** `PS:10857`: all three "before a value is written". `PS:10838` (unratified): the first values session (OD-186,
  `PS:10830`) waits on recorded directions and the engine reading OD-180 and OD-187.
- **Other answered, unbuilt rules that also gate values** (the engine refuses rather than decide): OD-92 and OD-99/OD-100
  (AC:1800-1890; owner-rulings-guide: "ANSWERED, not yet built"); OR-19 presumed echo (GAP-118); OR-21 per-lens direction.
- **One engine, one stored rule version.** A change in what `determine` returns touches `RULE_VERSION` (AC:133) and
  `derivation_sha`; K01 (`scripts/tests/test_db_integrity.py`) recomputes live determinations; there are none live today
  (8 retired: `q "select count(*) from specifications where retired_at is not null"`), so no stored answer changes.
- **Schema.** None of the three has a column made for it: no per-figure grade, no "our judgment" mark or per-lens direction,
  no provision dimension on `source_scans`. `CLAUDE.md` section 4 (one value per cell, a column per kind of fact) and rule 5
  (point, do not copy) govern any new one; schema changes are numbered migrations, apart from data.
- **Instruction text is part of the tools** and already says different things: `RR` applies OD-180 to recording, does not
  apply OD-187 or OD-191; `SK` still calls OD-180 open and statements unverifiable.
- **Live runs.** Hourly runs write rows while tooling changes (`PS:10860-10872`); `RR` is what they read.
- **Figures that move.** Any count in this dossier is as of the commit in 0.1.
- **Gates for a tooling diff** (from `CLAUDE.md`, not run by this collection): `scripts/preflight.sh`,
  `python3 scripts/run_checks.py --selftest`; a touched `decisions/` or `sessions/` path needs an attestation; `governance/`
  text changes are callers to sweep (`grep -r`, since the Grep tool hides frozen folders).

## 5. Looked for and not found; not read

Not found
- No owner words that define "a rule or standard" for OD-180, or say what a figure shows when the rule is named but not held.
- No computation of OD-180 (b) that keeps the value and changes the grade.
- No owner words on how a project judgment of direction is marked, or on whether it may later be replaced.
- No owner words on per-group display for a contested direction beyond OR-21, answer 9 (2026-12-14) and OD-187.
- No decision record under `decisions/` naming OD-180, OD-187 or OD-191 (`grep -rl "OD-180\|OD-187\|OD-191" decisions` → none).
- No attestation whose text settles any of the three (`grep -rl "OD-180" attestations` finds the repair session's and run 9's, both as open).
- No view reads `verified`, direction, or grades a figure.

Not read, or read in part
- `audits/` and `references/audits/` (files dated 2026-04/05; names listed only).
- Most sessions and transcripts: read only the passages that a search for the OD numbers and terms reached, the reports named
  above, and the two critic reports. Owner messages in `transcripts/` were not re-read to settle wording; every owner quote
  here is as the ledger or the cited file records it.
- `workplan/2026-12-25-run-audit/` beyond the lines cited; `UNIFIED.md`, `CRITIC.md` seen as search hits only.
- `governance/evidence-methodology.md` and `tier-system.md` outside §5; `references/methodology/value-genealogy-worked-example-corridor-width.md`.
- `scripts/db.py` outside the functions cited; `derive-extraction` and `relate-extraction` paths only in part.
- The rows themselves: no origin, direction or statement row was re-read against its source.
- No check, test or selftest was run by this collection; engine trials were on a scratch copy and wrote nothing to the
  repository.
