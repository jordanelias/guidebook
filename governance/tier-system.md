# Tier system — canonical definition

**Status:** OPERATIVE — 2026-05-25; amended 2026-07-20 (§8–§10 added; §3 binary rule superseded).
**Source decision:** Owner directive 2026-05-25 ("t2>t3 this is enshrined") closing GAP-273 and resolving GAP-296; owner directive 2026-07-20 (weighted-strength anchoring) enshrined by `decisions/DR-2026-07-20-weighted-strength-anchor-model.md`, closing GAP-298 and GAP-299.
**Supersedes:** drift between PI v10.14 standing rule #9 step 5 implicit usage and the guidebook-auditor skill's §4.1 explicit ladder (skill since deleted; git history).

---

## 1. The ladder

The Guidebook's evidence tiers run T1–T6 with two parallel community-knowledge tracks (Co-1, Co-2). Outer ranks are not "higher quality" in a vacuum — they answer different questions. **Tier number reflects what kind of claim a source can anchor, not how good the source is.**

| Tier | Evidence character | Typical `evidence_type` | What it can anchor |
|---|---|---|---|
| **T1** | Primary research with intervention-level or biomechanical control on the parameter under design | `clinical`, occasionally `grey` for unpublished primary | Best-practice claims that turn on physiological / behavioural / biomechanical mechanism |
| **Co-1** | Disability-led lived-experience publications — DPOs, named-org Deaf / blind / wheelchair-user / mental-health / autism-organisation outputs; CRPD Art. 4.3 consultation outputs. Co-1 only where the record names the co-production on retrieved proof (D-0178, OD-51); an organisation's restatement of a norm is T2 (owner, 2026-12-07) | `co1` | Best-practice claims that turn on user-stated preference, dignity, autonomy, or self-determined accommodation. Co-1 ranks alongside T1 because primary-research evidence and lived-experience evidence are non-substitutable on different claim types |
| **T2** | Community-consensus synthesis above primary studies but below international standards. Two streams: (a) systematic reviews / meta-analyses; (b) named-organisation evidence-based standards (DPO guidelines, professional-body standards) | `sr_meta`, `standard_eb`, occasionally `co2` for community-of-professional synthesis | Best-practice claims that turn on synthesised evidence across multiple primary studies, OR on professional-body / DPO position |
| **Co-2** | OT / professional-body CPGs (CAOT, AOTA, RCOT, COTEC, WFOT, national equivalents) | `co2` | Best-practice claims that turn on clinical-professional consensus on rehabilitation or activity-of-daily-living adaptation |
| **T3** | Clinical primary research at lower control level (cross-sectional, observational, qualitative, single-centre) plus grey-literature primary research | `clinical` (predominant), `grey`, occasionally `standard_eb` for specialised technical guidance | Supporting evidence for best-practice claims; rarely the sole basis |
| **T4** | International standards (ISO, IEC, CEN, BSI PAS, EN 81-70, EN 17210, etc.) — published by international bodies; legally significant within their adoption scope | `standard_eb` (predominant) | Code-baseline citations of international harmonisation; anchors best-practice claims at its marker (§5, §8); re-grained (`evidence-architecture.md` G1) if the standard itself rests on T1/T2 evidence |
| **T5** | National beyond-code frameworks — best-practice guidance issued by national bodies but not legally enforced (BS 8300, DIN 18040 draft, Boverket BBR advisories, national CPGs scoped to BE) | `national_fw` (predominant), `standard_eb` | Code-baseline citations at national best-practice tier; anchors best-practice claims at its marker (§5, §8); re-grained (`evidence-architecture.md` G1) if the framework rests on T1/T2 evidence |
| **T6** | Statutory code — legally enforceable national / sub-national accessibility code (ADA, AS 1428.1, NZS 4121, EN 81-70 when adopted as legal compliance, NZ Building Code D1/AS1, Approved Document M Vol 2, AS/NZS, GB 50763, MLIT barrier-free law, etc.) | `code` | **Code-baseline citations.** Tier 6 establishes regulatory floor. Superseded by §8 + Option A (2026-07-21): T6 anchors a **○ "best practice as currently known"** claim (§5), flagged code-derived; the convergence of multiple T6 codes on a value is convergence-not-evidence (see §3), retained as the honesty rule |

## 2. sr_meta placement — T2, not T3

The decision: systematic reviews and meta-analyses sit at **Tier 2** alongside named-organisation evidence-based standards.

The reasoning, in declining priority:

