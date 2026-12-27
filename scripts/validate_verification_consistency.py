#!/usr/bin/env python3
"""validate_verification_consistency.py — the has_unverified_sources truthfulness gate.

Mechanizes a lesson from the 2026-07-24 Phase-B session: a determination cell can
claim its sources are content-verified (has_unverified_sources=0) while the cited
sources still sit at verification_status='UNVERIFIED' in evidence_sources (D-0157; was
UNVERIFIED-1 before the standing split) — a
narrative/DB-state mismatch that no existing validator caught. (validate_evidence_state
only forces `pending` on a CLOSED unverified sole basis; it never
cross-checks the has_unverified_sources flag against the sources it names.)

Invariant, for every live `stated`/`provisional` cell: has_unverified_sources says whether the answer rests on a source
that is not VERIFIED. What it rests on has one home, `dbcore.unverified_behind`, which the engine reads too: the
governing sources, the sources the convergence record counts as evidence, the direction's source and the work a
governing figure is rooted in (GAP-1144: this read the governing sources alone, so a proxy resting on an unverified
direction finding had to say it rested on none). A floor claim (every governing source regulatory) may also carry the
flag for an unverified source it examined and did not rest on (ledger, "Correction 2026-10-22", item 6); which
examined sources are in the cell's lens is the engine's question, and `derivation_handshake_integrity` asks it.

Also flags governing_refs that do not resolve to an evidence_sources row (dangling).

Read-only. Exit 0 = consistent, 1 = violations. GUIDEBOOK_DB_PATH honored.
Standalone stdlib (no pydantic). Registered in governance/check-registry.yaml,
which is the only thing that wires a check — both CI and scripts/preflight.sh
call scripts/run_checks.py against it. Promotion to `blocking` is a one-word
change to this check's `level:` in that registry, once the owner approves.
(This line previously named a workflow battery that was folded into ci.yml on
2026-08-01, i.e. it described a promotion path that no longer existed.)
"""
import os
import sqlite3
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dbcore  # noqa: E402

DB = os.environ.get("GUIDEBOOK_DB_PATH", "data/guidebook.db")


def _floor_claim_examined_one(c, specification_id, governing) -> bool:
    """Is the cell a floor claim (every governing source regulatory) that examined a source not VERIFIED?"""
    tiers = dict(c.execute("SELECT ref_id, tier FROM evidence_sources").fetchall())
    if not governing or any((tiers.get(r) or 0) < dbcore.REGULATORY_FROM_TIER for r in governing):
        return False
    return c.execute(
        "SELECT 1 FROM specification_extraction_links l "
        "JOIN source_value_extractions x ON x.extraction_id = l.extraction_id "
        "JOIN evidence_sources e ON e.ref_id = x.ref_id "
        "WHERE l.specification_id = ? AND COALESCE(e.verification_status, '') <> 'VERIFIED'",
        (specification_id,)).fetchone() is not None


