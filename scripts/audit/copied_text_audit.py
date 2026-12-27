#!/usr/bin/env python3
"""Refuse a database change that copies text it could point to (owner 2026-12-27: prune, "design a compliance tool
for this"; OD-203, stop new copying, the old copies stay).

One question for each text cell the change wrote: does this text already stand in its column, or in the row it points
to? A column is RED when what the change copies into it outweighs what is new there and reaches ALLOWED bytes. A
column the base already fails that way is a DEBT: listed, never red, however much more it takes.

It sees only exact copies of a whole cell, or of 20 characters or more of the row pointed to. A copy with a word or a
number changed, a sentence added to different cells, a quotation from a row not pointed to, copied numbers and link
rows, and the who-and-when stamps all pass."""
import argparse
import gzip
import re
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "scripts"))
import dbcore                                                      # noqa: E402
STAMP = re.compile(r"(_at|_by_session)$")
# What one change may repeat in one column. Small repeats are ordinary (one reason for forty retired figures, one
# question raised for three lenses); the repeats that filled the database were 65,000 bytes and up a run.
ALLOWED = 32 * 1024


def _columns(c, schema, table):
    info = c.execute(f'PRAGMA {schema}.table_info("{table}")').fetchall()
    return [r[1] for r in info], [r[1] for r in sorted(info, key=lambda r: r[5]) if r[5]]


def _text_columns(c, schema, table):
    """The columns that hold free text: not the key, a pointer, a stamp, or a vocabulary the CHECK closes."""
    cols, pk = _columns(c, schema, table)
    ddl = c.execute(f"SELECT sql FROM {schema}.sqlite_master WHERE type='table' AND name=?", (table,)).fetchone()[0]
    pointers = {f[3] for f in c.execute(f'PRAGMA {schema}.foreign_key_list("{table}")')}
    return [k for k in cols if k not in pk and k not in pointers and not STAMP.search(k)
            and not re.search(rf'\b{k}"?\s+IN\s*\(', ddl)]


def _quoted(names):
    return ",".join(f'"{n}"' for n in names)


def _content(c, schema, table, column):
    pk = _columns(c, schema, table)[1]
    return frozenset(c.execute(f'SELECT {_quoted(pk + [column])} FROM {schema}."{table}" WHERE "{column}" IS NOT NULL'))


def _weigh(c, schema, table, before, gone=()):
    """{column: [bytes copied, bytes new, bytes copied from the row pointed to, cells]} over the cells of
    `schema`.`table` that differ from `before`.`table` by key. `before` None weighs every cell. A column the base does
    not have, holding exactly what a removed column held (`gone`), is a rename and is not weighed."""
    cols, pk = _columns(c, schema, table)
    names = _text_columns(c, schema, table)
    had = [k for k in names if before and k in _columns(c, before, table)[0]]
    names = [k for k in names if k in had or not gone or _content(c, schema, table, k) not in gone]
    old = {r[:len(pk)]: dict(zip(had, r[len(pk):])) for r in
           c.execute(f'SELECT {_quoted(pk + had)} FROM {before}."{table}"')} if had else {}
    stands = {k: {r[0] for r in c.execute(f'SELECT DISTINCT "{k}" FROM {before}."{table}"')} if k in had else set()
              for k in names}
    parents = {}
    for f in c.execute(f'PRAGMA {schema}.foreign_key_list("{table}")').fetchall():
        parent, column, ref = f[2], f[3], f[4] or (_columns(c, schema, f[2])[1] or [None])[0]
        if parent != table and ref in _columns(c, schema, parent)[0]:
            keep = _text_columns(c, schema, parent)
            if keep:
                parents[column] = {r[0]: [x for x in r[1:] if isinstance(x, str)] for r in
                                   c.execute(f'SELECT {_quoted([ref] + keep)} FROM {schema}."{parent}"')}
    out = {k: [0, 0, 0, 0] for k in names}
    for r in c.execute(f'SELECT {_quoted(cols)} FROM {schema}."{table}"'):
        row = dict(zip(cols, r))
        was = old.get(tuple(row[k] for k in pk), {})
        for k in names:
            text = row[k]
            if not isinstance(text, str) or was.get(k) == text:
                continue
            size = len(text.encode())
            out[k][3] += 1
            above = any(text == x or (len(text) >= 20 and text in x)
                        for column, held in parents.items() for x in held.get(row[column], ()))
            if above or text in stands[k]:
                out[k][0] += size
                out[k][2] += size * above
            else:
                out[k][1] += size
            stands[k].add(text)
    return out