1. **PI v10.14 standing rule #9 step 5 reading** (its text before 2026-12-14; git history). Rule #9 step 5 enumerates "Tier 1 / Co-1 / Tier 2 / Co-2 / Tier 3 evidence" with T4 / T5 explicitly excluded ("Tier 4 international / Tier 5 national-recommended excluded at this step"). The natural reading positions T2 as the synthesis-tier above T3 primary clinical work and below international standards. SR / meta-analysis is the canonical example of synthesis above primary studies.
2. **Evidence-type homology.** T2's other occupants (`standard_eb` from named DPOs / professional bodies) are themselves synthesis-tier — they aggregate primary evidence into a consensus position. SR / meta-analysis aggregates primary evidence into a statistical consensus position. Same epistemic move, different machinery.
3. **Citation behaviour.** When a Guidebook claim cites both an SR and a primary clinical study, the SR is treated as the warrant-source and the primary study as one of the inputs the SR weighed. The warrant-source must rank above the input-source. SR > primary clinical.
4. **GRADE alignment.** The GRADE framework places systematic reviews / meta-analyses of RCTs at the top of the evidence-quality hierarchy. The Guidebook does not adopt GRADE wholesale (the Guidebook reads built-environment claims rather than treatment-effect claims), but the synthesis-above-primary principle is the same.

The four sr_meta rows previously sitting at T3 are migrated to T2 by `scripts/migrations/data_20260525070000_sr_meta_t2_canonicalization.sql`.