def _check(con) -> list:
    """Core invariant over an open connection. Returns list of violation strings."""
    c = con.cursor()
    status = {
        r[0]: r[1]
        for r in c.execute("SELECT ref_id, verification_status FROM evidence_sources")
    }
    rows = c.execute(
        # Re-keyed by migration 071: the cell is parameter x lens. COALESCE over the
        # three lens columns yields the one the row is stated in; the table's CHECK
        # (D-0182) guarantees at least one is non-NULL.
        "SELECT specification_id,parameter_id,"
        "COALESCE(identity_code,icf_code,needs_code),state,"
        "has_unverified_sources, retired_at, convergence_id, value_min IS NOT NULL OR value_max IS NOT NULL "
        "FROM specifications "
        "WHERE state IN ('stated','provisional')"
    ).fetchall()
    errors = []
    for specification_id, parameter_id, lens, state, hus, retired_at, convergence_id, shows_value in rows:
        if retired_at:
            # A retired determination is history. It is read and counted (T-004: EXAMINED is the rows this check
            # reads), but its flag is not held to the sources' standing today: a source downgraded after the row
            # was retired (no logged retrieval, db.py amend-source) must not redden a blocking check forever.
            continue
        tag = f"specification {specification_id} (param {parameter_id}×{lens}, {state})"
        # THE JUNCTION, not the JSON copy. `governing_refs` is frozen history since the
        # writer retired it, so a row written after that carries NULL and this dangling-ref
        # check would silently examine nothing -- a gate passing over a subject it cannot
        # see, which is CLAUDE.md 5(a). The junction also has a real FK into
        # evidence_sources, so "dangling" is now structurally impossible for new rows and
        # this check becomes a guard on the frozen ones and on direct SQL.
        refs = dbcore.governing_refs(c, specification_id)
        for r in [r for r in refs if r not in status]:
            errors.append(f"{tag}: governing_ref {r} not in evidence_sources (dangling)")
        cited = [r[0] for r in c.execute(
            f"SELECT ref_id FROM convergence_sources WHERE convergence_id = ? "
            f"AND role IN ({','.join('?' * len(dbcore.EVIDENCE_AXIS_ROLES))})",
            (convergence_id, *dbcore.EVIDENCE_AXIS_ROLES)).fetchall()]
        figures = [r[0] for r in c.execute(
            "SELECT extraction_id FROM specification_extraction_links WHERE specification_id = ? AND role = 'governing'",
            (specification_id,)).fetchall()]
        bad = sorted(dbcore.unverified_behind(c, parameter_id, refs, cited, figures, shows_value))
        flag = bool(hus)
        if bad and not flag:
            errors.append(
                f"{tag}: has_unverified_sources=0 but rests on UNVERIFIED source(s) "
                f"{bad} — advance the source(s) or set the flag (Phase-B truthfulness)"
            )
        if flag and not bad and not _floor_claim_examined_one(c, specification_id, refs):
            errors.append(
                f"{tag}: has_unverified_sources=1 but no source the answer rests on is UNVERIFIED "
                f"— clear the flag (stale)"
            )
    return errors, len(rows)


