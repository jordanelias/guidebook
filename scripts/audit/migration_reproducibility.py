#!/usr/bin/env python3
"""
scripts/audit/migration_reproducibility.py — GAP-290 enforcement.

Rebuilds a fresh DB from the migration history alone and compares core invariants
against the committed data/guidebook.db. A divergence means someone wrote directly
to the DB and bypassed the migration system, so the committed blob no longer
reproduces from its own history.

WHY THIS IS A SCRIPT
--------------------
It used to exist twice — as an inline heredoc in .github/workflows/audit.yml and  [RETIRED-VOCAB-OK]
a second, separately-maintained heredoc in scripts/preflight.sh. Two copies of an
invariant list is one copy too many: adding a table to one does not add it to the
other, and nothing would have told you. This is now the single definition, wired
through governance/check-registry.yaml.

SCOPE (DR-2026-05-28 / D-4.3-H option 3a, ratified 2026-06-11)
--------------------------------------------------------------
The gate enforces the CORE INVARIANTS below. They cover all synthesis-bearing
content and must reproduce from migration history.

No table is exempt. The last exemption, `evidence_source_authors`, ended when the divergence the
scheduled job left in it was reverted (plan steps 1.5 to 1.5c).

Checks:
  C1  the migration history rebuilds without error
  C2  PRAGMA user_version matches
  C3  each core table's row count matches

Usage:
    python3 scripts/audit/migration_reproducibility.py
    python3 scripts/audit/migration_reproducibility.py --rebuilt-to /tmp/rebuilt.db
    python3 scripts/audit/migration_reproducibility.py --selftest

Exit codes: 0 = reproducible, 1 = divergence or rebuild failure, 2 = cannot run.

Honours GUIDEBOOK_DB_PATH (default data/guidebook.db).
"""

import argparse
import os
import shutil
import sqlite3
import subprocess
import sys
import tempfile

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(REPO_ROOT, "scripts"))
import dbcore                                                      # noqa: E402

# The invariants are DERIVED, not listed. This was six hardcoded table names --
# evidence_sources, citation_mining, source_slug_links, gaps, connections, items --
# and a handler that turned sqlite3.OperationalError into a silent `skip (no such
# table)`. Measured 2026-08-28 against the pending seven-stage rename: ALL SIX
# skipped, and the check printed `EXAMINED: 7` while examining one thing, the
# schema version. A gate that examined nothing gated nothing (CLAUDE.md §2a), and
# the moment it mattered most -- a rename -- it went blind by design.
#
# The skip existed for a real case ("a table may legitimately not exist in an
# older schema version"), but it cannot tell that case from "renamed and nobody
# swept me", which is the case this gate is FOR. Under a version mismatch,
# schema_version already reports it, so nothing is lost by making absence loud.
#
# Comparing every table costs nothing measurable (~66 COUNT(*) over a 3.6 MB DB)
# and is strictly stronger: measured the same day, a fresh rebuild reproduces the
# committed database on every table, so this cries no wolf.
SCHEMA_VERSION_INVARIANT = ("PRAGMA user_version", "schema_version")

# Columns whose divergence is bookkeeping rather than substance. Kept separate so
# --deep can say "277 rows differ, all of them only in updated_at" instead of
# reporting that as content drift and being ignored for crying wolf.
VOLATILE_COLUMNS = frozenset({
    "created_at", "updated_at", "last_updated",
    "created_by_session", "updated_by_session",
})

# data_migrations is the ledger *of* the rebuild, so comparing its application
# provenance compares the run to itself: applied_at is when this run applied each
# migration, and the runner stamps notes='rebuilt by runner'. What must match is
# which migrations exist and what their content hashed to. Handled by name rather
# than by adding "notes"/"applied_at" to VOLATILE_COLUMNS, which would blind the
# comparison to genuine drift in any other table carrying a column so named.
LEDGER_TABLE = "data_migrations"
LEDGER_COLUMNS = ("migration_id", "content_sha")


# The script `rebuild()` runs. It is an input to the rebuild exactly as the migrations are: it
# orders, applies and checks them, so a change to it can change what the replay produces.
REBUILD_SCRIPT = os.path.join(REPO_ROOT, "scripts", "migrate_db.py")


