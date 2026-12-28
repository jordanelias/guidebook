#!/usr/bin/env python3
"""
scripts/assess/assess_cell.py — the determination engine (rule_version: `RULE_VERSION` below).

THE STATE IS COMPUTED. Owner ruling 2026-09-09 (references/project-standards.md):
*"you have to compute it. I can't handle this load manually."* That supersedes
DR-2026-08-19 §12.5's "permanently manual" clause as it applies to `specifications`,
on contact (CLAUDE.md rule 0). Two sessions had read §12.5 as retiring this engine;
that reading is closed. What §12.5 still governs is untouched: the reasoning doc, the
Opus floor on best_practice_synthesis, the B-before-E gate — and this engine still
REFUSES data/guidebook.db outright and emits SQL for replay through
emit_data_migration.py → migrate_db.py. Computing the state is not licence to write
the canonical blob.

RE-KEYED 2026-09-09 by migration 071. The cell was (item_code × population_code) and
is now (parameter_id × lens). The item layer was emptied 2026-09-01 and the seven
hardcoded PILOT_CELLS this engine used to walk — E-08, E-12, G-03, C-02, E-06, B-10 —
were prior-version containers whose names stated their answers. They are gone with the
driver that held them; the engine now takes its cell on the command line.

RE-KEYED AGAIN 2026-09-10, AND THIS TIME AT THE POINT WHERE IT DECIDES. 071 re-keyed the
cell's IDENTITY; the engine still gathered its EVIDENCE by slug, so `parameter_id` reached
sha(), the report and validate_parameter() and never reached the evidence. `param 1 × MOB
→ stated basis=T1+CO1+T2` therefore meant "everything admitted to
accessible-circulation-geometry" — 10 sources, 8 of them flagged `tier_inconsistent` by
this engine's own report, all 10 DOWN-WEIGHTED. Two changes close it:

  B4c  gather_sources() takes a parameter_id and returns the sources holding an
       EXTRACTION for it, joined on (ref_id, parameter_id). Migration 073 made
       `source_value_extractions.parameter_id` NOT NULL (migration 170 made it nullable
       for a row about a provision, which names a term instead and is never gathered
       here) and `db.py add-extraction` — the writer that table shipped without —
       creates the edge this joins on.
  B5a  a source whose tier is not derivable from its own (evidence_type, scope) is
       NON-ANCHORING and cannot reach a `stated` determination. A parameter with no
       qualifying extraction is `pending` with a gap, which is what it always was.

`--slug` survives as the topic a determination is RECORDED under. It no longer selects
evidence, and every sentence this engine emits that mentions it has been re-derived to
say so.

Implements the pure determination function of workplan/best-practices-assessment-system.md
§3 under the doctrine of governance/evidence-architecture.md, with the G1/G2/G3/G6
fixes active, tagged with `RULE_VERSION`. G2, G3 and G6 are RATIFIED
(RATIFICATION-PACKAGE-2026-07-12, owner directive 2026-07-13).

PROMOTED 2026-09-10 (register item Q4). G3 and G6 used to be implemented ONLY in
this engine's own `source_grain()`, while schemas/directness.py's
`GRAIN_FROM_EVIDENCE_TYPE` mapped `co1 -> specific` and `standard_eb -> code`
unconditionally — two implementations of one ratified rule, disagreeing, which is
a rule that attests nothing. `schemas.directness.grain_for()` is now the single
home; `source_grain()` is deleted from this module and `GRAIN_FROM_EVIDENCE_TYPE`
is unchanged, kept as the default map `grain_for()` falls back to. Equivalence
was checked by enumeration over every (evidence_type, tier, co1_source_type)
triple the live schema admits, not by reading: 0 of 336 triples differ, including
REF-00978's live (co1, 1, 'dpo_annual_survey') — the corpus's only Co-1 source,
whose co1_source_type is not in schemas.enums.Co1SourceType and which both the
old and new implementation grain SPECIFIC via the same unrecognised-value
fallback. G2's NOT_ASSESSED moved the same way, into schemas.directness, so it
is a first-class shared grade rather than an engine-local string.

Determinism: same evidence + same rule_version ⇒ same state + same derivation_sha.
Timestamps come from --stamp, not wall-clock reads, so a re-run is byte-identical and
the double-run determinism check (evidence-architecture.md §10, check 2) is meaningful.

Module roster (PILOT-MANIFEST.md §4 — no silent omissions):
  schemas.directness          grain-matching (grain_for, G3/G6 — promoted 2026-09-10),
                              scale-directness, consolidation, NOT_ASSESSED (G2 —
                              promoted 2026-09-10). Co1SourceType is consulted inside
                              grain_for() itself, not imported here directly.
  schemas.tier_derivation     tier/evidence_type/scope consistency audit per source
  schemas.evidence_state      EvidenceStateRecord / ConvergenceAssessment /
                              ProvisionalConfidenceFlag — every row validated
                              against the pydantic model BEFORE insert
  schemas.enums               EvidenceCellState / ConvergenceStatus /
                              VerificationStatus vocabularies
  schemas.evidence_source     (via enums + verification gates below)
  source_value_extractions    the JUDGMENT item (D-0168) — what gather_sources
                              now joins on. The VALUE dimension stays NOT_ASSESSED,
                              and the reason is not emptiness: no value-directness
                              grading rule exists in this repository and inventing
                              one is stop condition 4 (G2; never silently EXACT)
  v_live_lens_links           which lens codes a figure is stated in (T-018); a figure reaches
                              a cell only through the codes written there (T-019, _lens_clause)
  (lens codes are validated against their own live base tables)

G-fixes (evidence-architecture.md §4, DR-2026-07-12-evidence-architecture-unification):
  G1  T4–6-only basis ⇒ regulatory-stratum determination (regulatory_stratum_only=1),
      `stated` at its tier's marker from one source up (owner 2026-12-14 (seventh), OD-96;
      the §2.3 richness threshold is gone), code_floor_only=1 iff T6-only; T4/T5 keep
      GRAIN_CODE (no pilot source has documented T1/T2 traceability, so no re-graining is
      claimed). Engine-side — not a directness-model rule.
  G2  A directness dimension that APPLIES but has never been assessed is NOT_ASSESSED,
      not None ("not applicable"): it caps consolidation at DOWN-WEIGHTED via
      consolidate()'s existing partial-dimension path, and the source is flagged.
      schemas.directness.NOT_ASSESSED (promoted 2026-09-10; was engine-local).
  G3  Co-1 grain follows co1_source_type (dpo_position_statement → aggregate; others,
      including an unrecognised co1_source_type → specific, noted).
      schemas.directness.grain_for() (promoted 2026-09-10; was source_grain() here).
  G6  standard_eb grain follows (type × tier): T2 → aggregate; T4/T5 → code.
      schemas.directness.grain_for() (promoted 2026-09-10; was source_grain() here).
"""
import argparse
import hashlib
import json
import os
import re
import sqlite3
from collections import Counter
import sys

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, REPO_ROOT)
sys.path.insert(0, os.path.join(REPO_ROOT, "scripts"))
import dbcore  # noqa: E402  -- stdlib only; the rulings several readers enforce live there
import db  # noqa: E402  -- the one home of the translation hash (db.translation_sha256)

from schemas.directness import (  # noqa: E402
    GRAIN_AGGREGATE, NOT_ASSESSED, SCALE_POPULATION, SCALE_UNIVERSAL,
    SD_NON_ANCHORING,
    COND_DIRECT, COND_DOWN_WEIGHTED, COND_DISCOUNTED, COND_NON_ANCHORING,
    consolidate, grain_for, population_directness_from_match_grade, scale_directness,
)
from schemas.tier_derivation import band, check_tier_consistency, floor_mean  # noqa: E402
from schemas.enums import (  # noqa: E402
    ConvergenceStatus, EvidenceCellState, EvidenceMarker, EvidenceType,
    VerificationStatus,
)
from schemas.evidence_state import (  # noqa: E402
    ConvergenceAssessment, EvidenceStateRecord, ProvisionalConfidenceFlag,
)

RULE_VERSION = "pilot-12"  # pilot-12 (owner 2026-11-14, "within whatever context"; 2026-12-14, "a contextual
#   adjudication"): a more accommodating figure from a source that does not fix the state is HELD and named beside the
#   answer; it takes the answer only through a recorded, unwithdrawn `same_case_as` judgment (migration 182,
#   `judged_same_case`), and a limit the answer states on its other side stays. The harm test is the judging session's,
#   before it records. A judged answer whose sources differ in mark takes the strongest (OD-92). With no judgment
#   recorded, no state, value or mark differs from pilot-11.
#   pilot-11 (owner 2026-12-26): a figure taken from a rule carries the rule's mark where that is
#   weaker than its source's, unless a study confirms it (OD-180, `rule_bands`); a direction that names no source is the
#   project's own judgment and holds only while every figure sets the limit on its side (OD-187, `dbcore.limit_side`).
#   A recorded conflict on the parameter bars the project's judgment (`dbcore.judgment_bar`), only a study's own row
#   confirms a figure (`STUDY_ROOT_TYPES`), and the answer's note says where a figure is a rule's or names a work of
#   unsettled kind (`figure_origins`), with the code-derived flag where the whole basis is rules' figures.
#   The sha payload is as pilot-10's.
#   pilot-10 (GAP-872): a finding that only repeats a rule's figure supplies no direction
#   (`_no_rule_repeat`); before, a tier 2 source quoting a building rule made that rule's own figure look backed by a
#   finding. The sha payload is unchanged.
#   pilot-9 (T-117, OD-57, OD-59, OD-64; T-056 item 3a, OD-48): the marker is the tier-system
#   section 5 table applied to the sources that state the shown value (`own`), with no regulatory-only override; a cell
#   whose shown value a non-VERIFIED source states, or whose stating sources' markers differ, is refused naming the open
#   owner questions (OD-99, OD-100, OD-92); `design_scale` is read off the key (whom the cell is for), not the stratum.
#   The sha payload is unchanged; the label moves because the same evidence now gives a different answer.
#   pilot-8 (T-030, OR-10, OD-22, OD-42): governing claims in units of one quantity kind (`base_units`: mm, cm, m,
#   in, ft; the gradient notations) compose on the kind's canonical unit, exactly, and the notations are shown with the rounding rule
#   of dbcore.SHOWN_STEPS; before, only the gradient notations composed. The sha payload is unchanged from pilot-7 (the
#   label moves because the same evidence now gives a different value, and "same evidence + same rule_version => same
#   answer" is the engine's contract).
#   pilot-7 (2026-11-16, the medical lens deleted by the owner): derivation_sha hashes the three lens codes of the
#   cell, not four; the payload loses one `|`-joined slot, so test_db_integrity K01 keeps pilot-6 on the four-slot form
#   (FOUR_LENS_SHA_VERSIONS). Nothing else in the engine changed.
#   pilot-6 (T-019, prior workplan T-3): a figure reaches a cell only through the live lens
#   links written on it (_lens_clause), and derivation_sha hashes all four lens codes of the cell (three from pilot-7). The
#   payload changed: test_db_integrity K01 keeps the earlier link-set labels on the COALESCE key
#   (COALESCE_LENS_SHA_VERSIONS).
#   pilot-5 (T-017, prior workplan T-2): conditioned governing claims are branches, not the
#   headline (OR-2). The sha payload gains one term, `|branches:<ids>`, only when a governing claim
#   has an outgoing `condition_on` edge (`sha()`), so an edge filed after a determination moves the
#   sha; the payload of a cell with no such claim is the pilot-4 payload, bar the label. K01
#   recomputes the term from `extraction_relations`; K02 reads this label as a link-set version.
#   pilot-4 (2026-10-21, owner: "pilot 4 I guess"): the engine writes a
#   marker, and the rules for which findings count, who may confirm and what a marker needs changed
#   (references/project-standards.md, "Owner statements 2026-10-21"). The sha payload is
#   UNCHANGED from pilot-3, so K01 and K02 read both labels. Rows labelled pilot-3 were written
#   without a marker.
#   pilot-3: 077: derivation_sha hashes the GRADED LINK SET, not the
#   governing ref list plus an unfiltered extraction count. Bumped from pilot-2 because
#   the sha PAYLOAD FORMAT changed: `rule_version` is what tells a verifier which format
#   to recompute, so K01 dispatches on it and pilot-2 rows replayed from migration
#   history still verify against the old format. Nothing else about the rule changed.
#   The predicate that made this necessary: since 075 only figure_role IN
#   ('claim','derived') governs, so re-grading a row flipped a cell's STATE while
#   leaving the old payload byte-identical -- a BLOCKING check (K01) reporting CLEAN
#   over a determination whose inputs had changed.
#
# pilot-1 + adversarial-review corrections (see PILOT-MANIFEST §7):
#   tier_basis now describes the GOVERNING set only (supporting strata listed separately);
#   derivation_sha includes cell identity (pending cells no longer share one constant sha);
#   has_unverified_sources / all_sources_disqualified implemented per §2.8;
#   population-match rows attributed to the cell's population or treated NOT_ASSESSED;
#   §2.3 richness checked T6 jurisdiction distinctness then (the richness check was dropped with the
#   convergence source arrays, migration 175);
#   jurisdiction distinctness is now NORMALISED before counting (2026-09-10, audit
#   Task 4): stripped, casefolded, empty/None dropped — ("US", None) is one
#   jurisdiction, not two, and ("US","us","US ") is one, not three;
#   G2/G3/G6 grain rules promoted into schemas.directness (2026-09-10, register
#   item Q4): source_grain() deleted from this module, grain_for() is the one home;
#   gap descriptions are PARAMETER-scoped as of 2026-09-10 (they were slug-scoped, and
#   said so, back when the gather was too — absence of an extraction for the parameter
#   is not corpus-level absence, and is not the same absence a missing slug-link is);
#   ~~the SQL artifact amends v_best_practice to exclude regulatory-stratum-only rows
#   (interim, marker-based; migration 027 adds the real column).~~ WITHDRAWN
#   2026-08-22 (BRK-26): the column exists and migration 029 superseded the
#   exclusion under ratified DR-2026-07-21. See the note at the emit site.
# Run-supplied, not wall-clock: --session and --stamp. Determinism is the point
# (evidence-architecture.md §10 check 2: the engine run twice must produce a
# byte-identical derivation_sha), so the stamp is an INPUT, never `now()`.
SESSION = None
STAMP = None

# G2: "dimension applies but was never assessed" is imported from
# schemas.directness, not redefined here. PROMOTED 2026-09-10: it used to be
# engine-local, exactly the "additive rule, not touching schemas.directness"
# posture G3/G6 were also under before that promotion left one ratified rule
# with two disagreeing implementations. Passing it to consolidate() still makes
# pop_full/val_full False -> caps at DOWN-WEIGHTED — that mechanism is
# unchanged; only its home moved.

# Verification gates (evidence-methodology.md §2.2 cond. 2 / §2.8)
# D-0157: the standing is binary, so the sound set is a single value. The old
# set also admitted VERIFIED-WITH-CORRECTION, an event during  [RETIRED-VOCAB-OK]
# verification rather than a different standing -- "it's merely verified".
VERIFIED_OK = {VerificationStatus.VERIFIED.value}
# Disqualification is now a disposition, not a status: effort spent and nothing
# found. Callers pass the disposition alongside the status; a plain UNVERIFIED
# row is not disqualified, because a return pass is still owed on it.
DISQUALIFIED_DISPOSITION = {"CLOSED"}
# Legacy statuses kept ONLY so that a fixture or an un-migrated DB still
# disqualifies correctly; live rows are disqualified by disposition.
DISQUALIFIED = {"UNVERIFIED-CLOSED", "CLOSED-DELETED"}


def _is_disqualified(rec) -> bool:
    """Effort was spent and nothing was found.

    D-0157: a plain UNVERIFIED source is NOT disqualified -- a return pass is
    still owed on it, which is what OPEN means. Disqualification is the CLOSED
    disposition on a non-VERIFIED row, the thing the old UNVERIFIED-CLOSED and
    CLOSED-DELETED values were each spelling out.
    """
    status = rec.get("verification_status") or ""
    if status in DISQUALIFIED:
        return True
    return status != "VERIFIED" and (rec.get("verification_disposition") or "") in DISQUALIFIED_DISPOSITION

# THE THREE LENSES (owner 2026-08-28, the medical lens deleted 2026-11-16; CHECK relaxed to "at least one" by D-0182).
# Each column, the base table its real FK points into, and that table's key. Derived
# from the schema rather than restated as a vocabulary in code — the tables ARE the
# vocabulary (CLAUDE.md §4).
LENS_COLUMNS = dbcore.LENS_COLUMNS            # one home, in dbcore (db._LENS_COLUMNS mirrors it)
# COALESCE order, matching the table's own CHECK and test_db_integrity K01's sha payload.
LENS_ORDER = dbcore.LENS_ORDER
# A cell's identity in SQL: the parameter and the three lens codes, blank and NULL alike (the COALESCE of
# `idx_spec_row_identity`, migration 071). One text, read by the already-determined refusal and by the
# supersession link; `_cell_vals` gives its parameters.
CELL_WHERE = ("parameter_id=? AND COALESCE(identity_code,'')=? AND COALESCE(icf_code,'')=? "
              "AND COALESCE(needs_code,'')=?")


def _cell_vals(parameter_id, lens):
    return (parameter_id,) + tuple(lens.get(c) or "" for c in LENS_ORDER)


def lens_key(lens):
    """The single lens value a cell is identified by — COALESCE over the three.

    K01 hashes this, and the D-0182 CHECK guarantees it is never None for a row that
    reached the table. A cell may be stated in several lenses at once; the KEY is the
    first present in COALESCE order, which is what the database's own COALESCE returns.
    """
    for col in LENS_ORDER:
        if lens.get(col):
            return lens[col]
    return None


# The identity and ICF lenses have a hierarchy (their registry carries `parent_code`; `dbcore.family_sql`): a cell keyed on a code
# gathers the figures linked to that code or to any code whose parent_code chain reaches it (T-055, OD-75). Derived from
# the registry on every gather, never a list. UNION, not UNION ALL, so a cycle ends.


def _lens_clause(conn, lens, alias):
    """`AND <every lens the cell states is among the figure's live links>` and its parameters.

    A lens with a hierarchy (`dbcore.family_sql`: identity, ICF) counts through `parent_code` (a parent's cell gathers its
    descendants' figures, a child's only its own); the predicate stays inside the per-figure EXISTS, so a figure carrying two codes of one family is
    gathered once and no count downstream multiplies by its number of links.

    A figure reaches a cell when, for each lens the cell states, it has a live link carrying that
    code; a lens the cell leaves NULL imposes nothing (T-018 design section 4). Read from
    `v_live_lens_links`, never from the retired lens columns of `source_value_extractions`, and
    never through a crossing map (D-0184): a figure tagged for another group, or for everyone,
    does not reach a cell that does not state that tag (OR-1b). A cell stating no lens would
    impose nothing and gather by parameter alone, which is the defect this closes, so it is refused."""
    parts = [(f"EXISTS (SELECT 1 FROM v_live_lens_links k WHERE "
              f"k.extraction_id = {alias}.extraction_id AND k.{c} "
              + f"IN {dbcore.family_sql(conn, c)})", lens[c])
             for c in LENS_ORDER if lens.get(c)]
    if not parts:
        raise Refusal("a cell states at least one lens (D-0182); gathering without one would "
                      "select evidence by parameter alone")
    return "AND " + " AND ".join(p for p, _ in parts), tuple(v for _, v in parts)


def _gather(conn, join, where, params):
    """The distinct sources, not superseded, behind the extraction rows (alias `x`) of one
    parameter that `where` selects, as the dicts `assess_source` takes: `ref_id` and
    `dbcore.ENGINE_SOURCE_COLUMNS`. `join` brings another table to those rows; `params` starts
    with the parameter id.

    verification_disposition arrived with migration 049 (D-0157). This script is run against
    scratch and fixture databases as well as the canonical one -- it refuses the canonical DB by
    design -- so a column the table lacks is selected as NULL. A pre-049 database still
    disqualifies correctly through the legacy status values in DISQUALIFIED."""
    cols = [f"e.{c}" if _has_column(conn, "evidence_sources", c) else "NULL"
            for c in dbcore.ENGINE_SOURCE_COLUMNS]
    return [dict(zip(("ref_id", *dbcore.ENGINE_SOURCE_COLUMNS), r))
            for r in conn.execute(
                f"SELECT DISTINCT e.ref_id, {', '.join(cols)} FROM source_value_extractions x "
                f"JOIN evidence_sources e ON e.ref_id = x.ref_id {join} "
                f"WHERE x.parameter_id = ? AND e.superseded_by_ref_id IS NULL AND {where} "
                f"ORDER BY e.ref_id", params)]


#: The grade a figure takes from a rule that is named and not held: the lowest rule tier, until the rule is admitted
#: and the row points at it (`root_ref_id`). One home; `governance/tier-system.md` section 5 states it.
UNHELD_RULE_BAND = EvidenceMarker.WEAK

#: The `root_type` of a row that is a study's own: it measured, asked disabled people or calculated. The set
#: `v_value_independence` counts as origins (codes and standards are not). Only such a row confirms a figure.
STUDY_ROOT_TYPES = ("measurement_primary", "participatory_finding", "derived_calculation")


def rule_bands(conn, parameter_id):
    """{extraction_id: band} for the live figures of the parameter that carry a RULE'S grade, not
    their source's (owner 2026-12-26, OD-180: "A figure a source takes from a rule or standard carries the rule's grade
    unless a study confirms the figure"; the confirmation is R39's `confirms` edge, `_confirmed_bands`).

    A figure is taken from a rule when its row says a committee laid it down (`root_type='committee_assertion'`) and
    names a work other than its own source: a held one (`root_ref_id`), whose grade is read from its own row, or one
    named only in `echo_of`, which is graded `UNHELD_RULE_BAND`. The rule's grade is carried only where its circle is
    weaker than the source's own (`band`): a mark is never raised by naming a rule, and a figure whose rule has the
    same circle changes nothing. The source's tier is not changed. A source with no tier has no circle to lower and
    never governs, so its rows are not asked. A fixture without the cells has no such figure."""
    if not all(_has_column(conn, "source_value_extractions", c) for c in ("echo_of", "root_type", "root_ref_id")):
        return {}
    out = {}
    for eid, tier, etype, r_tier, r_type in conn.execute(
            "SELECT x.extraction_id, e.tier, e.evidence_type, g.tier, g.evidence_type "
            "FROM source_value_extractions x JOIN evidence_sources e ON e.ref_id = x.ref_id "
            "LEFT JOIN evidence_sources g ON g.ref_id = x.root_ref_id AND g.ref_id <> x.ref_id "
            "WHERE x.parameter_id = ? AND x.root_type = 'committee_assertion' AND e.tier IS NOT NULL "
            f"AND (g.ref_id IS NOT NULL OR x.echo_of IS NOT NULL) {_live_figure(conn, 'x')}", (parameter_id,)):
        rule = band(r_tier, r_type) if r_tier is not None else UNHELD_RULE_BAND
        if rule.ordinal < band(tier, etype).ordinal:
            out[eid] = rule
    return out


def figure_origins(conn, parameter_id):
    """{extraction_id: "rule" | "unsettled"} for the live figures a reader is told about in the answer's note.

    "rule": the figure is a rule's or standard's -- its own source's tier is in the regulatory stratum, or a committee
    laid it down (`root_type='committee_assertion'`) and it names another work that is in that stratum or is not held.
    "unsettled": it names another work (`echo_of`) and its root cells do not say what that work is (`untraced` or
    empty), or call the figure the source's own. Nothing is guessed from the name: the row is repaired by reading it.
    A fixture without the cells has no such figure."""
    if not all(_has_column(conn, "source_value_extractions", c) for c in ("echo_of", "root_type", "root_ref_id")):
        return {}
    out = {}
    for eid, tier, root_type, echo, own_root, r_ref, r_tier in conn.execute(
            "SELECT x.extraction_id, e.tier, x.root_type, x.echo_of, x.root_ref_id = x.ref_id, g.ref_id, g.tier "
            "FROM source_value_extractions x JOIN evidence_sources e ON e.ref_id = x.ref_id "
            "LEFT JOIN evidence_sources g ON g.ref_id = x.root_ref_id AND g.ref_id <> x.ref_id "
            f"WHERE x.parameter_id = ? {_live_figure(conn, 'x')}", (parameter_id,)):
        named_rule = (root_type == "committee_assertion" and (r_ref is not None or echo is not None)
                      and (r_tier is None or r_tier >= dbcore.REGULATORY_FROM_TIER))
        if named_rule or (tier is not None and tier >= dbcore.REGULATORY_FROM_TIER):
            out[eid] = "rule"
        elif echo is not None and (root_type in (None, "untraced") or (root_type != "committee_assertion" and own_root)):
            out[eid] = "unsettled"
    return out


