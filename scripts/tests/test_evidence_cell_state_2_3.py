"""Stage 2.3 — tests for the directness-aware cell-state machine.

Two parts: (1) the revised Pydantic models in schemas/evidence_state.py
(item_code cell key, design_scale, directness-conditioned convergence,
state-field validators); (2) the migration-024 table DDL — FK enforcement,
CHECK constraints, and the UNIQUE cell key — exercised against the shipped SQL
with stub parents. Exit 0 = pass.
"""
import os
import sqlite3
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
fails = []
n_checked = 0   # assertions made, printed as EXAMINED


def check(name, cond):
    global n_checked
    n_checked += 1
    print(f"  [{'PASS' if cond else 'FAIL'}] {name}")
    if not cond:
        fails.append(name)


def reject(name, fn, expect=None):
    """`expect` names a substring the refusal must contain.

    A bare `except Exception` proves only that SOMETHING went wrong, and a refusal is
    only evidence for the refusal you asked for. Two assertions in this file passed for
    the wrong reason before `expect` existed: "reject the retired bare population key"
    was satisfied by `at_least_one_lens` rather than by any refusal of `population`, and
    a typo'd table name in a SQL reject stayed green because the typo itself raised.
    """
    try:
        fn(); check(name + " (NOT rejected!)", False)
    except Exception as e:
        if expect and expect not in str(e):
            check(f"{name} (rejected for the WRONG reason: {str(e).splitlines()[0][:90]})",
                  False)
        else:
            check(name, True)


# ----------------------------------------------------------------------------
# Part 1 — models
# ----------------------------------------------------------------------------
from schemas.evidence_state import EvidenceStateRecord, ConvergenceAssessment  # noqa: E402
from schemas.enums import EvidenceMarker  # noqa: E402
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import dbcore  # noqa: E402
dbcore.unpack_db()

# The glyphs come from the enum, never typed: the row's CHECK holds the same vocabulary.
M, WEAK = EvidenceMarker.FULL.value, EvidenceMarker.WEAK.value

conv = ConvergenceAssessment(status="convergent")
# Cell identity after migration 071: parameter_id is THE SUBJECT (owner 2026-08-26),
# the three lenses are THE LENS (owner 2026-08-28, relaxed by D-0182). item_code and
# population were the pre-071 key and are now refused outright.
cell = EvidenceStateRecord(parameter_id=1, identity_code="AUT", design_scale="population",
                           state="stated", convergence=conv, marker=M)
check("stated cell with parameter_id + design_scale + directness convergence",
      cell.parameter_id == 1 and cell.design_scale == "population")
# F54 (rule 5, one home per fact; owner 2026-11-06, one value per cell): a convergence's sources and their
# weighing live in `convergence_sources`, one row per (ref_id, role) with a real FK. The model carries no list.
reject("the model refuses a JSON source list (the junction convergence_sources is the one home)",
       lambda: ConvergenceAssessment(status="convergent", clinical_sources=["REF-001"]),
       expect="clinical_sources")
multi = EvidenceStateRecord(parameter_id=2, identity_code="DEAF", icf_code="b230",
                            needs_code="AN-HEAR", state="stated", marker=M)
check("D-0182: a cell may be stated in several lenses at once",
      (multi.identity_code, multi.icf_code, multi.needs_code)
      == ("DEAF", "b230", "AN-HEAR"))
check("D-0182: one lens alone is enough — the other two stay None",
      EvidenceStateRecord(parameter_id=3, needs_code="AN-REACH",
                          state="not_applicable",
                          not_applicable_rationale="reach range not implicated"
                          ).identity_code is None)
reject("reject a cell stated in NO lens (D-0182 CHECK, mechanised)",
       lambda: EvidenceStateRecord(parameter_id=1, state="stated"))
reject("reject the retired item_code key (item layer emptied 2026-09-01)",
       lambda: EvidenceStateRecord(parameter_id=1, item_code="A-02",
                                   identity_code="AUT", state="stated"),
       expect="item_code")
reject("reject the retired bare population key (populations is ONLY the identity lens)",
       # WITHOUT expect= this passed on `at_least_one_lens`, not on any refusal of
       # `population` — the model would have accepted the retired key had a lens been
       # supplied alongside it. A lens IS supplied here now, so only extra="forbid" can
       # produce this failure.
       lambda: EvidenceStateRecord(parameter_id=1, population="AUT",
                                   identity_code="AUT", state="stated"),
       expect="population")
reject("reject out-of-vocab design_scale",
       lambda: EvidenceStateRecord(parameter_id=1, identity_code="AUT",
                                   design_scale="molecular", state="stated"))
reject("pending without gap_register_id",
       lambda: EvidenceStateRecord(parameter_id=1, identity_code="AUT", state="pending"))
reject("provisional without confidence_flag",
       lambda: EvidenceStateRecord(parameter_id=1, identity_code="AUT", state="provisional"))