def db_path():
    return os.environ.get("GUIDEBOOK_DB_PATH", os.path.join(REPO_ROOT, "data", "guidebook.db"))


def migrations_fingerprint(rebuild_script=REBUILD_SCRIPT):
    """SHA over everything a rebuild runs: every migration file's bytes, the bytes of the script
    that replays them (`rebuild_script`), and the SQLite engine that executes the SQL.

    If this is unchanged, a rebuild is byte-for-byte the work already done. It keyed on the
    migration files alone, so a change to migrate_db.py (how it orders, applies or checks them)
    reused a rebuild made by the old script and the blocking gate compared the committed database
    against a rebuild nobody had re-made. migrate_db.py imports no project module; if that
    changes, add the file it imports here.
    """
    import hashlib
    digest = hashlib.sha256()
    with open(rebuild_script, "rb") as fh:
        digest.update(b"rebuild-script\0" + fh.read())
    digest.update(b"sqlite\0" + sqlite3.sqlite_version.encode())
    # Must be the SAME directory the rebuild replays. This fingerprinted the
    # repository's migrations unconditionally while the rebuild it guards honours
    # GUIDEBOOK_MIGRATIONS_DIR (scripts/migrate_db.py:42) — so pointing that
    # variable anywhere produced a cache key describing one input set and a
    # rebuild performed from another, and the mismatch surfaces as a spurious
    # FAIL on a BLOCKING gate. Found by the 2026-08-14 retirement planning pass
    # (remediation workplan §6, "a trap found in passing").
    migrations = os.environ.get(
        "GUIDEBOOK_MIGRATIONS_DIR", os.path.join(REPO_ROOT, "scripts", "migrations"))
    for name in sorted(os.listdir(migrations)):
        if not name.endswith(".sql"):
            continue
        digest.update(name.encode())
        with open(os.path.join(migrations, name), "rb") as fh:
            digest.update(fh.read())
    return digest.hexdigest()[:16]


def _usable_cache(path):
    """Is this cached rebuild safe to compare a BLOCKING gate against?

    Existence and non-zero size are not enough. A truncated or half-written file
    would be copied in and become the baseline the reproducibility gate measures
    the committed DB against — and a corrupt baseline produces a verdict that
    means nothing while looking exactly like one that does. Trusting a cache more
    than the thing it stands in for is how the defects this session spent its time
    on came about.

    So: open it, confirm SQLite agrees it is a database, and confirm it carries
    the core tables the comparison needs. Cheap (milliseconds) next to a ~45s
    rebuild, and a failed probe simply falls through to building fresh.
    """
    if not (os.path.exists(path) and os.path.getsize(path) > 0):
        return False
    try:
        con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
        try:
            if con.execute("PRAGMA quick_check").fetchone()[0] != "ok":
                return False
            present = {n for (n,) in con.execute(
                "SELECT name FROM sqlite_master WHERE type='table'")}
            needed = {"evidence_sources", "citation_mining", "source_slug_links",
                      "gaps", "connections", "slugs"}
            return needed <= present
        finally:
            con.close()
    except sqlite3.Error:
        return False


def rebuild(target, cache=True):
    """C1 — rebuild from migration history alone.

    COST. A rebuild is ~33s and dominates the board: this check and its --deep
    sibling are 66s of the full run's 110s, and they were doing the SAME rebuild
    twice because they are two registry entries sharing one input. The registry
    note conceded that and shipped it anyway.

    A rebuild's inputs are the migration files, the script that replays them and the SQLite
    engine, so it is cached on the fingerprint of all three (`migrations_fingerprint`). Both
    checks run in one CI job (the `data` battery), so the second invocation reuses the first's
    artifact and the pair costs one rebuild rather than two. A change to any of the three changes
    the fingerprint and forces a fresh build, so the cache cannot mask the thing the check exists
    to detect.
    """
    if cache:
        cached = os.path.join(tempfile.gettempdir(),
                              f"guidebook-repro-{migrations_fingerprint()}.db")
        if _usable_cache(cached):
            try:
                shutil.copyfile(cached, target)
                return True, f"reused cached rebuild ({os.path.basename(cached)})"
            except OSError:
                pass  # fall through to a real rebuild

    proc = subprocess.run(
        [sys.executable, REBUILD_SCRIPT, "--rebuild", target],
        cwd=REPO_ROOT, capture_output=True, text=True,
    )
    ok = proc.returncode == 0
    if ok and cache:
        try:
            shutil.copyfile(target, cached)
        except OSError:
            pass  # caching is an optimisation; never fail the check for it
    return ok, (proc.stdout + proc.stderr).strip()