def gather_sources(conn, parameter_id, lens):
    """The sources holding an EXTRACTION FOR THIS PARAMETER. Not the slug's sources.

    THE DEFECT THIS CLOSES, measured 2026-09-10. This function took a `slug` and
    joined `source_slug_links`, so the governing set was "everything admitted to this
    topic". `parameter_id` was carried through determine()'s signature, sha(), the
    report dict and validate_parameter() and never reached the evidence at all -- the
    071 re-key was cosmetic at the exact point where the engine decides. The visible
    result was `param 1 x MOB -> stated basis=T1+CO1+T2` anchored on all 10 sources
    linked to `accessible-circulation-geometry`, 8 of which the engine's own report
    flagged `tier_inconsistent`, and every one of the 10 DOWN-WEIGHTED.

    The cause was one absent table-writer, not a bad query: `db.py` held ZERO
    references to `source_value_extractions`, so no parameter->evidence edge existed
    and the slug was the only join available. `db.py add-extraction` (migration 073,
    same change as this) creates the edge; this query uses it.

    DISTINCT IS LOAD-BEARING, not tidiness. Evidence to judgment is 1:N (D-0168): one
    code document yields many clause-level extractions for one parameter. Without
    DISTINCT, NBC 3.8's clauses would each add a copy of the same source to the
    governing set, and a single document would look like corroboration of itself --
    the independence failure `v_value_independence` exists to detect, manufactured
    inside the engine.

    A CONSEQUENCE WORTH STATING, because it is stop condition 6 of the operative
    plan ("any `stated` cell whose governing set includes a source with no extraction
    for that parameter -- do not merge the migration"): after this change that cell is
    not merely forbidden, it is unconstructible. Every ref_id in the governing set
    came out of this query, and this query returns only sources that hold an
    extraction for the parameter being determined.

    ONLY VALUE-SUPPLYING ROWS GOVERN (added 2026-09-13, migration 075's whole point).
    Holding an extraction for the parameter was never enough. Measured on the live
    corpus the day the grading landed: specification 1 was `stated` at T1 -- the
    strongest claim this project makes -- on four rows of which TWO WERE CONDITIONS
    (the slopes a treadmill was set to; the ADA range a study tested) and two were
    findings, one of them `claim_type='absent'`, asserting nothing whatever. Not one
    governing row was a claim. Specification 2 was the same shape.

    So the predicate is `figure_role IN ('claim','derived')`:

      claim     -- the row states a value for the parameter. Governs.
      derived   -- the row's value was computed from other rows. Governs; its band
                   is the floored mean of its inputs' (owner ruling 2026-09-13).
      finding   -- the row reports something ABOUT the parameter without asserting a
                   value: "code-compliant width fails 10-100% of users". Supplies
                   DIRECTION, never value (owner ruling 2026-09-13). Not gathered here.
      condition -- a rig setting or a limit the value is conditioned by. Never anchors.
      NULL      -- ungraded. Not a value-supplier: a row nobody has stated the kind of
                   cannot be read as a claim, which is exactly how a tested slope came
                   to govern a `stated` cell.

    A cell whose value-supplying set is empty now comes out `pending`, which for both
    live cells is the truth -- not one retrieved source states a corridor width or a
    ramp gradient value. Gathering `finding` rows for direction, and the `confirms`
    edge that upgrades a code value, build ON this predicate and are not required by
    it.
    """
    # NOT-PUBLISHABLE METHODS ARE NOT GATHERED (owner 2026-10-09: "skimmed values are not
    # publishable"). A source whose only value-supplying rows were skimmed does not enter
    # the governing set; gather_extraction_links records each skimmed row as excluded with
    # the reason. Fixture tolerance as above: a synthetic table without the column has no
    # skimmed rows to leave out.
    skim, skim_params = _publishable_clause(conn, "x")
    lens_sql, lens_vals = _lens_clause(conn, lens, "x")
    use_sql, use_vals = _usable_clause(unusable_figures(conn, parameter_id), "x")
    return _gather(conn, "", f"x.figure_role IN ('claim', 'derived') {skim} {lens_sql} {use_sql}",
                   (parameter_id, *skim_params, *lens_vals, *use_vals))


def _has_column(conn, table, column):
    """Fixture tolerance: does this database's `table` carry `column`?"""
    return any(r[1] == column for r in conn.execute(f'PRAGMA table_info("{table}")'))


def _live_figure(conn, alias):
    """`AND <alias>.retired_at IS NULL`: a retired figure (db.py retire-extraction, migration 158) is history and feeds no
    cell. Every reader `_lens_clause` serves already drops it, because `v_live_lens_links` lists no link of a retired
    figure; this is for the reads that select figures by parameter alone. Nothing on a pre-158 fixture."""
    return f"AND {alias}.retired_at IS NULL" if _has_column(conn, "source_value_extractions", "retired_at") else ""


def unusable_figures(conn, parameter_id):
    """{extraction_id: reason} for the live figures of the parameter that no cell may use, whatever their role. Read
    where each set is gathered (`gather_sources`, `gather_findings`, `gather_confirmers`), so such a figure neither
    governs nor counts, and linked `excluded` with its reason (`gather_extraction_links`):

      * F26: `extraction_status='contradicted'`: a second reader rejected the figure, so it sets nothing on the page;
      * F10: a figure whose source's `lang_detected` is not English (in any letter case) and whose `claim_text` has no
        current `translated` or `reviewed` English translation of the text as it stands now (`db.translation_sha256`
        matches): "everything needs to be translated in order to be usable" (owner 2026-12-14; machine translation
        is accepted, answer 2). A source recording no language is excluded too: nobody can say it needs none.

    A fixture whose tables lack the columns has nothing to exclude on that ground."""
    out = {}
    if _has_column(conn, "source_value_extractions", "extraction_status"):
        out.update((eid, "extraction_status='contradicted': a second reader rejected this figure, so it sets "
                         "nothing on the page; record a corrected figure (db.py add-extraction) if one is owed")
                   for (eid,) in conn.execute(
                       "SELECT x.extraction_id FROM source_value_extractions x WHERE x.parameter_id = ? "
                       f"AND x.extraction_status = 'contradicted' {_live_figure(conn, 'x')}", (parameter_id,)))
    if not _has_column(conn, "evidence_sources", "lang_detected"):
        return out
    held = {}
    if _table_exists(conn, "translations"):
        for key, digest in conn.execute(
                "SELECT source_row_key, source_sha256 FROM translations WHERE source_table = "
                "'source_value_extractions' AND source_column = 'claim_text' AND UPPER(target_language) = 'EN' "
                "AND status IN ('translated', 'reviewed') AND superseded_by_translation_id IS NULL"):
            held.setdefault(str(key), set()).add(digest)
    for eid, lang in conn.execute(
            "SELECT x.extraction_id, TRIM(e.lang_detected) FROM source_value_extractions x "
            "JOIN evidence_sources e ON e.ref_id = x.ref_id "
            f"WHERE x.parameter_id = ? {_live_figure(conn, 'x')}", (parameter_id,)):
        if eid in out or (lang or "").upper() == "EN":
            continue
        if not lang:
            out[eid] = ("language not recorded: the source records no lang_detected, so nobody can say whether this "
                        "figure needs an English translation before it is used (owner 2026-12-14, 'everything needs "
                        "to be translated in order to be usable'); record the source's language")
            continue
        text, key, _why = dbcore.read_cell(conn, "source_value_extractions", "claim_text", eid)
        if text is None or db.translation_sha256(text) not in held.get(key, ()):
            out[eid] = (f"not yet translated: the source is in {lang} and this figure's claim_text has no current "
                        f"English translation of its present text (owner 2026-12-14, 'everything needs to be "
                        f"translated in order to be usable'); db.py request-translation, then record-translation")
    return out


def _usable_clause(unusable, alias):
    """`AND <alias>.extraction_id NOT IN (...)` over `unusable_figures`, and its parameters."""
    if not unusable:
        return "", ()
    return f"AND {alias}.extraction_id NOT IN ({','.join('?' * len(unusable))})", tuple(sorted(unusable))


#: The ruling lives in dbcore (stdlib only) so the stdlib-only checks can read it too.
NOT_PUBLISHABLE_METHODS = dbcore.NOT_PUBLISHABLE_METHODS


def _publishable_clause(conn, alias):
    """`AND <alias>.extraction_method NOT IN (...)` and its parameters, or nothing on a fixture
    whose table has no such column (the tolerance `gather_sources` documents)."""
    if not _has_column(conn, "source_value_extractions", "extraction_method"):
        return "", ()
    return (f"AND {alias}.extraction_method NOT IN "
            f"({','.join('?' * len(NOT_PUBLISHABLE_METHODS))})", NOT_PUBLISHABLE_METHODS)


def _no_rule_repeat(conn, alias):
    """`AND NOT (...)`: leaves out a finding that only repeats what a standard, code or rule lays down (`echo_of` names the
    work, `root_type='committee_assertion'` says its figure is a committee's). Such a row examined nobody, so it says
    nothing about which end of a range serves people: the owner's ground for counting findings is that they examine impacts
    (2026-09-16), at whatever tier. NOT left out, because no ruling settles it: a review's report of a study, or of any work
    but a rule (`echo_of` with another root_type); a study's row that `confirms` a figure, whose edge records that a study
    tested it (owner 2026-09-13; a row that repeats a rule confirms nothing, `_confirmed_bands`); a `claim`. A source that puts the norm's figure forward as its own demand keeps it as a `claim`;
    it supplies the value and carries the rule's mark (`rule_bands`, OD-180)."""
    if not _has_column(conn, "source_value_extractions", "echo_of"):
        return ""
    return f"AND NOT ({alias}.echo_of IS NOT NULL AND {alias}.root_type IS 'committee_assertion')"


#: Which figure_role values supply a value to a determination: `dbcore.VALUE_SUPPLYING_ROLES` (ONE HOME,
#: migration 077; aliased here, so `assess_cell.VALUE_SUPPLYING_ROLES` stays valid). `gather_sources` filters on it,
#: `gather_extraction_links` grades on it, and K01 recomputes the sha from the links this produces -- so the
#: three cannot disagree. Before 077 the predicate lived only inside gather_sources' SQL while the sha hashed an
#: UNFILTERED count, which is how re-grading a row could flip a cell from `stated` to `pending` without moving
#: its attestation.
VALUE_SUPPLYING_ROLES = dbcore.VALUE_SUPPLYING_ROLES
CONDITIONING_ROLES = ("condition",)
#: Rows that report something ABOUT the parameter without asserting a value for it.
#: They supply DIRECTION, never value (owner ruling 2026-09-13), and since the owner
#: statement of 2026-09-16 they may also carry a determination as a PROXY -- see
#: `gather_findings` and the proxy branch in `determine()`.
DIRECTION_SUPPLYING_ROLES = ("finding",)


def gather_findings(conn, parameter_id, lens):
    """The sources holding a FINDING for this parameter. Direction, never value.

    WHY THIS EXISTS, and it is not symmetry with `gather_sources`. Owner statement
    2026-09-16: "even if they aren't asserting a gradient, they are examining the
    impacts of gradients ... adjudication will be able to reason that whatever range
    of gradients corresponds to the best outcomes is the best range of gradient." Its
    ACTION (2) names this function's absence as the defect: "`assess_cell` must be
    able to reach a determination from findings plus a threshold, not only from
    `claim` rows -- today it cannot, and that is why batch 08 reads `refs=0`."

    WHAT THAT LOOKED LIKE. Batch 08 admitted two studies measuring articular
    discomfort rising 14->36% and pushrim force more than doubling across gradient,
    and the engine returned `pending` with `refs=0` -- which renders as "no evidence"
    over two studies that measured the thing. The rows were there; `gather_sources`
    filters `figure_role IN ('claim','derived')` and a `finding` contributed nothing
    however much it had measured.

    WHAT THIS DOES NOT DO. It does not make a finding a value-supplier. `governing`
    still means "supplied the value" and still comes from `gather_sources` alone --
    stop condition 6 of the operative plan turns on that, and migration 075 exists
    because two conditions and two findings once governed a `stated` cell. A finding
    reaching a determination through this function lands in `supporting`, and the
    determination is marked `rests_on_proxy_inference` so the book can tell an
    inference from a citation.
    """
    # A finding row counts for DIRECTION only if it is not skimmed (a skimmed finding cues a
    # dedicated reading, owner 2026-10-21) and not `claim_type='absent'`: a source that looked
    # and found nothing says nothing about which end of a permitted range the evidence favours.
    # Left out, never silently: `gather_extraction_links` says why on each such row.
    skim, skim_params = _publishable_clause(conn, "x")
    lens_sql, lens_vals = _lens_clause(conn, lens, "x")
    use_sql, use_vals = _usable_clause(unusable_figures(conn, parameter_id), "x")
    return _gather(
        conn, "",
        f"x.figure_role IN ({','.join('?' * len(DIRECTION_SUPPLYING_ROLES))}) "
        f"AND x.claim_type <> 'absent' {_no_rule_repeat(conn, 'x')} {skim} {lens_sql} {use_sql}",
        (parameter_id, *DIRECTION_SUPPLYING_ROLES, *skim_params, *lens_vals, *use_vals))


def gather_confirmers(conn, parameter_id, lens):
    """The sources holding a finding row of this parameter that originates a `confirms` edge to
    another row of it. Read apart from `gather_findings`, because confirming is not direction:
    an `absent` row supplies none, yet the edge it carries is the claim that confirms a code (a
    study that tested the existing value and found no case to change it, owner 2026-10-21,
    REF-00980). A skimmed row still confirms nothing. The lens clause applies to the finding row `x`
    that is gathered; the confirmed row `t` reaches the cell, or not, through `gather_sources`."""
    if not _table_exists(conn, "extraction_relations"):
        return []
    skim, skim_params = _publishable_clause(conn, "x")
    lens_sql, lens_vals = _lens_clause(conn, lens, "x")
    use_sql, use_vals = _usable_clause(unusable_figures(conn, parameter_id), "x")
    return _gather(
        conn,
        "JOIN extraction_relations r ON r.from_extraction_id = x.extraction_id "
        "AND r.relation = 'confirms' JOIN source_value_extractions t "
        f"ON t.extraction_id = r.to_extraction_id AND t.parameter_id = x.parameter_id {_live_figure(conn, 't')}",
        f"x.figure_role IN ({','.join('?' * len(DIRECTION_SUPPLYING_ROLES))}) {skim} {lens_sql} {use_sql}",
        (parameter_id, *DIRECTION_SUPPLYING_ROLES, *skim_params, *lens_vals, *use_vals))


def gather_extraction_links(conn, parameter_id, governing_refs, lens):
    """Every extraction for this parameter, graded by the part it played.

    THE BACKWARD WALK STARTS HERE (migration 077). `gather_sources` returns SOURCES and
    its DISTINCT is load-bearing -- collapsing the 1:N fan-out is what stops one document
    corroborating itself -- so it cannot also tell us WHICH rows governed. This does, and
    the two are deliberately separate functions rather than one that returns both: the
    first answers "how many independent sources", the second "which sentences", and
    conflating them is how the fan-out collapse would leak into the provenance record.

    Returns one dict per extraction, with `role` in:

      governing     figure_role supplies a value AND the row's source survived the tier,
                    verification and supersession gates -- i.e. its ref_id is in the
                    governing set this determination actually used.
      conditioning  figure_role='condition'. Qualifies a governing row. Carried onto the
                    determination so a slope arrives with its run length attached.
      excluded      everything else, with a MANDATORY reason. This is the row that makes
                    a `pending` cell legible: "examined, and here is why it did not
                    answer" reads differently from silence, and the two were previously
                    indistinguishable to everything except a hash collision. A figure whose
                    live lens links do not carry every code the cell states (T-019) is
                    `excluded` first, with that reason: it is LINKED, never dropped, because
                    K02 requires the junction to hold every extraction of the parameter, and
                    it is gathered nowhere (`_lens_clause`).

    Two facts ride along on each dict, beside the role, for the caller to report: `superseded`
    (the row's source has been replaced, so it is not gathered) and, on a `finding` row only,
    `left_out`: "skimmed", "absent" or "repeated" (`_no_rule_repeat`) when the row supplies no direction
    (`gather_findings`) and its source is still current. A skimmed one owes a dedicated reading.

    `governing_refs` is passed in rather than re-derived because the caller has already
    applied the tier/verification/supersession gates; re-deriving them here would be a
    second implementation of the anchoring rule, free to drift from the first.
    """
    # Positional, not by name: this module's connection carries no row_factory, and
    # assuming one made the first cut of this function raise `tuple indices must be
    # integers`. The column order here is the SELECT's, which is the only contract.
    method_col = ("x.extraction_method"
                  if _has_column(conn, "source_value_extractions", "extraction_method")
                  else "NULL")
    # The work a row only repeats a rule of, by the same predicate the direction set is gathered with.
    echo_col = (f"CASE WHEN 1 {_no_rule_repeat(conn, 'x')} THEN NULL ELSE x.echo_of END"
                if _no_rule_repeat(conn, "x") else "NULL")
    rows = conn.execute(
        f"SELECT x.extraction_id, x.ref_id, x.figure_role, x.claim_type, {method_col}, {echo_col}, "
        "e.superseded_by_ref_id IS NOT NULL FROM source_value_extractions x "
        "LEFT JOIN evidence_sources e ON e.ref_id = x.ref_id "
        f"WHERE x.parameter_id = ? {_live_figure(conn, 'x')} ORDER BY x.extraction_id", (parameter_id,)).fetchall()
    gov = set(governing_refs or ())
    lens_sql, lens_vals = _lens_clause(conn, lens, "x")
    in_lens = {r[0] for r in conn.execute(
        f"SELECT x.extraction_id FROM source_value_extractions x WHERE x.parameter_id = ? {lens_sql}",
        (parameter_id, *lens_vals))}
    cell = ", ".join(f"{c}={lens[c]}" for c in LENS_ORDER if lens.get(c))
    unusable = unusable_figures(conn, parameter_id)
    out = []
    for eid, ref, frole, ctype, method, repeats, superseded in rows:
        left_out, held = None, False
        if eid not in in_lens:
            # BEFORE every other branch: a figure the cell's lens does not reach played no part in it.
            role, why = "excluded", (
                f"not stated in this cell's lens ({cell})")     # what that means: run-pipeline section 6, item 3
        elif frole in VALUE_SUPPLYING_ROLES and method in NOT_PUBLISHABLE_METHODS:
            # Checked BEFORE the governing branch: a skimmed row is left out even when its
            # source governs through another, fully read row (owner 2026-10-09).
            role, why = "excluded", (
                f"extraction_method={method!r}: a skimmed figure is not publishable "
                f"(owner ruling 2026-10-09, 'skimmed values are not publishable'); it is "
                f"recorded and shown, never set as the value")
        elif eid in unusable:
            # Before the governing branch, as a skimmed row is (and after it, so a skimmed row keeps that reason): a
            # rejected or untranslated figure sets nothing, even when its source governs through another row.
            role, why = "excluded", unusable[eid]
        elif frole in VALUE_SUPPLYING_ROLES and ref in gov:
            role, why = "governing", None
        elif frole in CONDITIONING_ROLES:
            role, why = "conditioning", None
        elif frole in VALUE_SUPPLYING_ROLES:
            # Value-supplying, but its source did not survive the anchoring gates.
            role, why = "excluded", (
                f"figure_role={frole!r}, but {ref} is not in the governing set (tier, verification or supersession)")
            held = True     # a value this answer did not take up: held, and named beside it when it asks for more
        elif frole is None:
            role, why = "excluded", (
                "figure_role IS NULL -- ungraded, so nothing states whether this row "
                "asserts a value, reports a finding, or states a condition")
        else:
            role, why = "excluded", (
                f"figure_role={frole!r} asserts no value")
            if frole in DIRECTION_SUPPLYING_ROLES and not superseded:
                if method in NOT_PUBLISHABLE_METHODS:
                    left_out = "skimmed"
                    why += (f"; extraction_method={method!r}, so it supplies no direction and "
                            f"owes a dedicated reading (owner 2026-10-21)")
                elif ctype == "absent":
                    left_out = "absent"
                    why += ("; claim_type='absent', so it supplies no direction (it can still "
                            "confirm through a `confirms` edge)")
                if repeats:
                    left_out = left_out or "repeated"
                    why += f"; it only repeats a rule ({repeats}), so it supplies no direction"
        out.append({"extraction_id": eid, "ref_id": ref, "figure_role": frole,
                    "role": role, "exclusion_reason": why, "superseded": bool(superseded),
                    "left_out": left_out, "in_lens": eid in in_lens, "held": held})
    return out


# The unit arithmetic lives in dbcore and its units in `base_units` (T-030), so the writer that refuses an unreadable
# figure and the engine that reads it are one definition. Names are imported back so the engine's names stay valid.
from fractions import Fraction  # noqa: E402
from dbcore import (unit_kind, kind_members, canonical_unit,  # noqa: E402 -- one home (T-016, T-030)
                    from_canonical, bound_on_scale, MARK_STATED, MARK_UNROUNDED)