def selftest() -> int:
    """Mutation harness (integrity-protocol_SKILL Mode 1 rule 3): prove the checker FIRES on
    tampered input, not merely that it passes on clean input."""
    con = sqlite3.connect(":memory:")
    con.executescript(
        "CREATE TABLE evidence_sources(ref_id TEXT, verification_status TEXT, tier INT);"
        "CREATE TABLE specifications(specification_id INT, parameter_id INT,"
        " identity_code TEXT, icf_code TEXT, needs_code TEXT,"
        " state TEXT, has_unverified_sources INT, retired_at TEXT,"
        " convergence_id INT, value_min REAL, value_max REAL);"
        # THE JUNCTION, because that is what the checker reads since the 2026-09-21
        # retirement of `specifications.governing_refs`. A fixture is a caller (rule 4),
        # and one still building the retired column would have exercised nothing.
        "CREATE TABLE specification_source_links(specification_id INT, ref_id TEXT,"
        " role TEXT DEFAULT 'governing');"
        "CREATE TABLE convergence_sources(convergence_id INT, ref_id TEXT, role TEXT);"
        "CREATE TABLE specification_extraction_links(specification_id INT, extraction_id INT, role TEXT);"
        "CREATE TABLE source_value_extractions(extraction_id INT, ref_id TEXT, root_ref_id TEXT);"
        "CREATE TABLE base_parameters(parameter_id INT, direction_ref_id TEXT);"
        "INSERT INTO evidence_sources VALUES('R1','VERIFIED',2),('R2','UNVERIFIED',6),('R3',NULL,2),"
        "('R4','VERIFIED',6);"
        "INSERT INTO source_value_extractions VALUES(1,'R2',NULL),(2,'R1','R2');"
        "INSERT INTO base_parameters VALUES(12,'R2');"
    )
    cases = [
        # (flag, governing, what else stands on the row, expect_violation, why)
        (0, ["R1"], {}, False, "clean: verified ref, flag 0"),
        (0, ["R2"], {}, True, "lies: cites UNVERIFIED with flag 0"),
        (1, ["R1"], {}, True, "stale: flag 1 but no unverified ref"),
        (1, ["R2"], {}, False, "honest: unverified ref, flag 1"),
        (0, ["R9"], {}, True, "dangling: R9 not in sources"),
        (0, ["R2"], {"retired": "2026-11-20"}, False, "retired: a retired row states nothing"),
        (0, ["R3"], {}, True, "lies: a source with no recorded verification, flag 0"),
        (1, ["R1"], {"set_aside": 1}, True, "GAP-1144: flag 1 for a source gathered and set aside, not rested on"),
        (0, ["R1"], {"set_aside": 1}, False, "GAP-1144: flag 0 beside an unverified source that was set aside"),
        (0, ["R4"], {"cited": "clinical"}, True, "lies: a proxy whose direction finding is unverified, flag 0"),
        (1, ["R4"], {"cited": "clinical"}, False, "honest: a proxy whose direction finding is unverified"),
        (1, ["R1"], {"cited": "discounted"}, True, "stale: a discounted source is not evidence for the answer"),
        (0, ["R1"], {"direction": True}, True, "lies: the direction was read from an unverified source"),
        (0, ["R1"], {"root": 2}, True, "lies: the governing figure is taken from an unverified work"),
        (1, ["R4"], {"set_aside": 1}, False, "floor claim: an examined unverified source may be flagged"),
        (0, ["R4"], {"set_aside": 1}, False, "floor claim: flag 0 is left to the engine's replay"),
    ]
    ok = True
    for n, (flag, refs, extra, expect, why) in enumerate(cases, 1):
        for table in ("specifications", "specification_source_links", "convergence_sources",
                      "specification_extraction_links"):
            con.execute(f"DELETE FROM {table}")
        con.execute("INSERT INTO specifications VALUES(?,?,'X',NULL,NULL,'provisional',?,?,1,?,NULL)",
                    (n, 12 if extra.get("direction") else n + 100, flag, extra.get("retired"),
                     900.0 if extra.get("direction") else None))
        con.executemany("INSERT INTO specification_source_links VALUES(?,?,'governing')", [(n, r) for r in refs])
        if extra.get("cited"):
            con.execute("INSERT INTO convergence_sources VALUES(1,'R2',?)", (extra["cited"],))
        if extra.get("set_aside"):
            con.execute("INSERT INTO specification_extraction_links VALUES(?,?,'excluded')", (n, extra["set_aside"]))
        if extra.get("root"):
            con.execute("INSERT INTO specification_extraction_links VALUES(?,?,'governing')", (n, extra["root"]))
        errs, _ = _check(con)
        got = len(errs) > 0
        status = "OK" if got == expect else "**MISSED**"
        if got != expect:
            ok = False
        print(f"  [{status}] specification {n}: {why} -> violation={got} (expected {expect})")
    print(f"EXAMINED: {len(cases)} selftest case(s)")
    print("selftest:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


def _determinations_read(con) -> str:
    """`determinations read: <live> live, <retired> retired` over the rows this check reads: the stated and provisional
    ones (T-004). Its own SQL, not a library's: a gate computes what it reports for itself."""
    live, retired = con.execute("SELECT COALESCE(SUM(retired_at IS NULL), 0), COALESCE(SUM(retired_at IS NOT NULL), 0) "
                                "FROM specifications WHERE state IN ('stated','provisional')").fetchone()
    return f"determinations read: {live} live, {retired} retired"


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    con = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    errors, n = _check(con)
    if errors:
        print(f"FAIL verification-consistency ({DB}):")
        for e in errors:
            print(f"  {e}")
        print(f"\nFAIL: {n} specifications checked, {len(errors)} violations")
        print(_determinations_read(con))
        print(f"EXAMINED: {n}")
        return 1
    print(f"OK verification-consistency: {n} stated/provisional specification(s) consistent ({DB})")
    print(_determinations_read(con))
    print(f"EXAMINED: {n}")
    return 0


if __name__ == "__main__":
    dbcore.unpack_db()
    sys.exit(main())