def audit(base_db, changed_db):
    """(red lines, debt lines, summary) for the change from `base_db` to `changed_db`."""
    c = sqlite3.connect(f"file:{changed_db}?mode=ro", uri=True)
    try:
        c.execute("ATTACH ? AS b", (f"file:{base_db}?mode=ro",))
        tables = {s: [r[0] for r in c.execute(f"SELECT name FROM {s}.sqlite_master WHERE type='table' AND "
                                              "name NOT LIKE 'sqlite_%' AND name<>'data_migrations' ORDER BY 1")
                      if _columns(c, s, r[0])[1]] for s in ("main", "b")}
        gone = {_content(c, "b", t, k) for t in tables["b"] for k in _text_columns(c, "b", t)
                if t not in tables["main"] or k not in _columns(c, "main", t)[0]} - {frozenset()}
        fails = lambda v: v[0] > v[1] and v[0] >= ALLOWED                                  # noqa: E731
        red, debt = [], []
        cells = copied_all = new_all = 0
        for table in tables["main"]:
            held = table in tables["b"]
            now = _weigh(c, "main", table, "b" if held else None, gone)
            then = _weigh(c, "b", table, None) if held and any(map(fails, now.values())) else {}
            for column, v in now.items():
                cells, copied_all, new_all = cells + v[3], copied_all + v[0], new_all + v[1]
                if fails(v):
                    owed = column in then and fails(then[column])
                    (debt if owed else red).append((v[0], f"{table}.{column}: {v[0]:,} bytes copied, {v[1]:,} new"
                                                    + (f"; {v[2]:,} stand in the row it points to" if v[2] else "")))
        summary = f"EXAMINED: {cells} text cells written; {new_all:,} bytes new, {copied_all:,} copied"
    finally:
        c.close()
    lines = lambda rows: [line for _, line in sorted(rows, reverse=True)]                  # noqa: E731
    return lines(red), lines(debt), summary


def report(red, debt, summary):
    """The audit as text; 1 when anything is red."""
    print(summary)
    for line in red:
        print(f"RED: {line}")
    for line in debt:
        print(f"DEBT: {line}")
    if red:
        print("COPIED TEXT: FAIL. Point at the row that holds the words instead of writing them again "
              "(CLAUDE.md rule 5).")
        return 1
    print(f"COPIED TEXT: PASS ({len(debt)} column(s) the base already repeats)")
    return 0


def database_at(ref, folder):
    """The database committed at git `ref`, unpacked into `folder`."""
    packed = subprocess.run(["git", "show", f"{ref}:data/guidebook.db.gz"], cwd=REPO_ROOT, capture_output=True,
                            check=True).stdout
    path = Path(folder) / "base.db"
    path.write_bytes(gzip.decompress(packed))
    return path


def planted_cases_failed():
    """The names of the planted cases the rules get wrong. Run before every audit, so a rule that can no longer go red
    on a copy, or goes red on new text or a rename, fails the check itself."""
    words = "w" * (ALLOWED // 50)
    with tempfile.TemporaryDirectory() as tmp:
        def build(name, rows, column="note"):
            path = Path(tmp) / name
            c = sqlite3.connect(path)
            c.execute("CREATE TABLE why (why_id INTEGER PRIMARY KEY, note TEXT)")
            c.execute(f"CREATE TABLE said (said_id INTEGER PRIMARY KEY, why_id INTEGER REFERENCES why, {column} TEXT, "
                      "other TEXT, created_by_session TEXT)")
            c.execute("INSERT INTO why VALUES (1, ?)", (words,))
            c.executemany("INSERT INTO said VALUES (?,1,?,?,'session_x')",
                          [(i, f"{i} {words}", None) for i in range(200)] + rows)
            c.commit()
            c.close()
            return path

        base = build("base.db", [])
        ids = range(200, 260)
        cases = {
            "new text passes": (build("new.db", [(i, f"{i} {words}", None) for i in ids]), []),
            "one text written many times fails": (build("same.db", [(i, words + "!", None) for i in ids]),
                                                  ["said.note"]),
            "a parent's words under another name fail": (build("up.db", [(i, f"{i}", words) for i in ids]),
                                                         ["said.other"]),
            "a renamed column passes": (build("renamed.db", [], "remark"), []),
        }
        failed = []
        for label, (path, want) in cases.items():
            red = sorted(line.split(":")[0] for line in audit(base, path)[0])
            if red != want:
                failed.append(f"{label} (red: {red})")
    return failed


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--base", default="origin/main", help="git ref whose database the change is measured from")
    ap.add_argument("--db", help="the changed database (default: GUIDEBOOK_DB_PATH, else the repository's)")
    args = ap.parse_args(argv)
    if failed := planted_cases_failed():
        print("COPIED TEXT: FAIL. The check is wrong on its own planted cases: " + "; ".join(failed))
        return 1
    changed = Path(args.db) if args.db else dbcore.db_path()
    dbcore.unpack_db(changed)
    with tempfile.TemporaryDirectory() as tmp:
        return report(*audit(database_at(args.base, tmp), changed))


if __name__ == "__main__":
    sys.exit(main())