def derivation_handshake(conn, parameter_id, lens, sources):
    """H2/H3/H4 — which paths this value was derived along, and what gates it.

    THE RULE (DR-2026-07-13, ratified; evidence-architecture.md section 5.5). The corpus
    derives values along two paths that have never been required to meet: TOP-DOWN from
    population and community, BOTTOM-UP from function (the ICF-indexed references/fdr/
    corpus, population-blind at collection). "No mechanism requires the paths to agree
    before a value ships, and dual derivation is undetectable by query."

    BOTH PATHS ARE DERIVED, NOT ASKED FOR (CLAUDE.md rule 8). The population path is present
    when governing evidence exists -- that is what the rest of this engine computes. The
    function path is present when the cell's identity lens has rows in `identity_icf_map`
    -- migration 080's promotion of the functional-deficit-auditor's mapping out of skill
    prose. So `functional_basis` is READ from that table rather than typed onto the
    determination, and `derivation_paths` follows from the pair. Nothing here is a judgment
    a session could get wrong by assertion.

    THE CULTURAL/DIGNITY PROTECTION, and it is the reason this function is careful rather
    than clever. Claims whose normative force is community-rooted remain FULLY ASSERTABLE as
    `population_only`; no functional derivation may flatten, reduce or override a community
    claim; THERE IS NO BOTTOM-UP OVERRIDE OF Co-1. "A signing-space corridor width is not a
    wheelchair-envelope calculation that came out wrong; it is a different claim, held by the
    community whose language it serves."

    So the absence of a function path NEVER downgrades a cell here, and a culturally
    anchored population_only cell owes no rationale. The anchor is checked, not asserted:
    per the ratified boundary criterion, "community-rooted" means anchored by
    Co-1/participatory provenance per `co1_source_type`, and a population_only claim without
    such an anchor "is simply a single-path claim owing the standard named-path rationale;
    it gains no cultural exemption by assertion". That criterion "exists so the protection
    cannot become a route around the mechanism requirement".

    H4 GATES, with the deadlock discipline doctrine specifies:
      * they bind ONLY where a check has actually run -- so this reads gate ROWS, and no
        rows means no gating, which is the correct reading of "no silent pretence of
        coverage" rather than a gap;
      * a gate forces `provisional`, NEVER `stated`, and never below that;
      * the ladder cannot be inverted: a gate binds only when its trigger is at least as
        strong as the cell's best anchor, so "a grey-tier CONTRADICTS cannot pin a
        T1-anchored cell indefinitely".

    Returns (functional_basis_json, derivation_paths, rationale, cultural_anchor_json, gates).
    """
    identity = lens.get("identity_code")

    # --- the function path: the promoted population<->ICF map -------------------
    fb_rows = []
    if identity and _table_exists(conn, "identity_icf_map"):
        fb_rows = conn.execute(
            "SELECT icf_code, mechanism, mapping_confidence, provenance "
            "FROM identity_icf_map WHERE identity_code = ? AND retired_at IS NULL ORDER BY icf_code",
            (identity,)).fetchall()
    functional_basis = json.dumps(
        [{"icf_code": r[0], "mechanism": r[1], "mapping_confidence": r[2],
          "provenance": r[3]} for r in fb_rows]) if fb_rows else None

    # --- the population path ----------------------------------------------------
    has_population = bool(sources)
    has_function = bool(fb_rows)

    # --- the cultural anchor, and it is G3's predicate rather than a new one -----
    #
    # THE RATIFIED BOUNDARY CRITERION (evidence-architecture.md section 6.2, "the
    # protection is anchored, not self-declared"): "community-rooted" means anchored by
    # Co-1/participatory provenance per `co1_source_type` -- `dpo_position_statement`,
    # participatory peer-reviewed work -- or an equivalent documented community process.
    #
    # THAT SET IS ALREADY IMPLEMENTED, ONCE, and it is not re-typed here. G3 grades
    # `dpo_position_statement` as population-grain COMMUNITY CONSENSUS and everything else
    # Co-1 as individual-grain, and `schemas/directness.grain_for()` is that rule's ONE home
    # -- its own comment says so, in the change that closed a finding about two
    # implementations of it disagreeing. Restating the tuple here would reopen exactly that
    # (CLAUDE.md rule 5).
    #
    # WHERE THIS IS NARROWER THAN THE DOCTRINE, STATED RATHER THAN SMOOTHED OVER.
    # "Participatory peer-reviewed work" anchors under the criterion, and the live column now
    # has a value for it, `participatory_research`; G3 grades it individual-grain, so such a
    # source does NOT anchor here and owes the standard named-path rationale instead. That is
    # the conservative direction on purpose: widening it would also move the source's grain,
    # and the cost of erring the other way is every Co-1 claim inheriting the exemption by
    # tier alone, which is the "route around the mechanism requirement" the criterion was
    # written to close. Widening is a ruling, made in `grain_for`, and recorded there.
    anchors = sorted({r["ref_id"] for r in sources
                      if r.get("evidence_type") == "co1"
                      and grain_for("co1", r.get("tier"),
                                    r.get("co1_source_type"))[0] == GRAIN_AGGREGATE})
    cultural_anchor = json.dumps(anchors) if anchors else None

    if has_population and has_function:
        paths, rationale = "dual", None
    elif has_population:
        paths = "population_only"
        rationale = None if cultural_anchor else (
            "no identity_icf_map row characterises %s, so no function path exists to "
            "meet the population path; recorded as a single-path determination per H2. "
            "This is NOT a downgrade: the absence of a functional derivation never reduces "
            "a population-derived claim (DR-2026-07-13, the cultural-claim protection)."
            % (identity or "this lens"))
    elif has_function:
        paths = "function_only"
        rationale = ("no governing population evidence for this cell; the determination "
                     "rests on the functional mapping alone")
    else:
        # No governing evidence and no function path: nothing to derive and no anchor for a gate to cap, but a
        # QUESTION about the cell is still reported with it.
        return functional_basis, None, None, cultural_anchor, _open_gates(conn, parameter_id, lens, 6, questions_only=True)

    # --- H4 ---------------------------------------------------------------------
    best = min((r["tier"] for r in sources if r.get("tier")), default=6)
    gates = _open_gates(conn, parameter_id, lens, best)
    return functional_basis, paths, rationale, cultural_anchor, gates


def _open_gates(conn, parameter_id, lens, best, questions_only=False):
    """The open determination gates that reach this cell, as the engine reports them.

    A gate is skipped when the cell carries a DIFFERENT code in a lens the gate names (a lens the cell does not carry
    never skips it); for a lens with a hierarchy (identity, ICF) "different" means outside the cell's code and its descendants. A QUESTION (OD-21) is reported, never binding, and only on the cells of the groups it names (`dbcore.question_shows`, OD-204). Any other gate binds only when its trigger is at
    least as strong as the cell's best anchor `best` (the ladder-inversion guard)."""
    gates = []
    families = dbcore.lens_families(conn, lens)
    if _table_exists(conn, "determination_gates"):
        for g in conn.execute(
                "SELECT gate_id, verdict, trigger_tier, trigger_evidence_type, "
                "trigger_ref_id, detail, identity_code, icf_code, needs_code "
                "FROM v_open_determination_gates WHERE parameter_id = ?", (parameter_id,)):
            # A lens with a hierarchy counts through parent_code, as the figures do: a parent's cell gathers its descendants'
            # figures, so a gate on a descendant's code reaches it (the gate caps the figure wherever it is read); a gate
            # on the parent's code does not reach a child's cell, which does not gather the parent's own figures.
            named = dict(zip(dbcore.LENS_ORDER, g[6:10]))
            if dbcore.lens_differs(named, lens, families):
                continue                      # a gate on another lens
            if g[1] == "QUESTION":
                if not dbcore.question_shows(conn, named, lens, families):
                    continue                  # raised for another group (OD-204)
                # An objection to a published value, recorded as an open gate (OD-21). It FLAGS the cell and never
                # caps it: it states no tier, so there is no strength to weigh against the cell's anchors, and the
                # book does not call a value wrong because someone asked. It closes with a recorded answer
                # (resolve-determination-gate) or a re-derivation.
                gates.append({"gate_id": g[0], "verdict": g[1], "trigger_tier": None, "binds": False,
                              "question": True, "why": g[5]})
                continue
            if questions_only:
                continue
            if g[2] > best:
                # LADDER-INVERSION GUARD. The trigger is weaker than the cell's best
                # anchor; recorded as not-binding rather than dropped, so a reader can
                # see the gate exists and why it did not bite.
                gates.append({"gate_id": g[0], "verdict": g[1], "trigger_tier": g[2],
                              "binds": False,
                              "why": "trigger is T%d against a T%d anchor -- binding it "
                                     "would invert the ladder" % (g[2], best)})
                continue
            gates.append({"gate_id": g[0], "verdict": g[1], "trigger_tier": g[2],
                          "binds": True, "why": g[5]})
    return gates


def _table_exists(conn, name):
    """Fixture tolerance, as everywhere else in this engine."""
    return conn.execute(
        "SELECT 1 FROM sqlite_master WHERE type IN ('table','view') AND name = ?",
        (name,)).fetchone() is not None


def conditioned_governing(conn, links):
    """The governing claims of `links` that hold only under a condition, as sorted extraction ids:
    those with an OUTGOING `condition_on` edge. The one reader of that fact: `compose_value` takes
    the branches from it and `sha()` hashes it, so an edge filed after a determination moves the
    sha instead of silently changing what the engine would answer."""
    gov = {l["extraction_id"] for l in links if l["role"] == "governing"}
    if not gov or not _table_exists(conn, "extraction_relations"):
        return []
    # An edge to a RETIRED condition figure is kept (T-078): the source still states the claim under a condition; a
    # withdrawn condition figure does not make the claim unconditioned, so it stays a branch (K01 reads the same set).
    return sorted({r[0] for r in conn.execute(
        "SELECT from_extraction_id FROM extraction_relations WHERE relation = 'condition_on'")} & gov)


def compose_value(conn, links, direction, limit=None):
    """The determination's value from its HEADLINE claims; conditioned claims are branches (OR-2).

    A governing claim with an outgoing `condition_on` edge holds only under that condition
    (migration 075: "this figure only holds given a second figure"), so it is a branch beside the
    headline, never part of it (owner, OR-2: "Branches, and an empty headline when all are
    conditioned"). The edge points FROM the conditioned claim (`--from` the claim that holds only
    under the condition, `--to` the condition): an edge ARRIVING at a row conditions nothing (the
    relaxation rows point at the general claim they relax; reading them the other way would push the
    general claims out of the headline). Link roles are unchanged, so a conditioned row stays
    `governing`. Every note returned, a decline included, says how many claims are branches, and
    the notes of a headline that has branches name their denominator as UNCONDITIONED governing
    claims: a note computed over the headline alone is otherwise read as a statement about every
    governing claim. Returns what `_compose_headline` returns.

    `limit` (pilot-12): the limit a replaced answer stated on its other side, kept (`other_side_limit`).

    OPEN OWNER QUESTION (OI-55 (9)): OR-2 (2026-10-29) puts a conditioned claim beside the headline
    even when it is the gentlest value; the rulings of 2026-10-30 say the gentlest value is the
    gentlest value and that the steepest code value is never highlighted. This function encodes
    OR-2 and does not reconcile the three."""
    conditioned = set(conditioned_governing(conn, links))
    headline = [l for l in links
                if not (l["role"] == "governing" and l["extraction_id"] in conditioned)]
    if conditioned and not any(l["role"] == "governing" for l in headline):
        return None, None, None, (f"piecewise only: all {len(conditioned)} governing claim(s) are "
                                  f"conditioned (condition_on); the branches are the answer"), None, []
    vmin, vmax, unit, note, notations, stating = _compose_headline(
        conn, headline, direction, "unconditioned " if conditioned else "", limit)
    if conditioned:
        note = ((note + "; ") if note else "") + (
            f"{len(conditioned)} conditioned claim(s) are branches, not the headline")
    return vmin, vmax, unit, note, notations, stating


def judgeable_refs(recs):
    """The sources whose held figure may be named beside an answer and, once judged, take it: VERIFIED, and of a
    stratum that can give a value here (T1, Co-1, T2, Co-2 and T3 clinical where they may anchor; T4 to T6 as the
    regulatory branch takes them). Grey never: it leaves a cell `pending` everywhere else in this engine."""
    b = classify(recs)
    return {r["ref_id"] for r in _anchors_of(b) + anchoring(b["t3c"]) + b["t45"] + b["t6"]
            if _verified(r) and r["evidence_type"] != EvidenceType.GREY.value}


def other_side_limit(bounds, side, shown_other):
    """The limit today's answer states on the side a judged figure does not move, as (exact bound, the units its
    sources stated it in), or None. `bounds` are those of the figures stating the answer. One exact value ("= 900", both
    its bounds equal) is a value, not a limit on itself: it is replaced with the answer."""
    other = 1 - side
    hits = [(b[other], stated) for b, _unit, stated in bounds.values()
            if b[other] is not None and b[0] != b[1] and float(b[other]) == shown_other]
    return (hits[0][0], frozenset(u for _v, u in hits)) if hits else None


def asks_more(bound, shown, direction):
    """Is `bound` more accommodating than `shown`?"""
    return bound > shown if direction == "higher_is_better" else bound < shown


def judged_same_case(conn, links, answers, eligible_refs):
    """The figures a session has judged to be the same case as a figure that states this cell's answer, as
    {judged figure: every figure it was judged the same as}. The judgment is a `same_case_as` row of
    `extraction_relations`, written by `db.py relate-extraction` with its reason; a withdrawn row is not one. A figure
    with no such row is never returned, so one added later waits for its own judgment; and a row pointing at a figure
    that no longer states the answer (`answers`: the figures stating its preferred bound) returns nothing, so a
    judgment does not outlive the answer it was made against. A figure judged the same as a judged figure counts too. A
    conditioned figure is a branch and is never judged into the headline."""
    if not answers or not _has_column(conn, "extraction_relations", "withdrawn_reason"):
        return {}
    edges = conn.execute("SELECT from_extraction_id, to_extraction_id FROM extraction_relations "
                         "WHERE relation = 'same_case_as' AND withdrawn_reason IS NULL ORDER BY relation_id").fetchall()
    conditioned = {r[0] for r in conn.execute(
        "SELECT from_extraction_id FROM extraction_relations WHERE relation = 'condition_on'")}
    waiting = {l["extraction_id"] for l in links if l["held"] and l["ref_id"] in eligible_refs} - conditioned
    reached = set()
    while True:
        more = {f for f, t in edges if f in waiting and f not in reached and (t in answers or t in reached)}
        if not more:
            break
        reached |= more
    return {f: tuple(t for g, t in edges if g == f) for f in sorted(reached)}


def replaced_by(judged, figures):
    """The figures `figures` stand in for: what each was judged the same as, and what those were judged the same as."""
    out, todo = set(), list(figures)
    while todo:
        for target in judged.get(todo.pop(), ()):
            if target not in out:
                out.add(target)
                todo.append(target)
    return out - set(figures)


def _compose_headline(conn, links, direction, scope="", limit=None):
    """The determination's value, selected MOST-ACCOMMODATINGLY (owner, 2026-07-21).

    Ratified rule, `governance/evidence-architecture.md`: a determination anchors on "the
    MOST ACCOMMODATING available value, read per the parameter's accessibility direction --
    best-for-the-user, not largest-number: the widest minimum corridor, but the LOWEST
    maximum threshold height and the GENTLEST maximum ramp slope." That bullet has carried
    an `[ENGINE-LAG -> DR-2026-07-21 section 5]` marker since it was written, and this
    function is the half that removes it: every `specifications.value_min/value_max/
    value_unit` since the 057 baseline has been NULL because the engine passed literal None
    into those three slots, having no rule it could apply.

    Returns (value_min, value_max, value_unit, note, notations, stating): `stating` is the extraction ids
    of the headline rows whose own bound is a shown bound (OD-59's "its own source"; empty when no value
    is shown). `scope` ("unconditioned " when the
    caller has set conditioned claims aside) prefixes "governing claim(s)" in every note that counts
    or names them, so a denominator is named for what it counts. A NULL triple always arrives with a
    note saying WHY, because "no value" and "no rule to pick one" are different facts and a
    determination that cannot tell them apart is the pending-versus-never-read collision
    again, one column along.

    THE FOUR WAYS IT DECLINES, each reported rather than defaulted:
      * no governing claim states a number (every one is qualitative or a ratio);
      * the governing claims are in DIFFERENT UNITS that no row of `base_units` relates (units of one kind
        compose on the kind's canonical unit, exactly; units of different kinds, or a unit with no row beside
        another, have no common interval, and converting them here would invent a figure no source stated);
      * `direction` is NULL -- nobody has recorded which way is better for a disabled
        person on this parameter, so "most accommodating" has no meaning yet
        (`db.py set-parameter-direction` is the remedy, and the note says so);
      * `direction` is `contested` -- DR-2026-07-21 section 5: where the direction is
        population-contested, most-accommodating selection is INAPPLICABLE, no single value
        is anchored, and the spread is rendered with each population's direction stated.
        Anchoring one number here would silently pick a winner between two groups of
        disabled people, which is the whole thing that safeguard exists to prevent.

    SCOPE, STATED BECAUSE IT IS AN EXTENSION. The owner's wording is about jurisdictions'
    CODE FLOORS differing. This applies the same selection to any divergent governing set,
    because it is the only composition rule this project has ruled and the alternative is
    no value at all. Recorded here rather than assumed so it can be vetoed.
    """
    gov = [l for l in links if l["role"] == "governing"]
    if not gov:
        return None, None, None, None, None, []    # `pending` already says this

    ids = [l["extraction_id"] for l in gov]
    # Same fixture tolerance as the direction lookup: the pilot test builds a synthetic
    # source_value_extractions with only the columns its own assertions need. A fixture
    # that cannot state a value is a fixture with no value to compose, which is a true
    # answer rather than a crash.
    _cols = {r[1] for r in conn.execute("PRAGMA table_info(source_value_extractions)")}
    if not {"claimed_value", "claimed_unit", "comparator", "claim_type"} <= _cols:
        return None, None, None, (
            "this database's source_value_extractions carries no value columns, so no "
            "interval can be composed from it"), None, []
    rows = conn.execute(
        "SELECT extraction_id, claimed_value, claimed_unit, comparator, claim_type "
        "FROM source_value_extractions WHERE extraction_id IN (%s)"
        % ",".join("?" * len(ids)), ids).fetchall()

    # ── COMPOSE ACROSS UNITS OF ONE KIND, NEVER ACROSS KINDS (owner rulings 2026-09-17 and OR-10) ──
    # Each governing bound is placed on a COMMON SCALE. For a unit that is a row of `base_units` -- `1:12` and `5 %` are
    # two notations of one dimensionless gradient, `80 cm` and `800 mm` two units of one length -- the scale is the
    # canonical unit of its quantity kind and the conversion is exact, in Fraction. For a unit with no row the scale
    # IS the stated unit, and two different ones still refuse to compose: millimetres and degrees are different
    # kinds of quantity, and the ruling's ACTION (4) leaves that refusal alone.
    bounds, scales, stated_notations, unparsed, bound_ids = [], set(), set(), [], []
    for _eid, val, unit, cmp_, ctype in rows:
        fam = unit_kind(conn, unit)
        b = bound_on_scale(conn, val, unit, cmp_, ctype)
        if b is None:
            # Still reported, still not silently dropped (086). What changes since the
            # ruling is that a RATIO is no longer in this bucket -- it is a notation
            # this engine can now read, and the 2-of-7 composition that motivated the
            # ruling was exactly these rows going unread.
            unparsed.append((val, unit))
            continue
        bounds.append((b, (unit or "").strip()))
        bound_ids.append(_eid)
        # a scale is a kind or a stand-alone unit, keyed apart so a unit string can never equal a kind id (a unit
        # named like a kind would otherwise merge with the kind's units, in an order-dependent way)
        scales.add(("kind", fam) if fam else ("unit", (unit or "").strip()))
        if fam:
            stated_notations.add((unit or "").strip())
    if not bounds:
        return None, None, None, (
            f"no {scope}governing claim states a numeric value (all are qualitative, or a "
            "notation this engine does not read into a bound)"), None, []
    if len(scales) > 1:
        return None, None, None, (
            "%sgoverning claims are stated in different units (%s); composing an interval "
            "would require a conversion no source stated"
            % (scope, ", ".join(sorted({repr(u) for _b, u in bounds})))), None, []
    family = unit_kind(conn, bounds[0][1])             # one scale, so every bound's unit is of this kind or none is
    unit = (canonical_unit(conn, family) if family
            else (next(iter({u for _b, u in bounds})) or None))

    if direction is None:
        return None, None, unit, (
            "no accessibility_direction recorded for this parameter, so the "
            "most-accommodating rule (owner 2026-07-21) has nothing to read: record it "
            "with db.py set-parameter-direction"), None, []
    if direction == "contested":
        return None, None, unit, (
            "accessibility_direction is CONTESTED -- most-accommodating selection is "
            "inapplicable (DR-2026-07-21 section 5) and no single value is anchored; the "
            "spread is rendered with each population's direction stated"), None, []

    caveat = None
    if unparsed:
        _shown = ", ".join(sorted({repr(v) for v, _u in unparsed}))
        caveat = (f"composed from {len(bounds)} of {len(bounds) + len(unparsed)} {scope}governing "
                  f"claims: {len(unparsed)} state no parsable numeric bound ({_shown}) and "
                  f"contribute to the cell's STATE but not to this interval")

    los = [b[0] for b, _u in bounds if b[0] is not None]
    his = [b[1] for b, _u in bounds if b[1] is not None]
    if direction == "higher_is_better":
        # The widest minimum: the most demanding floor is the one that serves most people.
        vmin = max(los) if los else None
        vmax = max(his) if his else None
    else:                                        # lower_is_better
        # The gentlest maximum, the lowest ceiling.
        vmin = min(los) if los else None
        vmax = min(his) if his else None

    if limit:       # pilot-12: the limit a replaced answer stated on its other side stays, tighter where these state one
        value, units = limit
        if direction == "higher_is_better":
            vmax = value if vmax is None else min(vmax, value)
            bounds += [((None, value), u) for u in units]      # who stated it, for the notations below
        else:
            vmin = value if vmin is None else max(vmin, value)
            bounds += [((value, None), u) for u in units]
        stated_notations |= set(units) if family else set()

    # ── AN INCOHERENT INTERVAL IS A DEFECT, NOT A VALUE ───────────────────────────
    # vmin > vmax cannot describe anything. It arises when a claim carries NO
    # comparator: `dbcore.bound_on_scale`'s own docstring says the comparator IS the bound, and
    # a bare number is read as a POINT, so a ceiling stored without `<=` contributes
    # a floor as well. Before the 2026-09-17 ruling this was unreachable on parameter
    # 3 by luck -- the offending row was written as a ratio and the engine could not
    # read ratios, so it never reached the selection at all. Reading it exposed the
    # row. Refusing here rather than emitting means a missing comparator surfaces as
    # a named defect instead of a nonsense interval on a published determination.
    if vmin is not None and vmax is not None and vmin > vmax:
        _pointy = sorted({repr(u) for b, u in bounds
                          if b[0] is not None and b[0] == b[1]})
        return None, None, unit, (
            "INCOHERENT INTERVAL: the most-accommodating selection gives a minimum "
            "above its maximum, which describes nothing. The usual cause is a "
            "governing claim stored with NO comparator, which is read as a point "
            "value and so contributes a floor as well as a ceiling"
            + (" — point-valued claims are in %s" % ", ".join(_pointy) if _pointy else "")
            + ". Fix the comparator on the extraction (`db.py amend-extraction "
              "--field comparator`), do not widen the interval here"), None, []

    # ── PRESENT BOTH ──────────────────────────────────────────────────────────────
    # Every notation the governing set states, carrying the SELECTED bound. A notation
    # is `stated` when some governing claim wrote this very bound that way, and
    # `derived` when the engine rendered it -- and a derived rendering that does not
    # terminate is marked inexact, because ACTION (3) forbids a rounded figure standing
    # where a source's own figure would. 1:12 is 8.333...% and this says so.
    notations = None
    if family:
        _lo_from = {u for b, u in bounds if vmin is not None and b[0] == vmin}
        _hi_from = {u for b, u in bounds if vmax is not None and b[1] == vmax}
        # A POINT is ONE claim that states one value (both bounds are its own): shown at the nearest increment on both
        # ends. A floor and a ceiling that merely coincide are two claims: the minimum is still never shown below its
        # source and the maximum never above (OD-22: "a minimum never shows below the source, a maximum never above
        # it"), the rule is dbcore.SHOWN_STEPS.
        _point = vmin is not None and any(b[0] == vmin and b[1] == vmin for b, _u in bounds)
        _lo_kind, _hi_kind = (None, None) if _point else ("min", "max")

        def _num(text):
            try:
                return Fraction(text)
            except (TypeError, ValueError):
                return None                    # an a:b figure is no number to order

        notations = []
        for member in kind_members(conn, family):
            if member not in stated_notations:
                continue                      # the governing set never used it
            lo = from_canonical(conn, vmin, member, _lo_kind, _lo_from)
            hi = from_canonical(conn, vmax, member, _hi_kind, _hi_from)
            _a, _b = _num(lo[0]), _num(hi[0])
            _crossed = _a is not None and _b is not None and _a > _b
            if _crossed:
                # the increment cannot hold both bounds on their safe sides (a minimum rounded up passes a maximum
                # rounded down): show the exact conversion of each, which is on no wrong side, and say so
                lo = from_canonical(conn, vmin, member, _lo_kind, ())
                hi = from_canonical(conn, vmax, member, _hi_kind, ())
            lo_mark = None if lo[0] is None else MARK_STATED if member in _lo_from else (MARK_UNROUNDED if _crossed else lo[2])
            hi_mark = None if hi[0] is None else MARK_STATED if member in _hi_from else (MARK_UNROUNDED if _crossed else hi[2])
            notations.append({
                "notation": member,
                "min": lo[0], "max": hi[0],
                # each bound says how it was reached: `stated` (a source wrote this bound in this unit) or derived,
                # with the rounding direction, because no source stated 765 mm for a bound it stated as 30 in
                "min_mark": lo_mark, "max_mark": hi_mark,
                "stated": all(m == MARK_STATED for m in (lo_mark, hi_mark) if m is not None),
                "exact": bool(lo[1] and hi[1]),
            })
        if len(notations) > 1:
            caveat = ((caveat + "; ") if caveat else "") + (
                "value presented in %d notations of one quantity (owner ruling "
                "2026-09-17: present both, never choose)" % len(notations))
        if stated_notations - {unit}:
            caveat = ((caveat + "; ") if caveat else "") + (
                "the headline is in %s, the canonical unit of its kind, converted from the stated %s"
                % (unit, ", ".join(sorted(repr(u) for u in stated_notations))))

    stating = sorted(i for i, (b, _u) in zip(bound_ids, bounds)
                     if (vmin is not None and b[0] == vmin) or (vmax is not None and b[1] == vmax))
    return (float(vmin) if vmin is not None else None,
            float(vmax) if vmax is not None else None,
            unit, caveat, notations, stating)