reject("not_applicable without rationale",
       lambda: EvidenceStateRecord(parameter_id=1, identity_code="AUT", state="not_applicable"))
reject("divergent convergence without rationale",
       lambda: ConvergenceAssessment(status="divergent"))
reject("stated without a marker (migration 116's CHECK, mirrored by the model)",
       lambda: EvidenceStateRecord(parameter_id=1, identity_code="AUT", state="stated"),
       expect="requires marker")
reject("pending with a marker",
       lambda: EvidenceStateRecord(parameter_id=1, identity_code="AUT", state="pending",
                                   gap_register_id="GAP-001", marker=M),
       expect="carries no marker")
check("pending with real gap id accepted",
      EvidenceStateRecord(parameter_id=4, identity_code="MOB", state="pending",
                          gap_register_id="GAP-001").gap_register_id == "GAP-001")

# ----------------------------------------------------------------------------
# Part 2 — table DDL constraints (re-keyed table read LIVE, stub parents)
# ----------------------------------------------------------------------------
# The baseline is immutable and frozen at 2026-08-12, so it holds the PRE-071
# `specifications` — item_code, population_code, idx_specifications_item/_pop. A
# fixture built from it asserts against a table the database does not have, and
# passes: this file did exactly that until 2026-09-09, reporting "FK: non-existent
# item_code" green over a column dropped a fortnight earlier. So the re-keyed table,
# its indexes, and the parents its real FKs point into are read from the LIVE schema
# — the only place their current shape exists. `convergence_assessment` is read live too since migration 175
# dropped its five JSON source arrays (F54); the baseline still holds them.

_con = sqlite3.connect("file:data/guidebook.db?mode=ro", uri=True)
_live = [r[0] for r in _con.execute(
    "SELECT sql FROM sqlite_master WHERE sql IS NOT NULL AND ("
    "  name = 'specifications' OR tbl_name = 'specifications'"
    # `axes` left the list 2026-09-13: the ICF lens no longer points at it. Owner ruling,
    # "keep the ICF lens, give it real ICF codes", executed by migration 081 -- which
    # re-pointed specifications.icf_code at `base_icf`. A fixture still pulling `axes`
    # would build a parent nothing references and MISS the one the FK now needs, which is
    # how this test failed the moment 081 landed (rule 4: a test fixture is a caller).
    # `evidence_sources` joined the list 2026-11-06: migration 122 gave base_parameters a
    # direction_ref_id FK into it, and with foreign_keys ON the first INSERT into a table
    # whose FK parent does not exist fails "no such table" (the same rule-4 lesson as 081).
    # `base_quantity_kinds` and `observed_terms` joined it with migration 143 (T-020), which gave
    # base_parameters FKs into both.
    "  OR name IN ('base_parameters','terms','base_taxonomy_identity','base_icf',"
    "              'access_needs','evidence_sources','base_quantity_kinds','observed_terms',"
    "              'convergence_assessment'))")]
_con.close()
if not _live:
    print("  [FAIL] live schema has no `specifications` — fixture cannot be built.",
          file=sys.stderr)
    sys.exit(1)
# sqlite_master stores statements WITHOUT a trailing semicolon; executescript needs them.
ddl = ";\n".join(_live) + ";\n"

db = sqlite3.connect(":memory:")
db.execute("PRAGMA foreign_keys=ON")
db.execute("CREATE TABLE gaps(gap_id TEXT PRIMARY KEY)")
db.execute("INSERT INTO gaps VALUES ('GAP-001')")
db.executescript(ddl)

check("live convergence_assessment holds none of the five JSON source arrays (F54, migration 175)",
      not {r[1] for r in db.execute("PRAGMA table_info(convergence_assessment)")} & {
          "clinical_sources", "co1_sources", "co2_sources", "down_weighted_sources", "discounted_sources"})
