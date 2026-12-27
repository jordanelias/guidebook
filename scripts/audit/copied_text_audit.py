#!/usr/bin/env python3
"""Refuse a database change that copies text it could point to (owner 2026-12-27: prune, "design a compliance tool
for this"; OD-203, stop new copying, the old copies stay).

One question for each text cell the change wrote: does this text already stand in its column, or in the row it points
to? A column is RED when what the change copies into it outweighs what is new there and fills at least one page. A
column the base already fails that way is a DEBT: listed, never red. The file is RED when it grows by more than its
new text accounts for, at the base's own bytes of file per byte of new text, plus a page for each table and index
written. No limit is typed here.

It does not see reworded copies, a quotation inside a longer text the row does not point to, copied numbers, the run
stamps (who and when, which every writer sets on every row), or a list rewritten for a changed answer."""
import argparse
import gzip
import re
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
STAMP = re.compile(r"(_at|_by_session)$")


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


def _weigh(c, schema, table, before):
    """{column: [bytes copied, bytes new, bytes copied from the row pointed to]} over the cells of `schema`.`table`
    that differ from `before`.`table` by key. `before` None weighs every cell."""
    cols, pk = _columns(c, schema, table)
    names = _text_columns(c, schema, table)
    had = [k for k in names if before and k in _columns(c, before, table)[0]]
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
    out = {k: [0, 0, 0] for k in names}
    for r in c.execute(f'SELECT {_quoted(cols)} FROM {schema}."{table}"'):
        row = dict(zip(cols, r))
        was = old.get(tuple(row[k] for k in pk), {})
        for k in names:
            text = row[k]
            if not isinstance(text, str) or was.get(k) == text:
                continue
            size = len(text.encode())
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
        one = lambda q, *a: c.execute(q, a).fetchone()[0]                                   # noqa: E731
        page = one("PRAGMA main.page_size")
        used = lambda s: page * (one(f"PRAGMA {s}.page_count") - one(f"PRAGMA {s}.freelist_count"))  # noqa: E731
        fails = lambda copied, new: copied > new and copied >= page                        # noqa: E731
        red, debt = [], []
        copied_all = new_all = base_new = trees = seen = owing = 0
        tables = [r[0] for r in c.execute("SELECT name FROM main.sqlite_master WHERE type='table' AND "
                                          "name NOT LIKE 'sqlite_%' AND name<>'data_migrations' ORDER BY 1")]
        for table in tables:
            if not _columns(c, "main", table)[1]:
                continue
            held = one("SELECT count(*) FROM b.sqlite_master WHERE type='table' AND name=?", table)
            now = _weigh(c, "main", table, "b" if held else None)
            then = _weigh(c, "b", table, None) if held else {}
            base_new += sum(v[1] for v in then.values())
            if any(v[0] + v[1] for v in now.values()):
                trees += 1 + one("SELECT count(*) FROM main.sqlite_master WHERE type='index' AND tbl_name=?", table)
            for column, (copied, new, above) in now.items():
                seen, copied_all, new_all = seen + 1, copied_all + copied, new_all + new
                if fails(copied, new):
                    owed = column in then and fails(*then[column][:2])
                    owing += copied * owed
                    (debt if owed else red).append((copied, f"{table}.{column}: {copied:,} bytes copied, {new:,} new"
                                                    + (f"; {above:,} stand in the row it points to" if above else "")))
        grew, rate = used("main") - used("b"), used("b") / max(base_new, 1)
        allowed = rate * (new_all + owing) + trees * page
        if grew > allowed:
            red.append((grew, f"file: grew {grew:,} bytes; its new text and listed debts allow {allowed:,.0f}, at "
                              f"{rate:.2f} bytes of file per byte of text and a page for each table and index written"))
        summary = (f"EXAMINED: {seen} text columns; {new_all:,} bytes new, {copied_all:,} copied; "
                   f"file {used('main') / 1e6:.1f} MB, grew {grew:,}")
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
    on a copy, or goes red on new text, fails the check itself."""
    words = "a reason long enough to fill a page when it is written again and again " * 3
    with tempfile.TemporaryDirectory() as tmp:
        def build(name, rows, padding=0):
            path = Path(tmp) / name
            c = sqlite3.connect(path)
            c.execute("CREATE TABLE why (why_id INTEGER PRIMARY KEY, note TEXT)")
            c.execute("CREATE TABLE said (said_id INTEGER PRIMARY KEY, why_id INTEGER REFERENCES why, note TEXT, "
                      "other TEXT, created_by_session TEXT)")
            c.execute("INSERT INTO why VALUES (1, ?)", (words,))
            c.executemany("INSERT INTO said VALUES (?,1,?,?,'session_x')",
                          [(i, f"{i} {'base words ' * 20}", None) for i in range(200)] + rows)
            if padding:
                c.execute("CREATE TABLE pad (pad_id INTEGER PRIMARY KEY, blank BLOB)")
                c.execute("INSERT INTO pad VALUES (1, zeroblob(?))", (padding,))
            c.commit()
            c.close()
            return path

        base = build("base.db", [])
        ids = range(200, 260)
        cases = {
            "new text passes": (build("new.db", [(i, f"{i} {words}", None) for i in ids]), []),
            "one text written many times fails": (build("same.db", [(i, words + "!", None) for i in ids]), ["file", "said.note"]),
            "a parent's words under another name fail": (build("up.db", [(i, f"{i}", words) for i in ids]),
                                                         ["file", "said.other"]),
            "a file that grows without new text fails": (build("fat.db", [], padding=400_000), ["file"]),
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
    ap.add_argument("--db", default=str(REPO_ROOT / "data" / "guidebook.db"), help="the changed database")
    args = ap.parse_args(argv)
    if failed := planted_cases_failed():
        print("COPIED TEXT: FAIL. The check is wrong on its own planted cases: " + "; ".join(failed))
        return 1
    with tempfile.TemporaryDirectory() as tmp:
        return report(*audit(database_at(args.base, tmp), args.db))


if __name__ == "__main__":
    sys.exit(main())