def link_payload(links):
    """The governing set as `derivation_sha` hashes it, and as K01 recomputes it.

    ONE STRING, ONE FORMAT, TWO CALLERS -- this module and test_db_integrity's K01. The
    previous payload used the governing REF list plus an unfiltered extraction COUNT, and
    the count was there (per sha()'s own docstring) because the ref list alone could not
    distinguish a parameter never read from one read and rejected. Storing the graded
    links makes the real set recomputable in one query, which is the thing that docstring
    wanted and ruled out only because nothing stored it.

    Role is inside the hash, not just the id: a row moving excluded -> governing is
    EXACTLY the change that must move the attestation, and it moves no id. So is the figure's
    in-lens state for this cell (pilot-6, T-019): a lens link added to or retired from a figure that
    stays `excluded` for another reason changes no role, and an out-of-lens figure is hashed as
    `<role>:<id>:out`. The state is `l["in_lens"]`, read from `v_live_lens_links` when the links
    were graded, never a copy; K01 re-derives it from the same view and the stored reason must agree.
    """
    return "|".join(sorted(f"{l['role']}:{l['extraction_id']}" + ("" if l["in_lens"] else ":out")
                           for l in links))


def count_extractions(conn, parameter_id, lens):
    """How many extraction rows of this parameter are stated in the cell's lens (`_lens_clause`),
    across all sources.

    Reported alongside the source count so a reader can see the 1:N fan-out rather
    than infer it: 2 sources and 9 extractions is a normal, ruled shape (D-0168), and
    a report showing only "2 sources" hides which of the two carried the clauses.
    """
    lens_sql, lens_vals = _lens_clause(conn, lens, "x")
    return conn.execute(
        f"SELECT COUNT(*) FROM source_value_extractions x WHERE x.parameter_id = ? {lens_sql}",
        (parameter_id, *lens_vals)).fetchone()[0]


def unkeyed_models(conn, lens, links):
    """The lens columns this cell's key leaves NULL but that some governing figure's live links
    carry, in LENS_ORDER: reported, never acted on. Several codes of one model are several cells."""
    gov = [l["extraction_id"] for l in links if l["role"] == "governing"]
    marks = ",".join("?" * len(gov))
    return [c for c in LENS_ORDER if gov and not lens.get(c) and conn.execute(
        f"SELECT 1 FROM v_live_lens_links WHERE extraction_id IN ({marks}) "
        f"AND {c} IS NOT NULL LIMIT 1", gov).fetchone()]


def population_match(conn, ref_id, population):
    """Return a match_grade ONLY when a row is attributable to THIS population.
    target_population is free text, so attribution is conservative: the row must
    name the population code as a word (case-insensitive). Rows that exist but
    cannot be attributed to this population are NOT evidence of directness for
    it — the dimension stays NOT_ASSESSED (G2; a grade assessed against another
    population must never condition this cell)."""
    if not population:
        # No identity lens on this cell — a determination stated only in ICF or access-need
        # terms has no population to attribute a match row TO. The dimension is
        # then unassessed rather than absent, which is G2 exactly: consolidation caps at
        # DOWN-WEIGHTED and the source is flagged. Never silently EXACT.
        return None
    rows = conn.execute(
        "SELECT match_grade, target_population FROM evidence_population_match "
        "WHERE ref_id = ? ORDER BY match_id", (ref_id,)).fetchall()
    import re as _re
    for grade, target in rows:
        if target and _re.search(rf"\b{_re.escape(population)}\b", target, _re.I):
            return grade
    return None


def assess_source(conn, src, claim_scale, population):
    """Per-source directness record under pilot rules (G2/G3/G6 active)."""
    grain, grain_why = grain_for(src["evidence_type"], src["tier"], src["co1_source_type"])
    sd = scale_directness(grain, claim_scale)
    mg = population_match(conn, src["ref_id"], population)
    if mg is not None:
        pop = population_directness_from_match_grade(mg)
    else:
        pop = NOT_ASSESSED  # G2: applies but unassessed — never graded as EXACT
    # VALUE DIMENSION: NOT_ASSESSED, and it stays that way.
    #
    # The reason is not that the table is empty — it is writable from 2026-09-10 and
    # this engine now gathers BY its rows. The reason is that NO VALUE-DIRECTNESS
    # GRADING RULE EXISTS IN THIS REPOSITORY. Grading "how directly does this
    # source's stated value bear on this cell" is a judgment act with doctrine behind
    # it, and inventing one here — at the point where it is least visible and most
    # load-bearing — is stop condition 4 of the operative plan: "Any step needing a
    # value-directness grading rule. None exists. Do not invent one."
    #
    # This comment previously read that the table "holds 8 rows as of migration 052
    # and, since that migration, an item_code to join them on". Both halves are now
    # false: the item layer was emptied 2026-09-01 and migration 073 retired
    # `item_code` from this table outright. Corrected rather than deleted, because
    # the SUBSTANTIVE claim — G2 stands, applies but unassessed, never silently
    # full-match — never depended on either.
    val = NOT_ASSESSED
    cond = consolidate(pop, val, sd)
    tier_ok = check_tier_consistency(src["evidence_type"], src["scope"], src["tier"])
    # THE TIER GATE (B5a). A source whose stored tier is not derivable from its own
    # (evidence_type, scope) CANNOT ANCHOR. `tier_basis` is the sentence a `stated`
    # determination offers as its warrant — "T1+CO1+T2" — so anchoring on a source
    # whose tier the repository cannot re-derive is asserting a warrant out of an
    # input the engine's OWN report flags as underivable. That is not a marginal
    # case: on the 2026-09-10 walk, 8 of the 10 sources in the governing set were
    # flagged `tier_inconsistent` and the cell still came out `stated`.
    #
    # Implemented as CONDITIONING rather than as a separate filter, deliberately.
    # `anchoring()` is the single function that decides what may anchor (§1.7), and
    # routing the gate through it means the exclusion propagates everywhere anchoring
    # is consulted — the T1/Co-1/T2/Co-2 set AND the T3-clinical set — instead of
    # being applied in one branch and forgotten in another. NON-ANCHORING also lands
    # the ref in the `discounted` role of `convergence_sources`, whose own definition is "cannot anchor", so
    # the convergence record says what happened rather than hiding it.
    #
    # WHAT THIS DOES NOT DO, stated so silence is not read as oversight: it does not
    # touch the G1 regulatory branch, which reads `b["t45"] + b["t6"]` unfiltered.
    # That branch emits a code-only answer (`stated` since OD-96, 2026-12-14; a proxy
    # determination stays `provisional`) at its sources' marker. Widening
    # the gate to cover it is a doctrinal call about what an underivable tier means
    # for a code floor, and it is left open rather than decided here.
    #
    # The pre-gate grade is kept so the report shows both: a reader can see that a
    # source was DOWN-WEIGHTED on directness AND non-anchoring on tier, rather than
    # seeing one verdict and guessing which rule produced it.
    cond_before_tier_gate = cond
    if not tier_ok:
        cond = COND_NON_ANCHORING
    return {
        "ref_id": src["ref_id"], "tier": src["tier"], "evidence_type": src["evidence_type"],
        "grain": grain, "grain_why": grain_why, "scale_directness": sd,
        "population_directness": pop, "value_directness": val, "conditioning": cond,
        "conditioning_before_tier_gate": cond_before_tier_gate,
        "needs_population_assessment": pop == NOT_ASSESSED,
        "tier_consistent": tier_ok,
        "verification_status": src["verification_status"],
        "verification_disposition": src.get("verification_disposition"),
    }


def classify(recs):
    """Bucket assessed sources into doctrinal strata (disqualified sources excluded)."""
    live = [r for r in recs if not _is_disqualified(r)]
    b = {"t1": [], "co1": [], "t2": [], "co2": [], "t3c": [], "t3g": [], "t45": [], "t6": []}
    for r in live:
        t, ty = r["tier"], r["evidence_type"]
        if ty == "co1":
            # §2.2 cond. 2: Co-1 counts toward `stated` only when VERIFIED
            if _verified(r):
                b["co1"].append(r)
            else:
                b.setdefault("co1_unverified", []).append(r)
        elif ty == "co2":
            b["co2"].append(r)
        elif t == 1 and ty == "clinical":
            b["t1"].append(r)
        elif t == 2 and ty in ("sr_meta", "standard_eb"):
            b["t2"].append(r)
        elif t == 3 and ty == "clinical":
            b["t3c"].append(r)
        elif t == 3:
            b["t3g"].append(r)
        elif t in (4, 5):
            b["t45"].append(r)
        elif t == 6:
            b["t6"].append(r)
        else:
            b.setdefault("other", []).append(r)
    return b


def anchoring(recs):
    """A source anchors only if its conditioning permits (§1.7): never NON-ANCHORING/DISCOUNTED."""
    return [r for r in recs if r["conditioning"] not in (COND_NON_ANCHORING, COND_DISCOUNTED)]


def _anchors_of(b):
    """The anchoring sources of the four strata that can anchor, from `classify`'s buckets."""
    return anchoring(b["t1"]) + anchoring(b["co1"]) + anchoring(b["t2"]) + anchoring(b["co2"])


def sha(parameter_id, lens, links, conditioned=()):
    """Cell-scoped derivation sha: parameter + the three lens codes + the graded link set + the
    conditioned governing claims + rule version, so pending cells do not all share one constant
    hash and staleness stays checkable.

    The payload is byte-for-byte what test_db_integrity K01 recomputes when it verifies a stored
    sha. Two implementations of one hash that disagree is a hash that attests nothing, so this one
    and K01's move together or not at all. `lens` is the code dict from pilot-6 on (four slots to pilot-6, three from pilot-7), joined with
    `|` in LENS_ORDER (a code never contains the separator, so two splits of the same characters
    across two models cannot collide); the earlier link-set labels hashed the COALESCE key
    (`lens_key()`), which K01 keeps for them (COALESCE_LENS_SHA_VERSIONS). The links are
    `link_payload()`: each extraction's role and whether the cell's lens reaches it (pilot-6).
    `conditioned` (pilot-5) is `conditioned_governing()`, hashed as a `|branches:` term only when
    non-empty; K01 recomputes it from `extraction_relations`.

    THE SHA IS NOT A COUNT OF EVIDENCE. Before migration 077 it hashed an unfiltered extraction
    count so that a parameter never read and one read and rejected hashed differently; the graded
    links say the same thing, and each extraction of the parameter the cell reaches is among them,
    so the sha moves when evidence for the parameter is added or a figure leaves the cell's lens,
    not only when the stored row is edited. That is the doctrine it was built for: evidence-
    architecture §10 mechanical check 2, "same evidence + same rule_version => same state + same
    derivation_sha". A determination stamped before an extraction arrived, or before a lens link
    was added or retired, IS stale, and K01 saying so is the check working.
    """
    # The branch term (pilot-5): the governing claims that hold only under a condition
    # (`conditioned_governing`), absent when there are none. Without it the headline would depend on
    # `extraction_relations`, which the sha does not otherwise read, and an edge filed after the
    # determination would change the answer with nothing going red.
    branches = ("|branches:" + ",".join(map(str, sorted(conditioned)))) if conditioned else ""
    payload = (f"{parameter_id}|{'|'.join(lens.get(c) or '' for c in LENS_ORDER)}|"
               + link_payload(links) + branches + "::" + RULE_VERSION)
    return hashlib.sha256(payload.encode()).hexdigest()


def _verified(rec):
    """Only a VERIFIED source earns a band ("must be verified", owner 2026-10-21). An unverified
    one may still anchor a determination (D-0157: a return pass is owed); an answer that rests on it is
    flagged by `has_unverified_sources` (`dbcore.unverified_behind`). When it states the shown value
    the cell is refused (`own`, OD-99); otherwise it is left out of the marker, so it can neither raise
    nor lower it, and a cell that shows no value and has no verified governing source is weak
    (evidence-methodology 2.8)."""
    return (rec["verification_status"] or "") in VERIFIED_OK


def own(rec, confirmed_band=None):
    """One source's mark under the tier-system section 5 table, for a source that states the shown
    value (OD-59, "its own"): the warning marker for a grey basis, whatever the tier (OD-64, "triangle
    for all"); None for a source that is not VERIFIED, because which mark its value carries is OD-99
    Question 1 (and, if it could not be retrieved, OD-100), answered by the owner and not yet built, so the caller refuses;
    otherwise its band under confirmation by study (R39, `_confirmed_bands`) or its own circle."""
    if rec["evidence_type"] == EvidenceType.GREY.value:
        return EvidenceMarker.WARNING
    if not _verified(rec):
        return None
    return confirmed_band or band(rec["tier"], rec["evidence_type"])


def thin_extractions(conn, lens, extraction_ids):
    """The figures among `extraction_ids` that reach this cell only through THIN links: for some lens the cell states,
    every live link of the figure that carries that code (or a descendant, as `_lens_clause` counts) is basis `context`
    with no `connection_ref_id`, so nothing recorded in the repository establishes the connection between the group and
    the figure (owner 2026-12-14, OD-140; migration 171). Evidence of absence in the repository: a call for targeted
    research and connection mining. A value only thin figures state takes the warning marker (`determine`)."""
    ids = sorted(set(extraction_ids))
    if not ids:
        return set()
    thin = set()
    for c in LENS_ORDER:
        if not lens.get(c):
            continue
        seen = {}
        for eid, basis, conn_ref in conn.execute(
                f"SELECT k.extraction_id, k.basis, k.connection_ref_id FROM v_live_lens_links k "
                f"WHERE k.extraction_id IN ({','.join('?' * len(ids))}) AND k.{c} IN {dbcore.family_sql(conn, c)}",
                (*ids, lens[c])):
            seen[eid] = seen.get(eid, True) and basis == "context" and conn_ref is None
        thin |= {eid for eid, only_thin in seen.items() if only_thin}
    return thin


def _confirmed_bands(conn, parameter_id, links, confirmer_anchors, lens, bands, rule_bands=None):
    """R39: each governing source's band under confirmation by study. One confirmed clause does
    not confirm the code (owner 2026-10-21): an unconfirmed row takes its source's own band
    (`bands`, the tier-system section 5 table; it was weak while a regulatory source could be
    nothing else), and a source takes the floor of the mean of its rows, so it reaches the
    confirming band only when every row does. Returns (bands, confirmed, by_row, confirmed_rows): every
    governing source's band, the sources every governing row of which a study confirms (only those are a
    "confirmed claim, not a regulation-only floor", OR-22 and OR-22b), every governing row's own band and the
    rows a study confirms. A row
    no study confirms that takes its figure from a rule (the `rule_bands` argument) carries the
    rule's band, not its source's (OD-180).

    A row is confirmed by a `confirms` edge, whose referent is that row, from a row that is a study's
    own (`STUDY_ROOT_TYPES`: a row that repeats a rule, or whose origin is untraced or empty, confirms
    nothing; a fixture without `root_type` is not asked) of a VERIFIED
    anchoring source (`confirmer_anchors`, from `gather_confirmers`: not the direction set, which
    leaves out an `absent` row) through a finding row of THIS parameter that is
    not skimmed (`_publishable_clause`). An `absent` row confirms, because the edge is itself the
    claim: a study that tested the existing value and found no case to change it supports that
    value (owner, 2026-10-21, REF-00980: "the absence of the findings is actually research support
    for that tested code value"). The edge needs a row referent and a quote, so an absence that
    examined nothing carries no such edge and confirms nothing. A confirmed row takes the floor of
    the mean of its confirmers' bands, a source the floor of the mean of its rows'. A `to_label`
    referent names no row and confirms nothing. The confirming row is stated in the cell's lens
    (`_lens_clause`, as in `gather_confirmers`): a finding tagged for another group confirms nothing
    here, though its source is a confirmer through a row that is."""
    rows = {l["extraction_id"]: l["ref_id"] for l in links if l["role"] == "governing"}
    rule_bands = rule_bands or {}
    confirmer_bands = {r["ref_id"]: band(r["tier"], r["evidence_type"])
                       for r in confirmer_anchors if _verified(r)}
    skim, skim_params = _publishable_clause(conn, "e")
    lens_sql, lens_vals = _lens_clause(conn, lens, "e")
    study_sql = (f"AND e.root_type IN ({','.join(repr(t) for t in STUDY_ROOT_TYPES)})"
                 if _has_column(conn, "source_value_extractions", "root_type") else "")
    confirmers = {}
    for to_id, from_ref in conn.execute(
            "SELECT r.to_extraction_id, e.ref_id FROM extraction_relations r "
            "JOIN source_value_extractions e ON e.extraction_id = r.from_extraction_id "
            "WHERE r.relation = 'confirms' AND e.parameter_id = ? "
            "AND e.figure_role IN (%s) %s %s %s AND r.to_extraction_id IN (%s)"
            % (",".join("?" * len(DIRECTION_SUPPLYING_ROLES)), study_sql, skim, lens_sql, ",".join("?" * len(rows))),
            (parameter_id, *DIRECTION_SUPPLYING_ROLES, *skim_params, *lens_vals, *rows)
            ) if rows and _table_exists(conn, "extraction_relations") else ():
        if from_ref in confirmer_bands:
            confirmers.setdefault(to_id, {})[from_ref] = confirmer_bands[from_ref]
    by_row = {eid: floor_mean(confirmers[eid].values()) if eid in confirmers else rule_bands.get(eid, bands[ref])
              for eid, ref in rows.items()}
    by_source = {}
    for eid, ref in rows.items():
        by_source.setdefault(ref, []).append(by_row[eid])
    return ({**bands, **{ref: floor_mean(rb) for ref, rb in by_source.items()}},
            {ref for ref in by_source if all(eid in confirmers for eid, r in rows.items() if r == ref)}, by_row,
            set(confirmers))


def _beside_note(conn, links, eligible_refs, direction, shown, unit, today, promoted, judged, answers, left_out):
    """What stands beside the answer `shown`: that the figure shown was judged, and what it is in place of; each judged
    figure that is not shown, and why; and the figures held that ask for more and that no session has judged to be the
    same case as this answer. Sentences only; the value is never changed here."""
    named = lambda ids: ", ".join(f"extraction {e}" for e in sorted(ids))                   # noqa: E731
    in_unit = f" {unit}" if unit else ""
    said = []
    if promoted:
        said.append(f"the figure shown ({named(promoted)}), in place of {today:g}{in_unit}, was judged by a session to "
                    f"be the same case as the answer it replaces ({named(replaced_by(judged, promoted) & answers)});"
                    " the judgment and its reason are recorded")
    for why in sorted(set(left_out.values())):
        said.append(f"a figure judged to be the same case is not shown "
                    f"({named(e for e, w in left_out.items() if w == why)}): {why}")
    conditioned = {r[0] for r in conn.execute(
        "SELECT from_extraction_id FROM extraction_relations WHERE relation = 'condition_on'")} \
        if _table_exists(conn, "extraction_relations") else set()
    wait = {l["extraction_id"]: l["ref_id"] for l in links if l["held"] and l["ref_id"] in eligible_refs
            and l["extraction_id"] not in conditioned and l["extraction_id"] not in judged}
    side = 0 if direction == "higher_is_better" else 1
    more = {e: float(b[side]) for e, (b, u, _stated) in dbcore.scaled_bounds(conn, wait).items()
            if u == unit and b[side] is not None and asks_more(float(b[side]), shown, direction)}
    if more:
        top = (max if direction == "higher_is_better" else min)(more.values())
        refs = sorted({wait[e] for e in more})
        said.append(f"{len(more)} figure(s) from {len(refs)} source(s) are more accommodating than this answer and are "
                    f"held beside it, not judged to be the same case as this answer ({', '.join(refs)}); the furthest is "
                    f"{top:g}{in_unit} ({named(e for e, v in more.items() if v == top)})")
    return said