def compare(committed_path, rebuilt_path):
    """C2/C3 — compare schema version and EVERY table's row count.

    Returns (rows, mismatches). A table present in one database and absent from
    the other is a MISMATCH, never a skip: that asymmetry is exactly what a
    rename with an unswept caller looks like.
    """
    committed = sqlite3.connect(f"file:{committed_path}?mode=ro", uri=True)
    rebuilt = sqlite3.connect(f"file:{rebuilt_path}?mode=ro", uri=True)
    rows, mismatches = [], []

    sql, label = SCHEMA_VERSION_INVARIANT
    c = committed.execute(sql).fetchone()[0]
    r = rebuilt.execute(sql).fetchone()[0]
    rows.append((label, c, r, "OK" if c == r else "MISMATCH"))
    if c != r:
        mismatches.append((label, c, r))

    ct, rt = user_tables(committed), user_tables(rebuilt)
    for name in sorted(ct | rt):
        label = f"{name} count"
        if name not in ct or name not in rt:
            where = "rebuilt only" if name not in ct else "committed only"
            rows.append((label, None, None, f"MISMATCH (present in {where})"))
            mismatches.append((label, "absent" if name not in ct else "present",
                               "present" if name not in ct else "absent"))
            continue
        c = committed.execute('SELECT COUNT(*) FROM "%s"' % name).fetchone()[0]
        r = rebuilt.execute('SELECT COUNT(*) FROM "%s"' % name).fetchone()[0]
        rows.append((label, c, r, "OK" if c == r else "MISMATCH"))
        if c != r:
            mismatches.append((label, c, r))

    committed.close()
    rebuilt.close()
    return rows, mismatches


def q(identifier):
    """Quote an identifier. Table names reach PRAGMA and ORDER BY from sqlite_master,
    so an unquoted interpolation turns an odd-but-legal name into an OperationalError
    — a crash where a verdict belongs."""
    return '"' + str(identifier).replace('"', '""') + '"'