check("both tables created from live DDL",
      {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")} >=
      {"specifications", "convergence_assessment", "base_parameters"})

STAMP = "2026-09-09T00:00:00Z"
SESS = "test_evidence_cell_state_2_3"
db.execute("INSERT INTO terms(term_id,canonical_en,created_at,created_by_session,"
           "updated_at,updated_by_session) VALUES ('TERM-0001','corridor clear width',?,?,?,?)",
           (STAMP, SESS, STAMP, SESS))
db.execute("INSERT INTO base_parameters(parameter_id,term_id,created_at,created_by_session) "
           "VALUES (1,'TERM-0001',?,?)", (STAMP, SESS))
db.execute("INSERT INTO base_taxonomy_identity(identity_code,display_name) VALUES ('AUT','Autistic people')")
db.execute("INSERT INTO base_taxonomy_identity(identity_code,display_name) VALUES ('MOB','Mobility')")
# The ICF lens's parent. The old fixture seeded `axes` with axis_code='b230' -- a real ICF
# code sitting in the demand registry, which is the confusion the 2026-09-13 rulings ended.
# It now goes where it belongs.
db.execute("INSERT INTO base_icf(icf_code,component,title,title_source,created_at,"
           "created_by_session) VALUES ('b230','b','Hearing functions','test fixture',?,?)",
           (STAMP, SESS))

db.execute("INSERT INTO convergence_assessment(convergence_id,status) VALUES (1,'convergent')")
db.execute("INSERT INTO specifications(specification_id,parameter_id,identity_code,state,"
           "design_scale,convergence_id,marker) VALUES (1,1,'AUT','stated','population',1,'%s')" % M)
db.execute("INSERT INTO specifications(specification_id,parameter_id,identity_code,state,"
           "gap_register_id) VALUES (2,1,'MOB','pending','GAP-001')")
check("valid stated + pending cells inserted",
      db.execute("SELECT COUNT(*) FROM specifications").fetchone()[0] == 2)
check("D-0182 at the DB: a cell in several lenses at once is accepted",
      db.execute("INSERT INTO specifications(specification_id,parameter_id,identity_code,"
                 "icf_code,state,marker) VALUES (3,1,'AUT','b230','stated','%s')" % M) is not None)

reject("CHECK: a cell in NO lens (D-0182 floor)",
       lambda: db.execute("INSERT INTO specifications(specification_id,parameter_id,state,marker) "
                          "VALUES (10,1,'stated','%s')" % M))
reject("FK: non-existent parameter_id",
       lambda: db.execute("INSERT INTO specifications(specification_id,parameter_id,identity_code,"
                          "state,marker) VALUES (11,9999,'AUT','stated','%s')" % M))
reject("FK: non-existent identity_code",
       lambda: db.execute("INSERT INTO specifications(specification_id,parameter_id,identity_code,"
                          "state,marker) VALUES (12,1,'NOPE','stated','%s')" % M))
reject("FK: non-existent icf_code",
       lambda: db.execute("INSERT INTO specifications(specification_id,parameter_id,icf_code,"
                          "state,marker) VALUES (13,1,'zzz999','stated','%s')" % M))
reject("FK: non-existent gap_id",
       lambda: db.execute("INSERT INTO specifications(specification_id,parameter_id,identity_code,"
                          "state,gap_register_id) VALUES (14,1,'AUT','pending','GAP-99999')"))
reject("CHECK: bad state",
       lambda: db.execute("INSERT INTO specifications(specification_id,parameter_id,identity_code,"
                          "state) VALUES (15,1,'AUT','halfbaked')"))
reject("CHECK: bad design_scale",
       lambda: db.execute("INSERT INTO specifications(specification_id,parameter_id,identity_code,"
                          "state,design_scale,marker) VALUES (16,1,'AUT','stated','galactic','%s')" % M))
reject("CHECK: bad convergence status",
       lambda: db.execute("INSERT INTO convergence_assessment(convergence_id,status) VALUES (2,'bogus')"))
reject("CHECK: non-boolean has_unverified_sources",
       lambda: db.execute("INSERT INTO specifications(specification_id,parameter_id,identity_code,"
                          "state,has_unverified_sources,marker) VALUES (17,1,'AUT','stated',7,'%s')" % M))
reject("UNIQUE: duplicate (parameter_id, lens tuple)",
       lambda: db.execute("INSERT INTO specifications(specification_id,parameter_id,identity_code,"
                          "state,marker) VALUES (18,1,'AUT','stated','%s')" % M))
# The marker (migration 116): which states carry one, and the regulatory-stratum ceiling. Each
# refusal names its own CHECK, so none can pass on the lens or UNIQUE constraint instead.
_I = "INSERT INTO specifications(parameter_id,icf_code,state,regulatory_stratum_only,marker) VALUES (1,'b230',?,?,?)"
reject("CHECK: a live stated row with no marker", lambda: db.execute(_I, ("stated", 0, None)),
       expect="marker IS NOT NULL")
reject("CHECK: a live pending row with a marker", lambda: db.execute(_I, ("pending", 0, M)),
       expect="marker IS NOT NULL")
reject("CHECK: a glyph outside the vocabulary", lambda: db.execute(_I, ("stated", 0, "X")),
       expect="marker IN")
reject("CHECK: a regulatory-stratum-only row above the weakest marker",
       lambda: db.execute(_I, ("provisional", 1, M)), expect="regulatory_stratum_only = 0")
check("a regulatory-stratum-only row at the weakest marker is accepted",
      db.execute(_I, ("provisional", 1, WEAK)) is not None)
check("a RETIRED stated row needs no marker",
      db.execute("INSERT INTO specifications(parameter_id,icf_code,state,retired_at) "
                 "VALUES (1,'b230','stated','t')") is not None)
check("PRAGMA foreign_key_check clean", not db.execute("PRAGMA foreign_key_check").fetchall())
db.close()

print(f"\nEXAMINED: {n_checked} assertion(s)")
print(f"{'ALL PASS' if not fails else 'FAILURES: ' + ', '.join(fails)}  ({len(fails)} failed)")
sys.exit(1 if fails else 0)