def determine(conn, parameter_id, lens, slug, note):
    """The pure determination function. Returns (record dicts for insert, log).

    `lens` is the three-column dict; at least one value is non-None (D-0182). Only the
    identity lens conditions population-directness, because that is the only one
    evidence_population_match.target_population is written in — a cell in ICF or
    access-need terms alone leaves the dimension NOT_ASSESSED, which caps it at
    DOWN-WEIGHTED under G2 rather than pretending to a match.
    """
    identity = lens.get("identity_code")
    # THE SUBJECT, not the topic. Sources are gathered by the extractions they hold
    # for THIS parameter (B4c); `slug` no longer selects evidence and is carried only
    # as the topic the determination was recorded under.
    #
    # THE ABSENT CELL HAS NO ROW (OD-08, delegated resolution 2026-11-12; T-019). When no figure of the
    # parameter is stated in this lens there is nothing to determine, and a row ("pending, with a gap")
    # would claim a determination for a group nobody has evidence for. The refusal lives here, not in
    # `main`, so every caller sees it. The engine cannot judge whether the lens is relevant to the
    # parameter, so the gap is the judgment session's to raise.
    n_extractions = count_extractions(conn, parameter_id, lens)
    n_outside_lens = conn.execute(f"SELECT COUNT(*) FROM source_value_extractions x WHERE x.parameter_id = ? "
                                  f"{_live_figure(conn, 'x')}", (parameter_id,)).fetchone()[0] - n_extractions
    if n_extractions == 0:
        raise Refusal(
            f"no figure of parameter {parameter_id} is stated in this lens "
            f"({', '.join(f'{c}={lens[c]}' for c in LENS_ORDER if lens.get(c))}): the cell has no "
            f"row. If the lens is relevant to the parameter, record the absence as a gap at "
            f"judgment (db.py add-gap, naming the parameter and the lens); a figure is "
            f"given a lens only with warrant (db.py add-lens-link). Nothing was written.")
    sources = gather_sources(conn, parameter_id, lens)
    recs = [assess_source(conn, s, SCALE_POPULATION, identity) for s in sources]
    b = classify(recs)
    # THE DIRECTION SET (owner 2026-09-16, ACTION 2). Sources holding a `finding` for
    # this parameter: they measured an effect without stating a value. Assessed through
    # exactly the same gates as the value-supplying set -- tier consistency,
    # disqualification, population directness -- because a finding that cannot anchor
    # for one of those reasons cannot carry a proxy inference either.
    finding_sources = gather_findings(conn, parameter_id, lens)
    finding_recs = [assess_source(conn, s, SCALE_POPULATION, identity)
                    for s in finding_sources]
    fb = classify(finding_recs)
    finding_anchors = _anchors_of(fb)
    # THE CONFIRMING SET. Which sources raise a proxy answer's marker is read on its own, not off
    # the direction set: an `absent` finding supplies no direction and still confirms a code.
    confirmer_recs = [assess_source(conn, s, SCALE_POPULATION, identity)
                      for s in gather_confirmers(conn, parameter_id, lens)]
    confirmer_anchors = _anchors_of(classify(confirmer_recs))
    # §2.8 verification-status machinery
    live = [r for r in recs if not _is_disqualified(r)]
    all_disqualified = bool(recs) and not live
    anchors = _anchors_of(b)
    t3c = anchoring(b["t3c"])
    regulatory = b["t45"] + b["t6"]
    down_weighted = [r["ref_id"] for r in recs if r["conditioning"] == COND_DOWN_WEIGHTED]
    discounted = [r["ref_id"] for r in recs
                  if r["conditioning"] in (COND_DISCOUNTED, COND_NON_ANCHORING)]

    axes_clinical = [r["ref_id"] for r in anchors + t3c if r["evidence_type"] not in ("co1", "co2")]
    axes_co1 = [r["ref_id"] for r in anchors if r["evidence_type"] == "co1"]
    axes_co2 = [r["ref_id"] for r in anchors if r["evidence_type"] == "co2"]
    n_axes = sum(1 for a in (axes_clinical, axes_co1, axes_co2) if a)

    conv = None
    # WHOM THE CELL IS FOR, read off its key (OD-48, "whom it is for"; T-056 item 3a): `universal` when it
    # names no identity, `population` otherwise. What it rests on is `regulatory_stratum_only`'s alone.
    state = None
    design_scale = SCALE_POPULATION if identity else SCALE_UNIVERSAL
    tier_basis, governing, conf, gap_needed = None, [], None, False
    code_floor_only, regulatory_stratum_only = 0, 0
    rests_on_proxy_inference = 0
    falsification = None

    supporting = []
    if anchors:
        state = "stated"
        governing = sorted(r["ref_id"] for r in anchors)
        # tier_basis describes the GOVERNING set only (adversarial finding 8);
        # supporting strata (e.g. T3 when anchors exist) are listed separately.
        parts = [p for p, k in (("T1", b["t1"]), ("CO1", b["co1"]), ("T2", b["t2"]),
                                ("CO2", b["co2"])) if anchoring(k)]
        tier_basis = "+".join(parts)
        if t3c:
            supporting = sorted(r["ref_id"] for r in t3c)
        axes_named = [n for n, a in (("clinical", axes_clinical), ("co1", axes_co1),
                                     ("co2", axes_co2)) if a]
        if n_axes >= 2:
            # Axis co-presence is real; value-level convergence is NOT assessable
            # here. pending_assessment is the honest status — never claim
            # 'convergent' on ungraded values (G2 spirit).
            # The reason used to be given as "source_value_extractions empty",
            # both here and in the emitted rationale below. That is now false in
            # general (8 rows, item-typed since migration 052) AND it was never
            # something this code checked — it asserted a fact about the table it
            # had not queried. The true reason is narrower and does not expire:
            # no rule exists for grading value-level convergence, so nothing here
            # can grade it.
            # Rendering a pending_assessment cell deviates from §3.4's no-render
            # rule and is DR-gated as item G8 (mandatory disclosure in rendering).
            conv_status = "pending_assessment"
            rationale = (f"{n_axes} evidence axes present ({'/'.join(axes_named)}). "
                         f"Value-level convergence not yet assessable: no rule "
                         f"exists for grading agreement between extracted values; "
                         f"assessment queued, not assumed."
                         + (f" Supporting (non-governing) T3: {', '.join(supporting)}."
                            if supporting else ""))
        else:
            conv_status = "single_axis"
            axis = axes_named[0] if axes_named else "clinical"
            rationale = (f"single evidence axis: {axis}"
                         + (f"; supporting (non-governing) T3: {', '.join(supporting)}"
                            if supporting else ""))
        conv = dict(status=conv_status, clinical=axes_clinical, co1=axes_co1, co2=axes_co2,
                    downw=down_weighted, disc=discounted, rationale=rationale, synth=None)
        falsification = ("Overturned if the anchoring sources are retracted/superseded, or if "
                         "value-level extraction shows the axes diverge (then divergence protocol "
                         "§3.3 applies and a synthesis approach is owed).")
    elif t3c:
        # DR-2026-07-12-tier3-stated-threshold: T3-clinical-alone -> provisional
        state = "provisional"
        governing = sorted(r["ref_id"] for r in t3c)
        tier_basis = "T3-only"
        conv = dict(status="single_axis", clinical=[r["ref_id"] for r in t3c], co1=[], co2=[],
                    downw=down_weighted, disc=discounted,
                    rationale="single evidence axis: T3-clinical alone — 'rarely the sole basis' "
                              "(tier-system.md §1); provisional per tier3-stated-threshold DR",
                    synth=None)
        conf = dict(present=["Tier 3 lower-control primary clinical research"],
                    absent=["No Tier 1 clinical", "No Co-1", "No Tier 2 synthesis", "No Co-2 CPG"],
                    basis=f"Qualified synthesis from {len(t3c)} T3-clinical sources on {slug}")
        falsification = ("Overturned if T1/Co-1/T2/Co-2 evidence emerges (cell upgrades to stated "
                         "per §2.7) or the T3 sources are retracted (cell downgrades to pending).")
    elif regulatory:
        # G1: a regulatory-stratum determination. It may be NAMED best practice (owner
        # 2026-10-30, ratified in the second entry of that date; tier-system section 8, Option A),
        # with the code-derived flag; its marker is its sources' circle (T-117). Code-only is
        # `stated` (owner 2026-12-14 (seventh), OD-96); a proxy determination stays `provisional`.
        #
        # ── OPEN DOCTRINAL QUESTION, RECORDED 2026-09-10, DELIBERATELY NOT DECIDED ──
        # The B5a tier gate above conditions a source to NON-ANCHORING when its stored
        # tier is not derivable from its own (evidence_type, scope). That gate reaches
        # this branch NOT AT ALL: `regulatory = b["t45"] + b["t6"]` is unfiltered, and
        # unlike the T1/Co-1/T2/Co-2 and T3-clinical sets it does not pass through
        # `anchoring()`. Two consequences, both real and neither reachable on today's
        # corpus (0 sources at T4-T6, measured 2026-09-10):
        #
        #   1. A T4 source with scope=NULL -- tier underivable, exactly the state all
        #      nine live sources are in -- still reaches an answer (`stated` since OD-96),
        #      basis='T4-5-only', and writes a `specifications` row plus a `governing`
        #      link on a tier the repository cannot re-derive. The B5a comment in
        #      assess_source() says a warrant asserted out of an underivable tier is
        #      the defect; here it is asserted anyway.
        #
        #   2. B5a CHANGED WHAT REACHES THIS BRANCH. A cell whose T1 sources all fail
        #      the tier gate no longer stops at `stated` -- it falls through to here
        #      and, if any T4-6 source is present, emits a Universal-Mode FLOOR CLAIM.
        #      That is not a weaker version of the same claim; it is a different KIND
        #      of claim about the same cell, produced by a gate that was only meant to
        #      withhold anchoring.
        #
        # WHY IT IS LEFT OPEN. Whether an underivable tier disqualifies a CODE
        # citation is not the same question as whether it disqualifies an anchoring
        # source. A code's tier is a fact about the document's legal standing, and
        # `check_tier_consistency` derives tier from (evidence_type, scope) -- a map
        # built for the research ladder. Widening the gate to cover T4-6 might be
        # right, or might mean the map needs a regulatory arm; deciding that from
        # inside a defect fix is inventing doctrine at the point where it is least
        # visible, which is the failure this engine's own G2 comment refuses. Whoever
        # takes it: it is a §2.3/tier-system question, it needs a DR, and the two
        # consequences above are the evidence it should start from.
        # THE SOURCE COUNT, NOT A RICHNESS THRESHOLD (owner 2026-12-14 (seventh), OD-96: "Code-only answer is
        # stated. Code is acceptable and can be used to ground specifications."; OD-153 as the rulings guide applies it:
        # shown, never hidden until two agree). One code source gives its value at its tier's marker; the jurisdiction counts that
        # made such a cell `provisional` or `pending` (evidence-methodology section 2.3, as it stood) are gone.
        why = f"{len(b['t45'])} T4-5 and {len(b['t6'])} T6 source(s)"
        regulatory_stratum_only = 1
        code_floor_only = 1 if (b["t6"] and not b["t45"]) else 0
        state = "provisional"
        governing = sorted(r["ref_id"] for r in regulatory)
        _floor = ("T6-only" if code_floor_only else
                  ("T4-6-only" if b["t6"] else "T4-5-only"))
        if finding_anchors:
            # ── THE PROXY BRANCH (owner statement 2026-09-16, ACTIONS 1 and 2) ──
            #
            # The threshold is the regulatory stratum; the DIRECTION is measured by
            # anchoring-tier findings. Together they reach a determination that the
            # floor claim alone cannot: the codes say what is permitted, and the
            # findings say which end of what is permitted the evidence favours.
            # `compose_value` then selects most-accommodatingly, which is where the
            # findings actually bite -- without them, "gentlest ceiling" is a rule
            # with no evidence behind it on this parameter.
            #
            # WHAT CHANGES, AND WHAT DELIBERATELY DOES NOT:
            #   * `governing` is UNCHANGED. Findings do not supply values, so they
            #     do not govern -- stop condition 6 and migration 075 both turn on
            #     that, and the whole point of 075 was that findings and conditions
            #     had once governed a `stated` cell. They land in `supporting`.
            #   * `regulatory_stratum_only` becomes 0, because it is no longer TRUE:
            #     the evidence basis is not only the regulatory stratum. The
            #     tier_basis marker moves with it, because register_integrity_check
            #     cross-checks the two and a disagreement is a tuple misreport.
            #   * The absence list is CORRECTED. It read "No Tier 1 clinical" over a
            #     parameter with T1 dose-response evidence -- an assertion of absence
            #     across evidence that exists, which is the reading the owner called
            #     wrong.
            #   * `state` stays `provisional`, never `stated`. ACTION (1): a
            #     determination may rest on findings "marked as a proxy, never as a
            #     stated value". `stated` is what a source stating the value earns.
            rests_on_proxy_inference = 1
            regulatory_stratum_only = 0
            supporting = sorted(r["ref_id"] for r in finding_anchors)
            _fparts = [n for n, k in (("T1", fb["t1"]), ("CO1", fb["co1"]),
                                      ("T2", fb["t2"]), ("CO2", fb["co2"]))
                       if anchoring(k)]
            tier_basis = f"{_floor}-threshold+{'+'.join(_fparts)}-direction(proxy_inference)"
            _fax_clin = [r["ref_id"] for r in finding_anchors
                         if r["evidence_type"] not in ("co1", "co2")]
            _fax_co1 = [r["ref_id"] for r in finding_anchors
                        if r["evidence_type"] == "co1"]
            _fax_co2 = [r["ref_id"] for r in finding_anchors
                        if r["evidence_type"] == "co2"]
            # THE AXIS COUNT IS THE SAME RULE AS THE ANCHORED BRANCH, and it has to
            # be: `validate_evidence_state` recomputes it and refuses a convergence
            # row whose status contradicts the axes it carries. The first cut of
            # this branch hard-coded `single_axis` while populating three axes, and
            # that check caught it -- which is the check doing exactly its job.
            # `pending_assessment` rather than `convergent` for two or more, for the
            # reason the anchored branch gives at length: no rule exists for grading
            # value-level agreement, and on a PROXY determination there is even less
            # to grade, because the axes agree about DIRECTION and state no value.
            _fn_axes = sum(1 for a in (_fax_clin, _fax_co1, _fax_co2) if a)
            conv = dict(status=("pending_assessment" if _fn_axes >= 2 else "single_axis"),
                        clinical=_fax_clin, co1=_fax_co1, co2=_fax_co2,
                        downw=down_weighted, disc=discounted,
                        rationale="PROXY: the regulatory stratum supplies the threshold "
                                  "(" + why + ") and " + str(len(finding_anchors)) +
                                  " anchoring-tier finding(s) supply the direction. The "
                                  "value is selected most-accommodatingly within what the "
                                  "threshold permits, from the bounds the governing sources state. Owner "
                                  "2026-09-16: 'yes it's not perfect it's a proxy'.",
                        synth=None)
            conf = dict(present=[f"Tier 4-5 standards ({len(b['t45'])})",
                                 f"Tier 6 statutory codes ({len(b['t6'])})",
                                 f"Anchoring-tier findings supplying direction "
                                 f"({len(finding_anchors)}: {'+'.join(_fparts)})"],
                        absent=["No source states a value for this parameter at an "
                                "anchoring tier -- the threshold is regulatory and the "
                                "direction is inferred, so this is a PROXY determination "
                                "and not a best-practice claim"],
                        basis="Threshold from the regulatory stratum (" + why + "), "
                              "direction from measured findings. A proxy inference under "
                              "the owner statement of 2026-09-16, marked as one.")
            falsification = ("Overturned if a source states a value for this parameter at "
                             "an anchoring tier (the cell then rests on that, not on a "
                             "proxy), if the findings supplying direction are retracted or "
                             "re-graded off `finding`, or if the cited threshold editions "
                             "are superseded. It does NOT become a best-practice claim by "
                             "more codes agreeing (§2.7), and the proxy step is degenerate "
                             "without the threshold: 'best outcomes' alone resolves to the "
                             "gentlest gradient physically possible, which for a ramp is "
                             "not a ramp.")
        else:
            # A CODE-ONLY ANSWER IS STATED (owner 2026-12-14 (seventh), OD-96). The weaker grade is its marker (its
            # tier's circle, never ● while regulation-only: the row's CHECK), not its state. It keeps the confidence
            # flag naming the absent anchoring dimensions (evidence-architecture section 8.3). The proxy branch above
            # stays `provisional` (owner 2026-09-16, ACTION 1).
            state = "stated"
            conf = dict(present=[f"Tier 4-5 standards ({len(b['t45'])})",
                                 f"Tier 6 statutory codes ({len(b['t6'])})"],
                        absent=["No Tier 1 clinical", "No Co-1", "No Tier 2 synthesis",
                                "No Co-2 CPG", "No Tier 3 clinical"],
                        basis="Regulatory-stratum synthesis (" + why + "). NOT an "
                              "evidence-anchored best practice: no anchoring dimension "
                              "exists.")
            tier_basis = _floor + "(regulatory_stratum_only)"
            conv = dict(status="single_axis", clinical=[], co1=[], co2=[],
                        downw=[], disc=discounted,
                        rationale="regulatory stratum only (T4-6): convergence-not-evidence "
                                  "(tier-system.md §3). Code-only determination, stated at its "
                                  "tier's marker (owner 2026-12-14, OD-96); " + why,
                        synth=None)
            falsification = ("This is a floor claim: overturned if the cited editions are "
                             "superseded. It never becomes a best-practice claim by more "
                             "codes agreeing; only T1/Co-1/T2/Co-2 evidence can do that "
                             "(§2.7).")
    elif b["t3g"]:
        # tier3-threshold DR item 2: T3-grey-alone does not even reach provisional
        state = "pending"
        gap_needed = True
    else:
        # B5a, second half — AND THIS BRANCH IS NOW REACHABLE FOR AN HONEST REASON.
        # It catches three distinct states that all mean the same thing for the book:
        # the parameter has no extractions at all; it has extractions but every
        # source holding one is disqualified; or every one of them failed the tier
        # gate above and so cannot anchor. In each case there is no qualifying
        # evidence FOR THIS PARAMETER, and the honest cell is `pending` with a gap.
        # Before B4c the same cell came out `stated` on the slug's evidence, none of
        # which had been read for this parameter.
        state = "pending"
        gap_needed = True

    # THE PROVENANCE RECORD (migration 077). Graded AFTER the state is settled, because
    # `governing` means "its source survived the anchoring gates this determination
    # applied" -- which is not knowable until those gates have run. Every extraction for
    # the parameter appears exactly once, so a `pending` cell carries the reasons it is
    # pending rather than leaving a reader to infer them from an absence.
    links = gather_extraction_links(conn, parameter_id, governing, lens)

    # THE VALUE (078). Selected most-accommodatingly per the parameter's recorded
    # accessibility direction -- the ratified rule the engine has been unable to obey
    # since 2026-07-21 for want of that one piece of metadata.
    # TOLERANT OF A FIXTURE DATABASE, the same way `gather_sources` is tolerant of a
    # pre-049 one: this engine is run against scratch and synthetic databases as well as
    # the canonical schema, and `scripts/tests/test_assess_cell_pilot.py` builds one with
    # no `base_parameters` at all. A missing table means no direction is recorded, which
    # `compose_value` already handles and reports -- degrading to "cannot select" is
    # correct; raising would make the engine untestable on a fixture.
    _has_params = conn.execute(
        "SELECT 1 FROM sqlite_master WHERE type='table' AND name='base_parameters'"
    ).fetchone() is not None
    _direction, _direction_ref, _rationale = None, None, None
    if _has_params:
        _cols = {r[1] for r in conn.execute("PRAGMA table_info(base_parameters)")}
        if "accessibility_direction" in _cols:
            # direction_ref_id (migration 122): the admitted source the direction was read
            # from. Carried into the report so the determination can say whose finding set
            # the rule it was read by; absent on a fixture that predates the column.
            _dir_row = conn.execute(
                "SELECT accessibility_direction%s FROM base_parameters WHERE parameter_id = ?"
                % (", direction_ref_id" if "direction_ref_id" in _cols else ""),
                (parameter_id,)).fetchone()
            _direction = _dir_row[0] if _dir_row else None
            _direction_ref = _dir_row[1] if _dir_row and len(_dir_row) > 1 else None
            if "direction_rationale" in _cols:
                _rationale = conn.execute("SELECT direction_rationale FROM base_parameters WHERE parameter_id = ?",
                                          (parameter_id,)).fetchone()
                _rationale = _rationale[0] if _rationale else None
    # OUR OWN JUDGMENT OF DIRECTION (owner 2026-12-26, OD-187). A direction that names no source is the project's, and
    # holds "only where every rule found sets the limit on the same side" and no recorded conflict says groups need
    # opposite things: asked again on every run (`dbcore.judgment_bar`), never trusted from the day it was written.
    # Where it no longer holds, the cell is computed as having no direction and says why. A fixture whose
    # `base_parameters` has no source column records nobody's.
    _ours = (_direction in ("higher_is_better", "lower_is_better") and _direction_ref is None
             and "direction_ref_id" in _cols)
    _direction_lapsed = _lapsed_why = None
    if _ours and (_lapsed_why := dbcore.judgment_bar(conn, parameter_id, _direction)):
        _direction_lapsed, _direction, _ours = _direction, None, False
    value_min, value_max, value_unit, value_note, value_notations, stating_ids = \
        compose_value(conn, links, _direction)
    # A MORE ACCOMMODATING FIGURE TAKES THE ANSWER ONLY ONCE JUDGED (owner 2026-11-14 "within whatever context";
    # 2026-12-14 "a contextual adjudication", OD-136: by pointing at recorded figures, with the reason recorded). The
    # value above is today's. A judged figure that asks for more moves the side a person is served by; a limit today's
    # answer states on the other side stays. A judged figure that limit cannot hold, or in another unit, is left out
    # and named, and blocks no other.
    _directed = _direction in ("higher_is_better", "lower_is_better")
    _side = 0 if _direction == "higher_is_better" else 1
    _today = (value_min, value_max)[_side] if _directed else None        # a pending cell has none
    _eligible = judgeable_refs(recs)
    judged, answers, promoted, left_out, fit = {}, set(), set(), {}, {}
    if _today is not None:
        _stating = dbcore.scaled_bounds(conn, stating_ids)
        answers = {e for e, (b, _u, _s) in _stating.items() if b[_side] is not None and float(b[_side]) == _today}
        judged = judged_same_case(conn, links, answers, _eligible)
        limit = other_side_limit(_stating, _side, (value_min, value_max)[1 - _side])
        for eid, (bound, unit, _s) in dbcore.scaled_bounds(conn, judged).items():
            asks = bound[_side]
            if asks is None:
                continue
            if unit != value_unit:
                left_out[eid] = "it is in another unit than the answer"
            elif not asks_more(float(asks), _today, _direction):
                continue
            elif limit and asks_more(asks, limit[0], _direction):
                left_out[eid] = (f"the limit of {float(limit[0]):g}{f' {value_unit}' if value_unit else ''} on this "
                                 "answer stops it")
            else:
                fit[eid] = asks
    if fit:
        best = (max if _direction == "higher_is_better" else min)(fit.values())
        promoted = {e for e, v in fit.items() if v == best}
        left_out.update({e: "another judged figure asks more" for e in fit.keys() - promoted})
        links = [dict(l, role="governing", exclusion_reason=None, held=False)
                 if l["extraction_id"] in promoted else l for l in links]
        # The answer is the judged figure's OWN statement, under the limit kept: composed from the judged figures and
        # from nothing else (the conditioned claims ride along only to be counted as branches).
        keep = promoted | set(conditioned_governing(conn, links))
        value_min, value_max, value_unit, value_note, value_notations, stating_ids = compose_value(
            conn, [l for l in links if l["extraction_id"] in keep], _direction, limit)
        taken = {l["ref_id"] for l in links if l["extraction_id"] in promoted}
        for l in links:      # another figure of the same source stays held, and says so truly
            if l["held"] and l["ref_id"] in taken:
                l["exclusion_reason"] = (f"figure_role={l['figure_role']!r} supplies a value, but of {l['ref_id']} only "
                                         "the figure shown is taken up")
        governing = sorted(set(governing) | taken)
        if conv and taken & set(supporting):
            conv["rationale"] += (f" A figure of {', '.join(sorted(taken & set(supporting)))} is judged the same case "
                                  "as the answer and supplies the value shown; it does not fix the state.")
        supporting = [r for r in supporting if r not in taken]
    # NO DIRECTION, NO ANSWER (owner 2026-12-14, OD-144; run-pipeline section 6). When the only thing that stops a value
    # being shown is that nobody has recorded which way is better for a disabled person, the cell is `pending`, with
    # no marker, and its gap names `db.py set-parameter-direction`: a ● (or any circle) beside no number is a claim
    # about nothing. Asked of the composition itself: would either direction have given a value? A cell empty for
    # another reason (all claims conditioned, OR-2; no numeric claim; different units) keeps its state.
    pending_for_direction = (
        _direction is None and state in ("stated", "provisional") and value_min is None and value_max is None
        and any(compose_value(conn, links, d)[:2] != (None, None) for d in ("higher_is_better", "lower_is_better")))
    if pending_for_direction:
        # Pending as every other pending cell is: no answer, so no basis, convergence, flag or falsification is claimed.
        # The links keep their roles, so the junction still says which figures would give the value.
        state, gap_needed = "pending", True
        tier_basis = conv = conf = falsification = None

    # THE DERIVATION HANDSHAKE (080). H2/H3/H4 of DR-2026-07-13, whose
    # `[ENGINE-LAG 2026-08-15]` marker has named this absence ever since: "`specifications`
    # carries neither `functional_basis` nor `derivation_paths`; `population_icf_links` does  [RETIRED-VOCAB-OK]
    # not exist; `assess_cell.py` implements no H4 gate." All three now exist, so the engine
    # reads them.
    #
    # BOTH PATHS ARE DERIVED, NEVER ASSERTED (CLAUDE.md rule 8). The population path is the
    # governing evidence this function has already computed; the function path is whatever
    # `identity_icf_map` records for this cell's identity lens. An author cannot get
    # either wrong by typing, because neither is typed.
    functional_basis, derivation_paths, derivation_rationale, cultural_claim_anchor, gates = \
        derivation_handshake(conn, parameter_id, lens, sources)

    # H4, AND IT MOVES IN EXACTLY ONE DIRECTION. Doctrine: FDA verdicts UNLINKED /
    # MISLINKED / UNDER-CONSERVATIVE and FDR delta-classification CONTRADICTS "force the
    # affected cell to `provisional` -- never `stated` -- until resolved." That is a CAP,
    # not a downgrade ladder: a gate never lifts a `pending` cell up to provisional, and
    # never pushes a provisional cell lower. The ladder-inversion guard is upstream, in
    # derivation_handshake(), which marks a gate weaker than the cell's best anchor
    # `binds: False` rather than dropping it -- so a grey-tier CONTRADICTS cannot pin a
    # T1-anchored cell, and a reader can still see the gate existed and why it did not bite.
    #
    # THE GATE IS NOT COPIED ONTO THE DETERMINATION, and that is rule 5 rather than an
    # omission. A gate row is addressed by (parameter_id, identity_code) and reachable
    # through `v_open_determination_gates`; writing its id into `specifications` as well
    # would build the second home that a parity check can only make permanent. What the
    # row carries is the EFFECT -- a cell with anchors in `tier_basis` sitting at
    # `provisional` -- and `derivation_handshake_integrity` is what holds the two in step.
    if state == "stated" and any(g["binds"] for g in gates):
        state = "provisional"
        # AND IT MUST SAY WHY, or it cannot be emitted at all. Added 2026-09-18,
        # after this cap fired for the first time in the engine's life.
        #
        # `determination_gates` held ZERO rows until batch 16 raised gate 1, so this
        # branch had never executed. The anchored branch above sets state='stated' and
        # leaves `conf` None -- correct, because a stated cell carries no provisional
        # confidence flag. This cap then moved the cell to 'provisional' and left `conf`
        # None behind it, and `EvidenceStateRecord` refuses that combination outright:
        # "State 'provisional' requires confidence_flag". The result was an uncaught
        # pydantic traceback from validate_with_models(), no --emit-sql file, and
        # nothing written -- a determination that could be COMPUTED and not RECORDED.
        #
        # The flag is DESCRIPTIVE, not a new judgement: `present` is the anchoring
        # basis the cell genuinely has, `absent` names the gate that caps it. Both are
        # read off state this function already holds, so nothing here decides anything
        # the gate did not already decide.
        _binding = [g for g in gates if g["binds"]]
        conf = dict(
            present=[f"Anchoring-tier basis: {tier_basis}"]
                    + ([f"Supporting: {len(supporting)} Tier-3 source(s)"]
                       if supporting else []),
            # `why` is the gate's `detail` column -- derivation_handshake() names it
            # that when it builds these dicts. Reading `detail` here produced a flag
            # that named the gate and then said nothing about it.
            absent=[f"Capped at provisional by determination gate "
                    f"{g.get('gate_id', '?')} ({g.get('verdict', '?')}): "
                    f"{(g.get('why') or '').strip()[:280]}"
                    for g in _binding],
            basis="The evidence would carry a `stated` cell; an OPEN determination "
                  "gate caps it at `provisional` until resolved. Resolve the gate to "
                  "restore the cell, never re-run the engine to route around it.")

    # A PENDING CELL HAS NO ANSWER, so it derives nothing and claims no path (T-019, prior workplan T-3).
    if state == "pending":
        functional_basis = derivation_paths = derivation_rationale = cultural_claim_anchor = None

    # Every source examined is an input of an answer that rests on the regulatory stratum, so an
    # unverified one is flagged too, whether or not it anchors: an unverified Co-1 finding is no
    # anchor and supplies no direction, and that is the reason to say it exists. Read here, before
    # the marker block, which lifts `regulatory_stratum_only` from a floor claim a study confirms.
    floor_inputs = [r for r in live + finding_recs + confirmer_recs if not _is_disqualified(r)] \
        if regulatory_stratum_only or rests_on_proxy_inference else []

    # THE MARKER (migration 116; T-117). Only a stated or provisional cell carries one. A cell that
    # SHOWS A VALUE takes the mark of the figures that state it (OD-59, "its own"; `own`): the
    # tier-system section 5 circle, the rule's circle for a figure taken from a rule (OD-180,
    # `rule_bands`), or the warning marker in place of it for a grey basis (OD-64). Several stating
    # sources with circles take the strongest (OD-92).
    # Where that needs an owner answer the cell is REFUSED, naming every question that blocks it:
    # a stating source that is not VERIFIED (OD-99 Question 1, and OD-100 if it could not be
    # retrieved: this engine reads no retrieval log, so it cannot tell the two apart), and, where a
    # stating source is unverified, grey or thin, stating sources whose marks differ, or could differ
    # under either answer to OD-99 Question 1 (OD-92; never for a judged answer, pilot-12). A
    # cell that shows no value keeps RULINGS R7: the floor of the mean of its VERIFIED governing
    # sources' circles, weak when none is verified. A floor claim is no longer pinned weak: a T4 basis
    # shows the half circle ("T4 only half circle"). A row confirmed by a study takes the study's band
    # (R39, `_confirmed_bands`); a regulatory basis every governing row of which a study confirms is
    # then no longer regulation-only (OR-22b; one confirmed clause does not confirm the code, R39), so
    # `regulatory_stratum_only` and the tier_basis suffix move together
    # (the proxy branch's precedent; the CHECK keeps ● off a regulation-only row). THE MARKER IS A
    # CACHE over the `confirms` edges and over how rows are graded and sources verified:
    # `derivation_sha` hashes none of it (its one edge term is the set of conditioned governing
    # claims, below). `db.py` refuses a `confirms` edge to a row a live proxy determination is
    # governed by (`_refuse_live_confirmation`), a `condition_on` edge from a row that governs a
    # live determination and has none yet (`_write_relation_edge`), and regrading a row in a live
    # determination's provenance (`amend_extraction`); retiring the determination is how it is
    # re-determined. NOT guarded: a change of a source's verification_status, of a governing row's
    # comparator, and a finding row added after the answer was written.
    # THIN (owner 2026-12-14, OD-140; migration 171): a figure in this cell only through contextual links that name no
    # connecting source. Reported for every cell, as research owed; and a source whose every stating figure is thin gives
    # the shown value the warning marker in place of its circle (tier-system section 5: a thin basis takes the warning).
    thin = thin_extractions(conn, lens, [l["extraction_id"] for l in links if l["in_lens"]])
    _unusable = unusable_figures(conn, parameter_id)
    marker = None
    _rule = rule_bands(conn, parameter_id)
    if state in ("stated", "provisional"):
        by_ref = {r["ref_id"]: r for r in recs}
        bands = {g: band(by_ref[g]["tier"], by_ref[g]["evidence_type"]) for g in governing}
        confirmed, wholly_confirmed, row_band, confirmed_rows = _confirmed_bands(
            conn, parameter_id, links, confirmer_anchors, lens, bands, _rule)
        if value_min is not None or value_max is not None:
            _ref_of = {l["extraction_id"]: l["ref_id"] for l in links}
            basis = sorted({_ref_of[e] for e in stating_ids})
            if not basis:
                raise AssertionError("engine defect: a value is shown that no governing row states")
            # The band of the figures that state the value (OD-59 "its own"; OD-180: a figure taken from a rule carries
            # the rule's grade, whatever else its source states in the cell).
            marks = {g: own(by_ref[g], floor_mean([row_band[e] for e in stating_ids if _ref_of[e] == g])) for g in basis}
            marks = {g: (EvidenceMarker.WARNING if m is not None
                         and all(e in thin for e in stating_ids if _ref_of[e] == g) else m)
                     for g, m in marks.items()}
            blocked = []
            unverified = [g for g, m in marks.items() if m is None]
            if unverified:
                blocked.append(
                    f"OD-99 (Question 1) and OD-100: {', '.join(unverified)} "
                    f"state{'s' if len(unverified) == 1 else ''} the shown value and "
                    f"{'is' if len(unverified) == 1 else 'are'} not VERIFIED; whether such a value "
                    f"carries the warning marker or its tier's circle, and whether a source that "
                    f"could not be retrieved may govern at all, the owner answered on 2026-12-06; "
                    f"this engine does not apply those answers yet.")
            # OD-92 (owner 2026-12-06: "Strongest verified, non-grey"), applied where it can be without OD-99: when every
            # source stating the value is verified and none is grey or thin, the marks are all circles and the value
            # takes the strongest. With an unverified, grey or thin source among them the cell is still refused below,
            # except where the answer is one a session judged in (pilot-12): those sources are all verified, a judgment
            # must not turn an answered cell into a refused one, and the strongest circle is taken. The same for an
            # answer composed without a judgment would answer cells that are refused today, so it is not done here.
            circles = [m for m in marks.values() if m is not None and m is not EvidenceMarker.WARNING]
            if not promoted and len(basis) > 1 and len(circles) < len(marks) and any(
                    len({m or alt(g) for g, m in marks.items()}) > 1
                    for alt in (lambda g: EvidenceMarker.WARNING, lambda g: confirmed[g])):
                blocked.append(
                    "OD-92: several sources state the shown value and their "
                    "markers differ (" + ", ".join(
                        f"{g}: {m.value if m else EvidenceMarker.WARNING.value + ' or ' + confirmed[g].value}"
                        for g, m in marks.items()) + "); the owner answered which marker it takes on 2026-12-06 and "
                    "this engine does not apply that answer yet.")
            if blocked:
                raise OpenQuestion(
                    f"parameter {parameter_id} ({lens_key(lens)}): the cell is refused, naming every "
                    f"question that blocks it. " + " ".join(blocked) + " Nothing written.", links)
            mark = max(circles, key=lambda m: m.ordinal) if circles and (promoted or len(circles) == len(marks)) \
                else next(iter(marks.values()))
        else:
            basis = [g for g in governing if _verified(by_ref[g])]
            mark = floor_mean([confirmed[g] for g in basis] or [EvidenceMarker.WEAK])
            _figs = [l["extraction_id"] for l in links if l["in_lens"] and l["ref_id"] in basis]
            if _figs and all(e in thin for e in _figs):
                mark = EvidenceMarker.WARNING
        if regulatory_stratum_only and basis and all(g in wholly_confirmed for g in basis):
            regulatory_stratum_only = 0
            tier_basis = tier_basis.replace("(regulatory_stratum_only)", "(confirmed_by_study)")
        marker = mark.value

    # WHAT THE READER IS TOLD ABOUT THE ANSWER ITSELF. Plain sentences, saying only what the rows record.
    if marker is not None and (value_min is not None or value_max is not None):
        origins = figure_origins(conn, parameter_id)
        of = lambda e: None if e in confirmed_rows else origins.get(e)                      # noqa: E731
        said = []
        if all(of(e) == "rule" for e in stating_ids):
            said.append("the figure is taken from a building rule or standard, and no study is recorded as "
                        "confirming it")
            # The code-derived flag (tier-system section 5), where its meaning fits: the whole basis of the cell is
            # rules' figures. A cell with findings keeps the flags it has.
            if not (regulatory_stratum_only or rests_on_proxy_inference or finding_anchors) and all(
                    of(l["extraction_id"]) == "rule" for l in links if l["role"] == "governing"):
                regulatory_stratum_only = 1
                tier_basis += "(regulatory_stratum_only)"
        if _directed and (value_min, value_max)[_side] is not None:
            said += _beside_note(conn, links, _eligible, _direction, (value_min, value_max)[_side], value_unit,
                                 _today, promoted, judged, answers, left_out)
        if any(of(e) == "unsettled" for e in stating_ids):
            said.append("a figure stating this value names another work whose kind is not yet settled")
        if _ours:
            # Marked as ours on the answer itself (OD-187, "marked as our judgment"), with the reason stored.
            said.append(f"the direction ({_direction.replace('_', ' ')}) is the project's own judgment, and no source is "
                        "named for it"
                        + (f". Reason recorded: {_rationale.strip()}" if (_rationale or "").strip() else ""))
        if said:
            value_note = "; ".join(([value_note] if value_note else []) + said)

    # WHAT THE ANSWER RESTS ON, and nothing else (GAP-1144): a source gathered and set aside is in the junction with
    # its reason and is not behind the value. A `pending` cell has no answer, so it says what was gathered.
    if state == "pending":
        has_unverified = any(not _verified(r) for r in live)
    else:
        cited = [ref for role in dbcore.EVIDENCE_AXIS_ROLES for ref in (conv or {}).get(role) or []]
        has_unverified = any(not _verified(r) for r in floor_inputs) or bool(dbcore.unverified_behind(
            conn, parameter_id, governing, cited, [l["extraction_id"] for l in links if l["role"] == "governing"],
            value_min is not None or value_max is not None))

    return {
        "links": links,
        "marker": marker,
        # Research owed (OD-140): the figures in this cell that no recorded source connects to its group.
        "thin_extractions": sorted(thin),
        # OD-180: the governing figures that carry a rule's grade, not their source's (`rule_bands`).
        "rule_graded": sorted(l["extraction_id"] for l in links if l["role"] == "governing" and l["extraction_id"] in _rule),
        # OD-144: pending only because no accessibility_direction is recorded (`gap_account` names the verb).
        "pending_for_direction": pending_for_direction,
        # Left out whatever their role: rejected by a second reader, or not yet translated (`unusable_figures`).
        "excluded_unusable": sorted(l["extraction_id"] for l in links if l["in_lens"] and l["extraction_id"] in _unusable
                                    and l["exclusion_reason"] == _unusable[l["extraction_id"]]),
        # Reported, never counted (`gather_extraction_links` says why on each row):
        "skimmed_findings": [l["extraction_id"] for l in links if l["left_out"] == "skimmed"],
        "skimmed_finding_refs": sorted({l["ref_id"] for l in links if l["left_out"] == "skimmed"}),
        "n_findings_left_out": sum(1 for l in links if l["left_out"]),
        "n_extractions_superseded": sum(1 for l in links if l["superseded"] and l["in_lens"]),
        # THE EXCLUSION, STATED (owner 2026-10-09, "skimmed values are not publishable"):
        # the skimmed value-supplying rows left out of what sets this cell's value.
        "excluded_not_publishable": [
            l["extraction_id"] for l in links
            if l["role"] == "excluded"
            and (l["exclusion_reason"] or "").startswith("extraction_method=")],
        "value_min": value_min, "value_max": value_max, "value_unit": value_unit,
        "value_note": value_note, "value_notations": value_notations,
        "accessibility_direction": _direction,
        "direction_ref_id": _direction_ref,
        # OD-187: the direction is the project's own judgment (it names no source), or was and no longer holds.
        "direction_is_our_judgment": _ours,
        "direction_lapsed": _direction_lapsed, "direction_lapsed_why": _lapsed_why,
        # The two counts name their scope: the figures of the parameter the cell's lens reaches, and
        # those it does not. Neither is "the parameter's extractions".
        "n_extractions_in_lens": n_extractions, "n_extractions_outside_lens": n_outside_lens,
        "unkeyed_models": unkeyed_models(conn, lens, links),
        "parameter_id": parameter_id, "lens": dict(lens), "lens_key": lens_key(lens),
        "slug": slug, "note": note,
        "state": state, "design_scale": design_scale, "tier_basis": tier_basis,
        "governing_refs": governing, "supporting_refs": supporting,
        "convergence": conv, "confidence": conf,
        "gap_needed": gap_needed, "code_floor_only": code_floor_only,
        "regulatory_stratum_only": regulatory_stratum_only,
        "rests_on_proxy_inference": rests_on_proxy_inference,
        # Counted so the GAP DESCRIPTION can name the right absence. A parameter read
        # only into `finding` rows has sources that qualify perfectly well and supply
        # no value, which is a different fact from having none and a different fact
        # again from having them all superseded.
        "n_finding_sources": len(finding_sources),
        "n_finding_anchors": len(finding_anchors),
        "has_unverified_sources": 1 if has_unverified else 0,
        "all_sources_disqualified": 1 if all_disqualified else 0,
        "falsification": falsification,
        "derivation_sha": sha(parameter_id, lens, links, conditioned_governing(conn, links)),
        "functional_basis": functional_basis,
        "derivation_paths": derivation_paths,
        "derivation_rationale": derivation_rationale,
        "cultural_claim_anchor": cultural_claim_anchor,
        "gates": gates,
        "n_sources": len(sources),
        "needs_population_assessment": sorted(r["ref_id"] for r in recs
                                              if r["needs_population_assessment"]),
        "tier_inconsistent": sorted(r["ref_id"] for r in recs if not r["tier_consistent"]),
        # B5a made visible. `tier_inconsistent` was ALREADY reported before this
        # change and the cell came out `stated` anyway -- a report naming the defect
        # beside a verdict that ignored it. This key names the sources the tier gate
        # actually excluded, so the report says what the engine DID, not only what it
        # noticed. The two lists coincide today by construction; they are kept
        # separate because the reasons differ and a future gate may widen one.
        "non_anchoring_on_tier": sorted(r["ref_id"] for r in recs
                                        if not r["tier_consistent"]),
        "source_records": recs,
    }