**Scoping reviews and conceptual/framework papers are T3, not T2 (DR-2026-07-21).** `sr_meta` (T2) is reserved for *systematic* reviews and meta-analyses — a defined method with risk-of-bias appraisal and/or effect synthesis. A **scoping review** maps a literature without appraisal (a weaker synthesis) and anchors at **T3**; a peer-reviewed **conceptual/framework paper** (e.g. a design-index proposal such as ASPECTSS) is primary work, also **T3**. Relatedly (DR-2026-07-21): **national accessibility standards** (DIN 18040, BS 8300) and **professional-body design guides** (e.g. the RIBA/Habinteg Inclusive Housing Design Guide) sit at **T5** `national_fw` at the standard/guidance level — a specific provision only becomes T6 when cited as a legally-enforceable adopted code floor (the T5-vs-T6 split already drawn in §1's table).

## 3. Best-practice ≠ convergence

A separate canonical clarification, surfaced 2026-05-25 during reverification scoping.

**The convergence-not-evidence trap.** A claim of the form "BS 8300, DIN 18040-1, Part M, and AS 1428.1 all specify X" is a **convergence claim across Tier 4–6 sources**. Convergence is informative — it tells us multiple jurisdictions adopted the same value. Convergence is NOT best-practice evidence — the jurisdictions could all be wrong together, or could all be reading from a single shared earlier source that itself rests on no evidence, or could all reflect pre-evidence regulatory floors that no jurisdiction has updated.

**The corridor-width worked example.** Multiple Tier 5/6 codes converge on 1800mm two-wheelchair-passing. Co-1/T2/T3 evidence (DSDG Bauman 2010, DeafScape Vaughn 2018, Cloete & Rout 2025) anchors 2440mm primary corridors. The 1800mm convergence describes the regulatory floor; the 2440mm Co-1/T2/T3 anchor describes best practice. Labelling 1800mm "preferred" or "best practice" because it converges across T5/T6 jurisdictions is the failure mode this section names.

**The implication for citation tiering.** Tier 4–6 citations are valid for code-baseline claims (this is the legal floor in jurisdiction X) and for jurisdiction-tracking work.

> **⚠ Superseded 2026-07-20 by §8.** The original text here read *"they do not — by themselves — anchor best-practice claims. Best-practice claims require T1, Co-1, T2, or Co-2 evidence."* That binary is replaced by the **weighted-strength anchor model** (§8): a T4–T6-only claim *may* be stated, but is rendered at partial/weak strength with an explicit honesty flag. The convergence-not-evidence principle above is retained as the honesty rule for the weak band.

## 4. Code-currency check is part of citing T4–T6

When a BPC cites a T4–T6 source, the citation must additionally confirm that the cited edition is the **current legally-in-force edition** — not a superseded edition. Pre-existing supersession_check rows surface this for the supersession protocol; the same check applies inline to any new T4–T6 citation.

**Enforcement.** The currency fact is carried in the `evidence_sources.code_currency_*` columns; no mechanical check reads it since `scripts/audit/code_currency_audit.py` was deleted (plan step 1.6, RULINGS R4).

`code_currency_status` enum: `VERIFIED-CURRENT`, `PERMANENT-FRAMEWORK` (foundational references like CRPD, ICF, WHO Child Growth Standards that do not revise on the same cadence), `SUPERSEDED-PENDING-REPLACEMENT`, `UNVERIFIED-CHECK-DEFERRED` (e.g., T6 codes flagged in MOB Pass-2 supersession audit as out-of-scope per DR-2026-05-24).

Worked example surfaced 2026-05-25: `accessible-circulation-geometry.md` cites DIN 18040-1:2010-10. The 2010 edition is still legally in force in Germany (referenced in MVV TB 2024/1 published August 2024), but draft revision E DIN 18040-1:2023-02 exists and DIN EN 17210:2021 has been published as the European harmonised accessibility standard. A reverification of the BPC must consider whether the 2010 citation should be retained, supplemented, or replaced. Counter-example same day: NZS 4121:2001 is 24 years old but remains the NZ Building Act §119 / D1/AS1 Acceptable Solution per NZ Ministry of Education March 2025 guidance; age does NOT predict supersession.

## 5. evidence_quality marker mapping

The owner's answers of 2026-11-14 govern this section (ledger: "Owner answers 2026-11-14 (fourteenth set)", OD-57 and OD-59; "Owner answers 2026-11-14 (fifteenth set)", OD-64; and the 2026-11-14 entries they cite). The marker states are `●`, `◐`, `○` and `⚠` (U+26A0 WARNING SIGN, written without U+FE0F).

| Marker | Basis |
|---|---|
| `●` | T1, T2, Co-1, Co-2 |
| `◐` | T3, T4 |
| `○` | T5, T6 |
| `⚠` | in place of the circle, where the value's basis is grey (any tier, T3 grey included), unverified (the source could not be retrieved) or thin |

- A value carries `⚠` or a circle, never both.
- **Thin:** the evidence does not directly concern the people the value is shown for and is conjecture (the owner's working view: "I think thin is when the evidence doesn't directly concern someone but is conjecture"). For a figure shown for a group its source does not name, the owner's rule of 2026-12-14: "Mark as "thin" if and only if there is no existing literature that can be found which connects the unnamed group to the figure", starting from "evidence of absence, ie if there is nothing in repository recorded that establishes the connection", which "is a call for targeted research as well as for mining connections" ("Owner answers 2026-12-14 (second)" and "(third)"). In the schema: a contextual lens link with no `extraction_lens_links.connection_ref_id` (migration 171). Not thin: a clinician's professional judgment vetted by colleagues; a derivation by a clinician or an academic. Thin: the project's own inferences (cross-referential analysis, pair testing), and a value that mixes a source's finding with a project inference; each finding shown by itself keeps its own marker.
- **Sources that differ:** the value shown carries the mark of the figures that state it, with `⚠` only where that value's own basis is grey, unverified or thin (OD-59). Where several verified sources, none grey or thin, state it at different marks, it takes the strongest (OD-92).
- **A figure taken from a rule:** a figure a source takes from a rule or standard carries the rule's mark where that is weaker than its source's, unless a study is recorded as confirming the figure (a `confirms` edge from a study's own row, not from a row that repeats a rule); a rule that is named and not held here counts as `○` until it is admitted. The value and the state are not changed by this (owner 2026-12-26, OD-180). Where every figure stating a value is a rule's, the answer's note says so, with the code-derived flag where the cell rests on rules' figures alone.
- **One stratum only:** a T4-only basis takes `◐`; a T5- or T6-only basis takes `○`. A code value shown as best carries the code-derived flag with the convergence-not-evidence caveat (§3).
- A floor claim that a verified, retrieved study confirms by absence takes that study's marker (OR-22b).
- An unretrievable source anchors only with a valid academic route (OR-23, 2026-10-29) or, for T4–T6, a registry citation by jurisdiction, standard number and clause (OR-23b); with one it carries `⚠`; without one it anchors nothing.
- A derived figure (`figure_role='derived'`) takes the floor of the mean of its inputs' circle ordinals (`●` 3, `◐` 2, `○` 1; owner, 2026-09-13).
- Unmarked is an error.
- **Not yet ruled (owner):** how `⚠` enters a derived figure; whether every PROXY grade makes a value thin; how vetting and an author's standing are recorded; a single clinician's unvetted opinion; whether a `provisional` cell ("thin evidence", OD-10) is thin in the `⚠` sense.

## 6. Mapping back to legacy guidebook-auditor SKILL §4.1

The previous guidebook-auditor SKILL §4.1 had `[Tier 4]` = systematic review / meta-analysis. That mapping is **superseded**. SR / meta-analysis is `[Tier 2]` per this document. The SKILL file has since been deleted (git history).

## 7. Migration provenance

| Element | Source |
|---|---|
| Owner decision | 2026-05-25 directive "t2>t3 this is enshrined" |
| Migration | `scripts/migrations/data_20260525070000_sr_meta_t2_canonicalization.sql` |
| Gap closure | GAP-273 (CLOSED-FIXED), GAP-296 (CLOSED-FIXED) |
| Skill amendment | the guidebook-auditor skill §4.1, since deleted (git history) |
| Session | `session_2026-05-23-bpc-rewrite-phase-b-closure` |

## 8. Weighted-strength anchor model (2026-07-20)

Enshrined by `decisions/DR-2026-07-20-weighted-strength-anchor-model.md` per owner directive. **Supersedes the binary rule in §3** ("best-practice claims require T1/Co-1/T2/Co-2").

**Every tier can anchor a best-practice claim; the strength of the claim is weighted by the tier of its evidence.** The tiers exist so a reader can grade the confidence behind each proposal — not to gate whether a proposal may be stated. The bands are the markers of §5; they grade a claim and do not gate it. An unretrievable source keeps its tier and may still anchor a determination (D-0157: a return pass is owed), and is flagged `has_unverified_sources`.

> **AMENDED 2026-10-29** (owner rulings 2026-10-29, third; §5 states the conditions, OR-23 and OR-23b): "This applies only when the source is properly cited in an academic context, i.e. there is a valid academic route to the source." The sentence above holds only for a source that has such a route.

A band grades the strength of a claim; it does not set the cell's state (`governance/evidence-methodology.md` §2.2): T3-clinical alone is `provisional`; T3-grey alone is `pending`; T4–T6 alone is `stated`, at the band below (owner answer 2026-12-14 (seventh), OD-96: "Code-only answer is stated.").

Convergence-not-evidence (§3) is retained as the honesty rule for a code-only basis. **Amended 2026-07-21 (owner directive, Option A; `decisions/DR-2026-07-21-evidence-architecture-option-a-execution.md`):** a T4–T6-only determination *is* rendered as **"best practice as currently known"** — best available given that nothing stronger says otherwise — always flagged code-derived with the convergence-not-evidence caveat, never unflagged. This supersedes the prior wording ("never relabelled 'best practice'"): such a claim is now stated-and-flagged, not suppressed and not merely labelled "regulatory floor," when no stronger evidence exists. **Band assignment at determination level:** a cell resting on T4 alone takes `◐`, on T5 or T6 alone `○` (§5).

**A more accommodating figure that does not fix the state (coordinating session's reading, 2026-12-26, of the owner's 2026-11-14 "within whatever context" and 2026-12-14 "a contextual adjudication"; unratified).** It is held beside the answer and named in the value's note, not taken up. It takes the answer only once a session has recorded it, with a quote and a reason, as the same case as the figure that states the answer (`extraction_relations.relation = 'same_case_as'`): the two figures are about the same element, setting and measurement, for every group they are recorded for. Before recording it, the session looks for a recorded finding of worse results at the more accommodating value (owner 2026-11-14; OD-58); where there is one, no judgment is recorded. A limit the answer states on its other side stays. A judgment found wrong is withdrawn with a reason, never deleted.

**Which findings of worse results count (decided under delegation, 2026-12-26, OD-94).** Research publications, clinical guidelines (Co-2 included), Co-1 of any form with co-production proven (OD-192), and T2. A grey T3 report, or a standard or code at T4 to T6, does not set a more accommodating figure aside: its statement is to be shown beside the figure, named in the reason of any same-case judgment, and filed as a gap. No script enforces this.

## 9. Review-species tiering (closes GAP-298)

- **Systematic reviews / meta-analyses → T2** (`sr_meta`) — unchanged (§2).
- **Scoping reviews and narrative / literature reviews → T3** (`clinical`/`grey`, never `sr_meta`): they map breadth without graded critical-appraisal synthesis, so they are *supporting* but not a T2 synthesis anchor.
- **Rapid reviews → case-by-case:** T2 only if a systematic search + appraisal was retained; else T3 (default).

## 10. Practitioner / firm practice-stream (closes GAP-299)

Practitioner and firm design work (architects, accessibility consultants) is placed **by method, not authorship**, and sits **below Co-1 and Co-2 in authority**:
- Firm POE / measured study (outcome or cost data) → primary evidence at its method tier (T1/T3).
- Firm framework/index that genuinely synthesises evidence → T2-adjacent; else supporting (T3).
- Firm guidance/white-paper without method → T3-grey (⚠).

**Role-appropriate-authority gate.** A firm/architect source can anchor a *descriptive/measured* claim (what was built, cost, measured) at its method strength, but **cannot anchor a functional-need claim** ("disabled people need X / X works because Y") on its own — that requires **Co-1** (lived experience) or **Co-2** (OT). A firm asserting a functional-need claim alone is flagged *"designer assertion, unadjudicated."* A dedicated `practice` (Co-3) encoding is defined in the DR; its audit representation is deferred to the audit rework.