def user_tables(conn):
    return {n for (n,) in conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")}


def schema_objects(conn):
    """Tables, views, triggers and indexes, by name -> DDL.

    A table's stored DDL is compared as well as its columns: the column list is blind to a
    CHECK, a DEFAULT or a comment edited in an applied migration, and the committed database
    keeps the text it was built from.

    Rows are not the whole database. `v_best_practice` (migrations 027/029, redefined by
    116 and 117) carries the state and retirement guard in its WHERE clause, so editing that view
    in the committed DB changes what the project treats as a best-practice claim
    while leaving every row identical. A row-only comparison calls that PASS.
    """
    return {(t, n): sql for t, n, sql in conn.execute(
        "SELECT type, name, sql FROM sqlite_master "
        "WHERE type IN ('table','view','trigger','index') AND sql IS NOT NULL "
        "AND name NOT LIKE 'sqlite_%'")}


def deep_compare(committed_path, rebuilt_path):
    """Every table, every row — not just seven scalars.

    WHY THIS EXISTS. The core invariants are `PRAGMA user_version` plus COUNT(*)
    on six tables. An UPDATE changes no count, so the entire class of "someone
    edited values in the committed DB" is invisible to them, and so is any change
    to the 56 tables not on the list. CLAUDE.md rule 4 nonetheless says CI "fails
    on any divergence", which was never what the comparator did.

    Returns (report_rows, substantive, volatile_only), where each report row is
    (table, verdict, detail).
    """
    committed = sqlite3.connect(f"file:{committed_path}?mode=ro", uri=True)
    rebuilt = sqlite3.connect(f"file:{rebuilt_path}?mode=ro", uri=True)
    rows, substantive, volatile_only = [], [], []

    tc, tr = user_tables(committed), user_tables(rebuilt)
    for missing in sorted(tc - tr):
        rows.append((missing, "MISSING-IN-REBUILD", "table absent from migration history"))
        substantive.append(missing)
    for extra in sorted(tr - tc):
        rows.append((extra, "EXTRA-IN-REBUILD", "migration history builds a table the DB lacks"))
        substantive.append(extra)

    for table in sorted(tc & tr):
        cols = [r[1] for r in committed.execute(f"PRAGMA table_info({q(table)})")]
        rcols = [r[1] for r in rebuilt.execute(f"PRAGMA table_info({q(table)})")]
        if cols != rcols:
            rows.append((table, "SCHEMA-DIFF", f"columns differ: {set(cols) ^ set(rcols)}"))
            substantive.append(table)
            continue
        if table == LEDGER_TABLE:
            cols = [c for c in cols if c in LEDGER_COLUMNS]
        select = ", ".join(q(c) for c in cols)
        # Sort by the SUBSTANTIVE columns first, then the volatile ones. Sorting by
        # every column in declaration order pairs rows by whatever comes first, so
        # a table whose volatile column is declared early re-sorts when a timestamp
        # changes, zip() pairs row 1 against row 2, and the resulting diff smears
        # across unrelated columns — reporting a pure updated_at change as CONTENT.
        # Ordering on identity first makes a volatile-only edit leave the pairing
        # untouched. Where the substantive columns tie, any pairing is equivalent:
        # the rows agree on everything non-volatile, so the verdict is volatile
        # either way.
        ordered = ([c for c in cols if c not in VOLATILE_COLUMNS]
                   + [c for c in cols if c in VOLATILE_COLUMNS])
        order = ", ".join(q(c) for c in ordered)
        # Explicit column list, not SELECT * — the ledger case narrows `cols`, and
        # * would return the excluded columns anyway and compare them.
        sql = f'SELECT {select} FROM {q(table)} ORDER BY {order}'
        cr = committed.execute(sql).fetchall()
        rr = rebuilt.execute(sql).fetchall()
        if len(cr) != len(rr):
            rows.append((table, "COUNT", f"committed={len(cr)} rebuilt={len(rr)}"))
            substantive.append(table)
            continue
        differing_cols, n_rows = {}, 0
        for a, b in zip(cr, rr):
            if a == b:
                continue
            n_rows += 1
            for i, name in enumerate(cols):
                if a[i] != b[i]:
                    differing_cols[name] = differing_cols.get(name, 0) + 1
        if not differing_cols:
            rows.append((table, "OK", ""))
            continue
        real = {c: n for c, n in differing_cols.items() if c not in VOLATILE_COLUMNS}
        summary = ", ".join(f"{c}({n})" for c, n in
                            sorted(differing_cols.items(), key=lambda x: -x[1])[:5])
        if real:
            rows.append((table, "CONTENT", f"{n_rows} rows; {summary}"))
            substantive.append(table)
        else:
            rows.append((table, "TIMESTAMPS", f"{n_rows} rows; {summary}"))
            volatile_only.append(table)

    # Tables/views/triggers/indexes: DDL, not rows. See schema_objects().
    oc, orb = schema_objects(committed), schema_objects(rebuilt)
    for key in sorted(set(oc) - set(orb)):
        rows.append((f"{key[0]} {key[1]}", "MISSING-IN-REBUILD", "not built by the migrations"))
        substantive.append(f"{key[0]} {key[1]}")
    for key in sorted(set(orb) - set(oc)):
        rows.append((f"{key[0]} {key[1]}", "EXTRA-IN-REBUILD", "migrations build it; the DB lacks it"))
        substantive.append(f"{key[0]} {key[1]}")
    for key in sorted(set(oc) & set(orb)):
        if " ".join(oc[key].split()) != " ".join(orb[key].split()):
            rows.append((f"{key[0]} {key[1]}", "DDL", "definition differs from the migrations'"))
            substantive.append(f"{key[0]} {key[1]}")

    committed.close()
    rebuilt.close()
    return rows, substantive, volatile_only


def storage_problems(raw_tracked, raw, packed):
    """What is wrong with how the canonical database is held. `raw` is None when it is not unpacked."""
    problems = []
    if raw_tracked:
        problems.append("data/guidebook.db is in git's index; only data/guidebook.db.gz may be "
                        "(git rm --cached data/guidebook.db)")
    if raw is not None and raw != packed:
        problems.append("data/guidebook.db differs from what data/guidebook.db.gz holds; "
                        "python3 scripts/migrate_db.py packs it")
    return problems


def audit(rebuilt_to=None, deep=False):
    committed_path = db_path()
    held = None
    if dbcore.is_canonical(committed_path):
        # What git holds is the packed file, so that is what is compared with the rebuild.
        if not dbcore.packed_path().exists():
            print("ERROR: data/guidebook.db.gz not found")
            return 2
        packed = dbcore.packed_bytes()
        raw = dbcore.CANONICAL_DB.read_bytes() if dbcore.CANONICAL_DB.exists() else None
        problems = storage_problems(dbcore.is_tracked("data/guidebook.db"), raw, packed)
        if problems:
            for problem in problems:
                print(f"ERROR: {problem}")
            print("VERDICT: FAIL")
            return 1
        held = tempfile.NamedTemporaryFile(suffix=".db", prefix="packed_")
        held.write(packed)
        held.flush()
        committed_path = held.name
    if not os.path.exists(committed_path):
        print(f"ERROR: committed DB not found at {committed_path}")
        return 2

    print("=" * 70)
    print("Migration reproducibility (GAP-290)")
    print("=" * 70)
    print(f"  committed: {committed_path}")

    tmp = rebuilt_to
    cleanup = False
    if tmp is None:
        handle, tmp = tempfile.mkstemp(suffix=".db", prefix="reproducibility_")
        os.close(handle)
        os.unlink(tmp)          # migrate_db.py wants to create it itself
        cleanup = True
    print(f"  rebuilt:   {tmp}")
    print()

    ok, log = rebuild(tmp)
    if not ok:
        print("  C1 rebuild from migration history: FAIL")
        for line in log.splitlines()[-15:]:
            print(f"      {line}")
        return 1
    # Say when the rebuild was reused. A cache that is invisible is a cache nobody
    # can distrust, and "this check ran in 0.1s" should never be a silent fact.
    if "reused cached rebuild" in log:
        print(f"  C1 rebuild from migration history: OK ({log})")
        print("     cache key is the SHA of every migration file, so any migration "
              "change forces a fresh build")
    else:
        print("  C1 rebuild from migration history: OK (built fresh)")
    print()

    rows, mismatches = compare(committed_path, tmp)
    for label, c, r, status in rows:
        if c is None:
            print(f"  {label:30} {status}")
        else:
            print(f"  {label:30} committed={c:>8}  rebuilt={r:>8}  {status}")
    print(f"  EXAMINED: {len(rows)}")

    deep_substantive = deep_volatile = None
    if deep:
        print()
        print("  --- deep comparison: every table, every row ---")
        deep_rows, deep_substantive, deep_volatile = deep_compare(committed_path, tmp)
        for table, verdict, detail in deep_rows:
            if verdict == "OK":
                continue
            print(f"  {table:32} {verdict:20} {detail}")
        n_ok = sum(1 for _, v, _ in deep_rows if v == "OK")
        print(f"  ({n_ok} tables identical, not listed)")
        print(f"  EXAMINED: {len(deep_rows)}")

    if cleanup:
        try:
            os.unlink(tmp)
        except OSError:
            pass

    print()
    print("=" * 70)
    if mismatches:
        print(f"  ERROR: {len(mismatches)} invariant(s) diverge between the committed DB")
        print("  and what the migration history produces. Someone wrote to the database")
        print("  without emitting a data migration, or a migration is not packed yet.")
        print("  Per GAP-290, all DB writes go through scripts/emit_data_migration.py.")
        print("VERDICT: FAIL")
        return 1
    if deep and deep_substantive:
        print(f"  ERROR: {len(deep_substantive)} table(s) diverge in content that the")
        print("  seven core invariants cannot see, because an UPDATE changes no COUNT:")
        print(f"    {', '.join(sorted(deep_substantive))}")
        if deep_volatile:
            print(f"  ({len(deep_volatile)} more differ only in timestamp/session columns:")
            print(f"    {', '.join(sorted(deep_volatile))})")
        print("  Those writes owe a data migration; this check reports the divergence")
        print("  rather than choosing.")
        print("VERDICT: FAIL (deep)")
        return 1
    if deep and deep_volatile:
        print(f"  NOTE: {len(deep_volatile)} table(s) differ only in timestamp/session")
        print(f"  columns: {', '.join(sorted(deep_volatile))}")
    print("  PASS: the committed DB matches what the migration history produces.")
    print("VERDICT: PASS")
    return 0


def selftest():
    """Prove the comparator actually fires. Builds two DBs that differ by one row
    and asserts a mismatch is reported — the repo's "a gate nobody has watched
    fire is not a gate" norm."""
    print("=" * 70)
    print("migration_reproducibility --selftest")
    print("=" * 70)
    failures = []
    ran = 0

    def check(label, condition, detail=""):
        nonlocal ran
        ran += 1
        if condition:
            print(f"  [PASS] {label}")
        else:
            print(f"  [FAIL] {label}{': ' + detail if detail else ''}")
            failures.append(label)

    with tempfile.TemporaryDirectory() as tmpdir:
        a = os.path.join(tmpdir, "a.db")
        b = os.path.join(tmpdir, "b.db")
        for path, extra in ((a, 0), (b, 1)):
            con = sqlite3.connect(path)
            con.execute("PRAGMA user_version = 42")
            for table in ("evidence_sources", "citation_mining", "source_slug_links",
                          "gaps", "connections", "slugs"):
                con.execute(f"CREATE TABLE {table} (id INTEGER PRIMARY KEY)")
                con.execute(f"INSERT INTO {table} (id) VALUES (1)")
            for i in range(extra):
                con.execute("INSERT INTO slugs (id) VALUES (?)", (100 + i,))
            con.commit()
            con.close()

        _, same = compare(a, a)
        check("identical DBs report no mismatch", not same, str(same))

        check("a packed database with no tracked or differing raw file is accepted",
              not storage_problems(False, b"x", b"x") and not storage_problems(False, None, b"x"))
        check("a raw database in git's index IS reported", bool(storage_problems(True, None, b"x")))
        check("a raw database that differs from the packed file IS reported",
              bool(storage_problems(False, b"y", b"x")))

        _, differ = compare(a, b)
        check("a one-row divergence in `slugs` IS reported",
              any(label == "slugs count" for label, _, _ in differ), str(differ))

        # A database with no tables must not crash the comparator.
        c = os.path.join(tmpdir, "c.db")
        con = sqlite3.connect(c)
        con.execute("PRAGMA user_version = 42")
        con.commit()
        con.close()
        _, empty = compare(c, c)
        check("a database with no tables compares clean, not fatally", not empty, str(empty))
        # a table present in one database and absent from the other is a MISMATCH, never a skip
        rows, asym = compare(c, a)
        check("a table present in one database and absent from the other is a mismatch",
              bool(asym) and any(str(r[3]).startswith("MISMATCH (present in") for r in rows), str(rows))

        # --- deep comparison -------------------------------------------------
        # The point of --deep is the case the core invariants are blind to: an
        # UPDATE, which changes values while leaving every COUNT identical. These
        # two assertions are a matched pair — the second is only meaningful
        # because the first shows the core comparator says PASS on the same DBs.
        d = os.path.join(tmpdir, "d.db")
        e = os.path.join(tmpdir, "e.db")
        for path, title, stamp in ((d, "original", "2026-01-01"), (e, "TAMPERED", "2026-01-01")):
            con = sqlite3.connect(path)
            con.execute("PRAGMA user_version = 42")
            for table in ("evidence_sources", "citation_mining", "source_slug_links",
                          "gaps", "connections", "slugs"):
                con.execute(f"CREATE TABLE {table} (id INTEGER PRIMARY KEY)")
                con.execute(f"INSERT INTO {table} (id) VALUES (1)")
            con.execute("CREATE TABLE t (id INTEGER PRIMARY KEY, title TEXT, updated_at TEXT)")
            con.execute("INSERT INTO t VALUES (1, ?, ?)", (title, stamp))
            con.commit()
            con.close()

        _, core_mismatches = compare(d, e)
        check("core invariants are BLIND to a value-only edit (the gap --deep closes)",
              not core_mismatches, str(core_mismatches))

        _, substantive, _ = deep_compare(d, e)
        check("--deep reports the value-only edit the counts missed",
              "t" in substantive, str(substantive))

        # A timestamp-only difference must be separated from real content, or the
        # check cries wolf on every rebuild and stops being read.
        f = os.path.join(tmpdir, "f.db")
        con = sqlite3.connect(f)
        con.execute("PRAGMA user_version = 42")
        for table in ("evidence_sources", "citation_mining", "source_slug_links",
                      "gaps", "connections", "slugs"):
            con.execute(f"CREATE TABLE {table} (id INTEGER PRIMARY KEY)")
            con.execute(f"INSERT INTO {table} (id) VALUES (1)")
        con.execute("CREATE TABLE t (id INTEGER PRIMARY KEY, title TEXT, updated_at TEXT)")
        con.execute("INSERT INTO t VALUES (1, 'original', '2026-09-09')")
        con.commit()
        con.close()

        _, subst2, volatile2 = deep_compare(d, f)
        check("a timestamp-only difference is classed volatile, not content",
              "t" in volatile2 and "t" not in subst2, f"subst={subst2} volatile={volatile2}")

        # Regression: a table whose VOLATILE column is declared FIRST. Sorting by
        # every column in declaration order re-sorted the rows when the timestamp
        # changed, mis-paired them, and smeared the diff across `name` — reporting
        # a pure timestamp change as CONTENT. Found by adversarial review of this
        # very function, after the three cases above all passed.
        def volatile_first(path, ts):
            con = sqlite3.connect(path)
            con.execute("PRAGMA user_version = 42")
            for table in ("evidence_sources", "citation_mining", "source_slug_links",
                          "gaps", "connections", "slugs"):
                con.execute(f"CREATE TABLE {table} (id INTEGER PRIMARY KEY)")
                con.execute(f"INSERT INTO {table} (id) VALUES (1)")
            con.execute("CREATE TABLE vf (updated_at TEXT, name TEXT)")
            con.execute("INSERT INTO vf VALUES ('2026-06-01', 'alpha')")
            con.execute("INSERT INTO vf VALUES (?, 'beta')", (ts,))
            con.commit()
            con.close()

        g, h = os.path.join(tmpdir, "g.db"), os.path.join(tmpdir, "h.db")
        volatile_first(g, "2026-01-01")
        volatile_first(h, "2026-12-31")
        _, subst3, volatile3 = deep_compare(g, h)
        check("volatile-first column order does not mis-pair rows into false CONTENT",
              "vf" in volatile3 and "vf" not in subst3, f"subst={subst3} volatile={volatile3}")

        # A view whose WHERE guard is edited changes what the DB means while every
        # row stays identical. v_best_practice is exactly such a guard.
        i_, j_ = os.path.join(tmpdir, "i.db"), os.path.join(tmpdir, "j.db")
        for path, where in ((i_, "WHERE id > 0"), (j_, "")):
            con = sqlite3.connect(path)
            con.execute("PRAGMA user_version = 42")
            for table in ("evidence_sources", "citation_mining", "source_slug_links",
                          "gaps", "connections", "slugs"):
                con.execute(f"CREATE TABLE {table} (id INTEGER PRIMARY KEY)")
                con.execute(f"INSERT INTO {table} (id) VALUES (1)")
            con.execute(f"CREATE VIEW v_guard AS SELECT * FROM slugs {where}")
            con.commit()
            con.close()
        _, subst4, _ = deep_compare(i_, j_)
        check("an edited view definition is caught though every row is identical",
              any(s.startswith("view ") for s in subst4), str(subst4))

        # Odd-but-legal table names must yield a verdict, not an OperationalError.
        k_ = os.path.join(tmpdir, "k.db")
        con = sqlite3.connect(k_)
        con.execute("PRAGMA user_version = 42")
        for table in ("evidence_sources", "citation_mining", "source_slug_links",
                      "gaps", "connections", "slugs"):
            con.execute(f"CREATE TABLE {table} (id INTEGER PRIMARY KEY)")
            con.execute(f"INSERT INTO {table} (id) VALUES (1)")
        con.execute('CREATE TABLE "odd name" (id INTEGER PRIMARY KEY)')
        con.commit()
        con.close()
        try:
            deep_compare(k_, k_)
            check("a table name needing quoting does not crash the comparator", True)
        except sqlite3.OperationalError as exc:
            check("a table name needing quoting does not crash the comparator", False, str(exc))

        # T075-04 — the rebuild cache keys on everything the rebuild runs. Two copies of the
        # replay script one byte apart must key differently, or a change to migrate_db.py reuses
        # a rebuild made by the old one; and a different SQLite engine must key differently too.
        r1, r2 = os.path.join(tmpdir, "r1.py"), os.path.join(tmpdir, "r2.py")
        for path, body in ((r1, b"# replay\n"), (r2, b"# replaz\n")):
            with open(path, "wb") as fh:
                fh.write(body)
        check("T075-04 the fingerprint is stable for the same replay script",
              migrations_fingerprint(r1) == migrations_fingerprint(r1))
        check("T075-04 the fingerprint changes when the replay script changes by one byte",
              migrations_fingerprint(r1) != migrations_fingerprint(r2))
        real_engine = sqlite3.sqlite_version
        try:
            sqlite3.sqlite_version = real_engine + ".x"
            engine_moved = migrations_fingerprint(r1)
        finally:
            sqlite3.sqlite_version = real_engine
        check("T075-04 the fingerprint changes when the SQLite engine does",
              engine_moved != migrations_fingerprint(r1))
        # ...and the script it keys on is the one rebuild() really runs (seen through subprocess.run).
        launched, real_run = [], subprocess.run

        class _Done:
            returncode, stdout, stderr = 0, "", ""

        subprocess.run = lambda cmd, **kw: launched.append(cmd) or _Done()
        try:
            rebuild(os.path.join(tmpdir, "never-built.db"), cache=False)
        finally:
            subprocess.run = real_run
        check("T075-04 rebuild() runs the script the fingerprint reads",
              bool(launched) and launched[0][1] == REBUILD_SCRIPT, str(launched))

        # T075-05 — --deep compares a table's stored DDL, not just its columns and rows. A comment
        # edited in an applied migration changes neither, and passed.
        def ddl_db(path, comment):
            con = sqlite3.connect(path)
            con.execute("PRAGMA user_version = 42")
            for table in ("evidence_sources", "citation_mining", "source_slug_links",
                          "gaps", "connections", "slugs"):
                con.execute(f"CREATE TABLE {table} (id INTEGER PRIMARY KEY)")
                con.execute(f"INSERT INTO {table} (id) VALUES (1)")
            con.execute(f"CREATE TABLE t (id INTEGER PRIMARY KEY, v TEXT CHECK (v <> '') {comment})")
            con.execute("INSERT INTO t VALUES (1, 'x')")
            con.commit()
            con.close()

        d1, d2, d3 = (os.path.join(tmpdir, n) for n in ("ddl1.db", "ddl2.db", "ddl3.db"))
        ddl_db(d1, "-- as applied\n")
        ddl_db(d2, "-- as edited later\n")
        ddl_db(d3, "-- as applied\n")
        _, subst_same, _ = deep_compare(d1, d3)
        _, subst_comment, _ = deep_compare(d1, d2)
        check("T075-05 identical table DDL compares clean", not subst_same, str(subst_same))
        check("T075-05 a comment edited in a table's DDL is reported though rows and columns match",
              "table t" in subst_comment, str(subst_comment))

    print("=" * 70)
    print(f"EXAMINED: {ran} selftest case(s)")
    if failures:
        print(f"SELFTEST: FAIL — {', '.join(failures)}")
        return 1
    print("SELFTEST: PASS — the comparator fires on divergence.")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rebuilt-to", metavar="PATH",
                    help="keep the rebuilt DB at PATH instead of a temp file")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--deep", action="store_true",
                    help="compare every table and every row, not just the 7 core "
                         "invariants (which are counts, and so cannot see an UPDATE)")
    args = ap.parse_args()
    return selftest() if args.selftest else audit(args.rebuilt_to, deep=args.deep)


if __name__ == "__main__":
    dbcore.unpack_db()
    sys.exit(main())