#: What `main` stores of a determination that `determine` can be asked for again: the answer, not
#: the provenance. `stale_determinations` compares these.
STORED_ANSWER = ("state", "marker", "tier_basis", "derivation_sha", "rests_on_proxy_inference",
                 "regulatory_stratum_only", "code_floor_only", "value_min", "value_max",
                 "has_unverified_sources", "all_sources_disqualified")


def stale_determinations(conn):
    """The live determinations this engine wrote, under ANY of its rule versions, whose stored answer is no longer
    the one `determine` gives, as (specification_id, [the fields that differ]).

    A row of the current `RULE_VERSION` is compared on `STORED_ANSWER` and on `value_note`, so a sentence that names a
    held or judged figure and went stale (a `condition_on` edge or a withdrawal filed later) is reported. A row of an
    earlier version is compared on `STORED_ANSWER` without `derivation_sha`, which hashes the version: a bump of the
    version does not silence a difference in the answer, and reports none by itself.

    THE STORED MARKER IS A CACHE. It is read off the sources' verification and tier, the rows'
    grading and comparators, and the `confirms` edges, and `derivation_sha` hashes none of them
    (K01 verifies only the stored junction, each figure's in-lens state read off the live lens links,
    and the conditioned governing claims, K02 only that the junction is complete). A lens link added
    to or retired from a figure moves that in-lens state, so it moves the sha and is reported here as
    `derivation_sha` (or as the lens, when no figure is stated in the cell's lens any more). The stored VALUE and its note are read off the `condition_on` edges
    from governing rows (`compose_value`): those edges are in the sha payload, so a filed or
    removed one makes the sha, and with it this check, differ. `db.py` refuses the
    routes it knows (a regrading, an edge, a source's engine-read columns); a data migration, the
    verification cron or a route not yet thought of does not pass through it. This is what
    notices, whichever route moved the input. The remedy is the one the refusals name: retire the
    specification, re-determine."""
    cols = ("specification_id", "parameter_id", *LENS_ORDER, "rule_version", "value_note", *STORED_ANSWER)
    out = []
    for sid, pid, *rest in conn.execute(
            f"SELECT {', '.join(cols)} FROM specifications WHERE retired_at IS NULL "
            f"AND rule_version LIKE ? ORDER BY specification_id",
            (RULE_VERSION.rsplit("-", 1)[0] + "-%",)).fetchall():
        lens = dict(zip(LENS_ORDER, rest))
        version, value_note, *stored = rest[len(LENS_ORDER):]
        was = dict(zip(STORED_ANSWER, stored), value_note=value_note)
        if version != RULE_VERSION:
            del was["derivation_sha"], was["value_note"]
        try:
            det = determine(conn, pid, lens, "", "recomputed")
        except OpenQuestion as exc:
            out.append((sid, [f"marker (refused: {exc})"]))
            continue
        except Refusal:
            # The figures behind a stored cell can leave its lens when a link is retired.
            out.append((sid, ["lens (no figure is stated in it now)"]))
            continue
        diff = [f for f, value in was.items() if det[f] != value]
        if diff:
            out.append((sid, diff))
    return out


def scan_command(parameter_id):
    """The dedicated reading a skimmed row owes, as the command that records it, once per source.
    The file read, its scope and sha256 and the method are the operator's."""
    return (f"`db.py record-scan --mode targeted --target-parameter-id {parameter_id} --ref-id "
            f"<ref_id> --text-scope <scope> --file-sha256 <sha256> --method <method> "
            f"--session <session>`")


def gap_account(det):
    """(cause, remedy) for the gap a `pending` cell records: derived from the counts, because a
    description that names the wrong absence is followed."""
    parameter_id = det["parameter_id"]
    det_at = det["n_sources"]
    det_x = det["n_extractions_in_lens"]
    n_superseded = det["n_extractions_superseded"]
    # Every count below is over the figures the cell's lens reaches, so the text names that lens
    # as its scope, and says how many of the parameter's figures lie outside it.
    cell = ", ".join(f"{c}={det['lens'][c]}" for c in LENS_ORDER if det["lens"].get(c))
    held = f"{det_x} extraction(s) of parameter {parameter_id} stated in the lens ({cell})"
    outside = det["n_extractions_outside_lens"]
    scan = scan_command(parameter_id)
    # No zero-extraction branch: a cell no figure is stated in is refused in `determine` (OD-08, T-019)
    # and never reaches a gap, so `det_x` is at least one here.
    if det.get("pending_for_direction"):
        # OD-144: the evidence would carry a value; the direction is what is owed.
        cause = (f"{held}, from {det_at} source(s) whose figures would give a value, but no "
                 f"accessibility_direction is recorded for parameter {parameter_id}, so the most "
                 f"accommodating value cannot be picked and none is shown (owner 2026-12-14, OD-144)")
        if det.get("direction_lapsed"):
            cause += (f". The project's own judgment ({det['direction_lapsed']}) no longer holds: "
                      f"{det['direction_lapsed_why']} (owner 2026-12-26, OD-187)")
        remedy = ("record which way is better for a disabled person, from an admitted source that holds a "
                  f"finding for the parameter: `db.py set-parameter-direction --parameter-id {parameter_id} --direction "
                  "... --rationale ... --ref-id REF-NNNNN`; where no source states it, every figure held sets the limit "
                  "on the same side, no source says the opposite and no conflict names the parameter, as the project's "
                  "own judgment (`--our-judgment` in place of `--ref-id`; OD-187); then retire this "
                  "pending determination (`db.py retire-specification`) and run the engine again for the cell")
    elif det_at == 0 and _excluded_unusable(det):
        # EVERY FIGURE THAT COULD GIVE A VALUE IS EXCLUDED BEFORE USE (unusable_figures): not translated, its source's
        # language not recorded, or rejected by a second reader. The branches below would name a cause the cell does
        # not have (PR-1 adversarial finding 6: 36 untranslated figures read as "conditions, ungraded or skimmed").
        why = _excluded_unusable(det)
        langs = sorted({w.split("the source is in ", 1)[1].split(" ", 1)[0]
                        for w in why.values() if w.startswith("not yet translated")})
        label = {"untranslated": f"not yet translated (sources in {', '.join(langs)})",
                 "unrecorded": "whose source records no language", "contradicted": "rejected by a second reader"}
        parts = [f"{n} {label[k]}" for k, n in sorted(Counter(_unusable_kind(w) for w in why.values()).items())]
        cause = (f"{held}, but the figures that could give it a value are excluded before use: "
                 f"{'; '.join(parts)} (owner 2026-12-14, 'everything needs to be translated in order to be usable')")
        remedies = {"untranslated": "ask for the English rendering of each figure's claim_text (`db.py request-translation`), "
                                    "then record it (`db.py record-translation`)",
                    "unrecorded": "record each source's language as its logged bytes carry it (`db.py amend-source "
                                  "--field lang_detected` with a --reason), then translate if it is not English",
                    "contradicted": "record a corrected figure (`db.py add-extraction`) where one is owed"}
        remedy = "; ".join(remedies[k] for k in sorted({_unusable_kind(w) for w in why.values()}))
    elif det_at == 0 and det["n_finding_sources"]:
        # THE BATCH-08 CASE, AND THE BRANCH BELOW USED TO CLAIM IT WAS A
        # SUPERSESSION. `det_at` counts VALUE-SUPPLYING sources; a parameter
        # read only into `finding` rows has none, so it fell through to the
        # supersession text and told the next session that every source behind
        # it had been replaced. Nothing had been replaced: two studies had
        # measured the effect of the parameter and stated no value for it.
        # This block's own comment says a gap naming the wrong cause is worse
        # than a vague one because it is followed -- this is that, fixed.
        cause = (f"{held} from {det['n_finding_sources']} source(s), but NONE STATES A "
                 f"VALUE: every one is a `finding` (an effect measured) or a "
                 f"`condition`, and a determination needs a threshold to reason "
                 f"against" +
                 (f". {det['n_finding_anchors']} of those source(s) are at an "
                  f"anchoring tier, so this is not weak evidence -- it is "
                  f"evidence of a different KIND"
                  if det["n_finding_anchors"] else ""))
        remedy = ("retrieve the THRESHOLD half: a code value or an equivalent "
                  "criterion of acceptability (owner 2026-09-16 ACTION 3). With "
                  "one present, the findings supply direction and the cell "
                  "reaches a PROXY determination; without one, 'best outcomes' "
                  "is degenerate -- it resolves to the gentlest value physically "
                  "possible, which for a ramp is not a ramp. Do NOT re-read the "
                  "same sources for a value they do not state" +
                  (f"; the skimmed finding(s) of {', '.join(det['skimmed_finding_refs'])} DO owe "
                   f"a dedicated reading ({scan})" if det["skimmed_findings"] else ""))
    elif det_at == 0 and det["n_findings_left_out"]:
        # A parameter whose only findings are skimmed or report an absence has no
        # counted finding source either, and fell through to the supersession text
        # below although nothing was replaced (owner 2026-10-21: such a finding
        # supplies no direction).
        cause = (f"{held}, but NONE "
                 f"COUNTS: none states a value, and every finding is skimmed (owing a "
                 f"dedicated reading) or reports an absence, so none supplies direction")
        remedy = (f"if a finding was skimmed ({', '.join(det['skimmed_finding_refs']) or 'none'}), "
                  f"read it in full ({scan}, then a full-read "
                  f"extraction); an `absent` finding states no direction, so a finding that "
                  f"measures the effect is also wanted; and retrieve the THRESHOLD half")
    elif det_at == 0 and n_superseded == det_x:
        # The first draft of this text was FALSE. `count_extractions` counts every extraction for
        # the parameter; `gather_sources` filters `superseded_by_ref_id IS NULL`. When the only
        # source holding an extraction has been superseded the two disagree, and the text named the
        # tier gate for a supersession, sending the next session to re-read a tier ladder when what
        # it needs is the replacement source.
        cause = (f"{held}, "
                 f"but EVERY source holding one has been SUPERSEDED "
                 f"(evidence_sources.superseded_by_ref_id is set) and a "
                 f"superseded source is not gathered")
        remedy = ("the reading exists; the document behind it was replaced. "
                  "Re-extract the same parameter from the superseding source")
    elif det_at == 0:
        cause = (f"{held}, but none "
                 f"supplies a value or a direction: each that is gathered is a condition, an "
                 f"ungraded row, or a skimmed value (not publishable), and no source is left to "
                 f"anchor")
        remedy = ("read the parameter for a stated value: `db.py add-extraction`; a skimmed "
                  f"value row owes a dedicated reading ({scan})")
    else:
        cause = (f"{held}, from {det_at} source(s), but none of those sources "
                 f"qualified to anchor — disqualified, or tier not derivable "
                 f"from their own (evidence_type, scope)")
        remedy = ("the evidence has been read; what is missing is evidence "
                  "that can ANCHOR. Another extraction from the same sources "
                  "will not move this cell — fix the sources' derivable tier, "
                  "or admit evidence that qualifies")
    if det_at == 0 and 0 < n_superseded < det_x:
        # Some, not all: the branch above says "every", and the others never mention it.
        cause += (f". {n_superseded} of the {det_x} belong to a SUPERSEDED source, which is "
                  f"not gathered")
        remedy += "; re-extract those from the superseding source"
    if outside:
        cause += (f". {outside} further extraction(s) of parameter {parameter_id} lie outside this "
                  f"lens and are not counted here")
    if det.get("accessibility_direction") is None and not det.get("pending_for_direction"):
        # A cell with no direction cannot select a value whatever its evidence; compose_value
        # says so only once links exist, so a pending cell's gap was silent on it
        # (parameter 4, GAP-103, 2026-11-06). Named here so the gap is followed to the right
        # verb as well as to the right evidence.
        cause += (f". No accessibility_direction is recorded for parameter {parameter_id}, so "
                  f"no value could be selected even with anchoring evidence")
        remedy += ("; record which way is better for a disabled person, from an admitted "
                   "source that holds a finding for the parameter: `db.py "
                   "set-parameter-direction --ref-id REF-NNNNN` (or `--our-judgment` where no source states it, every "
                   "figure held sets the limit on the same side, no source says the opposite and no conflict names the "
                   "parameter; OD-187)")
    return cause, remedy


def _unusable_kind(why):
    """'untranslated', 'unrecorded' or 'contradicted': which ground of `unusable_figures` a reason states."""
    return ("untranslated" if why.startswith("not yet translated")
            else "unrecorded" if why.startswith("language not recorded") else "contradicted")


def _excluded_unusable(det):
    """{extraction_id: reason} for the cell's figures excluded by `unusable_figures` (its `excluded_unusable`)."""
    ids = set(det.get("excluded_unusable") or ())
    return {l["extraction_id"]: l.get("exclusion_reason") or "" for l in det.get("links") or () if l["extraction_id"] in ids}


def _excluded(det):
    """The cell's figures left out of it for any reason: excluded on any ground (untranslated, rejected, skimmed, its
    source not governing, ungraded, outside the lens, superseded) or a finding left out. A finding row is linked
    `excluded` only because it states no value; one that still supplies direction is not left out."""
    return {l["extraction_id"] for l in det.get("links") or ()
            if l.get("left_out") or l.get("superseded") or not l.get("in_lens", True)
            or (l.get("role") == "excluded" and not (l.get("figure_role") in DIRECTION_SUPPLYING_ROLES
                                                      and (l.get("exclusion_reason") or "").startswith("figure_role=")))}


def thin_gap_accounts(det):
    """[(extraction_id, cause, remedy)]: one gap for each figure that reaches the cell only through THIN links (OD-140),
    whatever the cell's state: "a call for targeted research" (owner 2026-12-14) and "file all in gap table"
    (2026-11-20), so the research is on a work list and not only in a report. Filed beside the cell's own gap, keyed by
    parameter and lens, and never in `specifications.gap_register_id`, which holds a pending cell's one gap. A figure
    excluded from the cell for any reason (`_excluded`) gets no thin gap: its exclusion is what is owed first (PR-1
    adversarial findings 6 and 15)."""
    excluded = _excluded(det)
    cell = ", ".join(f"{c}={det['lens'][c]}" for c in LENS_ORDER if det["lens"].get(c))
    return [(eid,
             f"extraction {eid} of parameter {det['parameter_id']} reaches the cell ({cell}) only through contextual "
             f"lens links that name no source connecting the group to the figure (owner 2026-12-14, OD-140): nothing "
             f"recorded establishes that connection",
             "run a targeted search and connection mining for this group and parameter; when a source establishes the "
             f"connection, record it on the figure's lens link (`db.py add-lens-link --extraction-id {eid} --basis "
             "context --connection-ref REF-NNNNN`)")
            for eid in det.get("thin_extractions") or [] if eid not in excluded]


def next_gap_id(conn):
    """Zero-padded to three digits, because the schema and the Pydantic model both
    require it. This minted `GAP-1` until 2026-09-09 — one short of `^GAP-\\d{3,4}$` —
    so every gap it created failed EvidenceStateRecord's own validator at the pydantic
    gate, which is where a pending cell dies. The bug survived because the pilot's
    pending cells were never replayed."""
    rows = [r[0] for r in conn.execute("SELECT gap_id FROM gaps WHERE gap_id LIKE 'GAP-%'")]
    mx = max((int(g.split("-")[1]) for g in rows if g.split("-")[1].isdigit()), default=0)
    return f"GAP-{mx + 1:03d}"


class Refusal(ValueError):
    """A deliberate refusal by the engine, addressed to the operator.

    A separate class rather than a bare ValueError so `__main__` can print these as
    sentences and leave everything else its traceback. The distinction is load-bearing:
    pydantic's ValidationError IS a ValueError, and a model rejecting a row THIS ENGINE
    built is an engine defect, not an operator mistake — it is how the GAP-1 padding bug
    (see next_gap_id) would have surfaced had a pending cell ever been replayed. Dressing
    that as a one-line refusal and throwing its location away is how such a defect gets
    read as a typo and retried.

    `scripts/dbcore.py` defines a class of the same name for the same reason, covering
    `db.py`'s write surface. The duplication is deliberate: this engine's import roster is
    documented per PILOT-MANIFEST.md §4 and reaches only `schemas.*`, and coupling it to
    the write library to share an exception class neither surface ever catches from the
    other would buy nothing.
    """


class OpenQuestion(Refusal):
    """A refusal that names an owner question (OD-92, OD-99, OD-100): the cell is not answered until
    this engine applies the answer (given 2026-12-06). Apart from a lens refusal so `stale_determinations`
    can say which."""

    def __init__(self, message, links=()):
        super().__init__(message)
        self.links = list(links)    # the provenance graded before the refusal: what the cell gathered


_ARGS = None   # main()'s parsed namespace: argparse takes abbreviations of any length, so the session and --db are read from it


def _record(sentence):
    """Keep what this process said no to (T-088): a refusal, a usage error or a crash."""
    dbcore.record_refusal("scripts/assess/assess_cell.py", sys.argv[1:], sentence,
                          session=getattr(_ARGS, "session", None), db=getattr(_ARGS, "db", None))


def _refuse(sentence, code=1):
    """Say a refusal as `REFUSING: <sentence>` on stderr, keep it (T-088) and exit `code`.
    Every place this engine says no goes through here, so none is left out of the batch's refusal record."""
    _record(sentence)
    print(f"REFUSING: {sentence}", file=sys.stderr)
    sys.exit(code)


def validate_parameter(conn, parameter_id):
    """The SUBJECT must exist and be alive (owner 2026-08-26; migration 071).

    A merged or retired parameter is refused rather than written: a determination keyed
    on a parameter that was folded into another is a determination about a subject that
    no longer stands on its own, and the FK cannot see the difference because the row
    is still there.
    """
    row = conn.execute("SELECT status, merged_into FROM base_parameters "
                       "WHERE parameter_id=?", (parameter_id,)).fetchone()
    if not row:
        raise Refusal(
            f"parameter_id {parameter_id}: no such parameter. Mint one from a term:\n"
            f"  db.py add-parameter --term-id TERM-NNN --quantity-kind K --quantity-kind-quote Q --quantity-kind-source-url U --quantity-kind-source-page P --session ...")
    status, merged_into = row[0], row[1]
    if status != "active":
        target = f" (merged into {merged_into})" if merged_into else ""
        raise Refusal(
            f"parameter_id {parameter_id} is {status}{target}, not active. "
            f"Key the determination on the surviving parameter.")


def validate_slug(conn, slug):
    """The SLUG is the topic the determination is recorded under, and must exist (R2-7).

    It selects no evidence (B4c gathers by parameter_id), but it lands in the report and in
    the gap description, and a row naming a topic that is not in `slugs` points at nothing.
    Existence only: a MERGED slug still names the topic its work was done under.
    """
    if not conn.execute("SELECT 1 FROM slugs WHERE slug=?", (slug,)).fetchone():
        raise Refusal(
            f"slug {slug!r}: no such slug. The slug is the topic this determination is "
            f"recorded under (--slug); it does not select evidence. Name an existing one "
            f"(SELECT slug, status FROM slugs); db.py has no slug writer (derive: "
            f"grep -n 'INSERT INTO slugs' scripts/db.py is empty), so a new slug is a "
            f"migration (see how the last one landed: grep -ln 'INSERT INTO slugs' "
            f"scripts/migrations/*.sql | tail -1). Nothing was written.")


def validate_lens(conn, lens):
    """Every supplied lens code must be live in its OWN base table, and at least one
    must be supplied (D-0182).

    The codes are checked against the tables, never against a list in code: the base
    tables ARE the vocabulary (CLAUDE.md §4). The PopulationCode enum that used to be
    consulted here to record drift was retired (plan step 1.6, RULINGS R44): the table
    is the truth and a copy kept beside it only disagrees.
    """
    if not lens_key(lens):
        raise Refusal(
            "a determination must be stated in at least one lens (D-0182): pass one or "
            "more of --identity / --icf / --needs. A cell in no lens is a "
            "cell about nobody.")
    # A BLANK IS NOT AN ABSENCE. `--identity ""` used to skip validation here (falsy),
    # satisfy lens_key() at the NEXT lens (truthiness), and be INSERTed as '' — which
    # COALESCE then returns as the key, so the row hashed one lens and was keyed on
    # another, and PRAGMA foreign_key_check reported a violation against `populations`.
    # Blanks are normalised to None before anything reads them.
    for col in LENS_ORDER:
        if lens.get(col) is not None and not str(lens[col]).strip():
            lens[col] = None
    for col, (table, key) in LENS_COLUMNS.items():
        code = lens.get(col)
        if not code:
            continue
        if not conn.execute(f"SELECT 1 FROM {table} WHERE {key}=?", (code,)).fetchone():
            raise Refusal(f"{col} {code!r} is not a live {key} in {table}")
        # LIVE means not retired (T-019): a registry that carries a status says which of its codes are
        # retired, as `db.py add-lens-link` already refuses a deprecated identity, so a retired code
        # gets no new cell either. A registry with no status column has nothing to read.
        if _has_column(conn, table, "status"):
            status = conn.execute(f"SELECT status FROM {table} WHERE {key}=?", (code,)).fetchone()[0]
            if status != "active":
                raise Refusal(f"{col} {code!r} is {status} in {table}: a determination is not newly "
                              f"stated in a retired code; use the live code that replaced it. "
                              f"Nothing was written.")


#: The columns that say when, by whom and under which id a row was written, not what the answer is.
_BOOKKEEPING = {"specification_id", "convergence_id", "created_at", "created_by_session", "updated_at",
                "updated_by_session", "retired_at", "retired_by_session", "retirement_reason",
                "superseded_by_specification_id"}

#: Ends a retirement that came to nothing: the session retired the row and the same answer came back.
REINSTATE_SQL = ("UPDATE specifications SET retired_at=NULL, retired_by_session=NULL, retirement_reason=NULL, "
                 "updated_at=?, updated_by_session=? WHERE specification_id=?")


def stored_answer(conn, specification_id):
    """Everything stored of a determination except `_BOOKKEEPING` and the derivation_sha (a fingerprint of the links,
    which are compared themselves): its row, its weighing and its links, reasons included. A column added later is
    compared without being named here."""
    def rows(table, key, value):
        cols = [r[1] for r in conn.execute(f"PRAGMA table_info({table})")
                if r[1] not in _BOOKKEEPING and r[1] != "derivation_sha"]
        return sorted(conn.execute(f"SELECT {', '.join(cols)} FROM {table} WHERE {key} IS ?", (value,)).fetchall(), key=repr)
    conv = conn.execute("SELECT convergence_id FROM specifications WHERE specification_id=?",
                        (specification_id,)).fetchone()[0]
    return ([rows(t, "specification_id", specification_id)
             for t in ("specifications", "specification_source_links", "specification_extraction_links")]
            + [rows(t, "convergence_id", conv) for t in ("convergence_assessment", "convergence_sources")])


def only_added(old, new):
    """The links `new` has beyond `old` (both from `stored_answer`), as (figure links, weighed sources), when that is
    all that differs: the same determination row, governing sources and weighing, and every old link unchanged.
    None when anything else differs."""
    if old[0] != new[0] or old[1] != new[1] or old[3] != new[3]:
        return None
    extra = []
    for before, after in ((old[2], new[2]), (old[4], new[4])):
        if Counter(before) - Counter(after):
            return None
        extra.append(sorted((Counter(after) - Counter(before)).elements(), key=repr))
    return tuple(extra)


def retirement_saved(specification_id):
    """Whether the committed database already records this row as retired. A saved retirement happened and stays,
    with its reason; only one still in the batch's scratch copy can come to nothing."""
    saved = sqlite3.connect(f"file:{os.environ.get('GUIDEBOOK_SAVED_DB_PATH') or dbcore.CANONICAL_DB}?mode=ro", uri=True)
    try:
        row = saved.execute("SELECT retired_at FROM specifications WHERE specification_id=?",
                            (specification_id,)).fetchone()
    finally:
        saved.close()
    return bool(row and row[0])


def validate_cell_undetermined(conn, parameter_id, lens):
    """This cell must not already carry a determination.

    `idx_spec_row_identity` (migration 071) is UNIQUE on the cell itself —
    `parameter_id` plus the three lens columns COALESCEd to `''` — so a second run for
    the same cell has always been refused. It was refused in the WRONG PLACE. The
    refusal fired inside the `specifications` INSERT, after the whole determination had
    been computed, as an untranslated `sqlite3.IntegrityError: UNIQUE constraint failed:
    index 'idx_spec_row_identity'`: a stack trace naming an index rather than a cell, no
    `--emit-sql` file written, and nothing said about what had happened or what to do.
    The engine knows the cell from argv, before it reads a single source, so it asks
    here — ahead of the gather, ahead of `next_gap_id`, ahead of the pydantic gate.

    The check restates the index's own COALESCE expression rather than probing for the
    error, so the two cannot drift apart on the blank-versus-NULL question that made the
    index need COALESCE in the first place. `validate_lens()` has already normalised
    blanks to None by the time this runs, which is what makes that restatement exact.

    THE REFUSAL NOW NAMES A REMEDY, because the owner made the decision it was waiting
    for. Until 2026-09-16 this asked "does a row exist for this cell" and named no way
    forward, deliberately: revisiting a determined cell needed a SUPERSEDE DESIGN, and a
    helpful-sounding suggestion here — delete the row, re-run on a fresh copy, bump the
    id — would have been that design, written in a help string by the one component that
    must not make it.

    The owner ruled "retire in place, never hard-delete" on 2026-09-16, which migration
    076 had already predicted would land here: "assess_cell's re-determination refusal
    could key on NOT RETIRED rather than NOT EXISTS". Migration 083 made
    `idx_spec_row_identity` PARTIAL over live rows, so the question this asks is now "is
    there a LIVE determination for this cell" — one live row per cell, any number of
    retired ones behind it. The remedy named below is the owner's design, not this
    function's invention, and the retirement it points at refuses without a reason.
    """
    where, vals = CELL_WHERE, _cell_vals(parameter_id, lens)
    # LIVE rows only. A retired determination is history, not an obstacle — that is the
    # whole point of retiring in place, and it must match idx_spec_row_identity's own
    # partial predicate (migration 083) or the two drift apart exactly as the COALESCE
    # expression above was written to avoid.
    row = conn.execute(
        "SELECT specification_id, state, rule_version, derivation_sha, created_at, "
        f"created_by_session FROM specifications WHERE {where} "
        "AND retired_at IS NULL", vals).fetchone()
    if not row:
        return
    spec_id, state, rule_version, dsha, created_at, created_by = row
    raise Refusal(
        f"cell {parameter_id}×{lens_key(lens)} is ALREADY DETERMINED. "
        f"specification_id {spec_id}, state {state!r}, rule_version {rule_version!r}, "
        f"derivation_sha {str(dsha)[:12]}, written {created_at} by session "
        f"{created_by}.\n"
        f"  Nothing was computed; no SQL artifact was written; the database is "
        f"unchanged.\n"
        f"  This is not a fault in the run. `idx_spec_row_identity` is UNIQUE on "
        f"(parameter_id, identity_code, icf_code, needs_code) over LIVE "
        f"rows, so a cell carries one live determination at a time.\n"
        f"  TO RE-DETERMINE, retire the standing one first — it stays in the table as "
        f"history:\n"
        f"      python3 scripts/db.py retire-specification --specification-id {spec_id} "
        f"--reason '<why this determination no longer stands>' --session <session>\n"
        f"  Then run this engine again. Retirement refuses without a reason, and the "
        f"new determination links back to the retired one (or, when this same session retired it, the "
        f"retirement is not yet saved and nothing stored differs, the retired one stands again). Owner ruling 2026-09-16, "
        f"'retire in place, never hard-delete'.\n"
        f"  If you meant a DIFFERENT cell, the difference has to be in --parameter-id "
        f"or in --identity/--icf/--needs. --slug is not part of the cell's "
        f"identity: it records the topic, and changing it changes nothing here.")


def validate_with_models(det, gap_id):
    """Pre-insert validation against schemas.evidence_state pydantic models."""
    conv_model = None
    if det["convergence"]:
        c = det["convergence"]
        conv_model = ConvergenceAssessment(
            status=ConvergenceStatus(c["status"]),
            rationale=c["rationale"], synthesis_approach=c["synth"])
    flag = None
    if det["confidence"]:
        flag = ProvisionalConfidenceFlag(
            dimensions_present=det["confidence"]["present"],
            dimensions_absent=det["confidence"]["absent"],
            synthesis_basis=det["confidence"]["basis"])
    EvidenceStateRecord(
        parameter_id=det["parameter_id"],
        **det["lens"],
        design_scale=det["design_scale"],
        state=EvidenceCellState(det["state"]),
        convergence=conv_model, confidence_flag=flag,
        gap_register_id=gap_id,
        not_applicable_rationale=None, marker=det["marker"])
    return True


def q(v):
    if v is None:
        return "NULL"
    if isinstance(v, (int, float)):
        return str(v)
    return "'" + str(v).replace("'", "''") + "'"


def main():
    global SESSION, STAMP, _ARGS
    ap = dbcore.RecordingArgumentParser(
        description="Determine one cell: a parameter under one or more lenses.",
        epilog="--db IS WRITTEN, NOT ONLY READ. The engine gathers the cell's evidence "
               "from it and INSERTs the determination -- plus any gap and convergence "
               "row -- straight back into it, committing before it exits. --emit-sql is "
               "a replayable COPY of those same inserts, not the only place they land: "
               "emit_batch_sql.py captures them from the scratch DB, so applying the "
               "artifact AS WELL double-inserts. Two consequences before you run: a --db "
               "that has been run against is no longer pristine, and a re-run for the "
               "same cell is refused by the row-identity index; and comparing two runs "
               "for determinism means two fresh copies, not one DB run twice. The "
               "canonical DB is refused outright.")
    ap.add_argument("--db", required=True,
                    help="scratch DB, READ for the evidence and WRITTEN with the "
                         "determination (NEVER data/guidebook.db)")
    ap.add_argument("--emit-sql", required=True,
                    help="path for the replayable SQL copy of the rows this run also "
                         "commits into --db")
    ap.add_argument("--parameter-id", dest="parameter_id", type=int, required=True,
                    help="base_parameters.parameter_id — THE SUBJECT (owner 2026-08-26)")
    # NO LONGER "the slug to gather from" -- B4c gathers by parameter_id. This is the
    # topic the determination is being RECORDED under: it lands in the report and in
    # the gap description's context, and it is required so a determination cannot be
    # made without saying which piece of work it belongs to.
    ap.add_argument("--slug", required=True,
                    help="the topic this determination is recorded under. It does NOT "
                         "select evidence -- sources are gathered by the extractions "
                         "they hold for --parameter-id whose live lens links carry every "
                         "lens code the cell states.")
    ap.add_argument("--identity", help="base_taxonomy_identity.identity_code")
    ap.add_argument("--icf", help="base_icf.icf_code — a real ICF b/d code")
    ap.add_argument("--needs", help="access_needs.need_code")
    ap.add_argument("--note", default="", help="why this cell is being determined")
    ap.add_argument("--session", required=True)
    ap.add_argument("--stamp", required=True,
                    help="fixed timestamp, e.g. '2026-09-09 00:00:00'. An INPUT, never "
                         "now(): the engine run twice must be byte-identical.")
    ap.add_argument("--report-json", default=None)
    args = _ARGS = ap.parse_args()
    if os.path.abspath(args.db) == os.path.abspath(os.path.join(REPO_ROOT, "data", "guidebook.db")):
        _refuse("this engine never writes the canonical DB (owner-gated).")
    # The DB holds the bare session stem; the pointer form carries `.md` (CLAUDE.md section 7), and
    # a wrong form scopes a gate to nothing. A stamp is stored verbatim, so it is refused unless it
    # has the shape every live created_at has: dbcore.now() is 'YYYY-MM-DD HH:MM', and the engine's
    # own examples add seconds. Both refusals precede every write.
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}(:\d{2})?", args.stamp):
        _refuse(f"--stamp {args.stamp!r} is not 'YYYY-MM-DD HH:MM' or 'YYYY-MM-DD "
                f"HH:MM:SS' (the shape dbcore.now() writes; no 'T', no zone). It is stored as "
                f"created_at, so a foreign shape would sit beside every other row's. Nothing was "
                f"written.", 2)
    SESSION, STAMP = re.sub(r"\.md$", "", args.session), args.stamp

    lens = {"identity_code": args.identity, "icf_code": args.icf,
            "needs_code": args.needs}

    conn = sqlite3.connect(args.db)
    # FKs OFF is the sqlite3 default, so the engine was writing rows into its scratch DB
    # that the replay would refuse — the scratch state and the report both looked clean
    # and only the migration caught it. An engine whose own run is laxer than the replay
    # tells you the wrong thing at the moment you are deciding whether to replay.
    conn.execute("PRAGMA foreign_keys=ON")
    sql_lines = [
        "-- determination — generated by scripts/assess/assess_cell.py",
        f"-- rule_version {RULE_VERSION}; deterministic (--stamp; explicit ids)",
        "-- Replay onto the canonical DB through emit_data_migration.py -> migrate_db.py,",
        "-- never by hand: the engine computes the state (owner 2026-09-09) but the write",
        "-- path is unchanged.",
        "-- REPLAY CAVEAT: gap ids (GAP-NNN) are assigned from the generating DB's",
        "-- gaps table; REGENERATE this artifact against the canonical DB immediately",
        "-- before replay — a stale copy can collide with gap ids created since.",
        "--",
        "-- NOT WRAPPED. This body carried its own BEGIN;/COMMIT; until 2026-09-09.",
        "-- migrate_db.py STRIPS a file's transaction control rather than nesting it",
        "-- (DR-2026-08-19 §12.0 F5/F6), so the wrapper was never load-bearing — but a",
        "-- body that commits itself mid-run is precisely what F5 exists to prevent,",
        "-- and emit_data_migration.py says bodies are never wrapped. Relying on the",
        "-- stripper to undo something the convention says not to write is one edit",
        "-- away from a body that commits while its data_migrations ledger row rolls",
        "-- back. The engine still commits its own scratch DB: conn.commit(), not this.",
    ]
    report = []
    # Explicit ids from the live high-water mark: reproducible against a given DB, and
    # no autoincrement drift between the emitted SQL and the DB it was generated from.
    base = max(
        conn.execute("SELECT COALESCE(MAX(specification_id), 0) FROM specifications").fetchone()[0],
        conn.execute("SELECT COALESCE(MAX(convergence_id), 0) FROM convergence_assessment").fetchone()[0])
    conv_id = base
    specification_id = base
    for (parameter_id, lens, slug, note) in [(args.parameter_id, lens, args.slug, args.note)]:
        validate_parameter(conn, parameter_id)
        validate_slug(conn, slug)
        validate_lens(conn, lens)
        # AFTER validate_lens, which normalises blanks to None — the row-identity check
        # restates the index's COALESCE and needs the same lens dict the INSERT will use.
        validate_cell_undetermined(conn, parameter_id, lens)
        det = determine(conn, parameter_id, lens, slug, note)

        def _file_gap(desc, keyed=()):
            gid = next_gap_id(conn)
            cols = ("gap_id", "category", "priority", "status", "description", "created_at",
                    "created_by_session", "updated_at", "updated_by_session") + tuple(c for c, _ in keyed)
            gvals = (gid, db.RESEARCH_GAP_CATEGORY, "P2", "OPEN", desc, STAMP, SESSION, STAMP, SESSION) + tuple(v for _, v in keyed)
            conn.execute(f"INSERT INTO gaps ({', '.join(cols)}) VALUES ({','.join('?' * len(cols))})", gvals)
            sql_lines.append(f"INSERT INTO gaps ({', '.join(cols)}) VALUES (" +
                             ", ".join(q(v) for v in gvals) + ");")
            return gid

        gap_id = None
        if det["gap_needed"]:
            # THE GAP DESCRIPTION IS DERIVED, and it had to change with the gather.
            # It used to read "no evidence is linked via slug '<slug>' ... This
            # records absence of a slug-link" and point at the item_bpc_links
            # bridge — a sentence about a join this engine no longer makes and a
            # bridge into the emptied item layer. A gap description that names the
            # wrong absence sends the next session looking in the wrong place.
            # The cause and remedy are derived in `gap_account`.
            cause, remedy = gap_account(det)
            gap_id = _file_gap(f"Evidence gap (parameter-scoped): {cause}. Cell "
                               f"{parameter_id}×{lens_key(lens)}; recorded while working slug "
                               f"'{slug}'. Remedy: {remedy}. Determination pending per §2.4.")
        # THIN FIGURES OWE RESEARCH (PLAN F02): one gap each, keyed by parameter and lens. An OPEN gap already filed
        # for the same figure in the same cell is not filed twice when the cell is determined again.
        keyed = (("parameter_id", parameter_id),) + tuple((c, lens.get(c)) for c in LENS_ORDER)
        for eid, cause, remedy in thin_gap_accounts(det):
            head = f"Thin lens link: extraction {eid} of parameter {parameter_id} "
            if conn.execute("SELECT 1 FROM gaps WHERE status LIKE 'OPEN%' AND parameter_id = ? AND "
                            + " AND ".join(f"{c} IS ?" for c in LENS_ORDER) + " AND substr(description, 1, ?) = ?",
                            (parameter_id, *(lens.get(c) for c in LENS_ORDER), len(head), head)).fetchone():
                continue
            _file_gap(f"Thin lens link: {cause}. Research owed, not the cell's state; recorded while working slug "
                      f"'{slug}'. Remedy: {remedy}.", keyed)

        validate_with_models(det, gap_id)  # pydantic gate BEFORE any insert

        # Undone below when the cell's answer comes back as the row this session retired.
        conn.execute("SAVEPOINT determination")
        _mark = len(sql_lines)
        this_conv = None
        if det["convergence"]:
            conv_id += 1
            this_conv = conv_id
            c = det["convergence"]
            # WRITER-RETIRE, step 2 of migration 093's sequence. The five *_sources columns
            # are NO LONGER WRITTEN: a ref_id inside a JSON string has no foreign key, so
            # the database could not refuse a dead ref and `schema_reference_audit` could
            # not see one. They are not dropped -- seven committed data migrations INSERT
            # them and rule 3 makes those immutable -- so rule 5's sequence is
            # writer-retire, reader-retire, NULL forward, and new rows leave them NULL.
            # The pairing now lands in `convergence_sources`, where the ref_id is an FK and
            # the weighing is the junction's own CHECK-constrained column.
            vals = (this_conv, c["status"], c["rationale"], c["synth"], STAMP, SESSION)
            conn.execute(
                "INSERT INTO convergence_assessment (convergence_id, status, rationale, "
                "synthesis_approach, created_at, created_by_session) "
                "VALUES (?,?,?,?,?,?)", vals)
            sql_lines.append(
                "INSERT INTO convergence_assessment (convergence_id, status, rationale, "
                "synthesis_approach, created_at, created_by_session) VALUES (" +
                ", ".join(q(v) for v in vals) + ");")
            # Roles are paired with the determination's own keys rather than re-listed, so a
            # role added to the CHECK and to determine() cannot be silently dropped here.
            for _role, _key in (("clinical", "clinical"), ("co1", "co1"), ("co2", "co2"),
                                ("down_weighted", "downw"), ("discounted", "disc")):
                for _ref in (c.get(_key) or []):
                    _cv = (this_conv, _ref, _role, STAMP, SESSION)
                    conn.execute(
                        "INSERT INTO convergence_sources (convergence_id, ref_id, role, "
                        "created_at, created_by_session) VALUES (?,?,?,?,?)", _cv)
                    sql_lines.append(
                        "INSERT INTO convergence_sources (convergence_id, ref_id, role, "
                        "created_at, created_by_session) VALUES (" +
                        ", ".join(q(v) for v in _cv) + ");")

        specification_id += 1
        conf = det["confidence"]
        # regulatory_stratum_only is written HERE for the first time. determine() has
        # computed it since G1 landed and main() dropped it on the floor, so every row
        # the pilot emitted said 0 for a column whose whole purpose is to mark a
        # determination resting entirely on the regulatory stratum. A computed flag
        # that never reaches its column is the same defect as a column nothing reads.
        vals = (specification_id, det["parameter_id"],
                det["lens"]["identity_code"], det["lens"]["icf_code"],
                det["lens"]["needs_code"],
                det["state"], det["design_scale"],
                this_conv,
                json.dumps(conf["present"]) if conf else None,
                json.dumps(conf["absent"]) if conf else None,
                conf["basis"] if conf else None,
                gap_id, None,
                det["tier_basis"],
                # WRITER-RETIRE (2026-09-21). `governing_refs` is no longer written: the
                # junction below is the home, with a real FK per ref_id. The column is NOT
                # dropped and cannot be -- twelve committed data migrations INSERT it and
                # rule 3 makes those immutable -- so this is rule 5's "NULL forward", and
                # rows written before today keep their arrays as frozen history.
                None,
                RULE_VERSION, det["derivation_sha"], det["code_floor_only"],
                # value_min, value_max, value_unit -- literal None here from the 057
                # baseline until 078, which is why the specification stage emitted the
                # marker and never the millimetres.
                det["value_min"], det["value_max"], det["value_unit"],
                det["value_note"],
                # 087. Every notation the governing set states, carrying the selected
                # bound, each marked stated-or-derived and exact-or-not. Owner ruling
                # 2026-09-17: present both, never choose.
                json.dumps(det["value_notations"]) if det["value_notations"] else None,
                det["falsification"],
                det["has_unverified_sources"], det["all_sources_disqualified"],
                det["regulatory_stratum_only"],
                # 086. The third marker of a weakened claim, beside code_floor_only and
                # regulatory_stratum_only: the value was selected under a proxy inference
                # from findings rather than stated by a source (owner 2026-09-16).
                det["rests_on_proxy_inference"],
                # 116. The band the determination rests on, computed by determine().
                det["marker"],
                # 080. `derivation_paths` carries a CHECK that a single-path row owes
                # either a rationale or a cultural anchor, so these four are written
                # together or the database refuses the row -- which is the dignity line
                # ceasing to be "doctrine binding on authors" and becoming a state the
                # schema will not hold.
                det["functional_basis"], det["derivation_paths"],
                det["derivation_rationale"], det["cultural_claim_anchor"],
                STAMP, SESSION, STAMP, SESSION)
        cols = ("specification_id, parameter_id, "
                "identity_code, icf_code, needs_code, "
                "state, design_scale, convergence_id, "
                "confidence_dimensions_present, confidence_dimensions_absent, "
                "confidence_synthesis_basis, gap_register_id, not_applicable_rationale, "
                "tier_basis, governing_refs, rule_version, derivation_sha, code_floor_only, "
                "value_min, value_max, value_unit, value_note, value_notations, "
                "falsification_condition, "
                "has_unverified_sources, all_sources_disqualified, regulatory_stratum_only, "
                "rests_on_proxy_inference, marker, "
                "functional_basis, derivation_paths, derivation_rationale, "
                "cultural_claim_anchor, "
                "created_at, created_by_session, updated_at, updated_by_session")
        conn.execute(f"INSERT INTO specifications ({cols}) VALUES ("
                     + ",".join("?" * len(vals)) + ")", vals)
        sql_lines.append(f"INSERT INTO specifications ({cols}) VALUES (" +
                         ", ".join(q(v) for v in vals) + ");")

        # THE JUNCTION IS THE ONLY HOME NOW. The rule-5 tension this comment used to
        # record -- JSON copy beside junction, with H01/H02 a live parity check over the
        # two -- is resolved rather than restated: the copy is no longer written (above),
        # every reader was switched to the junction, and H01/H02 were deleted as H03/H04
        # and H05 were, for the reason the owner gave on 2026-08-24: "Do not add parity
        # checks to police a copy -- remove the copy."
        #
        # THE BLOCKER THIS COMMENT NAMED WAS ALREADY GONE WHEN IT WAS WRITTEN. It said
        # dropping the JSON "re-keys the attestation" because derivation_sha hashes it --
        # true under pilot-2, and migration 077 changed derivation_sha to hash the GRADED
        # LINK SET instead, recording in its own header that it was noting this "so the
        # next session knows the blocker is gone rather than rediscovering it". This
        # comment then kept the retirement deferred for three migrations, and two
        # sessions rediscovered the blocker from it. Every live row is rule_version
        # pilot-3, so the pilot-2 hashing path is dead.
        # THE RETIRED ROW IT FOLLOWS POINTS AT IT (T-011). Re-determining a cell is retire, then run this engine
        # again; nothing linked the old value to the one that replaced it, so a reader at the old value could not
        # reach the current one. The most recently retired row of this cell gets one, if it has none, by the
        # statement `db.py retire-specification --superseded-by` uses (dbcore.SUPERSEDE_SQL), here and in the
        # emitted SQL. Older retired rows with no pointer stay as they are (history is not back-filled), and so
        # does a newest retired row that already has one; the unpointed ones are named on stderr, not silent.
        _retired = conn.execute(
            f"SELECT specification_id, superseded_by_specification_id, retired_by_session FROM specifications WHERE {CELL_WHERE} "
            "AND retired_at IS NOT NULL AND specification_id<>? ORDER BY retired_at DESC, specification_id DESC",
            _cell_vals(det["parameter_id"], det["lens"]) + (specification_id,)).fetchall()
        _bare = [r[0] for r in _retired if r[1] is None]
        if _retired and _retired[0][1] is None:        # the newest retired row has no successor yet
            _sup = (specification_id, STAMP, SESSION, _retired[0][0])
            conn.execute(dbcore.SUPERSEDE_SQL, _sup)
            _vals = iter(q(v) for v in _sup)           # one pass over the template: a `?` inside a value is data
            sql_lines.append(re.sub(r"\?", lambda _m: next(_vals), dbcore.SUPERSEDE_SQL) + ";")
            _bare = _bare[1:]
        if _bare:
            print(f"NOTE: {len(_bare)} older retired row(s) of this cell hold no pointer and are left as history "
                  f"(history is not back-filled): {_bare}", file=sys.stderr)
        for _ref in det["governing_refs"]:
            _link = (specification_id, _ref, "governing", STAMP, SESSION)
            _lcols = ("specification_id, ref_id, role, created_at, created_by_session")
            conn.execute(f"INSERT INTO specification_source_links ({_lcols}) "
                         f"VALUES (?,?,?,?,?)", _link)
            sql_lines.append(f"INSERT INTO specification_source_links ({_lcols}) VALUES (" +
                             ", ".join(q(v) for v in _link) + ");")

        # THE PROVENANCE JUNCTION (migration 077). Not a parallel copy of the one above:
        # that one records which SOURCES anchored, this one records which ROWS did, and
        # a source carries many rows that played different parts. It is also what
        # `derivation_sha` now hashes, so writing it is not optional bookkeeping -- the
        # attestation is unverifiable without it, and K01 recomputes the payload from
        # exactly these rows.
        _xcols = ("specification_id, extraction_id, role, exclusion_reason, "
                  "created_at, created_by_session")
        for _l in det["links"]:
            _xlink = (specification_id, _l["extraction_id"], _l["role"],
                      _l["exclusion_reason"], STAMP, SESSION)
            conn.execute(f"INSERT INTO specification_extraction_links ({_xcols}) "
                         f"VALUES (?,?,?,?,?,?)", _xlink)
            sql_lines.append(f"INSERT INTO specification_extraction_links ({_xcols}) "
                             f"VALUES (" + ", ".join(q(v) for v in _xlink) + ");")

        # THE SAME ANSWER IS NOT WRITTEN TWICE. A session retires a cell's answer to correct a figure the answer locks,
        # or because figures arrived since, and often the answer comes back the same. When this session retired the row
        # and nothing has replaced it, the copy (one link row per figure of the parameter) is undone, the row stands
        # again and only the links it did not have are added, under this session's stamp (OD-203). A row retired by
        # another session, or whose retirement is already saved, is history and stays retired.
        added = None
        if _retired and _retired[0][1] is None and _retired[0][2] == SESSION and not retirement_saved(_retired[0][0]):
            added = only_added(stored_answer(conn, _retired[0][0]), stored_answer(conn, specification_id))
        kept = added is not None
        if kept:
            conn.execute("ROLLBACK TO determination")
            del sql_lines[_mark:]
            specification_id = _retired[0][0]
            this_conv = conn.execute("SELECT convergence_id FROM specifications WHERE specification_id=?",
                                     (specification_id,)).fetchone()[0]

            def _write(statement, values):
                conn.execute(statement, values)
                _it = iter(q(v) for v in values)        # one pass over the template: a `?` inside a value is data
                sql_lines.append(re.sub(r"\?", lambda _m: next(_it), statement) + ";")

            _write(REINSTATE_SQL, (STAMP, SESSION, specification_id))
            _links, _sources = added
            if conn.execute("SELECT derivation_sha FROM specifications WHERE specification_id=?",
                            (specification_id,)).fetchone()[0] != det["derivation_sha"]:
                _write("UPDATE specifications SET derivation_sha=? WHERE specification_id=?",
                       (det["derivation_sha"], specification_id))
            for _extraction, _role, _why in _links:
                _write("INSERT INTO specification_extraction_links (specification_id, extraction_id, role, "
                       "exclusion_reason, created_at, created_by_session) VALUES (?,?,?,?,?,?)",
                       (specification_id, _extraction, _role, _why, STAMP, SESSION))
            for _ref, _role in _sources:
                _write("INSERT INTO convergence_sources (convergence_id, ref_id, role, created_at, "
                       "created_by_session) VALUES (?,?,?,?,?)", (this_conv, _ref, _role, STAMP, SESSION))
            print(f"KEPT: specification {specification_id}, which this session retired, gives the same answer and stands "
                  f"again; no new row is written, {len(_links)} figure link(s) and {len(_sources)} weighed source(s) added.")

        report.append({k: det[k] for k in
                       ("value_min", "value_max", "value_unit", "value_note",
                        "value_notations", "accessibility_direction", "direction_ref_id",
                        "direction_is_our_judgment", "direction_lapsed", "direction_lapsed_why", "rule_graded",
                        "parameter_id", "lens", "lens_key", "slug", "note", "state", "design_scale",
                        "tier_basis", "governing_refs", "supporting_refs", "code_floor_only",
                        "regulatory_stratum_only", "rests_on_proxy_inference", "marker",
                        "excluded_not_publishable", "skimmed_findings", "skimmed_finding_refs",
                        "thin_extractions", "n_findings_left_out", "excluded_unusable", "pending_for_direction",
                        "has_unverified_sources",
                        "all_sources_disqualified", "derivation_sha", "n_sources",
                        "n_extractions_in_lens", "n_extractions_outside_lens", "unkeyed_models",
                        "non_anchoring_on_tier",
                        "needs_population_assessment", "tier_inconsistent", "falsification", "gates")}
                      | {"convergence": det["convergence"], "confidence": det["confidence"],
                         "gap_register_id": gap_id, "specification_id": specification_id,
                         "convergence_id": this_conv,
                         "source_records": [{k2: r[k2] for k2 in
                                             ("ref_id", "tier", "evidence_type", "grain",
                                              "grain_why", "scale_directness",
                                              "population_directness", "conditioning",
                                              "conditioning_before_tier_gate",
                                              "tier_consistent")}
                                            for r in det["source_records"]]})

    # No view DDL is emitted here (BRK-26): a redefinition of v_best_practice shipped inside the
    # replayable SQL travelled into whatever migration carried the rows. A determination engine
    # has no business rewriting the schema it writes into; the view belongs to the migration layer.
    conn.commit()
    with open(args.emit_sql, "w") as f:
        f.write("\n".join(sql_lines) + "\n")
    if args.report_json:
        with open(args.report_json, "w") as f:
            json.dump(report, f, indent=1)

    for r in report:
        # `sources=` and `extractions_in_lens=` are printed because the 1:N fan-out is
        # invisible otherwise: 2 sources / 9 extractions and 9 sources / 9
        # extractions are very different evidence bases and the old line showed
        # neither. `nonanchor=` names how many were excluded by the tier gate, so a
        # thin `stated` cannot look thick.
        # EVERY lens the cell is stated in, not only the COALESCE key: a cell given --identity
        # and --icf printed as `3×MOB` and hid the ICF code it was also keyed on (2026-11-06).
        _lenses = "/".join(v for v in (r.get("lens") or {}).values() if v) or r["lens_key"]
        print(f"param {r['parameter_id']}×{_lenses:<8} {r['state']:<12} "
              f"basis={r['tier_basis'] or '-':<32} scale={r['design_scale']:<10} "
              f"refs={len(r['governing_refs'])} sources={r['n_sources']} "
              f"extractions_in_lens={r['n_extractions_in_lens']} "
              f"outside_lens={r['n_extractions_outside_lens']} "
              f"nonanchor={len(r['non_anchoring_on_tier'])} "
              f"rso={r['regulatory_stratum_only']} marker={r['marker'] or '-'} "
              f"cfo={r['code_floor_only']} sha={r['derivation_sha'][:12]}")
        for _g in r["gates"]:
            print(f"    {'QUESTIONED' if _g.get('question') else ('GATE binds' if _g['binds'] else 'gate does not bind')}: "
                  f"gate {_g['gate_id']} ({_g['verdict']}): {(_g.get('why') or '')[:200]}")
        if r["unkeyed_models"]:
            print(f"    lens model(s) its governing figures also carry, which the cell key leaves "
                  f"NULL: {', '.join(r['unkeyed_models'])}")
        if r["excluded_not_publishable"]:
            # Said on the line a reader sees, not only in the junction: a value composed
            # without figures the corpus holds must say which and why.
            print(f"    excluded, not publishable (skimmed; owner 2026-10-09): extraction(s) "
                  f"{r['excluded_not_publishable']}")
        if r["skimmed_findings"]:
            print(f"    skimmed finding(s) left out of direction: extraction(s) "
                  f"{r['skimmed_findings']} of {', '.join(r['skimmed_finding_refs'])}; a dedicated "
                  f"reading is owed, per source: {scan_command(r['parameter_id'])}")
        if r["excluded_unusable"]:
            print(f"    excluded, rejected or not yet translated (the junction says which): extraction(s) "
                  f"{r['excluded_unusable']}")
        if r["thin_extractions"]:
            print(f"    thin (owner 2026-12-14, OD-140): extraction(s) {r['thin_extractions']} reach this cell only by "
                  f"contextual links naming no source that connects the group to the figure; a targeted search and "
                  f"connection mining are owed, and a recorded connection is written with add-lens-link --connection-ref")
    print(f"\n{len(report)} cell(s) determined; SQL artifact: {args.emit_sql}\n"
          f"COMMITTED into {args.db} — those rows are in that scratch DB now, and\n"
          f"emit_batch_sql.py captures them from there. Applying the artifact AS WELL\n"
          f"double-inserts. Re-running this cell against this DB is refused.\n"
          f"REPLAY through emit_data_migration.py -> migrate_db.py, never by hand.")


if __name__ == "__main__":
    # REFUSALS ARE MESSAGES, NOT STACK TRACES. The canonical-DB guard has exited cleanly
    # via sys.exit since this file was written, and every other refusal here — a merged
    # parameter, a lens code that is not live, a cell already determined — arrived as a
    # traceback with the sentence at the bottom. These messages cite the ruling and name
    # the next move; a stack trace above them buries the part the operator needs. Same
    # refusals, same non-zero exit, no stack. Refusal only: anything else keeps its
    # traceback, because anything else is a defect and its location is the evidence.
    try:
        main()
    except Refusal as exc:
        _refuse(str(exc))
    except sqlite3.IntegrityError as exc:
        # Belt and braces on the one constraint an operator meets by ordinary use.
        # validate_cell_undetermined() restates this index's own COALESCE expression,
        # so reaching here means the two have drifted — which is worth saying plainly
        # rather than as a bare constraint name.
        if "idx_spec_row_identity" in str(exc):
            _refuse("this cell is already determined — "
                    "`idx_spec_row_identity` refused a second row for the same "
                    "parameter × lens, at the INSERT rather than at the "
                    "pre-flight check that should have caught it "
                    "(validate_cell_undetermined). There is no re-determination path; "
                    "revisiting a determined cell needs a supersede design first.")
        _record(f"{type(exc).__name__}: {exc}")
        raise
    except Exception as exc:   # a defect, kept and then raised unchanged: traceback and exit code are the evidence
        _record(f"{type(exc).__name__}: {exc}")
        raise
