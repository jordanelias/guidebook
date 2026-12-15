"""
scripts/db.py — SQLite interface for guidebook data layer.

Environment:
    GUIDEBOOK_DB_PATH   Path to database file (default: data/guidebook.db)

CLI usage:
    python3 scripts/db.py init
    python3 scripts/db.py migrate
    python3 scripts/db.py gaps [--priority P1] [--status OPEN]
    python3 scripts/db.py connections [--status PENDING] [--confidence HIGH] [--summary]
    python3 scripts/db.py is-mined --slug SLUG --ref REF-ID
    python3 scripts/db.py log-mining --slug S --ref R --direction backward
                          --notes "found N items, staged on exec X" --session SESSION
                          [--dry-run]
    python3 scripts/db.py next-id connections|gaps|terms|conflicts|ref
    python3 scripts/db.py coverage --slug SLUG
    python3 scripts/db.py add-gap --category RES --priority P2 --description "..." --session SESSION
    python3 scripts/db.py close-gap --gap-id GAP-001 --status CLOSED-FIXED --resolution-kind KIND --resolution-ref "..." --session SESSION
    python3 scripts/db.py gaps --closed       (closed gaps, with when, by which session and by what each was resolved)
    python3 scripts/db.py add-connection --confidence HIGH --connection-type CROSS-POPULATION --filed-in sensory-environment --description "..." --source-skill connection-discovery --target-slug sensory-environment --session SESSION
    python3 scripts/db.py update-connection --con-id CON-0001 --status CONSUMED --session SESSION
    python3 scripts/db.py unmined [--slug SLUG] [--tier-max 3]
    python3 scripts/db.py log-search --slug SLUG --language EN --query-text '...' --engine pubmed \
        --depth-method scoping --session SESSION
    python3 scripts/db.py add-source --author "Smith|Jane" --author "corp|WHO" --year 2022 --title "..." --evidence-type clinical --scope high_control --session SESSION [--slug SLUG [--local-ref-id RAP-07]]
        (the GLOBAL REF-NNNNN is computed; --local-ref-id is the per-slug label. Different values.)
        (--authors "Smith J; Jones K" still works and is parsed into author rows; --author is preferred because it keeps the given name)
    python3 scripts/db.py validate
    python3 scripts/db.py record-adversarial-pass --subject-session S --subject-commit SHA \
        --reviewer-transcript transcripts/.../reviewer.jsonl --author-transcript transcripts/.../author.jsonl \
        --session SESSION      (RC4; then dispose-adversarial-finding and close-adversarial-pass)
    python3 scripts/db.py --help
"""

import csv
import functools
import hashlib
import io
import json
import os
import re
import subprocess
import unicodedata
import zipfile
import sqlite3
import sys
import argparse
from contextlib import contextmanager, nullcontext
from datetime import datetime, timezone
from pathlib import Path

# MOVED TO scripts/dbcore.py 2026-08-25. This module now IMPORTS the connection,
# path, audit-stamp and reference-id mechanics it used to own privately -- it was the
# only correct implementation in the repository and it had zero importers, so 55 other
# files re-implemented it 104 times and inherited none of its lessons.
sys.path.insert(0, str(Path(__file__).resolve().parent))
# The REPO ROOT too, so `schemas.*` resolves. add-source derives the ratified tier from
# schemas/tier_derivation.py rather than re-stating the ladder here — a second copy of a
# ratified rule is the dual home rule 5 forbids, and this CLI's whole value is that it
# refuses from the one authority rather than from a list of its own.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import dbcore                                                      # noqa: E402
# The ONE dbcore name imported bare rather than reached through the module: it is raised,
# not called, and a module path in front of it at 114 sites crowds the line whose whole job
# is to carry a sentence. See dbcore.Refusal for why these are a subclass rather than plain
# ValueError -- in short, so that a defect keeps the traceback a refusal does not need.
from dbcore import Refusal                                         # noqa: E402


_ARGS = None   # main()'s parsed namespace: argparse takes abbreviations of any length, so the catch sites read the session from it


def _record(sentence):
    """Keep what this process said no to (T-088): a Refusal, a JSON error, a usage error, or a crash."""
    dbcore.record_refusal("scripts/db.py", sys.argv[1:], sentence, session=getattr(_ARGS, "session", None))


def _json_refusal(sentence):
    """The verbs that answer in JSON refuse as `{"error": ...}` and exit 2: the same refusal as a `Refusal`, kept (T-088)."""
    _record(sentence)
    print(json.dumps({"error": sentence}))
    sys.exit(2)


def _retrieval_log():
    """`scripts/research/retrieval_log`, imported on first use.

    It lives beside the bytes and outside the write path on purpose (its own docstring says
    why), and most verbs never need it, so it is not imported at module load.
    """
    research = str(Path(__file__).resolve().parent / "research")
    if research not in sys.path:
        sys.path.insert(0, research)
    import retrieval_log                                              # noqa: E402
    return retrieval_log


def _ladder_evidence_types():
    """The evidence-type vocabulary, from the ratified ladder (CLAUDE.md rule 8).

    `schemas/tier_derivation.TIER_MAP`'s keys are the authority `add-source` already
    validates against. Used for argparse `choices=` where the column being written
    declares no CHECK of its own, so `dbcore.schema_choices()` has nothing to read.

    Returns None rather than raising if schemas is not importable: a parser that cannot
    be built is worse than one without a choices constraint, and the writer refuses the
    same values at run time either way.
    """
    try:
        from schemas.tier_derivation import TIER_MAP                 # noqa: E402
        return sorted({et for et, _ in TIER_MAP})
    except Exception:
        return None

# DB_PATH stays a module attribute because callers and tests read it. It is resolved
# through dbcore so there is one resolution, not two.
DB_PATH = dbcore.db_path()


# connect(), now(), audit(), _upd() and _validate_cols() MOVED to scripts/dbcore.py.
# They are re-exported here under their original names so that every existing caller
# and every skill that documents them keeps working unchanged (CLAUDE.md rule 4: a
# rename is not done until the callers are swept -- so this is not a rename).
connect = dbcore.connect
now = dbcore.now
audit = dbcore.audit
_upd = dbcore.upd
_validate_cols = dbcore.validate_cols


def _txn(conn, dry_run: bool = False):
    """`conn` itself when the caller already holds a write transaction, else a new one.

    Lets two writers share ONE transaction, so a refusal in the second rolls back the
    first. `add-source --slug` is the case: the source and its slug link are one
    admission. As two connect() blocks, a failure in the second left the first
    committed (GAP-058), and under --dry-run the link's foreign key could not see the
    rolled-back source, so the dry run crashed with a traceback instead of reporting.
    """
    return nullcontext(conn) if conn is not None else connect(dry_run)










def _emit(data):
    """Print JSON to stdout."""
    print(json.dumps(data, indent=2, default=str))


# --- Storage layer (CRUD) ---


def next_ref() -> str:
    """The next global REF-NNNNN. Thin CLI wrapper — `dbcore.next_ref_id(conn)` is the rule
    (CLAUDE.md §4: the high-water mark is the UNION of every table holding a ref_id); this
    does not reimplement it. `add-source`'s refusal on a bad ref_id named that function
    directly, sending an operator to a Python call instead of a command
    (workplan/2026-09-10-road-to-batch-06.md B2)."""
    with connect(readonly=True) as conn:
        return dbcore.next_ref_id(conn)


def _next_con_id(conn) -> str:
    row = conn.execute("SELECT con_id FROM connections ORDER BY con_id DESC LIMIT 1").fetchone()
    return "CON-0001" if not row else f"CON-{int(row['con_id'].split('-')[1]) + 1:04d}"


def next_con_id() -> str:
    with connect(readonly=True) as conn:
        return _next_con_id(conn)


#: How many targets of which kind each connection_type needs: the skill's own test for the
#: type ("does evidence for parameter X constrain parameter Y" needs two parameters). One
#: home, and it is JUDGEMENT (what a type means), not a restatement of the CHECK; a type the
#: CHECK gains later needs a row here or add-connection refuses it by name.
_CONNECTION_ARITY = {
    "CROSS-PARAMETER": ("parameter_id", 2),
    "COMPOUND-INTERACTION": ("parameter_id", 2),
    "CROSS-POPULATION": ("identity_code", 2),
    "METHODOLOGY": ("methodology", 1),
}


#: The kinds of thing a connection can point at, one column each (migration 120). Four are foreign
#: keys, so a dangling target is refused here by name and by SQLite; `methodology` is the one kind
#: with no table of its own. The set is the table's own columns, never restated elsewhere.
_CONNECTION_TARGET_KINDS = ("parameter_id", "slug", "identity_code", "extraction_id", "methodology")


def insert_connection(data: dict, targets: list[tuple[str, object]],
                      session: str, dry_run: bool = False) -> str:
    """Insert a connection and its targets. `targets` is a list of (kind, value), kind one of
    _CONNECTION_TARGET_KINDS. At least one is required: a connection that connects nothing is noise."""
    targets = list(dict.fromkeys(targets))
    if not targets:
        raise Refusal("a connection needs at least one target: --parameter, --target-slug, "
                      "--identity, --extraction or --methodology. Nothing was written.")
    row = {**data, **audit(session)}
    with connect(dry_run) as conn:
        # THE ID IS COMPUTED, NEVER TYPED (rule 8). `--con-id` was required and unchecked:
        # a walk-through filed `X1`, and a repeat of a real id died on the UNIQUE constraint
        # (2026-11-06). Given, it must be the next id; omitted, it is.
        nxt = _next_con_id(conn)
        if row.get("con_id") in (None, ""):
            row["con_id"] = data["con_id"] = nxt
        elif row["con_id"] != nxt:
            raise Refusal(f"--con-id {row['con_id']!r} is not the next connection id, which is "
                          f"{nxt} (db.py next-id connections). Omit the flag and it is computed. "
                          f"Nothing was written.")
        dbcore.check_declared(conn, "connections", "connection_type", row.get("connection_type"),
                              "add-connection --connection-type")
        dbcore.check_declared(conn, "connections", "confidence", row.get("confidence"),
                              "add-connection --confidence")
        dbcore.check_declared(conn, "connections", "status", row.get("status"),
                              "add-connection --status")
        dbcore.fk_declared(conn, "connections", "filed_in", row.get("filed_in"),
                           "add-connection --filed-in")
        for kind, value in targets:
            if kind not in _CONNECTION_TARGET_KINDS:
                raise Refusal(f"unknown connection target kind {kind!r}.")
            dbcore.fk_declared(conn, "connection_targets", kind, value, f"add-connection {kind}",
                               remedy=("SELECT parameter_id FROM base_parameters WHERE status = 'active'"
                                       if kind == "parameter_id" else ""))
            if kind == "extraction_id":
                _refuse_retired_figure(conn, value, "add-connection --extraction")
            if kind == "parameter_id":
                st = conn.execute("SELECT status FROM base_parameters WHERE parameter_id=?",
                                  (value,)).fetchone()[0]
                if st != "active":
                    raise Refusal(f"--parameter {value} is {st}, not active: a connection joins "
                                  f"parameters that still stand. Nothing was written.")
        ctype = row.get("connection_type")
        if ctype not in _CONNECTION_ARITY:
            raise Refusal(f"{ctype!r} is in the connection_type CHECK but add-connection holds no "
                          f"arity rule for it (_CONNECTION_ARITY); a type is added with its rule "
                          f"(what it must join), never silently. Nothing was written.")
        need_kind, need_n = _CONNECTION_ARITY[ctype]
        have = sum(1 for k, _ in targets if k == need_kind)
        if need_kind and have < need_n:
            flag = {"parameter_id": "--parameter", "identity_code": "--identity",
                    "methodology": "--methodology"}[need_kind]
            raise Refusal(f"{ctype} needs at least {'two' if need_n == 2 else 'one'} {flag} "
                          f"target(s); {have} given. A {ctype} connection that names fewer "
                          f"joins nothing of that kind. Nothing was written.")
        # THE SKILL SAYS "skip duplicates"; the writer holds it: the same type over the same
        # target set is one relationship, already recorded.
        want = sorted((k, str(v)) for k, v in targets)
        for (cid,) in conn.execute("SELECT con_id FROM connections WHERE connection_type IS ? AND retired_at IS NULL",
                                   (ctype,)):   # a retired connection is withdrawn history: it does not block a new one
            got = sorted((k, str(r[0])) for k in _CONNECTION_TARGET_KINDS for r in conn.execute(
                f"SELECT {k} FROM connection_targets WHERE con_id=? AND {k} IS NOT NULL", (cid,)))
            if got == want:
                raise Refusal(f"{cid} already records a {ctype} connection over exactly these "
                              f"targets -- a duplicate, not a second relationship. Update it "
                              f"(db.py update-connection) or describe a different one. "
                              f"Nothing was written.")
        cols = ", ".join(row)
        ph = ", ".join(["?"] * len(row))
        conn.execute(
            f"INSERT INTO connections ({cols}) VALUES ({ph})",
            list(row.values())
        )
        for kind, value in targets:
            conn.execute(f"INSERT INTO connection_targets (con_id, {kind}) VALUES (?, ?)",
                         [data["con_id"], value])
    return data["con_id"]


def update_connection_status(con_id: str, status: str,
                             session: str, dry_run: bool = False):
    u = _upd(session)
    with connect(dry_run) as conn:
        if not dbcore.exists(conn, "connections", "con_id", con_id):
            raise Refusal(f"update-connection: {con_id} is not a connection. Nothing was written. "
                          f"`db.py connections` lists the live ids (a retired connection stays a row and is not listed); "
                          f"`db.py add-connection` writes a new one.")
        if conn.execute("SELECT retired_at FROM connections WHERE con_id=?", [con_id]).fetchone()[0]:
            raise Refusal(f"update-connection: {con_id} is retired: a retired connection is the record of a claim that "
                          f"was withdrawn and its status is not changed afterwards. To record the relationship again, "
                          f"add a new connection (db.py add-connection). Nothing was written.")
        dbcore.check_declared(conn, "connections", "status", status, "update-connection --status")
        conn.execute(
            "UPDATE connections SET status=?, updated_at=?, updated_by_session=? WHERE con_id=?",
            [status, u["updated_at"], u["updated_by_session"], con_id]
        )


def next_gap_id() -> str:
    with connect(readonly=True) as conn:
        row = conn.execute(
            "SELECT gap_id FROM gaps "
            "WHERE gap_id GLOB 'GAP-[0-9]*' "
            "ORDER BY CAST(SUBSTR(gap_id,5) AS INTEGER) DESC LIMIT 1"
        ).fetchone()
    if not row:
        return "GAP-001"
    return f"GAP-{int(row['gap_id'].split('-')[1]) + 1:03d}"


# The open half of gaps.status. The column's CHECK is `status LIKE 'OPEN%' OR status LIKE 'CLOSED%'`, a
# prefix pair with no IN list, so `dbcore.check_values` reads nothing from it; this is that CHECK's own
# predicate, and it is the one `get_open_gaps` and `bootstrap.sh` already use.
_OPEN_GAP = "status LIKE 'OPEN%'"


def _check_language(conn, language: str, noun: str, flag: str = "--language") -> str:
    """Refuse a language `lang_jur_map` does not hold; a new language is a doctrine change, not a
    flag. Returns the language in the map's OWN spelling, found case-insensitively (T-015), so a writer
    stores what the map holds without assuming its letter case. One home for `log-search`, `add-gap`,
    `observe-term`, `add-source --lang-detected` and `add-alias`; `noun` names the record the refusal is about
    and `flag` the option the operator typed."""
    _langs = dbcore.live_vocab(conn, "lang_jur_map", "language")
    if not _langs:
        return (language or "").strip().upper()          # an empty map holds nothing to match; fold as every writer did
    held = {v.upper(): v for v in _langs}
    if (language or "").strip().upper() not in held:
        raise Refusal(
            f"{flag} {language!r} is not a language lang_jur_map holds "
            f"({', '.join(sorted(_langs))}). The map is the vocabulary of research "
            f"languages (rule 8); a language is added there, not at the {noun}.")
    return held[language.strip().upper()]


def insert_gap(data: dict, session: str, dry_run: bool = False) -> str:
    """Insert a gap. A gap that has NO cell may name what it is a gap in (parameter, the three lens
    codes, jurisdiction, language); each is refused by name before any row is written, the way
    `log_search` refuses its own. A gap the assessment engine files for a pending cell names none of
    these: its cell already holds them, reached through the join `specifications.gap_register_id`
    (including a retired cell), which `v_gap_subject` does; not through `v_pending`. So a subject whose
    live cell exists is refused here (the cell holds it; rule 5), and so is an identical open gap."""
    row = {**data, **audit(session)}
    if row.get("language") is not None:
        row["language"] = row["language"].strip().upper()
    dbcore.check_jurisdiction(row.get("jurisdiction"), "add-gap --jurisdiction")
    with connect(dry_run) as conn:
        for col in ("parameter_id", *_LENS_COLUMNS):
            dbcore.fk_declared(conn, "gaps", col, row.get(col), f"add-gap {col}")
        if row.get("language") is not None:
            _check_language(conn, row["language"], "gap")
        subject = {c: row.get(c) for c in ("parameter_id", *_LENS_COLUMNS, "jurisdiction", "language")}
        if row.get("parameter_id") is not None:
            cell = conn.execute(
                "SELECT specification_id, gap_register_id, state FROM specifications WHERE retired_at IS NULL "
                "AND parameter_id=? AND identity_code IS ? AND icf_code IS ? AND needs_code IS ? "
                "ORDER BY specification_id LIMIT 1",
                [row["parameter_id"], *(row.get(c) for c in _LENS_COLUMNS)]).fetchone()
            if cell:
                raise Refusal(
                    f"add-gap: parameter {row['parameter_id']} with this lens is already a cell "
                    f"(specification {cell[0]}, state {cell[2]}), and the cell holds that subject. A gap "
                    f"for it is the cell's own gap ({cell[1] or 'none filed: the cell is not pending'}), "
                    f"reached through specifications.gap_register_id; typing it again here would store "
                    f"the fact twice (rule 5). Nothing was written.")
        if any(v is not None for v in subject.values()):
            twin = conn.execute(
                f"SELECT gap_id FROM gaps WHERE {_OPEN_GAP} AND " +
                " AND ".join(f"{c} IS ?" for c in subject) + " ORDER BY gap_id LIMIT 1",
                list(subject.values())).fetchone()
            if twin:
                raise Refusal(
                    f"add-gap: open gap {twin[0]} already names exactly this subject "
                    f"({', '.join(f'{k}={v}' for k, v in subject.items() if v is not None)}). Amend or "
                    f"close that gap rather than filing it twice. Nothing was written.")
        cols = ", ".join(row)
        ph = ", ".join(["?"] * len(row))
        conn.execute(
            f"INSERT INTO gaps ({cols}) VALUES ({ph})",
            list(row.values())
        )
    return data["gap_id"]


# The shape every closing status has (`select distinct status from gaps where status like 'CLOSED%'`): CLOSED and one or
# more hyphenated words of capital ASCII letters. A shape, not a list: the values in use are read from the rows when a
# status is refused. The column's own CHECK (LIKE 'CLOSED%', case-blind) admits any tail; this is the writer's stricter half.
_CLOSED_STATUS_SHAPE = re.compile(r"CLOSED(?:-[A-Z]+)+")
_SHA_SHAPE = re.compile(r"[0-9a-f]{7,40}")
_TASK_ID_SHAPE = re.compile(r"T-[0-9]{3}")
_TASKS_DIR = dbcore.REPO_ROOT / "workplan" / "2026-11-12-bidirectional-pipeline" / "tasks"


def _resolution_ref_refusal(conn, gap_id: str, kind: str, ref: str):
    """None when `ref` is a pointer of `kind` (migration 163's resolution_kind), else the refusal's text. Each kind is
    checked by what it is, as dispose-adversarial-finding checks each disposition's ref."""
    if kind == "commit":
        if not _SHA_SHAPE.fullmatch(ref):
            return f"--resolution-ref {ref!r} is not a commit sha (7 to 40 lower-case hex characters)"
        try:
            ok = subprocess.run(["git", "-C", str(dbcore.REPO_ROOT), "cat-file", "-e", f"{ref}^{{commit}}"],
                                capture_output=True).returncode == 0
        except FileNotFoundError:
            return ("git is not available here, so the commit cannot be proved to exist: close the gap from a checkout "
                    "with git, or give the task (--resolution-kind task) or the reason in words (--resolution-kind reason)")
        return None if ok else f"--resolution-ref {ref} is not a commit in this repository (git cat-file -e {ref}^{{commit}})"
    if kind == "ledger":
        m = dbcore.LEDGER_REF_RE.match(ref)
        if not m:
            return (f"--resolution-ref {ref!r} is not a ledger pointer of the form "
                    f"'references/project-standards.md :: \"<verbatim quote>\"'")
        dbcore.require_ledger_quote_once(m.group(1), f"close-gap {gap_id}: the quote of --resolution-ref")
        return None
    if kind == "task":
        if not _TASK_ID_SHAPE.fullmatch(ref):
            return f"--resolution-ref {ref!r} is not a task id (T-nnn)"
        return None if list(_TASKS_DIR.glob(f"{ref}-*.md")) else \
            f"--resolution-ref {ref} has no task file ({_TASKS_DIR.relative_to(dbcore.REPO_ROOT)}/{ref}-*.md)"
    if kind == "duplicate":
        if ref == gap_id:
            return f"a gap is not its own duplicate: --resolution-ref names {gap_id} itself"
        return None if conn.execute("SELECT 1 FROM gaps WHERE gap_id=?", (ref,)).fetchone() else \
            f"--resolution-ref {ref!r} is not a gap (a duplicate names the other gap that holds the question)"
    # reason: words, never a pointer of another kind stored as prose
    if _SHA_SHAPE.fullmatch(ref) or _TASK_ID_SHAPE.fullmatch(ref) or \
            conn.execute("SELECT 1 FROM gaps WHERE gap_id=?", (ref,)).fetchone():
        return (f"--resolution-ref {ref!r} is shaped as a commit, a task or a gap: give it with that "
                f"--resolution-kind, where it is checked")
    if ref.startswith(("references/", "scripts/migrations/")):
        return (f"--resolution-ref {ref!r} is a path, not a reason: a ledger pointer goes under --resolution-kind ledger, "
                f"and a data migration does not exist yet when the gap is closed (give the commit, the task or the reason)")
    return None


def close_gap(gap_id: str, status: str, resolution_ref: str, session: str, dry_run: bool = False,
              resolution_kind: str = None):
    """Close an OPEN gap and say what closed it (T-144, migrations 162 and 163): `status`, `resolved_at`,
    `resolved_by_session`, `resolution_kind` and `resolution_ref` in one guarded UPDATE inside one IMMEDIATE transaction,
    so two closers cannot both succeed. The kinds are migration 163's CHECK (dbcore.check_values), each checked by
    `_resolution_ref_refusal`.

    REFUSES: a status not of the closing shape; a blank pointer (dbcore.is_blank); a kind outside the CHECK; a pointer
    not of its kind; a session that is not a stem; an unknown gap; a gap already closed (its first closing stands; the
    refusal names the next act). No verb reopens a gap: a reopening NULLs the four cells with the status, or the CHECK
    refuses it."""
    if not _CLOSED_STATUS_SHAPE.fullmatch(status or ""):
        raise Refusal(f"close-gap {gap_id}: --status {status!r} is not a closing status: CLOSED and one or more words of "
                      f"capital letters joined by hyphens, with nothing invisible in it. The closing statuses in use: "
                      f"SELECT DISTINCT status FROM gaps WHERE status LIKE 'CLOSED%'. Nothing was written.")
    ref = (resolution_ref or "").strip()
    if dbcore.is_blank(ref):
        raise Refusal(f"close-gap {gap_id}: --resolution-ref is required: what resolved the gap, of the kind "
                      f"--resolution-kind names (a commit sha in this repository; references/project-standards.md :: "
                      f"\"<verbatim quote>\"; a task id with its file; the other gap it duplicates; or the reason in "
                      f"words). A gap closed without saying by what cannot be checked. Nothing was written.")
    stamp, stem = dbcore.now(), dbcore.session_stem(session)
    if not dbcore.is_session_stem(stem):
        raise Refusal(f"close-gap: --session {session!r} is not a session stem (session_<name>, "
                      f"dbcore.is_session_stem). Nothing was written.")
    with connect(dry_run) as conn:
        kinds = sorted(dbcore.check_values(conn, "gaps", "resolution_kind"))
        if not kinds:
            raise Refusal("close-gap: gaps.resolution_kind declares no kinds (migration 163 not applied?). Nothing was written.")
        if resolution_kind not in kinds:
            raise Refusal(f"close-gap {gap_id}: --resolution-kind {resolution_kind!r} is not one the schema declares "
                          f"({', '.join(kinds)}). Nothing was written.")
        conn.execute("BEGIN IMMEDIATE")
        row = conn.execute(f"SELECT status, resolved_at, resolution_kind, resolution_ref, {_OPEN_GAP} AS open "
                           f"FROM gaps WHERE gap_id=?", (gap_id,)).fetchone()
        if row is None:
            raise Refusal(f"close-gap: {gap_id}: no such gap (db.py gaps lists the open ones). Nothing was written.")
        if not row["open"]:
            raise Refusal(f"close-gap: {gap_id} is already {row['status']} ("
                          + (f"since {row['resolved_at']}: {row['resolution_kind']} {row['resolution_ref']}"
                             if row["resolved_at"] else "closed with no resolution recorded")
                          + "); its first closing stands. To correct its text, db.py amend-gap --gap-id "
                          f"{gap_id} --append-note ...; a corrected resolution is a new gap (db.py add-gap) whose "
                          f"description names {gap_id}. Nothing was written.")
        why = _resolution_ref_refusal(conn, gap_id, resolution_kind, ref)
        if why:
            raise Refusal(f"close-gap {gap_id}: {why}. Nothing was written.")
        cur = conn.execute(
            "UPDATE gaps SET status=?, resolved_at=?, resolved_by_session=?, resolution_kind=?, resolution_ref=?, "
            f"updated_at=?, updated_by_session=? WHERE gap_id=? AND {_OPEN_GAP}",
            [status, stamp, stem, resolution_kind, ref, stamp, stem, gap_id])
        if cur.rowcount != 1:
            raise Refusal(f"close-gap: {gap_id} was closed by another writer while this one ran; its closing stands. "
                          f"Nothing was written.")
    return {"closed": gap_id, "status": status, "resolved_at": stamp, "resolved_by_session": stem,
            "resolution_kind": resolution_kind, "resolution_ref": ref, "dry_run": dry_run}


_VALID_DIRECTIONS = frozenset({"backward", "forward"})


def _require_ref_id(value: str, flag: str) -> str:
    """A mining verb speaks in global reference ids. `unmined` printed only the per-slug
    label until 2026-11-06, and `is-mined --ref 11` answered `row_exists: false` for a value
    that was never an id at all."""
    ref = dbcore.fold_ref(value)
    if not ref or not dbcore.REF_ID_SHAPE.fullmatch(ref):
        raise Refusal(f"{flag} {value!r} is not a reference id (REF-NNNNN). `db.py unmined` "
                      f"prints each source's ref_id; use that, not its per-slug label.")
    return ref


def is_mined(slug: str, ref_id: str) -> dict | None:
    ref_id = _require_ref_id(ref_id, "--ref")
    # Keyed on the REFERENCE ID. Callers pass a global ref_id; this matched it
    # against local_ref_id, the per-slug label, which only worked while the two
    # happened to agree. They stopped agreeing on 2026-08-23.
    # THE DIRECTION FLAGS DO NOT MEAN THE PASS RAN, so this verb could not answer the
    # question its only caller asks. Owner ruling 2026-09-18: "executed is 'mined'" --
    # the execution signal is evidence_sources.citation_mining_status, and log_mining
    # sets backward/forward to 1 on a DEFERRED pass as readily as an executed one.
    # citation-miner SKILL.md step 3 reads this verb and says "If already mined (both
    # B+F) -> skip", so on REF-01002 -- backward=1, status='deferred', the anchor named
    # as the next pass's highest-value target -- the next session would have skipped it.
    # `status` and `deferred_reason` are returned so a caller can read the fact the
    # ruling makes authoritative; they are POINTED AT, not copied (rule 5).
    with connect(readonly=True) as conn:
        # connections_produced is NOT selected -- retired 2026-09-28 (DR-2026-09-26
        # phase 2b), and a helper has no obligation to keep surfacing a column the
        # schema still carries for history alone (rule 3 governs the column, not this
        # function's return shape). Dropped here rather than returned-and-disclaimed.
        row = conn.execute(
            "SELECT cm.backward, cm.forward, "
            "       cm.deferred_reason, cm.notes, "
            "       es.citation_mining_status AS status, "
            "       (es.ref_id IS NOT NULL) AS resolves "
            "FROM citation_mining cm "
            "LEFT JOIN evidence_sources es ON es.ref_id = cm.global_ref_id "
            "WHERE cm.slug=? AND cm.global_ref_id=?",
            [slug, ref_id]
        ).fetchone()
    if not row:
        return None
    out = dict(row)
    out["executed"] = mining_executed(out["status"], row["resolves"])
    return out


def mining_executed(status, resolves_in_evidence_sources) -> bool | None:
    """Did the mining pass RUN? True / False / None, and None is not False.

    ONE derivation of "executed", called by `is_mined` and by `log_mining`'s
    regression guard, because answering it twice in one module from two different
    columns is rule 5 at code level -- and the second answer was wrong both ways.

    `None` MEANS THE QUESTION DOES NOT APPLY, and collapsing it to False is the
    defect this exists to prevent. A `citation_mining` row's `global_ref_id` may name
    a `source_locators` LEAD rather than an admitted source: migration 067 dropped
    that FK deliberately -- "a ref_id is an identity that SPANS two tables" -- so the
    ref resolves nowhere in `evidence_sources` and carries no status at all. Measured
    2026-09-18: 10 of 23 live rows, every one of them fully mined with a real DOI
    list. Reporting those as not-executed tells the next session to re-mine finished
    work, which is verbatim the RAP-F61/F69/F70 failure the citation-miner skill
    already records.
    """
    if not resolves_in_evidence_sources:
        return None
    return status == "mined"


def log_mining(slug: str, ref_id: str, direction: str,
               session: str,
               dry_run: bool = False, deferred_reason: str = None,
               status: str = None, notes: str = None,
               discharge_deferral: bool = False):
    """Record a mining pass. Keyed on the global ref_id.

    The `doi` parameter was REMOVED 2026-08-24. It wrote a copy of a value that
    is reachable through global_ref_id, and 2 of 10 rows had already drifted by
    case. Accepting it while ignoring it would have been worse than either
    keeping or dropping it: a caller would believe a DOI had been recorded.

    `connections` was REMOVED 2026-09-28 for the identical reason, the moment
    `connections_produced` stopped being written (DR-2026-09-26 phase 2b, RC5's
    event home: `search_executions.mined_ref_id` together with
    `search_candidates.exec_id` now records what a mining pass surfaced -- this
    column was a copy of exactly that, rule 5). An earlier version of this
    retirement kept `--connections` as an accepted-but-discarded argument, on the
    theory that it still proved a pass "did something" alongside `deferred_reason`/
    `notes`. An adversarial pass caught that as the exact anti-pattern the `doi`
    paragraph above already names: the CLI validated the JSON, used it to satisfy a
    refusal, and reported `"connections": 3` in a call that recorded zero of them
    anywhere -- a caller had every reason to believe a list had been persisted. A
    pass that ran and found something now says so through `--notes` (describe what
    was found, e.g. "N items, staged as candidates on exec X"), and stages the
    items themselves via `add-candidate --exec-id <the mining search's own exec,
    from log-search --mined-ref-id> --surfaced-in <payload>` -- the same discipline
    every other discovery step already follows. Two ways to prove a call did
    something now, not three: `deferred_reason` (not run) or `notes` (ran).
    """
    ref_id = _require_ref_id(ref_id, "--ref")
    if direction not in _VALID_DIRECTIONS:
        raise Refusal(
            f"direction must be 'backward' or 'forward', got '{direction}'"
        )
    deferred_reason = (deferred_reason or "").strip() or None
    notes = (notes or "").strip() or None
    if deferred_reason and discharge_deferral:
        raise Refusal(
            f"{ref_id}: --discharge-deferral asserts the standing deferral belongs to "
            f"the {direction} pass just RUN; --deferred-reason asserts this pass was "
            f"deliberately NOT run. One call, one direction, cannot be both. Run the "
            f"discharging pass and the new deferral as two calls, naming the direction "
            f"each belongs to. (Silently ignored until 2026-09-18, which let the new "
            f"text overwrite the standing deferral with no carry into notes -- against "
            f"this verb's own --help, which promises the old text is never destroyed.)")
    if deferred_reason and notes:
        raise Refusal(
            f"{ref_id}: --deferred-reason says the pass was NOT run; --notes records what "
            f"a pass that RAN found. A row cannot assert both. R6: deferred_reason means "
            f"DELIBERATELY NOT SEARCHED and is never a findings channel.")
    if not deferred_reason and not notes:
        # THIRD STATE, ADDED 2026-09-18, NARROWED TO TWO 2026-09-28 when `connections`
        # was removed (see the docstring). The two-way guard this replaced conflated a
        # pass that was never run with one that ran and found nothing, and offered only
        # --deferred-reason for both -- which R6 forbids, since deferred_reason means
        # DELIBERATELY NOT SEARCHED. Measured on REF-00984: its backward pass ran over
        # 38 deposited references, 0 matched, and there was no way to say so. The column
        # for it already existed (citation_mining.notes) and had no writer at all.
        raise Refusal(
            f"{ref_id}: no --deferred-reason and no --notes. A mining pass that ran and "
            f"does not say what it found (even 'nothing') is indistinguishable from one "
            f"that never ran (R8's rule for searches, applied to mining). Use "
            f"--deferred-reason if the pass was NOT run; use --notes if it ran, whether "
            f"or not it found anything.")
    # citation_mining_status is asserted AGAINST this table by test_db_integrity C08:
    # 'mined' iff a non-deferred mining row resolves to it. Nothing in this writer ever
    # moved it, so the biconditional could not hold through the sanctioned path -- the
    # CLI was structurally unable to produce a state its own integrity test accepts.
    # `status` is DELIBERATELY NOT DERIVED HERE. It is derived at its point of use,
    # beside check_vocab, so that `status is None` still means "the operator named
    # none" everywhere above it. Deriving it here made the state-aware refusal below
    # dead code for the first hour of its life -- the reproduction meant to confirm
    # that guard is what caught it.
    dir_col = direction
    ts = now()

    with connect(dry_run) as conn:
        # THE WRITER IS WHERE THE DRIFT CAME FROM. This took a global ref_id and
        # wrote it into local_ref_id while leaving global_ref_id NULL, so the
        # pointer column the readers need was never populated and the label
        # column carried a value that was not a label. Key on the reference id;
        # derive the label from source_slug_links, which owns it.
        # ONE snapshot of the row, read BEFORE anything is written. It was two SELECTs
        # on the same key in the same transaction until 2026-09-18, the second issued
        # AFTER the UPDATE/INSERT below -- so the state-aware refusal fired with a write
        # already on the transaction, and in the INSERT branch it re-read a row this
        # function had just created, where both columns are NULL by construction.
        row = conn.execute(
            "SELECT backward, forward, notes, deferred_reason "
            "FROM citation_mining WHERE slug=? AND global_ref_id=?",
            [slug, ref_id]
        ).fetchone()
        prior_notes = (row["notes"] if row else None) or None
        prior_def = (row["deferred_reason"] if row else None) or None
        undischarged = None
        if row:
            # connections_produced is NOT touched here — retired 2026-09-28, see the
            # docstring. The row's existing value (if any, from before retirement)
            # is left exactly as it was; this UPDATE never re-reads or rewrites it.
            conn.execute(
                f"UPDATE citation_mining SET {dir_col}=1, "
                "updated_at=?, updated_by_session=? "
                "WHERE slug=? AND global_ref_id=?",
                [ts, session, slug, ref_id]
            )
        else:
            # local_ref_id is LOOKED UP, never invented: source_slug_links owns the
            # per-slug label. THE LOOKUP CAN MISS, and until 2026-09-18 the miss fell
            # through as `[None][0]` into a NOT NULL column, so a valid ref_id against
            # the wrong slug exited with an uncaught
            # `sqlite3.IntegrityError: NOT NULL constraint failed` instead of a
            # sentence. CLAUDE.md section 4: db.py refuses, and that is its whole value.
            label = (conn.execute("SELECT local_ref_id FROM source_slug_links "
                                  "WHERE slug=? AND ref_id=?", [slug, ref_id]
                                  ).fetchone() or [None])[0]
            if label is None:
                raise Refusal(
                    f"{ref_id} is not linked to slug '{slug}', so it has no per-slug "
                    f"label to key a mining row on. Either the slug is wrong, or the "
                    f"source needs `db.py link-source-slug` first. Mining a source "
                    f"under a slug it was never filed to writes a row no reader of "
                    f"that slug can resolve.")
            conn.execute(
                # doi is NOT written -- it is reachable through global_ref_id, and
                # copying it is what drifted 2 of 10 rows by case.
                # connections_produced is NOT written either -- retired 2026-09-28,
                # see the docstring. NULL forward (rule 5): the column survives
                # because committed data migrations INSERT it (rule 3), but no new
                # row sets it, and migration 099 relaxed its NOT NULL so this INSERT
                # can omit it instead of taking the old '[]' default and reading as
                # a real empty result.
                "INSERT INTO citation_mining "
                "(slug,local_ref_id,global_ref_id,backward,forward,"
                " created_at,created_by_session,"
                " updated_at,updated_by_session) "
                "VALUES (?,?,?,?,?,?,?,?,?)",
                [slug, label,
                 ref_id,
                 1 if direction == "backward" else 0,
                 1 if direction == "forward" else 0,
                 ts, session, ts, session]
            )
        # THE ROW'S EXISTING STATE DECIDES, NOT THIS CALL'S ARGUMENTS ALONE. The two
        # guards at the top of this function inspect only argv, so a --notes pass
        # followed by a --deferred-reason pass left BOTH columns populated -- the state
        # those guards call impossible -- and regressed citation_mining_status from
        # 'mined' back to 'deferred', erasing the record that a pass had executed.
        if deferred_reason:
            # KEYED ON citation_mining_status, VIA THE ONE DERIVATION -- not on whether
            # `notes` happens to be non-empty, which is how this guard was first
            # written and which was wrong in BOTH directions. False negative: a
            # `--connections` pass sets status='mined' and writes NO notes, so the
            # guard stayed silent on the skill's own documented happy path and let the
            # status regress -- the exact thing it exists to stop. False positive: it
            # fired on lead anchors whose ref resolves in source_locators rather than
            # evidence_sources, which have no status to regress. And `notes` had no
            # writer at all before 2026-09-18, so it was blind to every legacy row.
            _es = conn.execute("SELECT citation_mining_status FROM evidence_sources "
                               "WHERE ref_id=?", [ref_id]).fetchone()
            if mining_executed(_es["citation_mining_status"] if _es else None,
                               _es is not None) and status is None:
                raise Refusal(
                    f"{ref_id}: citation_mining_status already reads 'mined', so "
                    f"writing a deferral would regress it to 'deferred' and erase the "
                    f"record that a pass executed. That column is ONE flag for BOTH "
                    f"directions (GAP-015/GAP-022, unruled), so this is not guessed: "
                    f"pass --status explicitly to say which reading this source "
                    f"carries.")
            # A REPLACED DEFERRAL IS CARRIED, NOT DESTROYED. This UPDATE overwrote
            # `deferred_reason` outright, so re-deferring a row erased the reason the
            # previous session recorded -- while --help promised "its text is carried
            # into notes, never destroyed" and the else-branch below carried a
            # DISCHARGED one faithfully. Corrected 2026-09-18 after an adversarial pass.
            if prior_def and prior_def != deferred_reason:
                superseded = (f"DEFERRAL SUPERSEDED {ts} by {session} "
                              f"({direction} pass). It read: {prior_def}")
                carried_notes = "\n\n".join(
                    [x for x in (prior_notes, superseded) if x])
                conn.execute("UPDATE citation_mining SET notes=? "
                             "WHERE slug=? AND global_ref_id=?",
                             [carried_notes, slug, ref_id])
            conn.execute("UPDATE citation_mining SET deferred_reason=?, updated_at=?, "
                         "updated_by_session=? WHERE slug=? AND global_ref_id=?",
                         [deferred_reason, ts, session, slug, ref_id])
        else:
            # A PASS THAT RAN MAY DISCHARGE THE DEFERRAL IT WAS OWED -- BUT ONLY WHEN
            # SOMEONE SAYS SO. Added 2026-09-18 and narrowed the same day. The first cut
            # cleared deferred_reason UNCONDITIONALLY, which is wrong because
            # `deferred_reason` is ONE column while `backward`/`forward` are TWO: a
            # backward pass silently discharged REF-00989's FORWARD deferral ("Forward
            # mining means finding who cites this source...") and marked the source
            # mined, erasing owed work that the ruling's "runs eventually" depends on.
            # The direction cannot be recovered from the text, so it is not guessed:
            # --discharge-deferral is the operator asserting that the standing deferral
            # belongs to the direction just run. Without it the deferral STANDS, and the
            # returned dict says so rather than leaving it to be noticed later.
            carried = None
            if prior_def and discharge_deferral:
                carried = (f"DEFERRAL DISCHARGED {ts} by {session} "
                           f"({direction} pass). It read: {prior_def}")
            elif prior_def:
                undischarged = prior_def
            # NOTES ACCUMULATE, THEY DO NOT OVERWRITE. Corrected 2026-09-18: this UPDATE
            # replaced the column outright while `connections_produced` a few lines above
            # was carefully merged, so a second pass destroyed the first pass's record --
            # and any carried discharge text with it. (`connections_produced` itself
            # retired 2026-09-28; the contrast is historical, the lesson about `notes`
            # is not.)
            parts = [x for x in (prior_notes,
                                 f"[{direction} {ts}] {notes}" if notes else None,
                                 carried) if x]
            merged_notes = "\n\n".join(parts) if parts else None
            # ONE static statement, conditionality in the PARAMETERS. It was assembled
            # by `+` with a spliced ", deferred_reason=NULL" fragment, which hides the
            # column from the grep rule 4's caller sweep runs. `carried` is always an
            # element of `parts`, so `merged_notes != prior_notes` already covers it --
            # the old `or carried` could never change the outcome.
            if merged_notes != prior_notes:
                conn.execute(
                    "UPDATE citation_mining SET notes=?, deferred_reason=?, "
                    "updated_at=?, updated_by_session=? "
                    "WHERE slug=? AND global_ref_id=?",
                    [merged_notes, None if carried else prior_def,
                     ts, session, slug, ref_id])
        if status is None:
            # THE ROW'S POST-WRITE STATE DECIDES, NOT THIS CALL'S ARGUMENTS. Keyed on
            # `deferred_reason` alone, a --notes pass over a row whose
            # deferral STANDS wrote 'mined' while deferred_reason was still populated --
            # exactly the state test_db_integrity C08 rejects ('mined' iff a NON-deferred
            # row resolves to it). The sanctioned writer produced a C08-red database on
            # its own documented path; batch 17 escaped only because every pass happened
            # to carry --discharge-deferral. `undischarged` is set above precisely when a
            # deferral survived this call, so it is the state, not a second guess at it.
            status = "deferred" if (deferred_reason or undischarged) else "mined"
        dbcore.check_vocab(conn, "evidence_sources", "citation_mining_status",
                           status, "--status")
        conn.execute("UPDATE evidence_sources SET citation_mining_status=?, "
                     "updated_at=?, updated_by_session=? WHERE ref_id=?",
                     [status, ts, session, ref_id])
    out = {"logged": True, "status_set": status, "dry_run": dry_run}
    # The deferral this pass did not discharge stays visible -- see the else branch -- and so does any deferral the SAME
    # source carries under ANOTHER slug: citation_mining_status is one flag for every slug, so this pass set it to
    # 'mined' while that row's own deferred_reason stands (v_deferred_acts lists it from the row, not from the flag).
    standing_here = [undischarged] if undischarged else []
    if not deferred_reason:
        with connect(True) as conn2:
            standing_here += [f"[{r['slug']}] {r['deferred_reason']}" for r in conn2.execute(
                "SELECT slug, deferred_reason FROM citation_mining WHERE global_ref_id = ? AND slug <> ? "
                "AND deferred_reason IS NOT NULL ORDER BY slug", (ref_id, slug))]
    if standing_here:
        out["deferral_still_standing"] = "\n".join(standing_here)
    return out


def _link_result_artefacts(conn, exec_id, artefacts, *, mined_ref_id, query_text,
                           session, ts):
    """Validate and insert `search_execution_artefacts` rows for `artefacts`.

    RC1 (DR-2026-09-26 section 2.2b)'s writer side, shared by `log-search
    --result-artefact` and `amend-search --add-result-artefact` so the two writers
    cannot drift. `retrieval_log.check_artefact_link` is the ONE place the refusal
    is evaluated -- `provenance_artefact_audit.py`'s re-derivation from bytes calls
    the same function, per rule 5.
    """
    if not artefacts:
        return
    retrieval_log = _retrieval_log()
    for artefact in artefacts:
        try:
            if mined_ref_id:
                retrieval_log.check_artefact_link(artefact, mined_ref_id=mined_ref_id)
            else:
                retrieval_log.check_artefact_link(artefact, query_text=query_text)
        except ValueError as e:
            raise Refusal(f"--result-artefact {artefact}: {e}")
        conn.execute(
            "INSERT INTO search_execution_artefacts "
            "(exec_id, artefact, created_by_session, created_at) VALUES (?, ?, ?, ?)",
            [exec_id, artefact, session, ts])


def _in_research_scope(language: str, jurisdiction: str = None) -> bool:
    """Does this (language, jurisdiction) pair count toward what the research scope owes?
    Reads v_research_scope, the one home of "owed"; a search with no jurisdiction names no
    pair, so it counts toward none. A sub-national jurisdiction counts toward its parent
    country (OD-04), so it is looked up as that country."""
    with connect(readonly=True) as conn:
        return bool(jurisdiction) and conn.execute(
            "SELECT 1 FROM v_research_scope WHERE language=? AND jurisdiction="
            "COALESCE((SELECT parent_code FROM base_jurisdictions WHERE jurisdiction_code=?), ?)",
            [(language or "").strip().upper(), jurisdiction, jurisdiction]).fetchone() is not None


def log_search(slug: str, language: str, query_text: str, engine: str,
               depth_method: str, session: str,
               jurisdiction: str = None, target_tier: int = None,
               target_evidence_type: str = None, target_scope: str = None,
               terms_used: str = None, mining_direction: str = None,
               results_found: int = 0, results_screened: int = 0,
               results_admitted: int = 0, saturation_signal: str = None,
               admitted_ref_ids=None, deferred_reason: str = None,
               backfill: int = 0, findings_note: str = None,
               harm_finding: int = 0, prior_expectation: str = None,
               origin: str = "planned", mined_ref_id: str = None,
               origin_pass_id: int = None, result_artefacts=None,
               identity_code: str = None, icf_code: str = None,
               needs_code: str = None,
               parameter_id: int = None, absence_class: str = None,
               gap_id: str = None, form_ids=None, dry_run: bool = False) -> int:
    """Append one row to search_executions. Returns its exec_id.

    `form_ids` are term_aliases.form_id values (T-026; a declared key since T-028): the forms
    this search fired. One search_execution_forms row per distinct form is written; a search
    records the forms it used, never the label.
    `terms_used` is refused for a new row (the JSON held term ids and free words, so no word
    maps mechanically to a form); the column stays for the rows that already carry it.

    A search names what it looked for: a `slug`, a `parameter_id` (a catalogue
    search for one design parameter, R43) or a `mined_ref_id` (a pass over one
    source). Any one will do; none is refused.

    A row here is a completed
    unit of work whether or not it found anything: R8 says keep the empties, and
    a zero-yield search with a well-formed query is evidence about the world,
    not a failure to record. A search deliberately not run is also a row —
    `deferred_reason` is what makes "not looked for" different from "nothing
    found", which is the distinction the whole pipeline is built on.

    `backfill=1` marks a row reconstructed after the fact rather than logged as
    it happened. It exists so honest reconstruction is possible without being
    indistinguishable from contemporaneous logging; it is currently 0 on every
    row.
    """
    # Refuse what H05/H07 forbid, at write time, with a named cause.
    #
    # The first version accepted all of this and let the blocking gate find it
    # later: duplicate ids (H07), results_admitted disagreeing with the number of
    # admitted ids (H05), and a junction written with INSERT OR IGNORE — the same
    # silent no-op this file denounces at length twenty lines up in
    # insert_evidence_source. One file, one diff, two opposite doctrines. A gate
    # that catches a bad write after it lands is strictly worse than a write path
    # that cannot make it.
    # R8 says log every query WITH the prior written before you run it. A flag that
    # is merely available is not that rule: batch 05 logged 43 searches and CHECK 7
    # reports 9 verified citations with no prior, permanently, because
    # search_executions is append-only (R8) and `amend-search` cannot write
    # prior_expectation -- so those nine can never be cleared by any
    # sanctioned path. The check went red forever, and a check that is red forever
    # is one its reader learns to skip: exactly the cry-wolf failure this session
    # fixed in the fidelity checker and then rebuilt here. Refusing at the writer is
    # the only place the prior can still be honest, because after this call the
    # results exist and anything written is a reconstruction.
    #
    # Deliberately NOT argparse required=True: this refusal also catches programmatic
    # callers, and it can say why. An empty string is refused too -- R8 keeps empties
    # as completed work, and "I expected nothing" is a prior worth typing.
    if not (prior_expectation or "").strip():
        raise Refusal(
            "--prior-expectation is required. Write what you expect this search to "
            "find BEFORE you run it (DR-2026-05-09 24). Written afterwards it is a "
            "rationalisation wearing the field that exists to prevent one, and there "
            "is no sanctioned path to add it later: search_executions is append-only "
            "under R8 and amend-search cannot touch this column. A zero-yield "
            "expectation is a legitimate prior -- say so.")
    # The declared jurisdiction vocabulary (I7). Append-only like the prior: amend-search
    # cannot correct this column either, so a wrong code here costs a compensating
    # migration.
    dbcore.check_jurisdiction(jurisdiction, "log-search --jurisdiction")
    if terms_used is not None:
        raise Refusal(
            "--terms-used is no longer written: its JSON held term ids and free words, so no "
            "word maps to a form. Name the forms this search fired with --form-id N "
            "(repeatable; N is the form_id of a term_aliases row), which writes "
            "search_execution_forms. The words of the query stay in --query-text. "
            "Nothing was written.")
    if not (slug or parameter_id is not None or mined_ref_id):
        raise Refusal(
            "A search names what it looked for: pass --slug, --parameter (a "
            "base_parameters.parameter_id) or --mined-ref-id. The table's CHECK refuses a "
            "row with none of the three, and a search that looked for nothing has no "
            "coverage to record.")

    # RC5 (DR-2026-09-26 5.2c). `origin` is the INITIATION axis (why the step ran);
    # `mining_direction` is the METHOD axis (how) -- orthogonal, so neither can stand
    # in for the other, and each refusal below names which one was left incoherent.
    mining_on = (mining_direction or "none") != "none"
    if mining_on and not mined_ref_id:
        raise Refusal(
            f"--mining-direction {mining_direction} with no --mined-ref-id. A "
            f"mining pass with no typed source is the gap RC5 exists to close -- "
            f"name what was mined.")
    if mined_ref_id and not mining_on:
        raise Refusal(
            f"--mined-ref-id {mined_ref_id} with --mining-direction "
            f"{mining_direction or 'none'!r}. A mined source with no mining "
            f"direction is incoherent.")
    if origin != "planned" and (target_tier or target_evidence_type or target_scope):
        raise Refusal(
            f"--origin {origin} with a --target-tier/--target-evidence-type/"
            f"--target-scope flag. A lookup targets no tier -- that is what keeps "
            f"it out of v_coverage_branch's Co-1 count.")
    if origin == "adversarial-pass" and origin_pass_id is None:
        raise Refusal(
            "--origin adversarial-pass with no --origin-pass-id. Name the pass "
            "that ran it, or log this as history with amend-search --set-origin "
            "adversarial-pass, which alone accepts a NULL pass id for a pass that "
            "predates adversarial_passes.")
    if origin_pass_id is not None and origin != "adversarial-pass":
        # Named, not the bare `CHECK constraint failed` the schema's own
        # `origin_pass_id IS NULL OR origin = 'adversarial-pass'` raises at INSERT.
        raise Refusal(
            f"--origin-pass-id {origin_pass_id} with --origin {origin!r}. The CHECK "
            f"permits a pass id only with origin=adversarial-pass.")

    # THE LANGUAGE IS FOLDED, THEN STORED FOLDED: the map holds `EN` and the log held `en`,
    # `fr`, `nl` beside it, so every coverage reader had to fold at read time (R2-2).
    language = (language or "").strip().upper()
    ids = list(admitted_ref_ids or [])
    if len(set(ids)) != len(ids):
        dupes = sorted({r for r in ids if ids.count(r) > 1})
        raise Refusal(
            f"--admitted-ref-id repeated: {', '.join(dupes)}. One admission edge "
            f"per (search, source); a repeat is a miscount, not two admissions "
            f"(invariant H07).")
    if results_admitted and not ids:
        # THE DIRECTION THE CHECK BELOW COULD NOT SEE, closed 2026-09-13.
        # That check is conditioned on `ids`, so it fires only when SOME edges
        # were named. An admission count with NO --admitted-ref-id at all --
        # the emptiest violation of the same invariant -- passed silently and
        # wrote a row claiming admissions it has no junction edges for. Found
        # by tripping it while logging batch 07, then measured against
        # canonical: 8 of the 13 executions claiming admissions carry 0 edges,
        # and one of them (exec 44) is batch 06, which the definition-of-done
        # gate had passed COMPLIANT. This is CLAUDE.md 5(a) inside the refusal
        # that exists to prevent it -- a guard that examined nothing.
        #
        # It matters because the junction is the ONE carrier (see the comment
        # at the INSERT below): admitted_ref_ids is deliberately not written,
        # so with no edge there is no path at all from a source back to the
        # search that admitted it.
        raise Refusal(
            f"--results-admitted {results_admitted} with no --admitted-ref-id. "
            f"The count and the edges are the same fact (invariant H05), and "
            f"search_admissions is the only carrier of it -- admitted_ref_ids "
            f"is deliberately not written. A count with no edge claims an "
            f"admission nothing can trace. Name the ref_id(s) admitted, or "
            f"record 0 and say why in --findings-note.")
    if ids and results_admitted and results_admitted != len(ids):
        raise Refusal(
            f"--results-admitted {results_admitted} disagrees with "
            f"{len(ids)} --admitted-ref-id value(s). The count and the edges are "
            f"the same fact; they may not differ (invariant H05).")
    if ids and not results_admitted:
        results_admitted = len(ids)

    ts = now()
    row = {
        "slug": slug, "jurisdiction": jurisdiction, "language": language,
        "target_tier": target_tier, "target_evidence_type": target_evidence_type,
        "target_scope": target_scope, "query_text": query_text,
        "engine": engine, "depth_method": depth_method,
        "mining_direction": mining_direction,
        "results_found": results_found, "results_screened": results_screened,
        "results_admitted": results_admitted,
        "saturation_signal": saturation_signal,
        # admitted_ref_ids intentionally NOT written — search_admissions is the
        # sole home (owner ruling 2026-08-24). Column retained because committed
        # data migrations INSERT it and migrations are append-only.

        "deferred_reason": deferred_reason, "backfill": backfill,
        # The audit columns are DERIVED below, inside the connection, and are
        # deliberately absent here -- see the stamp_for call.
        "findings_note": findings_note, "harm_finding": harm_finding,
        # The prior belongs HERE, on the search, and nowhere else. Migration 069
        # moved it off evidence_sources, where it could only be reconstructed after
        # reading the source -- the artefact the field exists to prevent.
        "prior_expectation": prior_expectation,
        "origin": origin, "mined_ref_id": mined_ref_id,
        "origin_pass_id": origin_pass_id,
        # The lens this search covered (R18). Optional; write-once like the prior and the
        # jurisdiction, so a wrong code costs a compensating migration.
        "identity_code": identity_code, "icf_code": icf_code,
        "needs_code": needs_code,
        "parameter_id": parameter_id, "absence_class": absence_class,
        # The gap this search was run to close (nullable: most searches are not for a gap).
        "gap_id": gap_id,
    }
    # A count is a whole number of results, never a string, a bool or a negative: `"0"` and `-1` each slip past every
    # test of `== 0` below and every reader of results_found = 0 (T-080 critic, 2026-11-15).
    if isinstance(results_found, bool) or not isinstance(results_found, int) or results_found < 0:
        raise Refusal(f"log-search: --results-found must be a whole number of results, 0 or more (got "
                      f"{results_found!r}). Nothing was written.")
    # A blank reason is no reason: it would make the row read as deferred (not run) to every zero-yield reader
    # while stating no cause.
    deferred_reason = (deferred_reason or "").strip() or None
    row["deferred_reason"] = deferred_reason
    if deferred_reason and absence_class is not None:
        raise Refusal(f"log-search: --deferred-reason says the search was not run, and --absence-class "
                      f"{absence_class!r} says it ran and found nothing. A row cannot assert both. Nothing was written.")
    if absence_class is not None and results_found != 0:
        raise Refusal(f"--absence-class {absence_class!r} with --results-found {results_found}: only a "
                      "search that found nothing can be classed as an absence (R14). Nothing was written.")
    if results_found == 0 and absence_class is None and not deferred_reason:
        # An empty result is evidence that nothing exists only if the query was well formed and the index the right
        # one (R14), so a search that found nothing states which. A request that returned no result list at all (a
        # block, a rate limit, a reset, a stub page) was not RUN: log it with --deferred-reason naming the failure, as a
        # search owed a re-run (OD-45, resolved under delegation), never as a zero-result search.
        raise Refusal("log-search: --results-found 0 needs --absence-class (R14: query malformed, index wrong, or "
                      "genuinely absent; the values are the column's own CHECK: "
                      + ", ".join(dbcore.schema_choices("search_executions", "absence_class") or [])
                      + "). If the request returned no result list (blocked, rate-limited, reset, a stub page) the search "
                        "was not run: log it with --deferred-reason naming the failure instead. Nothing was written.")
    with connect(dry_run) as conn:
        if absence_class is not None:
            dbcore.check_declared(conn, "search_executions", "absence_class", absence_class,
                                  "log-search --absence-class")
        # Each lens code must name a row of the registry its own foreign key points at. Read
        # from PRAGMA foreign_key_list, so no vocabulary is restated here, and a blank value
        # is refused rather than dropped: a blank is not an absence.
        for col in (*_LENS_COLUMNS, "parameter_id", "slug", "gap_id"):
            dbcore.fk_declared(conn, "search_executions", col, row[col], f"log-search {col}")
        if slug:
            _check_slug_filable(conn, slug)       # a MERGED slug is a folded topic (R3-14)
        if parameter_id is not None:
            _pst = conn.execute("SELECT status FROM base_parameters WHERE parameter_id=?",
                                (parameter_id,)).fetchone()[0]
            if _pst != "active":
                raise Refusal(f"--parameter {parameter_id} is {_pst}, not active. A search is "
                              f"for a parameter that still stands; name the surviving one.")
        # A search is logged in a language the map holds (the 19-language doctrine; a new
        # language is a doctrine change, owner question 5). The language was free text until
        # 2026-11-06 (a walk-through logged `ZZ`). The (language, jurisdiction) PAIR is NOT
        # checked: whether a search counts toward the owed scope is `in_research_scope`,
        # reported by `_in_research_scope`, and a real search outside it is logged and
        # visible, never refused (R8; the pair refusal made ISO, INT and UN searches
        # unloggable, R2-2).
        _check_language(conn, language, "search")
        if gap_id is not None:
            # A search for a gap says the same thing about its subject the gap does, and the gap is open.
            # The gap's subject comes from v_gap_subject (its own columns, else its cell, retired or not).
            st = conn.execute("SELECT status FROM gaps WHERE gap_id=?", (gap_id,)).fetchone()[0]
            if not conn.execute(f"SELECT 1 FROM gaps WHERE gap_id=? AND {_OPEN_GAP}", (gap_id,)).fetchone():
                raise Refusal(f"--gap-id {gap_id} is {st}, not open. A search is run to close a gap that "
                              f"still stands; log it without --gap-id, or reopen the question as a new gap.")
            sub = conn.execute("SELECT * FROM v_gap_subject WHERE gap_id=?", (gap_id,)).fetchone()
            for col in ("parameter_id", *_LENS_COLUMNS, "jurisdiction", "language"):
                if row[col] is not None and sub[col] is not None and row[col] != sub[col]:
                    raise Refusal(f"--gap-id {gap_id} is a gap in {col} {sub[col]!r} (subject from "
                                  f"{sub['subject_home']}), but this search is for {col} {row[col]!r}. A search "
                                  f"names the gap it was run to close; fix the flag or the gap. Nothing was written.")
        # The forms this search fired, resolved BEFORE the execution row is written.
        forms = {}
        for fid in form_ids or []:
            frow = conn.execute("SELECT form_id, alias, language FROM term_aliases "
                                "WHERE form_id = ?", [fid]).fetchone()
            if frow is None:
                raise Refusal(f"--form-id {fid} names no term_aliases row. Read the form_id "
                              f"(select form_id, term_id, alias, language from term_aliases). "
                              f"Nothing was written.")
            if frow["language"].upper() != language:
                raise Refusal(f"--form-id {fid} is the {frow['language']!r} form "
                              f"{frow['alias']!r}, but this search is --language {language!r}: a "
                              f"search fires the forms of its own language. Nothing was written.")
            forms[frow["form_id"]] = None
        if mined_ref_id and not conn.execute(
                "SELECT 1 FROM evidence_sources WHERE ref_id=?", [mined_ref_id]).fetchone():
            # Named, not a bare FOREIGN KEY constraint failed -- same discipline as
            # the --admitted-ref-id check below.
            raise Refusal(
                f"--mined-ref-id {mined_ref_id} is not in evidence_sources. File "
                f"the source first, then log the pass that mined it.")
        # DERIVED, NEVER HAND-TYPED. This table's audit columns were spelled
        # `session` and `executed_at` here as string literals until migration
        # 085 renamed them to the corpus-wide `created_by_session`/`created_at`.
        # That rename's sweep was empirical -- it ran the check battery against
        # a rebuilt DB -- and it could not see these two, because NO CHECK
        # WRITES A SEARCH EXECUTION. The battery stayed green and `log-search`,
        # the first command of every research batch, raised "table
        # search_executions has no column named session" on its next call.
        # Every writer that reached for stamp_for instead survived the same
        # rename untouched, which is the whole argument for deriving: the
        # schema is the one home of the column's name (rule 8).
        row.update(dbcore.stamp_for(conn, "search_executions", session))
        # Keep the junction rows stamped with the execution row's own instant
        # rather than a second, slightly later `now()`.
        ts = row.get("created_at", ts)
        cols = ", ".join(row)
        ph = ", ".join(["?"] * len(row))
        cur = conn.execute(
            f"INSERT INTO search_executions ({cols}) VALUES ({ph})",
            list(row.values()))
        exec_id = cur.lastrowid
        # ONE carrier: search_admissions. Until 2026-08-24 this dual-wrote the
        # same fact into admitted_ref_ids (JSON on the row) and kept the two
        # honest with parity checks H03/H04. Owner ruling 2026-08-24: "it is
        # better to have a table cell point to another table cell than to
        # rewrite" — a fact written into two tables is drift waiting to happen,
        # and a parity check does not prevent that, it makes it survivable and
        # therefore permanent. Nothing ever READ the JSON: it was write-only
        # data guarded by a test. The junction is the record, and it carries its
        # own created_at.
        for ref_id in ids:
            if not conn.execute("SELECT 1 FROM evidence_sources WHERE ref_id=?",
                                [ref_id]).fetchone():
                # Named, not a bare FOREIGN KEY constraint failed. The whole
                # transaction rolls back, execution row included.
                raise Refusal(
                    f"--admitted-ref-id {ref_id} is not in evidence_sources. "
                    f"File the source first (`db.py add-source`), then log the "
                    f"search that admitted it.")
            conn.execute(
                "INSERT INTO search_admissions "
                "(exec_id, ref_id, created_at, created_by_session) "
                "VALUES (?, ?, ?, ?)", [exec_id, ref_id, ts, session])
        for form_id in forms:
            conn.execute(
                "INSERT INTO search_execution_forms "
                "(exec_id, form_id, created_at, created_by_session) "
                "VALUES (?, ?, ?, ?)", [exec_id, form_id, ts, session])
        _link_result_artefacts(conn, exec_id, result_artefacts,
                               mined_ref_id=mined_ref_id, query_text=query_text,
                               session=session, ts=ts)
        return exec_id


def next_term_id() -> str:
    with connect(readonly=True) as conn:
        row = conn.execute(
            "SELECT term_id FROM terms ORDER BY term_id DESC LIMIT 1"
        ).fetchone()
    if not row:
        return "TERM-0001"
    return f"TERM-{int(row['term_id'].split('-')[1]) + 1:04d}"


# --- Domain queries ---


def get_open_gaps(priority: str = None, closed: bool = False) -> list[dict]:
    """The open gaps, or with `closed` the closed ones (each row carries its resolution cells, migrations 162-163)."""
    q = f"SELECT * FROM gaps WHERE {'NOT ' if closed else ''}{_OPEN_GAP}"
    params = []
    if priority:
        q += " AND priority=?"
        params.append(priority)
    q += " ORDER BY priority, gap_id"
    with connect(readonly=True) as conn:
        rows = [dict(r) for r in conn.execute(q, params).fetchall()]
        # The subject is read from v_gap_subject, not from the gap's own columns: an engine-made gap
        # keeps those NULL and its subject lives in its cell (rule 5), retired or not.
        subject = {r["gap_id"]: dict(r) for r in conn.execute("SELECT * FROM v_gap_subject")}
    return [{**r, **subject[r["gap_id"]]} for r in rows]


def get_connections(status: str = None, confidence: str = None,
                    summary: bool = False) -> list[dict] | dict:
    if summary:
        q = """
            SELECT confidence, COUNT(*) AS cnt
            FROM connections
            WHERE retired_at IS NULL
        """
        params = []
        if status:
            q += " AND status=?"
            params.append(status)
        q += " GROUP BY confidence"
        with connect(readonly=True) as conn:
            rows = conn.execute(q, params).fetchall()
        result = {r["confidence"]: r["cnt"] for r in rows}
        result["total"] = sum(result.values())
        return result

    q = """
        SELECT c.*, GROUP_CONCAT(COALESCE('parameter ' || ct.parameter_id, 'slug ' || ct.slug,
                                          'identity ' || ct.identity_code,
                                          'extraction ' || ct.extraction_id,
                                          'methodology ' || ct.methodology), ', ') AS targets
        FROM connections c
        LEFT JOIN connection_targets ct ON ct.con_id = c.con_id
             -- a target that is a retired figure (retire-extraction) is not listed; the target row stays as history
             AND (ct.extraction_id IS NULL OR ct.extraction_id NOT IN
                  (SELECT extraction_id FROM source_value_extractions WHERE retired_at IS NOT NULL))
        WHERE c.retired_at IS NULL
    """
    params = []
    if status:
        q += " AND c.status=?"
        params.append(status)
    if confidence:
        q += " AND c.confidence=?"
        params.append(confidence)
    q += " GROUP BY c.con_id ORDER BY c.confidence DESC"
    with connect(readonly=True) as conn:
        return [dict(r) for r in conn.execute(q, params).fetchall()]


def get_unmined_sources(slug: str) -> list[dict]:
    with connect(readonly=True) as conn:
        rows = conn.execute("""
            SELECT es.ref_id, ssl.local_ref_id,
                   es.doi, es.pub_title,
                   -- THE RULING'S COLUMN IS THE ANSWER; the flags are reported beside
                   -- it so a reader can see the disagreement rather than inherit it.
                   COALESCE(es.citation_mining_status, '') AS citation_mining_status,
                   cm.deferred_reason,
                   COALESCE(cm.backward, 0) AS backward,
                   COALESCE(cm.forward,  0) AS forward
            FROM source_slug_links ssl
            JOIN evidence_sources es ON ssl.ref_id = es.ref_id
            LEFT JOIN citation_mining cm
                -- POINTER, NOT COPY (owner ruling 2026-08-24). This joined on
                -- local_ref_id, the per-slug LABEL, which is copied into both tables
                -- and had already drifted: source_slug_links held RAP-06/09/10 while
                -- citation_mining held RAP-F61/F69/F70 for the same three sources, so
                -- REF-00561/00969/00970 reported UNMINED after being fully mined. The
                -- reference id was in every row the whole time; join on it.
                ON cm.slug=ssl.slug AND cm.global_ref_id=ssl.ref_id
            WHERE ssl.slug=?
            -- OWNER RULING 2026-09-18: "executed is `mined`". The direction flags do
            -- NOT mean a pass ran -- log_mining raises {direction}=1 on a DEFERRAL too
            -- -- so `backward=0 OR forward=0` answered a different question from the one
            -- this verb is asked. Measured the same day: REF-00989 and REF-00993 carry
            -- backward=1, forward=1 AND a standing FORWARD deferral, so this returned
            -- neither, and a session routed to the backlog through this verb was handed
            -- a quarter less work than it was owed. citation_mining_status is the column
            -- the ruling names; a row with no mining row at all is NULL and sorts in.
            AND COALESCE(es.citation_mining_status, '') <> 'mined'
            ORDER BY ssl.local_ref_id
        """, [slug]).fetchall()
    return [dict(r) for r in rows]


def _gap_applies(row, lens, jurisdiction, lang, families, roll=lambda j: j):
    """A gap names the subject it is about; it is skipped for a cell only when it names a DIFFERENT code in a lens the cell
    states, or a different jurisdiction or language than the one asked for (the rule the engine applies to a gate)."""
    return not (dbcore.lens_differs(row, lens, families)
                or (jurisdiction and row["jurisdiction"] and roll(row["jurisdiction"]) != jurisdiction)
                or (lang and row["language"] and row["language"].upper() != lang))


def _reread_flagged(conn, parameter_id: int) -> list:
    """The sources flagged to be read again for this parameter (T-031, OD-23): owed, no clause of the inventory
    matches, no retained text on disk. Read from scan_debt.reread_routes, the flag's one home."""
    audit = str(Path(__file__).resolve().parent / "audit")
    if audit not in sys.path:
        sys.path.insert(0, audit)
    import scan_debt                                                  # noqa: E402
    return [r["ref_id"] for r in scan_debt.reread_routes(conn, _retrieval_log(), parameter_id)
            if r["route"] == "reread"]


# A logged search that RAN its query: not deferred, and not classed as a failed query (premise check F42; OD-138 (4)).
# Only `genuine_absence` and an unclassed row count; `query_shape_failure` and `wrong_index` searched nothing. The same
# predicate is in v_coverage_priority (migration 173), which coverage --slug reads beside it.
_SEARCH_RAN = "(se.deferred_reason IS NULL AND COALESCE(se.absence_class, 'genuine_absence') = 'genuine_absence')"


def cell_status(parameter_id: int, identity: str = None, icf: str = None, needs: str = None,
                jurisdiction: str = None, language: str = None) -> dict:
    """Where one cell stands, stage by stage, read from the tables and nothing else (T-034).

    For a parameter, and optionally a lens, a jurisdiction and a language, each stage reports four lists of
    row ids: `held` (what is there), `examined_empty` (looked at and found nothing), `never_examined` (not
    looked at) and `owed` (what the record says is still to be done). Every list is computed from the live
    tables and views (`v_research_scope`, `v_scan_ledger`, `v_live_lens_links`, ...), never typed, so a run
    started mid-pipeline can read what to skip and what to do. Read-only: nothing is written.

    A pair's scope is reported as it stands in `lang_jur_map.scope_status`: a NULL is reported as
    `scope_unrecorded` (owed, as `v_research_scope` reads it), never as in scope or out of it."""
    given = {"identity_code": identity, "icf_code": icf, "needs_code": needs}
    lens = {k: v for k, v in given.items() if v}
    with connect(readonly=True) as conn:
        param = conn.execute("SELECT parameter_id, status FROM base_parameters WHERE parameter_id=?",
                             (parameter_id,)).fetchone()
        if param is None:
            raise Refusal(f"cell-status: parameter_id {parameter_id}: no such parameter. List them with SELECT "
                          f"parameter_id FROM base_parameters.")
        for col, (tbl, key) in _LENS_COLUMNS.items():
            if lens.get(col) and not dbcore.exists(conn, tbl, key, lens[col]):
                raise Refusal(f"cell-status: {col} {lens[col]!r} is not in {tbl}. List the codes with SELECT "
                              f"{key} FROM {tbl}.")
        ids = lambda sql, *a: [r[0] for r in conn.execute(sql, a)]          # noqa: E731
        # A sub-national code counts toward its country everywhere coverage is read (the map is keyed on the country), so
        # the cell is asked about, and every row compared, at the country level.
        _parents = {r[0]: r[1] for r in conn.execute(
            "SELECT jurisdiction_code, parent_code FROM base_jurisdictions WHERE parent_code IS NOT NULL")}
        roll = lambda j: _parents.get(j, j)          # noqa: E731
        if jurisdiction:
            dbcore.check_jurisdiction(jurisdiction, "cell-status --jurisdiction")
            jurisdiction = roll(jurisdiction)
        lang = _check_language(conn, language, "cell-status") if language else None
        families = dbcore.lens_families(conn, lens)
        # ---- research: the searches logged against this parameter, and the pairs the scope owes ----------
        pj = "COALESCE(b.parent_code, se.jurisdiction)"
        # Searches are keyed on a SLUG (most rows have no parameter_id): a parameter's searches are those logged against
        # it directly and those logged against any slug its figures carry.
        slugs = ids("SELECT DISTINCT slug FROM source_value_extractions WHERE parameter_id = ? AND slug IS NOT NULL "
                    "AND retired_at IS NULL", parameter_id)
        sfilter = (f"(se.parameter_id = ?{' OR se.slug IN (' + ','.join('?' * len(slugs)) + ')' if slugs else ''})"
                   + (f" AND {pj} = ?" if jurisdiction else "")
                   + (" AND UPPER(se.language) = ?" if lang else ""))
        sargs = [parameter_id, *slugs] + ([jurisdiction] if jurisdiction else []) + ([lang] if lang else [])
        base = ("SELECT se.exec_id FROM search_executions se LEFT JOIN base_jurisdictions b "
                "ON b.jurisdiction_code = se.jurisdiction WHERE " + sfilter)
        searched = {(r[0], r[1]) for r in conn.execute(
            f"SELECT UPPER(se.language), {pj} FROM search_executions se LEFT JOIN base_jurisdictions b "
            f"ON b.jurisdiction_code = se.jurisdiction WHERE {sfilter} AND {_SEARCH_RAN}", sargs)}
        pairs = [dict(r) for r in conn.execute("SELECT language, jurisdiction, role, scope_status FROM lang_jur_map "
                                               "ORDER BY language, jurisdiction")
                 if (not jurisdiction or r["jurisdiction"] == jurisdiction) and (not lang or r["language"] == lang)]
        unsearched = [p for p in pairs if (p["language"], p["jurisdiction"]) not in searched]
        # A search that found results holds them, screened, whether or not one was admitted; only a search that ran and
        # found nothing is examined and empty; one whose query failed searched nothing and is owed (premise check F41,
        # F42; OD-138 (4)). `found_none_admitted` is the part of `held` whose results were screened and none admitted.
        found = " AND (se.results_found > 0 OR se.results_admitted > 0)"
        research = {
            "held": ids(base + f" AND {_SEARCH_RAN}" + found, *sargs),
            "found_none_admitted": ids(base + f" AND {_SEARCH_RAN}" + found + " AND se.results_admitted = 0", *sargs),
            "examined_empty": ids(base + f" AND {_SEARCH_RAN} AND se.results_found = 0 AND se.results_admitted = 0", *sargs),
            "never_examined": {"deferred_searches": ids(base + " AND se.deferred_reason IS NOT NULL", *sargs),
                               "pairs_scoped_out": [f"{p['language']}/{p['jurisdiction']}" for p in unsearched
                                                    if p["scope_status"] == "scoped-out"]},
            "owed": {"searches_failed": ids(base + " AND se.deferred_reason IS NULL AND NOT " + _SEARCH_RAN, *sargs),
                     "pairs_in_scope": [f"{p['language']}/{p['jurisdiction']}" for p in unsearched
                                        if p["scope_status"] == "in-scope"],
                     "scope_unrecorded": [f"{p['language']}/{p['jurisdiction']}" for p in unsearched
                                          if p["scope_status"] is None]}}
        # ---- evidence and judgment: the extractions of this parameter, and the scan ledger ----------------
        ex_sql, ex_args = ("SELECT e.extraction_id FROM source_value_extractions e WHERE e.parameter_id = ? "
                           "AND e.retired_at IS NULL"), [parameter_id]
        if jurisdiction:
            ex_sql += (" AND COALESCE((SELECT parent_code FROM base_jurisdictions WHERE jurisdiction_code = e.jurisdiction), "
                       "e.jurisdiction) = ?"); ex_args.append(jurisdiction)
        for col, val in lens.items():
            # the identity and ICF lenses count through parent_code, as the engine gathers a cell's figures (T-055, OD-75)
            ex_sql += (f" AND EXISTS (SELECT 1 FROM v_live_lens_links l WHERE l.extraction_id = e.extraction_id "
                       f"AND l.{col} IN {dbcore.family_sql(conn, col)})"); ex_args.append(val)
        extractions = ids(ex_sql + " ORDER BY e.extraction_id", *ex_args)
        scan = lambda *st: ids("SELECT ref_id FROM v_scan_ledger WHERE parameter_id = ? AND status IN (%s) ORDER BY ref_id"  # noqa: E731
                               % ",".join("?" * len(st)), parameter_id, *st)
        evidence = {"held": scan("EXTRACTED", "STATED-ABSENT"), "examined_empty": scan("READ-NOTHING-FOUND"),
                    "never_examined": scan("NOT-READ"), "owed": {"read_in_part_only": scan("READ-PARTIAL"),
                                                                 "reread_flagged": _reread_flagged(conn, parameter_id)}}
        qs = ",".join("?" * len(extractions)) or "NULL"
        if lens or jurisdiction:
            # `held` is narrowed to the sources of the figures that survived the filter; the other three lists are per
            # (source, parameter) in the scan ledger and are NOT narrowed by a lens or a jurisdiction.
            _kept = set(ids(f"SELECT DISTINCT ref_id FROM source_value_extractions WHERE extraction_id IN ({qs})", *extractions))
            evidence["held"] = [r for r in evidence["held"] if r in _kept]
            evidence["not_narrowed"] = ["examined_empty", "never_examined", "owed"]
        # the figures of the cell whose claim_text is owed or due an English translation at judgment (premise check F10,
        # the cell-status half; OD-145 "Translate first, then judge"); a request into another language is not judgment's
        _cell, _en = {str(x) for x in extractions}, _check_language(conn, "EN", "cell-status")
        judgment = {"held": extractions, "examined_empty": [], "never_examined": [],
                    "owed": {"open_follow_ups": ids(f"SELECT follow_up_id FROM extraction_follow_ups WHERE resolved_at "
                                                    f"IS NULL AND extraction_id IN ({qs}) ORDER BY follow_up_id", *extractions),
                             "translations_due": sorted({int(t["source_row_key"]) for t in translations_due("judgment")
                                                         if t["source_table"] == "source_value_extractions"
                                                         and t["source_column"] == "claim_text"
                                                         and t["target_language"] == _en and t["source_row_key"] in _cell}),
                             # the figures the engine excludes because their source records no language
                             # (assess_cell.unusable_figures): owed `amend-source --field lang_detected`, read from the
                             # bytes, before any translation can be asked for (PR-1 adversarial finding 7)
                             "languages_unrecorded": ids(
                                 "SELECT x.extraction_id FROM source_value_extractions x JOIN evidence_sources s USING "
                                 f"(ref_id) WHERE x.extraction_id IN ({qs}) AND TRIM(COALESCE(s.lang_detected, '')) = '' "
                                 "ORDER BY x.extraction_id", *extractions)}}
        # ---- synthesis: what weighs these figures together, and the gaps still open on the parameter -------
        synthesis = {"held": {"conflicts": ids("SELECT conflict_id FROM conflicts WHERE parameter_id = ? ORDER BY conflict_id", parameter_id),
                              "connections": ids("SELECT DISTINCT ct.con_id FROM connection_targets ct JOIN connections c USING (con_id) "
                                              "WHERE ct.parameter_id = ? AND c.retired_at IS NULL ORDER BY ct.con_id", parameter_id)},
                     "examined_empty": [], "never_examined": [],
                     "owed": {"open_gaps": [r["gap_id"] for r in conn.execute(
                         "SELECT gap_id, identity_code, icf_code, needs_code, jurisdiction, language FROM gaps "
                         "WHERE parameter_id = ? AND status LIKE 'OPEN%' ORDER BY gap_id", (parameter_id,))
                         if _gap_applies(r, lens, jurisdiction, lang, families, roll)]}}
        # ---- specification: the live determination(s) of the cell, their history, and the open gates ------
        sp = "SELECT specification_id FROM specifications WHERE parameter_id = ?" + "".join(f" AND {c} = ?" for c in lens)
        sp_args = [parameter_id, *lens.values()]
        _lensed = lambda r: not dbcore.lens_differs(r, lens, families)          # noqa: E731
        gates = [r["gate_id"] for r in conn.execute(
            "SELECT gate_id, identity_code, icf_code, needs_code FROM v_open_determination_gates "
            "WHERE parameter_id = ? ORDER BY gate_id", (parameter_id,)) if _lensed(r)]
        specification = {"held": [{"specification_id": r[0], "state": r[1]} for r in conn.execute(
                             sp.replace("SELECT specification_id", "SELECT specification_id, state")
                             + " AND retired_at IS NULL ORDER BY specification_id", sp_args)],
                         "retired": ids(sp + " AND retired_at IS NOT NULL ORDER BY specification_id", *sp_args),
                         "examined_empty": [], "never_examined": [], "owed": {"open_gates": gates}}
    return {"parameter_id": parameter_id, "parameter_status": param["status"], "lens": lens,
            "jurisdiction": jurisdiction, "language": lang,
            "stages": {"research": research, "evidence": evidence, "judgment": judgment, "synthesis": synthesis,
                       "specification": specification},
            "note": "Lists are row ids read from the live tables. `scope_unrecorded` pairs are owed until a scope is "
                    "recorded (set-pair-scope); render holds no rows of its own."}


def get_coverage_completeness(slug: str) -> dict:
    """Coverage for a slug, answered from the search LOG.

    This used to count non-NOT-RUN cells in the frozen grids, which is how a slug
    could report 14 jurisdictions searched against 0 logged searches. The grids
    are hand-kept and were never reconciled against the log; the log is the only
    store that can show its work.

    """
    with connect(readonly=True) as conn:
        if not dbcore.exists(conn, "slugs", "slug", slug):
            # Zeros for a slug that does not exist read as "nothing searched" (2026-11-06).
            raise Refusal(f"coverage: {slug!r} is not in slugs. Nothing to report.")
        _slug = conn.execute("SELECT status, merged_into FROM slugs WHERE slug=?", [slug]).fetchone()
        jur = conn.execute(
            "SELECT COUNT(DISTINCT COALESCE(b.parent_code, se.jurisdiction)) AS n "
            "FROM search_executions se LEFT JOIN base_jurisdictions b "
            "ON b.jurisdiction_code = se.jurisdiction "
            "WHERE se.slug=? AND se.jurisdiction IS NOT NULL AND se.deferred_reason IS NULL",
            [slug]).fetchone()["n"]
        deferred = conn.execute(
            "SELECT COUNT(*) AS n FROM search_executions "
            "WHERE slug=? AND deferred_reason IS NOT NULL", [slug]).fetchone()["n"]
        # WHAT IS OWED has ONE home, the view v_research_scope (every lang_jur_map row not
        # recorded `scoped-out`; a NULL scope_status is owed). v_coverage_priority reads the
        # same view, so "required", "unsearched" and "searched" are three readings of one
        # set and cannot disagree. Until 2026-11-06 this function read the column itself and
        # treated NULL as "not recorded", so marking four languages `scoped-out` emptied the
        # requirement and the slug read required 0/0, complete true (R2-1). Derive today's
        # figure, never quote it: SELECT COUNT(*) FROM v_research_scope.
        #
        # A map jurisdiction the declared vocabulary (base_jurisdictions, I7)
        # refuses can never be logged, so it stays owed -- hence unsearched, hence `complete`
        # stays false -- and is NAMED so the two homes' disagreement is visible (owner question 5).
        # `complete` also needs a non-empty requirement: an empty one examined nothing.
        required = [(r["language"], r["jurisdiction"]) for r in conn.execute(
            "SELECT language, jurisdiction FROM v_research_scope ORDER BY 1, 2")]
        unsearched = [[r["language"], r["jurisdiction"]] for r in conn.execute(
            "SELECT language, jurisdiction FROM v_coverage_priority WHERE slug=? ORDER BY 1, 2",
            [slug])]
        # SEARCHED IS READ FROM THE LOG, not taken as required-minus-unsearched: the view lists
        # unsearched pairs only for the slugs it covers, so for any other slug that subtraction
        # reads every pair searched and `complete` true over a slug nothing was logged for.
        # Same anti-join as the view (migration 137): a row that RAN names the pair; a deferred one (not run) does not.
        searched = conn.execute(
            "SELECT COUNT(*) AS n FROM v_research_scope v WHERE EXISTS (SELECT 1 FROM "
            "search_executions se LEFT JOIN base_jurisdictions b "
            f"ON b.jurisdiction_code = se.jurisdiction WHERE se.slug=? AND {_SEARCH_RAN} "
            "AND COALESCE(b.parent_code, se.jurisdiction) = v.jurisdiction "
            "AND UPPER(se.language) = v.language)", [slug]).fetchone()["n"]
        # A search is a search whatever its spelling: the log holds `en` beside `EN`.
        outside = conn.execute(
            "SELECT COUNT(*) AS n FROM search_executions se LEFT JOIN base_jurisdictions b "
            "ON b.jurisdiction_code = se.jurisdiction WHERE se.slug=? "
            "AND se.deferred_reason IS NULL AND NOT EXISTS (SELECT 1 FROM v_research_scope v "
            "WHERE v.jurisdiction = COALESCE(b.parent_code, se.jurisdiction) "
            "AND v.language = UPPER(se.language))",
            [slug]).fetchone()["n"]
        lang = conn.execute(
            "SELECT COUNT(DISTINCT UPPER(language)) AS n FROM search_executions "
            "WHERE slug=? AND deferred_reason IS NULL", [slug]).fetchone()["n"]
    unreachable = sorted({j for _, j in required if not dbcore.jurisdiction_declared(j)})
    return {
        "slug": slug,
        "pairs_required": len(required),
        "pairs_searched": searched,
        "pairs_unsearched": unsearched,
        "jurisdictions_required": len({j for _, j in required}),
        "languages_required": len({l for l, _ in required}),
        "jurisdictions_searched": jur,
        "languages_searched": lang,
        "searches_outside_scope": outside,
        "searches_deferred_with_reason": deferred,
        "jurisdictions_unreachable": unreachable,
        **({"unreachable_note": "owed by lang_jur_map, not held by base_jurisdictions: "
            "owner question 5 of the 2026-11-06 round-3 adjudication"} if unreachable else {}),
        # A slug outside ACTIVE/STUB owes nothing (R3-17): the survivor owes it. Without these
        # keys a MERGED slug read "70 pairs required, 0 searched" -- debt no search can pay.
        "slug_status": _slug["status"],
        "merged_into": _slug["merged_into"],
        **({"owes_searches": False} if _slug["status"] not in ("ACTIVE", "STUB") else {}),
        "complete": bool(required) and not unsearched and searched == len(required),
    }


# ── CO-0009 Phase 1 Session 1b additions ──────────────────────────────────

import re as _re


def next_conf_id() -> str:
    with connect(readonly=True) as conn:
        row = conn.execute(
            "SELECT conflict_id FROM conflicts "
            "WHERE conflict_id GLOB 'CONF-[0-9]*' "
            "ORDER BY CAST(SUBSTR(conflict_id,6) AS INTEGER) DESC LIMIT 1"
        ).fetchone()
    if not row:
        return "CONF-0001"
    return f"CONF-{int(row['conflict_id'].split('-')[1]) + 1:04d}"


_CONFLICT_SIDES = ("a", "b")


def insert_conflict(data: dict, session: str, dry_run: bool = False) -> str:
    """Record that two groups pull one parameter in opposite directions (the conflict mapper's row).

    EACH SIDE IS A GROUP IN THE THREE DISABILITY LENSES (owner ruling 2026-08-28: identity, ICF, access need; D-0182 at
    least one; migration 174, premise check F53): `identity_code_a`, `icf_code_a`, `needs_code_a` and the same for
    `_b`, from `--identity-a/--icf-a/--needs-a` and `-b`. Each code is checked under the flag the operator typed, before
    the sides are ordered (R3-14). `ALL` is not an identity (OD-31: a scope marker): a side not restricted by identity
    names its ICF code or access need and leaves the identity blank. THE PAIR IS UNORDERED, so the writer orders the two
    sides (rule 8: derive what the machine can; the table's CHECK holds the order) and refuses only what no order can
    fix: a side against itself."""
    data = dict(data)
    if not (data.get("domain") or "").strip():
        raise Refusal("--domain is blank: name the parameter's domain in the skill's own words "
                      "(prose label; the key is --parameter-id). Nothing was written.")
    sides = {}
    with connect(readonly=True) as _c:
        for side in _CONFLICT_SIDES:
            codes = []
            for col in _LENS_COLUMNS:
                code = (data.pop(f"{col}_{side}", None) or "").strip() or None
                flag = f"--{col.split('_')[0]}-{side}"
                if code == dbcore.SCOPE_MARKER_IDENTITY and col == "identity_code":
                    _dn = _c.execute("SELECT display_name FROM base_taxonomy_identity WHERE identity_code=?",
                                     (code,)).fetchone()
                    raise Refusal(f"{flag} {code} is a scope marker, not a group"
                                  + (f" (base_taxonomy_identity says: {_dn[0]!r})" if _dn else "")
                                  + ": a conflict is between two groups (OD-31). A side not restricted by identity "
                                    f"names its ICF code or access need (--icf-{side}, --needs-{side}) and leaves "
                                    f"{flag} out. Nothing was written.")
                if code is not None:
                    try:
                        _require_lens_code(_c, col, code)
                    except Refusal as exc:
                        raise Refusal(f"add-conflict {flag}: {exc} List the codes: SELECT * FROM "
                                      f"{_LENS_COLUMNS[col][0]}. Nothing was written.") from None
                codes.append(code)
            if not any(codes):
                raise Refusal(f"side {side} names no group: give at least one of --identity-{side}, --icf-{side} and "
                              f"--needs-{side} (the three disability lenses, owner ruling 2026-08-28; at least one, "
                              f"D-0182). Nothing was written.")
            sides[side] = tuple(codes)
    if sides["a"] == sides["b"]:
        raise Refusal(f"the two sides name the same group ({', '.join(c for c in sides['a'] if c)}): a conflict is "
                      f"between two groups, not one and itself. Nothing was written.")
    for side, codes in zip(_CONFLICT_SIDES, sorted(sides.values(), key=lambda t: tuple(c or "" for c in t))):
        data.update({f"{col}_{side}": code for col, code in zip(_LENS_COLUMNS, codes)})
    if data.get("parameter_id") is None:
        raise Refusal("--parameter-id is required: a conflict is keyed on the parameter the two "
                      "groups pull in opposite directions on (base_parameters.parameter_id; "
                      "migration 122). The domain label describes it; the key joins it.")
    row = {**data, **audit(session)}
    with connect(dry_run) as conn:
        _pst = conn.execute("SELECT status FROM base_parameters WHERE parameter_id=?",
                            (data["parameter_id"],)).fetchone()
        if _pst is None or _pst[0] != "active":
            raise Refusal(f"--parameter-id {data['parameter_id']} is "
                          f"{'not a parameter' if _pst is None else _pst[0]}; a conflict is "
                          f"keyed on an active parameter. Nothing was written.")
        # conflicts.status happens to share its vocabulary with decisions.status; this
        # writer INSERTs into conflicts, so that is the CHECK it validates against
        # (rule 8: derive from the column the writer actually writes, not whichever
        # column a value-set match finds first).
        dbcore.check_declared(conn, "conflicts", "status", data.get("status"),
                              "insert_conflict")
        # gap_id and parameter_id are foreign keys (migration 121): refused by name, not left
        # to SQLite's bare constraint failure. The lens codes were checked above, before the sort.
        for col in ("gap_id", "parameter_id"):
            dbcore.fk_declared(conn, "conflicts", col, data.get(col), f"add-conflict {col}")
        _keys = [f"{col}_{side}" for side in _CONFLICT_SIDES for col in _LENS_COLUMNS]
        _held = conn.execute(
            "SELECT conflict_id FROM conflicts WHERE parameter_id=? AND "
            + " AND ".join(f"{k} IS ?" for k in _keys),
            (data["parameter_id"], *(data[k] for k in _keys))).fetchone()
        if _held:
            # idx_conflicts_dedup (migration 174) says the same in SQLite's words.
            raise Refusal(f"{_held[0]} already records the conflict between these two groups on parameter "
                          f"{data['parameter_id']}. Update it (db.py update-conflict); one conflict per parameter "
                          f"and pair. Nothing was written.")
        cols = ", ".join(row)
        ph   = ", ".join(["?"] * len(row))
        conn.execute(f"INSERT INTO conflicts ({cols}) VALUES ({ph})", list(row.values()))
    return data["conflict_id"]


def update_conflict(conflict_id: str, session: str,
                    status: str = None, resolution: str = None,
                    evidence: str = None, gap_id: str = None,
                    dry_run: bool = False):
    u    = _upd(session)
    sets = [f"updated_at=?", f"updated_by_session=?"]
    vals = [u["updated_at"], u["updated_by_session"]]
    if status is not None:
        sets.append("status=?");     vals.append(status)
    if resolution is not None:
        sets.append("resolution=?"); vals.append(resolution)
    if evidence is not None:
        sets.append("evidence=?");   vals.append(evidence)
    if gap_id is not None:
        sets.append("gap_id=?");     vals.append(gap_id)
    vals.append(conflict_id)
    with connect(dry_run) as conn:
        if not dbcore.exists(conn, "conflicts", "conflict_id", conflict_id):
            raise Refusal(f"update-conflict: {conflict_id} is not a conflict. Nothing was written. "
                          f"`db.py conflicts` lists the ids; `db.py add-conflict` writes a new one.")
        if status is not None:
            dbcore.check_declared(conn, "conflicts", "status", status, "update_conflict")
        # Named, not the bare FOREIGN KEY constraint failed a walk-through met on GAP-99999.
        dbcore.fk_declared(conn, "conflicts", "gap_id", gap_id, "update-conflict --gap-id")
        conn.execute(
            f"UPDATE conflicts SET {', '.join(sets)} WHERE conflict_id=?", vals
        )


def get_conflicts(domain: str = None,
                  status: str = None, summary: bool = False,
                  parameter_id: int = None) -> list | dict:
    q     = "SELECT * FROM conflicts WHERE 1=1"
    params = []
    if domain:
        q += " AND domain=?";    params.append(domain)
    if status:
        q += " AND status=?";    params.append(status)
    if parameter_id is not None:
        q += " AND parameter_id=?"; params.append(parameter_id)
    q += " ORDER BY conflict_id"
    with connect(readonly=True) as conn:
        rows = [dict(r) for r in conn.execute(q, params).fetchall()]
    if summary:
        from collections import Counter
        return dict(Counter(r["status"] for r in rows))
    return rows


def delete_connection(con_id: str, reason: str, session: str, dry_run: bool = False):
    """Retire a connection IN PLACE (T-050, OD-29): the verb keeps its name, nothing is deleted.

    A connection is a data row under the owner's ruling of 2026-09-16 (retire in place, never hard-delete): the
    row and its targets stay, `retired_at`, `retired_by_session` and `retirement_reason` are set, and every reader
    that lists connections filters on `retired_at IS NULL`. A genuine deletion is an exception only the owner
    rules on. A target of a retired connection is retired through its pointer, so `connection_targets` is untouched.

    REFUSES an id that is not a connection (T-006): the UPDATE would match nothing for a mistyped id, and the
    verb used to answer `{"deleted": ...}` all the same, so a session believed the wrong link was gone while it
    was still there. The id is looked up in `connections` itself, so `connection_targets` rows with no
    connection (not constructible through db.py) are refused too. Also REFUSES a blank reason and a connection
    that is already retired (the first reason is the record)."""
    reason = dbcore.require_reason(reason, f"delete-connection {con_id!r}",
                                   "A retirement that cannot say why erases a claim without a trace.")
    with connect(dry_run) as conn:
        if not dbcore.exists(conn, "connections", "con_id", con_id):
            raise Refusal(f"delete-connection: {con_id!r} is not a connection. Nothing was written. "
                          f"`db.py connections` lists the live ids (a retired connection stays a row and is not listed).")
        was = conn.execute("SELECT retired_at FROM connections WHERE con_id=?", [con_id]).fetchone()[0]
        if was is not None:
            raise Refusal(f"delete-connection: {con_id} is already retired (since {was}); its first reason stands. "
                          f"Nothing was written.")
        stamp = dbcore.now()
        conn.execute("UPDATE connections SET retired_at=?, retired_by_session=?, retirement_reason=?, "
                     "updated_at=?, updated_by_session=? WHERE con_id=?",
                     [stamp, dbcore.session_stem(session), reason, stamp, dbcore.session_stem(session), con_id])


# --- CLI ---


def _add_lens_flags(p):
    """The three repeatable lens flags and their one warrant, for add-extraction and derive-extraction
    (a figure's lens is a set of links, OR-1c; argparse's default keeps only the last of a repeated flag)."""
    p.add_argument("--identity", action="append", help="base_taxonomy_identity.identity_code (repeatable)")
    p.add_argument("--icf", action="append", help="base_icf.icf_code — a real ICF b/d code (repeatable)")
    p.add_argument("--needs", action="append", help="access_needs.need_code (repeatable)")
    p.add_argument("--lens-basis", dest="lens_basis", choices=_lens_basis_choices(),
                   help="REQUIRED with any lens flag. Why the figure is stated in these groups (live "
                        "vocabulary, read from extraction_lens_links.basis's own CHECK): the figure's own "
                        "words name them, its heading does, its study's participants are them, or its "
                        "context warrants them by your judgment (any tier; owner 2026-12-14). A code "
                        "with a different warrant is added afterwards with add-lens-link.")
    p.add_argument("--lens-basis-text", dest="lens_basis_text",
                   help="REQUIRED with any lens flag. The exact words that warrant the links; found in the "
                        "figure's own words or its source's saved file, or refused.")
    p.add_argument("--lens-basis-reason", dest="lens_basis_reason",
                   help="With --lens-basis context only: your judgment, in words, of why the figure's context "
                        "warrants the links ('typically concerns wheelchair users'); --lens-basis-text then holds "
                        "the source's words that state the context.")
    p.add_argument("--lens-connection-ref", dest="lens_connection_ref",
                   help="With --lens-basis context only, optional: the ref_id of a recorded source that "
                        "establishes the connection between the groups and the figure. Without it the links are "
                        "THIN: nothing recorded establishes the connection, a call for targeted research and "
                        "connection mining (owner 2026-12-14), and a value shown only through them takes the "
                        "warning marker.")


def _vocab_help(column: str) -> str:
    """An extraction_relations vocabulary for --help, read from the column's own CHECK.
    `add-extraction`'s aligned flags cannot take `choices=` because each also admits the
    placeholder '-' (or 'none'); None-safe, because an unreadable database must not make
    `--help` fail (dbcore.schema_choices returns None)."""
    vals = dbcore.schema_choices("extraction_relations", column)
    return "{" + ", ".join(vals) + "}" if vals else f"the extraction_relations.{column} CHECK values"


def main():
    global _ARGS
    parser = dbcore.RecordingArgumentParser(
        description="Guidebook SQLite data layer CLI"
    )
    sub = parser.add_subparsers(dest="command")

    # init — RETIRED 2026-08-15 with scripts/init_db.py (owner approval of the
    # Tier-1 batch). It applied migration 001 only, so it never produced a
    # working database; `migrate_db.py --rebuild` is the real path and is what
    # CLAUDE.md §4 already tells readers to use instead. (Pointer corrected
    # 2026-08-22, was §10.)

    # migrate
    sub.add_parser("migrate", help="Run pending schema migrations")

    # gaps
    p_gaps = sub.add_parser("gaps", help="Query gaps")
    p_gaps.add_argument("--priority", choices=dbcore.schema_choices("gaps", "priority"))
    p_gaps.add_argument("--status")
    p_gaps.add_argument("--closed", action="store_true",
                        help="List the CLOSED gaps instead, with resolved_at, resolved_by_session, resolution_kind "
                             "and resolution_ref (NULL on a gap closed with no resolution recorded)")

    # connections
    p_conn = sub.add_parser("connections", help="Query connections")
    p_conn.add_argument("--status")
    p_conn.add_argument("--confidence")
    p_conn.add_argument("--summary", action="store_true")

    # is-mined
    p_mined = sub.add_parser("is-mined", help="Check mining status")
    p_mined.add_argument("--slug", required=True)
    p_mined.add_argument("--ref", required=True)

    # log-mining
    p_logm = sub.add_parser("log-mining", help="Log citation mining")
    p_logm.add_argument("--slug", required=True)
    p_logm.add_argument("--ref", required=True)
    p_logm.add_argument("--direction", required=True,
                        choices=["backward", "forward"])
    p_logm.add_argument("--deferred-reason", dest="deferred_reason",
                        help="Why this anchor was NOT mined -- DELIBERATELY NOT SEARCHED "
                             "(R6). Never a findings channel: if the pass RAN, use --notes.")
    p_logm.add_argument("--notes",
                        help="What a pass that RAN found, including nothing. Writes "
                             "citation_mining.notes, which existed with no writer until "
                             "2026-09-18. APPENDS -- it never overwrites an earlier "
                             "pass's note. Mutually exclusive with --deferred-reason.")
    p_logm.add_argument("--discharge-deferral", dest="discharge_deferral",
                        action="store_true",
                        help="Assert that the deferral standing on this row belongs to "
                             "the direction just run, and clear it (its text is carried "
                             "into notes, never destroyed). NOT automatic, and that is "
                             "the point: deferred_reason is ONE column while backward "
                             "and forward are TWO, so a backward pass cannot tell "
                             "whether the standing deferral was its own. Without this "
                             "flag the deferral stands and the result says so.")
    p_logm.add_argument("--status", dest="mining_status",
                        help="citation_mining_status to set on the source. Live "
                             "vocabulary from the column's own CHECK. Derived when "
                             "omitted: 'deferred' with --deferred-reason, 'mined' "
                             "otherwise -- so an executed zero-yield pass (--notes) "
                             "derives 'mined', which is the 2026-09-18 ruling that "
                             "executed IS mined. This help said \"'mined' with "
                             "connections, 'deferred' without\" until that day, which "
                             "described neither the code nor the ruling.")
    p_logm.add_argument("--session", required=True)
    p_logm.add_argument("--dry-run", action="store_true")

    # ---- ACT 2 (2026-08-25): the tables the CLI could not write ----
    p_cand = sub.add_parser("add-candidate", help="Stage a screened candidate (search_candidates)")
    p_cand.add_argument("--exec-id", type=int)
    p_cand.add_argument("--found-under-slug",
                        help="required unless --exec-id names a search that has no slug")
    p_cand.add_argument("--suggested-slug")
    p_cand.add_argument("--disposition", required=True,
                        choices=dbcore.schema_choices("search_candidates", "disposition"),
                        help="Live vocabulary, derived from the table; not a list in this file")
    p_cand.add_argument("--title", required=True)
    p_cand.add_argument("--locator")
    p_cand.add_argument("--locator-status")
    p_cand.add_argument("--tier-guess", type=int)
    p_cand.add_argument("--harm-finding", type=int, default=0, choices=[0, 1])
    p_cand.add_argument("--why-not-admitted",
                        help="Why it was set aside; required with --disposition OUT-OF-SCOPE or EXHAUSTED (OM-11:8)")
    p_cand.add_argument("--notes")
    # RC1 (DR-2026-09-26 2.2c/d). The path of the payload the candidate appeared
    # in -- or a tracked file under transcripts/, for a route that was never
    # persisted (exec 100's TRANSCRIPT-ONLY shape).
    p_cand.add_argument("--surfaced-in", required=True,
                        help="retrieval-log/<session>/<file> (must already be a "
                             "search_execution_artefacts row for --exec-id), or a "
                             "tracked transcripts/ file")
    p_cand.add_argument("--surfaced-quote",
                        help="a verbatim string from --surfaced-in, required only "
                             "when locator carries no single DOI")
    p_cand.add_argument("--session", required=True)
    p_cand.add_argument("--dry-run", action="store_true")

    p_epm = sub.add_parser("add-population-match",
                           help="Grade population-of-study vs population-served (R13)")
    p_epm.add_argument("--ref-id", required=True)
    p_epm.add_argument("--target-population", required=True)
    p_epm.add_argument("--study-population")
    p_epm.add_argument("--sample-size", type=int)
    p_epm.add_argument("--match-grade", required=True,
                       choices=dbcore.schema_choices("evidence_population_match", "match_grade"),
                       help="Live vocabulary, read from the column's own CHECK")
    p_epm.add_argument("--mismatch-note")
    p_epm.add_argument("--gap-id")
    p_epm.add_argument("--session", required=True)
    p_epm.add_argument("--dry-run", action="store_true")

    p_econ = sub.add_parser("add-economics-entry", help="Record a Part-13 economics finding")
    p_econ.add_argument("--entry-id", required=True)
    p_econ.add_argument("--pillar", required=True)
    p_econ.add_argument("--entry-type", required=True)
    p_econ.add_argument("--ref-id", help="Preferred. Bibliographic facts are reached through it")
    p_econ.add_argument("--source", help="Only for an entry with NO ref_id")
    p_econ.add_argument("--finding", required=True)
    p_econ.add_argument("--status", required=True)
    p_econ.add_argument("--value-numeric", type=float)
    p_econ.add_argument("--value-unit")
    p_econ.add_argument("--currency")
    p_econ.add_argument("--jurisdiction")
    p_econ.add_argument("--notes")
    p_econ.add_argument("--session", required=True)
    p_econ.add_argument("--dry-run", action="store_true")

    p_cs = sub.add_parser("add-case-study", help="Record a Part-12 case study")
    p_cs.add_argument("--case-study-id", required=True)
    p_cs.add_argument("--slug", required=True)
    p_cs.add_argument("--title", required=True)
    p_cs.add_argument("--building-type", required=True)
    p_cs.add_argument("--location", required=True)
    p_cs.add_argument("--year", type=int)
    p_cs.add_argument("--harm-finding", type=int, default=0, choices=[0, 1])
    p_cs.add_argument("--status", required=True)
    p_cs.add_argument("--sources", help="Material with NO ref_id. A REF-NNNNN here is refused")
    p_cs.add_argument("--notes")
    p_cs.add_argument("--session", required=True)
    p_cs.add_argument("--dry-run", action="store_true")

    p_rcl = sub.add_parser("add-code-lead",
                           help="Record a code/standard lead (research_code_leads)")
    p_rcl.add_argument("--jurisdiction", required=True,
                       help="e.g. GB, DE, ISO. NOT NULL: a lead that cannot say where it "
                            "applies is not retrievable.")
    p_rcl.add_argument("--standard-name", required=True,
                       help="e.g. 'BS 8300-2:2018'. Keyed with --jurisdiction; restating "
                            "one standard per design parameter is refused, and so is a "
                            "name that differs from a held one only in case, spacing or "
                            "punctuation (see --distinct-from).")
    p_rcl.add_argument("--clause", help="R3's locator: clause/section/page, once retrieved")
    p_rcl.add_argument("--status", default="REFERENCE-ONLY",
                       choices=dbcore.schema_choices("research_code_leads", "status"),
                       help="Live vocabulary, derived from the table; not a list in this file")
    p_rcl.add_argument("--recovered-from")
    p_rcl.add_argument("--notes")
    p_rcl.add_argument("--distinct-from", type=int, action="append", default=None,
                       dest="distinct_from", metavar="LEAD_ID",
                       help="Repeatable. Admit a name that folds to the same key as this "
                            "held lead because they are genuinely different documents. "
                            "Requires --reason, which is appended to --notes.")
    p_rcl.add_argument("--reason",
                       help="Only with --distinct-from: why the near-identical names are "
                            "two documents.")
    p_rcl.add_argument("--session", required=True)
    p_rcl.add_argument("--dry-run", action="store_true")

    p_ucl = sub.add_parser("update-code-lead",
                           help="Move a code lead's status or clause, APPENDING a dated note "
                                "(R15: re-describe from the source)")
    p_ucl.add_argument("--lead-id", required=True, type=int)
    p_ucl.add_argument("--append-note", required=True, dest="append_note",
                       help="Appended as a dated UPDATED segment carrying any replaced "
                            "status or clause. The existing note is never rewritten.")
    p_ucl.add_argument("--status",
                       help="From the column's own CHECK; any move is allowed and ledgered")
    p_ucl.add_argument("--clause", help="R3's locator, replacing the held one")
    p_ucl.add_argument("--session", required=True)
    p_ucl.add_argument("--dry-run", action="store_true")

    p_cs = sub.add_parser("correct-source",
                          help="Rewrite bibliographic fields FROM THE LOGGED PAYLOAD")
    p_cs.add_argument("--ref-id", required=True)
    p_cs.add_argument("--contributor", action="append", dest="contributors",
                      help="Repeatable, 'Last|Given' or 'corp|Name': a co-researcher the source credits as a "
                           "contributor (owner 2026-12-14, \"Co-researchers as per academia\"). Refused unless the "
                           "name occurs in the bytes logged for the source")
    p_cs.add_argument("--field", action="append", dest="fields",
                      # DERIVED from _CORRECTABLE (rule 8). The list here was typed, and
                      # named seven fields while the writer accepted ten (2026-11-06).
                      help="Repeatable. One of: authors, " + ", ".join(sorted(_CORRECTABLE))
                           + ". There is NO flag for the VALUE — it comes from the payload.")
    p_cs.add_argument("--log-session",
                      help="retrieval-log session holding the payload to read (needed with --field)")
    p_cs.add_argument("--session", required=True)
    p_cs.add_argument("--dry-run", action="store_true")

    p_am = sub.add_parser("amend-search",
                          help="APPEND a dated correction to a logged search's findings_note, and "
                               "set the typed columns its flags name")
    p_am.add_argument("--exec-id", required=True, type=int)
    p_am.add_argument("--append-note", required=True, dest="append_note",
                      help="Appended after a '|| CORRECTED <date>:' marker. The existing "
                           "note is never rewritten -- R8 makes this log append-only.")
    # ADDED 2026-09-18 (batch 18), when R5 fired on a NON-ENGLISH search targeted as 'grey'.
    # That batch had targeted a Dutch 1981 research paper 'grey' because the item has no
    # DOI, and then had no way to correct it, because the log is append-only and
    # amend-search could append only PROSE.
    #
    # R5 NO LONGER READS THIS COLUMN (2026-10-02, process-gap remediation plan WP12). It
    # now fails a non-English ADMISSION filed evidence_type 'grey' that is a journal
    # article, names a journal or carries a DOI -- corrected with amend-source --field
    # evidence_type, not here -- and prints the non-English grey-target count as a
    # REPORTED line only. A target says what a search SOUGHT, and a non-English search may
    # honestly seek grey material. Use this flag to make a target TRUE, never to clear a
    # gate: batch 23 retargeted two grey searches to 'co1' to clear the old R5, which made
    # the column false (session record §2.5).
    #
    # Scoped to this one column on purpose: target_evidence_type classifies what was
    # SOUGHT, not what happened, so correcting it rewrites no history. The query text,
    # results_found and the findings note stay append-only, which is what R8 protects.
    p_am.add_argument("--set-target-evidence-type",
                      help="Correct a MISCLASSIFIED target_evidence_type. The replaced "
                           "value is appended to findings_note, so the correction is "
                           "itself logged rather than silent.")
    p_am.add_argument("--set-absence-class",
                      choices=dbcore.schema_choices("search_executions", "absence_class"),
                      help="R14: classify a zero-yield search (query-shape failure / wrong index / "
                           "genuine absence). Write-once; refused when the search found anything or is deferred.")
    p_am.add_argument("--set-deferred-reason",
                      help="OD-45: a search logged as run whose request returned no result list (blocked, "
                           "rate-limited, reset, a stub page) was not run. Records the failure in deferred_reason "
                           "(free text; the column has no CHECK). Write-once; refused when the search found or "
                           "admitted anything or carries an absence class.")
    p_am.add_argument("--set-harm-finding", action="store_true",
                      help="Raise harm_finding 0 -> 1. R7 makes harm first-class, so a "
                           "search logged with the flag down that did surface harm has an "
                           "incomplete record. Only rises; lowering is refused.")
    # RC5/RC1 (DR-2026-09-26 5.2d). History, through writers only -- never hand SQL.
    p_am.add_argument("--set-origin",
                      choices=dbcore.schema_choices("search_executions", "origin"),
                      help="Correct a row's origin. --set-origin adversarial-pass "
                           "with no --set-origin-pass-id is accepted here for history "
                           "that predates adversarial_passes; --append-note must say "
                           "why no pass id exists.")
    p_am.add_argument("--clear-target", action="store_true",
                      help="NULL target_tier/target_evidence_type/target_scope together "
                           "(2026-09-27, DR-2026-09-26 5.2d). Required before --set-origin "
                           "can move a row off 'planned' when any of the three is set; "
                           "combine both flags in one call.")
    p_am.add_argument("--set-mined-ref-id",
                      help="NULL -> a value only; refuses a mining_direction of none "
                           "and a value already set.")
    p_am.add_argument("--set-origin-pass-id", type=int,
                      help="NULL -> a value only; requires origin=adversarial-pass "
                           "(pass --set-origin too, or it must already be set).")
    p_am.add_argument("--add-result-artefact", action="append",
                      dest="add_result_artefacts",
                      help="repeatable; same refusal as log-search --result-artefact "
                           "(RC1, DR-2026-09-26 2.2b), for a payload fetched after "
                           "logging or history never linked at the time.")
    p_am.add_argument("--session", required=True)
    p_am.add_argument("--dry-run", action="store_true")

    p_ag2 = sub.add_parser("amend-gap",
                           help="APPEND a dated correction to a gap's description")
    p_ag2.add_argument("--gap-id", required=True)
    p_ag2.add_argument("--append-note", required=True, dest="append_note",
                       help="Appended after a '|| CORRECTED <date>:' marker. close-gap "
                            "records what resolved a gap (resolution_ref), not a correction of "
                            "its text, so this is the only way to correct a filed description.")
    p_ag2.add_argument("--session", required=True)
    p_ag2.add_argument("--dry-run", action="store_true")

    p_rca = sub.add_parser("reattribute-candidate",
                           help="Repoint a candidate at the search that surfaced it")
    p_rca.add_argument("--candidate-id", required=True, type=int)
    p_rca.add_argument("--exec-id", required=True, type=int,
                       help="The search that ACTUALLY surfaced it. Must already be "
                            "logged -- backfill it with log-search first if it was not.")
    p_rca.add_argument("--reason", required=True,
                       help="Why the original attribution was wrong. Carried into notes "
                            "with the old exec_id, so the move is itself on the record.")
    p_rca.add_argument("--surfaced-in",
                       help="RC1 (DR-2026-09-26 2.2d), same refusal as add-candidate. "
                            "NULL -> a value only; a value already set needs a new exec.")
    p_rca.add_argument("--surfaced-quote",
                       help="required only when the candidate's locator carries no "
                            "single DOI")
    p_rca.add_argument("--session", required=True)
    p_rca.add_argument("--dry-run", action="store_true")

    p_rap = sub.add_parser(
        "record-adversarial-pass",
        help="Record a completed antagonist pass and its findings block (RC4)")
    p_rap.add_argument("--subject-session", required=True,
                       help="Bare stem or .md form; the writer strips a trailing .md")
    p_rap.add_argument("--subject-commit", required=True,
                       help="The sha the reviewer read")
    p_rap.add_argument("--reviewer-transcript", required=True,
                       help="Tracked path under transcripts/")
    p_rap.add_argument("--author-transcript", required=True,
                       help="Tracked path under transcripts/; must differ from "
                            "--reviewer-transcript")
    p_rap.add_argument("--session", required=True)
    p_rap.add_argument("--dry-run", action="store_true")

    p_daf = sub.add_parser(
        "dispose-adversarial-finding",
        help="Set an adversarial finding's disposition (RC4)")
    p_daf.add_argument("--finding-id", required=True, type=int)
    p_daf.add_argument("--disposition", required=True,
                       choices=dbcore.schema_choices("adversarial_findings", "disposition"))
    p_daf.add_argument("--ref",
                       help="REPAIRED: a scripts/migrations/data_*.sql path. OWNER-RULED: "
                            "references/project-standards.md :: \"<verbatim quote>\", "
                            "occurring exactly once. Ignored for REJECTED/PROVISIONAL-DISPUTED, "
                            "which take --reason instead.")
    p_daf.add_argument("--reason",
                       help="Required for REJECTED and PROVISIONAL-DISPUTED.")
    p_daf.add_argument("--session", required=True)
    p_daf.add_argument("--dry-run", action="store_true")

    p_cap = sub.add_parser(
        "close-adversarial-pass",
        help="Close a pass once every lens is covered and at least one row SURVIVED (RC4)",
        description="Close a pass once every lens is covered and at least one row "
                    "SURVIVED (RC4). Do NOT use it on pass 1: the owner ruling of "
                    "2026-09-27 (second; references/project-standards.md, ACTION (2)) "
                    "holds pass 1 OPEN. Pass 2 was left open by its session "
                    "(sessions/session_2026-09-28-research-batch-21-selection.md); the "
                    "process-gap plan the owner approved on 2026-10-01 says not to close "
                    "it, citing that ruling, which names only pass 1. Nothing refuses "
                    "either; the operator is the gate.")
    p_cap.add_argument("--pass-id", required=True, type=int)
    p_cap.add_argument("--session", required=True)
    p_cap.add_argument("--dry-run", action="store_true")

    p_rc = sub.add_parser("resolve-candidate",
                          help="Close a staged candidate, re-describing it from the source (R15)")
    p_rc.add_argument("--candidate-id", required=True, type=int)
    p_rc.add_argument("--disposition", required=True,
                      choices=dbcore.schema_choices("search_candidates", "disposition"),
                      help="Live vocabulary, read from the column's own CHECK")
    p_rc.add_argument("--redescription", required=True,
                      help="What the SOURCE says, now that it has been read. Appended "
                           "after a RESOLVED marker; the staged hypothesis is kept.")
    p_rc.add_argument("--admitted-ref-id", dest="admitted_ref_id",
                      help="Required when --disposition ADMITTED")
    p_rc.add_argument("--suggested-slug", dest="suggested_slug",
                      help="REQUIRED with --disposition REHOME, refused otherwise: the slug "
                           "the candidate belongs under. Must be a filable (not MERGED) "
                           "slug other than the one it was found under; the replaced value "
                           "is recorded in the RESOLVED line.")
    p_rc.add_argument("--clear-suggested-slug", dest="clear_suggested_slug",
                      action="store_true",
                      help="Empty a stale suggested_slug (not with REHOME). The cleared "
                           "value is recorded in the RESOLVED line.")
    p_rc.add_argument("--why-not-admitted", dest="why_not_admitted",
                      help="REQUIRED with --disposition OUT-OF-SCOPE or EXHAUSTED unless the candidate already "
                           "records one: why it was set aside (F45)")
    p_rc.add_argument("--session", required=True)
    p_rc.add_argument("--dry-run", action="store_true")

    p_la = sub.add_parser("link-admission",
                          help="Record that an EXISTING search admitted a source -- only "
                               "when a resolved candidate already records both ends")
    p_la.add_argument("--exec-id", required=True, type=int)
    p_la.add_argument("--ref-id", required=True)
    p_la.add_argument("--reason", required=True,
                      help="Why the edge was not written when the search was logged. "
                           "Appended to the search's findings_note.")
    p_la.add_argument("--session", required=True)
    p_la.add_argument("--dry-run", action="store_true")

    p_ula = sub.add_parser("unlink-admission",
                           help="Retire a WRONG admission edge in place (the corrective half of "
                                "link-admission): the edge stays as a row with the reason and the "
                                "session; a re-admission is a new search (log-search)")
    p_ula.add_argument("--exec-id", required=True, type=int)
    p_ula.add_argument("--ref-id", required=True)
    p_ula.add_argument("--reason", required=True,
                       help="Why the edge is wrong. Stored in the edge's retirement_reason.")
    p_ula.add_argument("--session", required=True)
    p_ula.add_argument("--dry-run", action="store_true")

    p_apm = sub.add_parser("amend-population-match",
                           help="Re-grade an R13 match in place (a ruling, not a dissent -- "
                                "a dissent is a second add-population-match row)")
    p_apm.add_argument("--match-id", required=True)
    p_apm.add_argument("--match-grade", required=True,
                       choices=dbcore.schema_choices("evidence_population_match", "match_grade"),
                       help="Live vocabulary, read from the column's own CHECK")
    p_apm.add_argument("--reason", required=True,
                       help="Appended to mismatch_note with the grade it replaces")
    p_apm.add_argument("--session", required=True)
    p_apm.add_argument("--dry-run", action="store_true")

    p_amt = sub.add_parser("amend-term",
                           help="Replace a term's definition, scope_note or domain, recording the "
                                "value it replaces (canonical_en is not amendable)")
    p_amt.add_argument("--term-id", required=True)
    p_amt.add_argument("--field", required=True, choices=list(_AMENDABLE_TERM_FIELDS))
    p_amt.add_argument("--replacement", required=True)
    p_amt.add_argument("--reason", required=True)
    p_amt.add_argument("--session", required=True)
    p_amt.add_argument("--dry-run", action="store_true")

    p_ams = sub.add_parser("amend-source",
                           help="Correct a JUDGEMENT field on an evidence row, recording what was replaced")
    p_ams.add_argument("--ref-id", required=True)
    p_ams.add_argument("--field", required=True,
                       help="A judgement field, not a bibliographic one. Bibliographic "
                            "fields belong to correct-source and are refused here.")
    p_ams.add_argument("--replacement", required=True)
    p_ams.add_argument("--reason", required=True,
                       help="Why the previous text was wrong. Recorded in "
                            "metadata_integrity_detail with the replaced text.")
    p_ams.add_argument("--tier", type=int, default=None,
                       help="Optional with --field scope or --field evidence_type: the tier "
                            "moves to the one value the ratified ladder derives, in the "
                            "same statement, and a value that disagrees is refused. The "
                            "tier is never set on its own.")
    p_ams.add_argument("--scope", default=None,
                       help="Only with --field evidence_type: the scope the new tier is "
                            "derived from. Required when the new type spans more than one "
                            "tier; derived when it admits exactly one.")
    p_ams.add_argument("--co1-provenance", default=None,
                       help="Only with --field evidence_type --replacement co1, and "
                            "required there: the D-0178 warrant naming the co-production. "
                            "A move OFF co1 keeps the old warrant in the ledger and NULLs "
                            "the column.")
    p_ams.add_argument("--co1-source-type", default=None,
                       help="Only with --field evidence_type --replacement co1, and "
                            "required there: a member of schemas.enums.Co1SourceType. "
                            "grain_for grades a Co-1 source's grain from it.")
    p_ams.add_argument("--session", required=True)
    p_ams.add_argument("--dry-run", action="store_true")

    p_lss = sub.add_parser(
        "link-source-slug",
        help="Cross-file an ADMITTED source to an ADDITIONAL slug (R9)")
    p_lss.add_argument("--ref-id", required=True)
    p_lss.add_argument("--slug", required=True,
                       help="Target slug. Vocabulary is the slugs table's own.")
    p_lss.add_argument("--rationale", required=True,
                       help="WHICH CLAIM of this source bears on THIS slug. The "
                            "link is a judgement and the warrant is stored with it; "
                            "a link with no rationale cannot be told from a mis-file.")
    p_lss.add_argument("--local-ref-id",
                       help="The per-slug label. Optional: DERIVED from the slug's own "
                            "scheme when omitted. Give it where derivation refuses (a "
                            "slug whose labels mix schemes, GAP-013). A label another "
                            "ref_id holds on the slug is refused.")
    p_lss.add_argument("--session", required=True)
    p_lss.add_argument("--dry-run", action="store_true")

    p_sps = sub.add_parser(
        "supersede-source",
        help="Mark an admitted source SUPERSEDED BY another (a mirror, a DOI-less "
             "re-entry). Neither row is deleted; dependents are reported, not moved.")
    p_sps.add_argument("--ref-id", required=True, help="The source that stops counting")
    p_sps.add_argument("--by", required=True, help="The admitted source that replaces it")
    p_sps.add_argument("--reason", required=True,
                       help="Why these are one source. Appended to the superseded row's "
                            "notes as a dated SUPERSEDED line.")
    p_sps.add_argument("--session", required=True)
    p_sps.add_argument("--dry-run", action="store_true")

    p_ul = sub.add_parser("update-locator", help="Move a lead's status in the clue store")
    p_ul.add_argument("--ref-id", required=True)
    p_ul.add_argument("--status", required=True,
                      choices=dbcore.schema_choices("source_locators", "status"),
                      help="Live vocabulary, read from the column's own CHECK")
    p_ul.add_argument("--reason",
                      help="REQUIRED for SCREENED-OUT: why this lead was worked and "
                           "judged unacceptable. The judgement is what the work bought; "
                           "a lead dismissed with no record of why is indistinguishable "
                           "from one nobody examined.")
    p_ul.add_argument("--session", required=True)
    p_ul.add_argument("--dry-run", action="store_true")

    # retire-specification — the supersede path the owner ruled on 2026-09-16.
    p_rs = sub.add_parser("retire-specification",
                          help="Retire a determination in place so its cell can be determined again")
    p_rs.add_argument("--specification-id", required=True, type=int)
    p_rs.add_argument("--reason",
                      help="REQUIRED to retire: why this determination no longer stands. "
                           "The trigger on the table refuses without it.")
    p_rs.add_argument("--superseded-by", type=int,
                      help="The specification that replaced it. The engine writes this "
                           "pointer itself when the cell is determined again (T-011), so a "
                           "later call is needed only for a row it did not link: a "
                           "replacement that exists but is not the next determination.")
    p_rs.add_argument("--session", required=True)
    p_rs.add_argument("--dry-run", action="store_true")

    p_obs = sub.add_parser("observe-term",
                           help="Record that a source USES a phrase (evidence stage, D-0173)")
    p_obs.add_argument("--ref-id", required=True)
    p_obs.add_argument("--surface-form", required=True,
                       help="The phrase AS THE SOURCE WRITES IT. Not normalised, not "
                            "translated, not mapped to one of our terms.")
    p_obs.add_argument("--language", default="EN",
                       help="The language the phrase APPEARS IN, which need not be the "
                            "source's own language; one lang_jur_map holds (refused otherwise), "
                            "stored in the map's spelling")
    p_obs.add_argument("--locator",
                       help="R3: where in the source it appears. REQUIRED for a new "
                            "observation: an observation is one SIGHTING, keyed on the "
                            "phrase and its place (migration 102)")
    p_obs.add_argument("--context-quote",
                       help="REQUIRED for a new observation: the sentence the phrase sits "
                            "in, verbatim. It must contain the phrase and be found in a "
                            "file saved FOR this source (scripts/research/full_text.py "
                            "registers one)")
    p_obs.add_argument("--verbatim-exempt", dest="verbatim_exempt",
                       help="Reason no artefact of this source can carry the quote (a page "
                            "read from an image, say). LEDGERED onto the row's notes, and "
                            "REFUSED where a decodable body is held for the source (a "
                            "text page, a derived text, or a PDF with a text layer) "
                            "unless a page render of it is persisted (page_image.py)")
    p_obs.add_argument("--notes")
    p_obs.add_argument("--session", required=True)
    p_obs.add_argument("--dry-run", action="store_true")

    # add-term — the writer NAMES-NEW needs. See insert_term for why the term and its
    # adjudication land together.
    p_at = sub.add_parser("add-term",
                          help="Mint a term for a NEW concept with its first form: from an observation "
                               "(adjudicated NAMES-NEW) or from a located form (--first-form, with a judge)")
    p_at.add_argument("--from-observation", dest="from_observation", type=int,
                      help="observation route: observed_terms.observation_id the term is minted FROM")
    p_at.add_argument("--first-form", dest="first_form",
                      help="base route: the form a source uses, verbatim (T-028)")
    p_at.add_argument("--form-language", dest="form_language",
                      help="base route: the form's language, a language lang_jur_map holds")
    p_at.add_argument("--form-jurisdiction", dest="form_jurisdiction",
                      help="base route: the form's jurisdiction, paired with its language in lang_jur_map")
    p_at.add_argument("--source-url", dest="source_url", help="base route: where the form is used")
    p_at.add_argument("--source-page", dest="source_page", help="base route: page (or this or --source-clause)")
    p_at.add_argument("--source-line", dest="source_line", type=int, help="base route: line, optional")
    p_at.add_argument("--source-clause", dest="source_clause", help="base route: clause (or --source-page)")
    p_at.add_argument("--attestation", choices=dbcore.schema_choices("term_aliases", "attestation"),
                      help="instrument or other_source: required on the base route, optional on the "
                           "observation route (default other_source)")
    p_at.add_argument("--usage-type", dest="usage_type",
                      choices=dbcore.schema_choices("term_aliases", "usage_type"),
                      help="base route, optional: the form's usage, from the column's CHECK")
    p_at.add_argument("--judge", help="base route (required): who judged that this form names a new concept")
    p_at.add_argument("--canonical-en", dest="canonical_en", required=True,
                      help="our English descriptive label -- never a value, never a comparator; inside "
                           "the form when the form is English")
    p_at.add_argument("--rationale", required=True,
                      help="why this phrase names a concept we did not hold")
    p_at.add_argument("--definition")
    p_at.add_argument("--domain")
    p_at.add_argument("--scope-note", dest="scope_note")
    p_at.add_argument("--distinct-from", dest="distinct_from", action="append", default=[],
                      help="repeatable: a TERM-ID the writer reports as a near match "
                           "(shared tokens) that this concept is NOT; the --rationale "
                           "says why. Without it a near match is refused")
    p_at.add_argument("--session", required=True)
    p_at.add_argument("--dry-run", action="store_true")

    # add-parameter — the writer base_parameters shipped without. See insert_parameter
    # for its refusals and for why --status/--merged-into are deliberately absent.
    p_spd = sub.add_parser(
        "set-parameter-direction",
        help="Record which way is better for a disabled person on this parameter "
             "(the most-accommodating rule, owner directive 2026-07-21)")
    p_spd.add_argument("--parameter-id", type=int, required=True)
    p_spd.add_argument("--direction", required=True,
                       choices=dbcore.schema_choices("base_parameters",
                                                     "accessibility_direction"),
                       help="higher_is_better (widest minimum corridor) / "
                            "lower_is_better (lowest maximum threshold height, gentlest "
                            "maximum ramp slope) / contested (population-contested: no "
                            "single value is anchored, DR-2026-07-21 section 5)")
    p_spd.add_argument("--rationale", required=True,
                       help="WHY, for a disabled person. Required by the schema too.")
    p_spd.add_argument("--ref-id", dest="ref_id", required=True,
                       help="the admitted source the direction was READ FROM (ledger "
                            "2026-10-30 ACTION 6: never hand-set); it must hold an "
                            "extraction for this parameter. Stored in "
                            "base_parameters.direction_ref_id")
    p_spd.add_argument("--session", required=True)
    p_spd.add_argument("--dry-run", action="store_true")

    p_ap = sub.add_parser("add-parameter",
                          help="Promote an adjudicated term into base_parameters "
                               "(THE SUBJECT of a determination)")
    p_ap.add_argument("--term-id", dest="term_id", required=True,
                      help="terms.term_id. Refused if absent, filed under a domain that holds "
                           "lenses, methods or bodies of law (dbcore.NON_QUANTITY_DOMAINS: decline "
                           "it, or amend-term --field domain), declined, value-bearing or "
                           "already a parameter. A NAMES-NEW/NAMES-EXISTING adjudication is "
                           "REPORTED as provenance, not required (insert_parameter)")
    p_ap.add_argument("--quantity-kind", dest="quantity_kind",
                      help="the kind of quantity this parameter measures: a kind_id of base_quantity_kinds "
                           "(the refusal lists them; db.py add-quantity-kind adds one). Two cases are two "
                           "parameters only when they cannot be placed on one scale or their accessibility "
                           "directions differ.")
    _kind_warrant_flags(p_ap)
    p_ap.add_argument("--notes")
    p_ap.add_argument("--session", required=True)
    p_ap.add_argument("--dry-run", action="store_true")

    # set-parameter-kind -- the kind and its warrant on a parameter that already exists (T-083), written once.
    p_spk = sub.add_parser("set-parameter-kind",
                           help="Set the quantity kind and where a source states a value of it on an existing "
                                "active parameter that has none (written once)")
    p_spk.add_argument("--parameter-id", dest="parameter_id", type=int, required=True)
    p_spk.add_argument("--quantity-kind", dest="quantity_kind",
                       help="a kind_id of base_quantity_kinds (the refusal lists them; db.py add-quantity-kind adds one)")
    _kind_warrant_flags(p_spk)
    p_spk.add_argument("--session", required=True)
    p_spk.add_argument("--dry-run", action="store_true")

    # add-quantity-kind — a quantity kind is added by data, on a ledger pointer (T-020).
    p_aqk = sub.add_parser("add-quantity-kind",
                           help="Admit a quantity kind to base_quantity_kinds, on a recorded approval")
    p_aqk.add_argument("--kind-id", dest="kind_id", required=True,
                       help="lower-case letters and underscores, a letter first")
    p_aqk.add_argument("--definition", required=True, help="what the quantity is; no value, no digit")
    p_aqk.add_argument("--approval-ref", dest="approval_ref", required=True,
                       help="the dated `## ` heading of the ledger entry that admits the kind")
    p_aqk.add_argument("--session", required=True)
    p_aqk.add_argument("--dry-run", action="store_true")

    # decline-parameter — the other answer to "is this term a parameter?" (migration 101).
    # See decline_parameter for its refusals; revoke-declination (below) reverses one.
    p_dp = sub.add_parser("decline-parameter",
                          help="Record that a term is NOT a design parameter, and why "
                               "(parameter_declinations)")
    p_dp.add_argument("--term-id", dest="term_id", required=True,
                      help="terms.term_id being declined — must exist and must not "
                           "already be a parameter")
    p_dp.add_argument("--reason", required=True,
                      help="WHY this term is not a quantity under determination (an "
                           "element, a lens term, a method). Required: a declination that "
                           "cannot say why cannot be contested.")
    p_dp.add_argument("--session", required=True)
    p_dp.add_argument("--dry-run", action="store_true")

    # add-term-relation / retire-term-relation / element-parameters -- typed pointers from one term to another
    # (T-029, migration 147). The kinds are the column's own CHECK; each row names its warrant.
    p_atr = sub.add_parser("add-term-relation",
                           help="Record that one term is related to another by a kind, with the row that says "
                                "so (term_relations)")
    p_atr.add_argument("--from-term", dest="from_term", required=True,
                       help="terms.term_id the row reads from: '<from> <kind> <to>'")
    p_atr.add_argument("--kind", required=True, choices=dbcore.schema_choices("term_relations", "kind"),
                       help="Live vocabulary, read from term_relations.kind's own CHECK (the migration's DDL "
                            "comment defines each kind and its direction)")
    p_atr.add_argument("--to-term", dest="to_term", required=True, help="terms.term_id the row points at")
    p_atr.add_argument("--reason", help="Why, in words (the judge's reason). Required for `distinct`, which "
                                        "rests on it; optional otherwise; a blank one is refused")
    p_atr.add_argument("--source-url", dest="source_url", help="where a source says so (OD-71: the base holds its "
                       "own justification); required with --source-page or --source-clause for every kind but `distinct`")
    p_atr.add_argument("--source-page", dest="source_page", help="page (or this or --source-clause)")
    p_atr.add_argument("--source-line", dest="source_line", type=int, help="line, optional")
    p_atr.add_argument("--source-clause", dest="source_clause", help="clause (or --source-page)")
    p_atr.add_argument("--ref-id", dest="ref_id", help="the source's ref_id, as PROVENANCE ONLY: validated "
                       "against nothing, and no decision reads it (OD-71)")
    p_atr.add_argument("--session", required=True)
    p_atr.add_argument("--dry-run", action="store_true")

    p_rtr = sub.add_parser("retire-term-relation",
                           help="Retire one term relation in place, with a reason (a relation is changed by "
                                "retiring it, never by an UPDATE)")
    p_rtr.add_argument("--relation-id", dest="relation_id", type=int, required=True)
    p_rtr.add_argument("--reason", required=True)
    p_rtr.add_argument("--session", required=True)
    p_rtr.add_argument("--dry-run", action="store_true")

    p_ep = sub.add_parser("element-parameters",
                          help="Read-only: the parameters and the provisions a building element is related to "
                               "by live term_relations rows, each with its warrant")
    p_ep.add_argument("--element", required=True, help="terms.term_id of the building element")

    # propose-identity-need-icf / review-identity-need-icf / lens-crosswalk -- the judged identity x access need x ICF
    # matrix (T-145, migration 165). A session proposes; only the owner's review makes a triple `stated`.
    p_pin = sub.add_parser("propose-identity-need-icf",
                           help="Propose one triple of the identity, access-need and ICF matrix, with its warrant "
                                "(state `pending`, or `not_applicable` with --not-applicable)")
    p_pin.add_argument("--identity", required=True, help="base_taxonomy_identity.identity_code (live)")
    p_pin.add_argument("--need", required=True, help="access_needs.need_code")
    p_pin.add_argument("--icf-code", dest="icf_code", required=True, help="base_icf.icf_code")
    p_pin.add_argument("--warrant", required=True,
                       help="why the three belong together (or, with --not-applicable, why they do not), in the "
                            "judge's words; a source it rests on is named in it")
    p_pin.add_argument("--not-applicable", dest="not_applicable", action="store_true",
                       help="record a judged non-link: the three do not go together, and the row says why")
    p_pin.add_argument("--session", required=True)
    p_pin.add_argument("--dry-run", action="store_true")

    p_rin = sub.add_parser("review-identity-need-icf",
                           help="Record the owner's review of a batch of triples, bound to the ledger entry that "
                                "records it: accept (stated), accept a pending one with a caveat (provisional), or "
                                "reject (retire in place with the reason)")
    p_rin.add_argument("--triple-ids", dest="triple_ids", required=True,
                       help="comma-separated triple_id values of the batch; every one must be live")
    p_rin.add_argument("--decision", required=True, choices=("stated", "provisional", "reject"))
    p_rin.add_argument("--approval-ref", dest="approval_ref", required=True,
                       help="the heading of the dated ledger entry, beginning 'Owner', that records the owner's "
                            "review and names each triple as the token TRIPLE-<id> (e.g. TRIPLE-12)")
    p_rin.add_argument("--reason", help="required for reject (why) and provisional (the caveat)")
    p_rin.add_argument("--session", required=True)
    p_rin.add_argument("--dry-run", action="store_true")

    p_lcw = sub.add_parser("lens-crosswalk",
                           help="Read-only: the live triples of the identity x access need x ICF matrix from an "
                                "identity, a need or an ICF code; --uncovered lists identities and needs with none")
    p_lcw.add_argument("--identity")
    p_lcw.add_argument("--need")
    p_lcw.add_argument("--icf-code", dest="icf_code")
    p_lcw.add_argument("--uncovered", action="store_true",
                       help="identities and needs no REVIEWED live triple names")
    p_lcw.add_argument("--retired", action="store_true", help="the rejected triples, each with its reason")

    # Tooling T1 (owner approval D8, 2026-10-09): the reading record, the vocabulary
    # lifecycle, the catalogue minting route and extraction follow-ups. Each function's
    # docstring holds its refusals; vocabularies are read from each column's CHECK.
    p_rsc = sub.add_parser(
        "record-scan",
        help="Record one READING of a source against the parameter list (source_scans); "
             "the catalogue version and page coverage are computed, never typed. READ ONCE "
             "(OD-23, minimise duplicate reads): before reading a source, list every pair owed "
             "for it (scan_debt.py --reread) and read once for all of them (catalogue); use "
             "targeted only when exactly one parameter is owed; never re-read a pair a full "
             "scan of the same file covers, unless that scan was not full, the file changed, "
             "or the pair is flagged for re-reading")
    p_rsc.add_argument("--ref-id", required=True)
    p_rsc.add_argument("--mode", required=True,
                       choices=dbcore.schema_choices("source_scans", "mode"),
                       help="catalogue: every active parameter up to the computed "
                            "catalogue version; targeted: one parameter")
    p_rsc.add_argument("--target-parameter-id", dest="target_parameter_id", type=int,
                       help="required with --mode targeted, refused otherwise")
    p_rsc.add_argument("--text-scope", dest="text_scope", required=True,
                       choices=dbcore.schema_choices("source_scans", "text_scope"),
                       help="how much of the document the file read holds; 'full' is "
                            "refused over a fetched file and over a text missing pages; "
                            "over a text with no page markers the result says `uncounted`")
    p_rsc.add_argument("--file-sha256", dest="file_sha256", required=True,
                       help="the manifest sha256 of the saved file read; it must be a "
                            "file the retrieval-log holds for this source")
    p_rsc.add_argument("--method", required=True,
                       choices=dbcore.schema_choices("source_scans", "method"))
    p_rsc.add_argument("--open-pass-done", dest="open_pass_done", action="store_true",
                       help="the open pass for quantities the catalogue lacks was done")
    p_rsc.add_argument("--clauses",
                       help="with --open-pass-done on a full catalogue full-read: a JSON file holding a "
                            "list of the source's clauses, each an object of source_clauses columns (the "
                            "locator columns and clause_text, each one string); a text is stored as given, "
                            "and its letters and digits, in order, must be a passage of the file read")
    p_rsc.add_argument("--catalogue-version", dest="catalogue_version",
                       help=argparse.SUPPRESS)   # accepted only to be refused in words
    p_rsc.add_argument("--notes")
    p_rsc.add_argument("--session", required=True)
    p_rsc.add_argument("--dry-run", action="store_true")

    p_dfr = sub.add_parser(
        "defer-reading",
        help="Record that a source's reading is owed and deliberately not done yet (reading_deferrals). It ends "
             "when nothing is owed any longer (full readings cover it), never by a write; `select * from v_deferred_acts order by deferred_at` lists every "
             "deferred act with its age")
    p_dfr.add_argument("--ref-id", required=True)
    p_dfr.add_argument("--parameter", "--parameter-id", dest="parameter_id", type=int,
                       help="the active parameter whose reading is deferred; omit to defer the whole-source "
                            "catalogue reading")
    p_dfr.add_argument("--reason", required=True, help="why the reading is not done now")
    p_dfr.add_argument("--session", required=True)
    p_dfr.add_argument("--dry-run", action="store_true")

    p_rp = sub.add_parser("retire-parameter",
                          help="Retire a parameter IN PLACE (status retired; reason "
                               "appended to notes); refused while a live determination or "
                               "an open gate stands on it")
    p_rp.add_argument("--parameter-id", dest="parameter_id", type=int, required=True)
    p_rp.add_argument("--reason", required=True)
    p_rp.add_argument("--session", required=True)
    p_rp.add_argument("--dry-run", action="store_true")

    p_mp = sub.add_parser("merge-parameter",
                          help="Fold one parameter into another: status merged, "
                               "merged_into set, every row holding it re-pointed with a "
                               "dated note, in one transaction")
    p_mp.add_argument("--from", dest="from_id", type=int, required=True)
    p_mp.add_argument("--into", dest="into_id", type=int, required=True)
    p_mp.add_argument("--reason", required=True)
    p_mp.add_argument("--session", required=True)
    p_mp.add_argument("--dry-run", action="store_true")

    p_rnt = sub.add_parser("rename-term",
                           help="Correct a term's label from one of its attested forms, an "
                                "observation or an owner ruling, naming the judge; the former label "
                                "is kept in term_label_picks")
    p_rnt.add_argument("--term-id", dest="term_id", required=True)
    p_rnt.add_argument("--canonical-en", dest="canonical_en", required=True)
    p_rnt.add_argument("--from-form", dest="from_form", type=int,
                       help="the form_id of an attested member form of this term whose text is the new label")
    p_rnt.add_argument("--judge", help="who picked this label (required on every route, OD-38)")
    p_rnt.add_argument("--from-observation", dest="from_observation", type=int,
                       help="an observation whose LATEST adjudication names this term and whose phrase "
                            "contains the new name")
    p_rnt.add_argument("--ruling-quote", dest="ruling_quote",
                       help="the owner's words, verbatim, found exactly once in "
                            "references/project-standards.md, containing the new name")
    p_rnt.add_argument("--reason", required=True)
    p_rnt.add_argument("--session", required=True)
    p_rnt.add_argument("--dry-run", action="store_true")

    p_rvd = sub.add_parser("revoke-declination",
                           help="Revoke a parameter declination (recorded on the row, "
                                "never deleted); needs a decision reference")
    p_rvd.add_argument("--term-id", dest="term_id", required=True)
    p_rvd.add_argument("--reason", required=True)
    p_rvd.add_argument("--decision-ref", dest="decision_ref", required=True,
                       help="decisions/DR-....md, or 'references/project-standards.md :: "
                            "\"<verbatim quote>\"' found once")
    p_rvd.add_argument("--session", required=True)
    p_rvd.add_argument("--dry-run", action="store_true")

    p_anp = sub.add_parser("annotate-parameter",
                           help="Append a dated, attributed line to a parameter's notes "
                                "(never overwrites)")
    p_anp.add_argument("--parameter-id", dest="parameter_id", type=int, required=True)
    p_anp.add_argument("--note", required=True)
    p_anp.add_argument("--session", required=True)
    p_anp.add_argument("--dry-run", action="store_true")

    p_aal = sub.add_parser("add-alias",
                           help="Record a form of a term and how it is attested: from an "
                                "adjudicated observation (--observation-id), from a source "
                                "read directly (--alias ... --source-url), or as a seed "
                                "(--alias ... --seed). Exactly one route")
    p_aal.add_argument("--term-id", dest="term_id", required=True)
    p_aal.add_argument("--observation-id", dest="observation_id", type=int,
                       help="observation route: the phrase, language, jurisdiction and "
                            "locator are read from it")
    p_aal.add_argument("--alias", help="base and seed routes: the form, verbatim")
    p_aal.add_argument("--language", help="base and seed routes: a language lang_jur_map holds")
    p_aal.add_argument("--jurisdiction", help="base route (required) and seed route (optional): "
                                              "must pair with --language in lang_jur_map")
    p_aal.add_argument("--source-url", dest="source_url", help="base route: where the form is used")
    p_aal.add_argument("--source-page", dest="source_page", help="base route: page (or this or --source-clause)")
    p_aal.add_argument("--source-line", dest="source_line", type=int, help="base route: line, optional")
    p_aal.add_argument("--source-clause", dest="source_clause", help="base route: clause (or --source-page)")
    p_aal.add_argument("--attestation", choices=dbcore.schema_choices("term_aliases", "attestation"),
                       help="instrument or other_source: required on the base route, optional "
                            "on the observation route (default other_source)")
    p_aal.add_argument("--seed", choices=dbcore.schema_choices("term_aliases", "attestation"),
                       help="seed route: owner_supplied (a search aid, never vocabulary); "
                            "model_seed is withheld (OR-17)")
    p_aal.add_argument("--approval-ref", dest="approval_ref",
                       help="seed route: the dated `## ` heading of the ledger entry in which "
                            "the owner supplies the alias, found once and naming it; printed, "
                            "not stored")
    p_aal.add_argument("--alias-type", dest="alias_type", required=True,
                       choices=dbcore.schema_choices("term_aliases", "alias_type"),
                       help="from the column's CHECK; DEPRECATED, TRANSLATION and DOMAIN are legacy "
                            "values no route writes")
    p_aal.add_argument("--usage-type", dest="usage_type",
                       choices=dbcore.schema_choices("term_aliases", "usage_type"),
                       help="the form's usage, from the column's CHECK (optional)")
    p_aal.add_argument("--session", required=True)
    p_aal.add_argument("--dry-run", action="store_true")

    p_mtc = sub.add_parser("mint-term-from-catalogue",
                           help="Mint a term from a PERMITTED catalogue, pointing at the "
                                "ledger entry that records the owner's approval "
                                "(owner D3, 2026-10-09)")
    p_mtc.add_argument("--catalogue", required=True,
                       choices=dbcore.schema_choices("terms", "catalogue"))
    p_mtc.add_argument("--entry-ref", dest="entry_ref", required=True,
                       help="the entry the name comes from: a registry standard_cited "
                            "value, a verified-source ref_id, or terms:<TERM-ID> in the "
                            "pre-reset corpus")
    p_mtc.add_argument("--canonical-en", dest="canonical_en", required=True)
    p_mtc.add_argument("--definition", required=True)
    p_mtc.add_argument("--domain")
    p_mtc.add_argument("--scope-note", dest="scope_note")
    p_mtc.add_argument("--approval-ref", dest="approval_ref", required=True,
                       help="the dated `## ` heading of the ledger entry that records the "
                            "owner's approval, found exactly once in "
                            "references/project-standards.md")
    p_mtc.add_argument("--session", required=True)
    p_mtc.add_argument("--dry-run", action="store_true")

    p_aj = sub.add_parser("add-jurisdiction",
                          help="Admit a jurisdiction code to base_jurisdictions, pointing at the "
                               "ledger entry that records the owner's approval")
    p_aj.add_argument("--code", required=True,
                      help="upper case; not GB-prefixed (UK is the project's code). A "
                           "sub-national code is <parent>-<subdivision>")
    p_aj.add_argument("--kind", required=True,
                      help="a value of base_jurisdictions.kind's own CHECK")
    p_aj.add_argument("--parent",
                      help="the held country a sub-national code counts toward; given for "
                           "that kind only")
    p_aj.add_argument("--name", required=True,
                      help="the jurisdiction's name in English, as the owner reads it "
                           "(e.g. Bangladesh, European Union)")
    p_aj.add_argument("--approval-ref", dest="approval_ref", required=True,
                      help="the dated `## ` heading of the ledger entry that records the "
                           "approval, found exactly once in references/project-standards.md")
    p_aj.add_argument("--session", required=True)

    p_nj = sub.add_parser("name-jurisdiction",
                          help="Give a held jurisdiction that has no name its English name "
                               "(base_jurisdictions.name_en); fill-only: a wrong name is filed "
                               "as a GAP for a correcting verb, never hand SQL")
    p_nj.add_argument("--code", required=True, help="a code base_jurisdictions holds")
    p_nj.add_argument("--name", required=True, help="the name in English, as the owner reads it")
    p_nj.add_argument("--session", required=True)
    p_nj.add_argument("--dry-run", action="store_true")
    p_aj.add_argument("--dry-run", action="store_true")

    p_alp = sub.add_parser("add-lang-jur-pair",
                           help="Admit a language-and-jurisdiction pair to lang_jur_map after checking the ledger "
                                "entry that records the owner's approval (checked and printed, not stored)")
    p_alp.add_argument("--language", required=True, help="upper case; a language new to the map is reported as new_language")
    p_alp.add_argument("--jurisdiction", required=True, help="a code base_jurisdictions holds (admit one with add-jurisdiction)")
    p_alp.add_argument("--role", required=True, choices=dbcore.schema_choices("lang_jur_map", "role"),
                       help="Live vocabulary, read from the column's own CHECK")
    p_alp.add_argument("--notes")
    p_alp.add_argument("--approval-ref", dest="approval_ref", required=True,
                       help="the dated `## ` heading of the ledger entry that records the approval, found exactly once")
    p_alp.add_argument("--session", required=True)
    p_alp.add_argument("--dry-run", action="store_true")

    p_sps = sub.add_parser("set-pair-scope",
                           help="Set scope_status of a held lang_jur_map pair after checking the ledger entry that records the answer (the entry is checked, printed and stored in lang_jur_map.scope_approval_ref; pairs scoped before migration 173 hold NULL there)")
    p_sps.add_argument("--language", required=True)
    p_sps.add_argument("--jurisdiction", required=True)
    p_sps.add_argument("--scope-status", dest="scope_status", required=True,
                       choices=dbcore.schema_choices("lang_jur_map", "scope_status"),
                       help="Live vocabulary, read from the column's own CHECK")
    p_sps.add_argument("--approval-ref", dest="approval_ref", required=True,
                       help="the dated `## ` heading of the ledger entry that records the answer, found exactly once")
    p_sps.add_argument("--session", required=True)
    p_sps.add_argument("--dry-run", action="store_true")

    p_aid = sub.add_parser("add-identity",
                           help="Mint a base_taxonomy_identity code after checking the ledger entry that records the owner's approval (checked and printed, not stored: the table has no column for it)")
    p_aid.add_argument("--code", required=True, help="upper case, no space")
    p_aid.add_argument("--display-name", dest="display_name", required=True)
    p_aid.add_argument("--category", required=True, choices=dbcore.schema_choices("base_taxonomy_identity", "category"),
                       help="Live vocabulary, read from the column's own CHECK")
    p_aid.add_argument("--description", required=True)
    p_aid.add_argument("--parent", help="a held active identity code this one decomposes")
    p_aid.add_argument("--approval-ref", dest="approval_ref", required=True,
                       help="the dated `## ` heading of the ledger entry that records the approval, found exactly once")
    p_aid.add_argument("--session", required=True)
    p_aid.add_argument("--dry-run", action="store_true")

    p_amid = sub.add_parser("amend-identity",
                            help="Correct the name, description or category of a held identity code, printing what it replaces")
    p_amid.add_argument("--code", required=True)
    p_amid.add_argument("--display-name", dest="display_name")
    p_amid.add_argument("--description")
    p_amid.add_argument("--category", choices=dbcore.schema_choices("base_taxonomy_identity", "category"),
                        help="Live vocabulary, read from the column's own CHECK")
    p_amid.add_argument("--approval-ref", dest="approval_ref", required=True,
                        help="the dated `## ` heading of the ledger entry that records the approval, found exactly once")
    p_amid.add_argument("--reason", required=True, help="printed, not stored")
    p_amid.add_argument("--session", required=True)
    p_amid.add_argument("--dry-run", action="store_true")

    p_rr = sub.add_parser("register-root",
                          help="Register an external root of a figure (a source that is not an admitted source here)")
    p_rr.add_argument("--root-id", dest="root_id", required=True, help="no space; the key a figure's --root-id names")
    p_rr.add_argument("--description", required=True)
    p_rr.add_argument("--root-type", dest="root_type", required=True,
                      choices=dbcore.schema_choices("external_root_registry", "root_type"),
                      help="Live vocabulary, read from the column's own CHECK")
    p_rr.add_argument("--provenance", required=True, help="the warrant: where the root comes from and how that is known")
    p_rr.add_argument("--population-note", dest="population_note")
    p_rr.add_argument("--notes")
    p_rr.add_argument("--session", required=True)
    p_rr.add_argument("--dry-run", action="store_true")

    p_ri = sub.add_parser("retire-identity",
                          help="Retire an identity code in place to the access need or identity code that carries it")
    p_ri.add_argument("--code", required=True)
    p_ri.add_argument("--need", help="the access_needs code that carries it (exactly one of --need, --to-identity)")
    p_ri.add_argument("--to-identity", dest="to_identity", help="the live identity code that carries it")
    p_ri.add_argument("--approval-ref", dest="approval_ref", required=True,
                      help="the dated `## ` heading of the owner's ledger entry, found exactly once")
    p_ri.add_argument("--reason", required=True, help="printed, not stored")
    p_ri.add_argument("--session", required=True)
    p_ri.add_argument("--dry-run", action="store_true")

    p_rpl = sub.add_parser("retire-population-icf-link",
                           help="Retire one crossing row of identity_icf_map in place (never deleted, never un-retired)")
    p_rpl.add_argument("--link-id", dest="link_id", type=int, required=True)
    p_rpl.add_argument("--reason", required=True)
    p_rpl.add_argument("--session", required=True)
    p_rpl.add_argument("--dry-run", action="store_true")

    p_rfu = sub.add_parser("raise-follow-up",
                           help="Tag an extraction for a reviewer to re-check "
                                "(extraction_follow_ups; owner D1, 2026-10-09)")
    p_rfu.add_argument("--extraction-id", dest="extraction_id", type=int, required=True)
    p_rfu.add_argument("--reason", required=True,
                       choices=dbcore.schema_choices("extraction_follow_ups", "reason"),
                       help="why; a cross-slug figure takes the reason that says so (owner D1); "
                            f"'{dbcore.ABSENCE_FOLLOW_UP_REASON}' is only for an extraction "
                            "with claim_type='absent' whose tested value is still to be "
                            "found by backward citation mining and context (owner OR-22)")
    p_rfu.add_argument("--warrant", required=True,
                       help="what a reviewer should re-check, and why")
    p_rfu.add_argument("--session", required=True)
    p_rfu.add_argument("--dry-run", action="store_true")

    p_sfu = sub.add_parser("resolve-follow-up",
                           help="Close an open extraction follow-up with what the re-check "
                                "found")
    p_sfu.add_argument("--follow-up-id", dest="follow_up_id", type=int, required=True)
    p_sfu.add_argument("--resolution", required=True)
    p_sfu.add_argument("--session", required=True)
    p_sfu.add_argument("--dry-run", action="store_true")

    # add-population-icf-link / raise-determination-gate / resolve-determination-gate —
    # the writers migration 080's two tables shipped without. See the functions for the
    # refusals, and for the two that are DELIBERATELY ABSENT (a second link for the same
    # population under a different mechanism, and a resolved-on-creation gate).
    # add-icf-code / set-icf-title — the writers `base_icf` needs to grow after migration
    # 081 seeded it. See the functions for the refusals, and for why a title may never
    # arrive without a source.
    p_icf = sub.add_parser(
        "add-icf-code",
        help="Mint one ICF code into base_icf — the registry the ICF lens points at")
    p_icf.add_argument("--icf-code", dest="icf_code", required=True,
                       help="b/d/e/s + digits, optionally a range (d450, b1342, "
                            "d310–d329). `component` and `is_range` are DERIVED from it")
    p_icf.add_argument("--title", help="the classification's own wording. Needs --title-payload")
    p_icf.add_argument("--title-payload", dest="title_payload",
                       help="path under retrieval-log/ whose BYTES contain --title. ONLY "
                            "this makes the title verified rather than recorded")
    p_icf.add_argument("--notes")
    p_icf.add_argument("--session", required=True)
    p_icf.add_argument("--dry-run", action="store_true")

    p_sit = sub.add_parser(
        "set-icf-title",
        help="Name a seeded ICF code (GAP-ICF-TITLES); refuses to overwrite a title")
    p_sit.add_argument("--icf-code", dest="icf_code", required=True)
    p_sit.add_argument("--title", required=True)
    p_sit.add_argument("--title-payload", dest="title_payload",
                       help="path under retrieval-log/ whose BYTES contain --title")
    p_sit.add_argument("--session", required=True)
    p_sit.add_argument("--dry-run", action="store_true")

    p_iit = sub.add_parser(
        "import-icf-tree",
        help="Set base_icf.parent_code and WHO titles from a persisted WHO ICF tabulation (OD-74); mints the blocks")
    p_iit.add_argument("--payload", required=True,
                       help="path under retrieval-log/ of the WHO simple-tabulation zip (retrieved through retrieval_log)")
    p_iit.add_argument("--session", required=True)
    p_iit.add_argument("--dry-run", action="store_true")

    p_igl = sub.add_parser(
        "icf-glossary",
        help="Read-only: each ICF umbrella with the codes beneath it, WHO's titles and what links to each (OD-75)")
    p_igl.add_argument("--umbrella", help="one umbrella by code, e.g. b750\u2013b789")

    p_pil = sub.add_parser(
        "add-population-icf-link",
        help="Map a population to an ICF activity it has a functional deficit in (H3)")
    p_pil.add_argument("--population", required=True,
                       help="base_taxonomy_identity.identity_code — LIVE code, not a retired one")
    p_pil.add_argument("--icf-code", dest="icf_code", required=True,
                       help="d### or a range d###–d###. Free text by design: there is no "
                            "d-code registry to point at yet (080)")
    p_pil.add_argument("--mechanism", required=True,
                       help="HOW the deficit arises — biomechanical, sensory, autonomic, "
                            "cognitive. The same population may reach one code by two "
                            "mechanisms and both are real rows")
    p_pil.add_argument("--mapping-confidence", dest="mapping_confidence", required=True,
                       choices=dbcore.schema_choices("identity_icf_map",
                                                     "mapping_confidence"))
    p_pil.add_argument("--provenance", required=True,
                       help="WHERE this row came from: a ref_id, or the promotion that "
                            "produced it. A mapping with no provenance is skill prose "
                            "in a table")
    p_pil.add_argument("--notes")
    p_pil.add_argument("--session", required=True)
    p_pil.add_argument("--dry-run", action="store_true")

    p_gate = sub.add_parser(
        "raise-determination-gate",
        help="Raise an H4 gate (cap a cell at provisional until it is resolved), or, with "
             "--verdict QUESTION, record a question about a published cell that flags it "
             "without capping it")
    p_gate.add_argument("--parameter-id", dest="parameter_id", type=int, required=True)
    p_gate.add_argument("--identity",
                        help="base_taxonomy_identity.identity_code. OMIT to gate every lens on "
                             "this parameter — what an audit that does not yet know "
                             "which cells exist should do")
    p_gate.add_argument("--icf", help="base_icf.icf_code. The gate reaches every cell that does not carry a DIFFERENT ICF code (a cell with no ICF code is reached too, as an identity-keyed gate always was)")
    p_gate.add_argument("--needs", help="access_needs.need_code. Reaches every cell that does not carry a DIFFERENT need code")
    p_gate.add_argument("--verdict", required=True,
                        choices=dbcore.schema_choices("determination_gates", "verdict"),
                        help="QUESTION records an objection to a published value: no source, no tier "
                             "(refused if given); it flags the cell as questioned, never as wrong, and "
                             "is closed with resolve-determination-gate")
    p_gate.add_argument("--trigger-ref-id", dest="trigger_ref_id",
                        help="the source that raised it. Its tier and evidence_type are "
                             "READ from it; passing them too is refused")
    p_gate.add_argument("--trigger-tier", dest="trigger_tier", type=int,
                        help="required ONLY without --trigger-ref-id: an audit-raised "
                             "gate has no source, so the strength is asserted")
    p_gate.add_argument("--trigger-evidence-type", dest="trigger_evidence_type",
                        help="required ONLY without --trigger-ref-id")
    p_gate.add_argument("--detail", required=True, help="WHAT was found")
    p_gate.add_argument("--session", required=True)
    p_gate.add_argument("--dry-run", action="store_true")

    p_rg = sub.add_parser(
        "resolve-determination-gate",
        help="Close an H4 gate by the named path, with the rationale the schema requires")
    p_rg.add_argument("--gate-id", dest="gate_id", type=int, required=True)
    p_rg.add_argument("--rationale", required=True,
                      help="the adjudication. A gate released with no stated reason is a "
                           "cell let through by nobody")
    p_rg.add_argument("--session", required=True)
    p_rg.add_argument("--dry-run", action="store_true")

    # add-extraction — the writer source_value_extractions shipped without. See
    # insert_extraction for the refusals, and for the three that are DELIBERATELY
    # ABSENT (uniqueness on (ref_id, parameter_id), a value-directness grade, and
    # --promoted-to-rdc-id).
    p_ax = sub.add_parser("add-extraction",
                          help="Record what one source asserts for one parameter or one provision "
                               "(the JUDGMENT item, D-0168)")
    p_ax.add_argument("--ref-id", required=True, help="evidence_sources.ref_id — the source read")
    p_ax.add_argument("--parameter-id", dest="parameter_id", type=int,
                      help="base_parameters.parameter_id — THE SUBJECT (owner 2026-08-26) of a figure; "
                           "exactly one of this and --provision-term-id")
    p_ax.add_argument("--provision-term-id", dest="provision_term_id",
                      help="terms.term_id of the provision a qualitative, framework or absent statement is "
                           "about (how to place or install it, that it be present; owner 2026-12-09, "
                           "migration 170); exactly one of this and --parameter-id")
    # The three lenses. At least one is required (D-0182); the CLI names them by lens
    # rather than by column so the operator is choosing a LENS, not filling a field. Each flag
    # may be repeated (OR-1c): one link per code, all with the warrant of --lens-basis.
    _add_lens_flags(p_ax)
    p_ax.add_argument("--claim-type", dest="claim_type", required=True,
                      choices=dbcore.schema_choices("source_value_extractions", "claim_type"),
                      help="Live vocabulary, read from the column's own CHECK. "
                           "'absent' records that the source asserts NO value — which is "
                           "evidence, and takes no --claimed-value.")
    p_ax.add_argument("--claimed-value", dest="claimed_value")
    p_ax.add_argument("--claimed-unit", dest="claimed_unit")
    p_ax.add_argument("--value-as-written", dest="value_as_written",
                      help="The source's own wording of the figure, exactly as it stands in "
                           "--claim-text, when it does not write the claimed number as a "
                           "numeral (vijf procent; 1,200 for 1200). The numeral goes in "
                           "--claimed-value and the unit in --claimed-unit. Refused when the "
                           "quote states every claimed number as a numeral.")
    # REQUIRED, and this flag is the ONLY thing holding the verbatim guarantee.
    # Before migration 073 `parameter` was NOT NULL, so every row carried at least
    # the source's own phrase for what it measures. 073 retired that column (its
    # verbatim job belongs to observed_terms.surface_form) and left `claim_text`,
    # `source_section` and all 16 `loc_*` columns NULLABLE — so a happy-path row
    # could carry ZERO verbatim from the source it claims to have read. The schema
    # cannot be tightened without a compensating migration; the writer can, in one
    # line, and this is it. The guarantee is therefore the CLI's, not the schema's:
    # a row written by any other path can still carry none.
    p_ax.add_argument("--verbatim-exempt", dest="verbatim_exempt",
                      help="Reason this --claim-text cannot be verified against a "
                           "persisted artefact (a clause read from a standards PDF that "
                           "was never retrieved as JSON/XML, say). LEDGERED onto the "
                           "row's notes, and REFUSED if the text would have verified.")
    p_ax.add_argument("--claim-text", dest="claim_text", required=True,
                      help="REQUIRED. The source's exact phrasing of the claim, "
                           "verbatim. This is the row's only guaranteed verbatim "
                           "anchor — without it an extraction asserts a value with "
                           "nothing of the source's own words behind it. For "
                           "--claim-type absent, quote the passage that SHOULD have "
                           "carried the value and does not.")
    p_ax.add_argument("--source-section", dest="source_section")
    p_ax.add_argument("--jurisdiction")
    p_ax.add_argument("--setting")
    p_ax.add_argument("--extraction-method", dest="extraction_method", required=True,
                      choices=dbcore.schema_choices("source_value_extractions", "extraction_method"),
                      help="Live vocabulary, read from the column's own CHECK")
    p_ax.add_argument("--extraction-status", dest="extraction_status",
                      choices=dbcore.schema_choices("source_value_extractions", "extraction_status"),
                      help="Live vocabulary, read from the column's own CHECK "
                           "(the column's own DEFAULT applies when omitted)")
    # Value genealogy (DR-2026-07-13 H1) — what v_value_independence counts over.
    p_ax.add_argument("--root-id", dest="root_id")
    p_ax.add_argument("--root-type", dest="root_type",
                      choices=dbcore.schema_choices("source_value_extractions", "root_type"),
                      help="Live vocabulary, read from the column's own CHECK")
    p_ax.add_argument("--root-ref-id", dest="root_ref_id",
                      help="evidence_sources.ref_id of the root the value traces to")
    p_ax.add_argument("--echo-of", dest="echo_of")
    p_ax.add_argument("--measurement-paradigm", dest="measurement_paradigm",
                      choices=dbcore.schema_choices("source_value_extractions", "measurement_paradigm"),
                      help="Live vocabulary, read from the column's own CHECK")
    p_ax.add_argument("--device-class", dest="device_class",
                      choices=dbcore.schema_choices("source_value_extractions", "device_class"),
                      help="Live vocabulary, read from the column's own CHECK")
    p_ax.add_argument("--root-population-note", dest="root_population_note")
    p_ax.add_argument("--root-classification-basis", dest="root_classification_basis")
    p_ax.add_argument("--contested", type=int, choices=[0, 1])
    p_ax.add_argument("--file-anchor", dest="file_anchor")
    # Pinpoint locator (migration 053). One flag per column, generated rather than
    # typed out twice: the columns ARE the list, and duplicating them here would be a
    # second home for the locator hierarchy.
    p_ax.add_argument("--locator-scheme", dest="locator_scheme",
                      help="which family's naming applies (ISO clause vs ADA section)")
    for _lvl in ("division", "part", "section", "subsection", "paragraph",
                 "clause", "subclause"):
        p_ax.add_argument(f"--loc-{_lvl}", dest=f"loc_{_lvl}")
        p_ax.add_argument(f"--loc-{_lvl}-end", dest=f"loc_{_lvl}_end",
                          help=f"end of a span, e.g. ADA 2010 §604-608")
    p_ax.add_argument("--loc-note", dest="loc_note")
    p_ax.add_argument("--clause-id", dest="clause_id", type=int,
                      help="the source_clauses row the figure was read from (T-031): its locator is reached "
                           "through it, so no --locator-scheme or --loc-* flag is taken beside it")
    p_ax.add_argument("--notes")
    # figure_role / comparator (migration 075) and the comparator junction they imply
    # a row into -- extraction_relations. See insert_extraction and _write_relation_edge
    # for the refusals; this parser only names the shape.
    p_ax.add_argument("--figure-role", dest="figure_role", required=True,
                      help="REQUIRED. Live vocabulary, read from "
                           "source_value_extractions.figure_role's own CHECK "
                           "('claim'/'finding'/'condition'/'derived'). A value with "
                           "no role reads as a claim, and a tested slope read as a "
                           "claim is how '1:20, 1:16, 1:12, 1:8' became a range no "
                           "source ever asserted (extraction_id 1).")
    p_ax.add_argument("--harm-finding", dest="harm_finding", action="store_true",
                      help="R7: this finding reports failure, harm or inadequacy (e.g. code-compliant "
                           "design that caused incidents). Only with --figure-role finding.")
    p_ax.add_argument("--comparator",
                      help="Live vocabulary, read from the column's own CHECK "
                           "('='/'<'/'<='/'>'/'>='/'between'/'approx'). REQUIRED for a "
                           "value-supplying numerical row (--figure-role claim or derived; "
                           "'=' for a point): the writer refuses it without one. Omit for a "
                           "finding, a condition or a non-numerical claim.")
    p_ax.add_argument("--relation", action="append", dest="relations", required=True,
                      help="REQUIRED, repeatable -- one per comparator edge, aligned "
                           "by position with --to-extraction/--to-label/--to-kind/"
                           "--stated/--quote/--input-role/--cross-source below. Pass "
                           "the literal 'none' -- alone, exactly once, no other "
                           "relation flag -- to say the source states its figure "
                           "ABSOLUTELY. Silence is not the same claim: five of five "
                           "corridor-width sources in the live corpus state theirs "
                           "against a reference they name or invoke. Otherwise one of "
                           + _vocab_help("relation") + " or the literal 'none' (live "
                           "vocabulary, read from extraction_relations.relation's own "
                           "CHECK).")
    p_ax.add_argument("--to-extraction", action="append", dest="to_extractions",
                      default=[], help="Repeatable, aligned by position with "
                           "--relation. A row this project already holds. Pass '-' "
                           "for an edge that uses --to-label instead.")
    p_ax.add_argument("--to-label", action="append", dest="to_labels", default=[],
                      help="Repeatable, aligned by position with --relation. Prose "
                           "naming a referent this project has not captured as a "
                           "row. Pass '-' for an edge that uses --to-extraction "
                           "instead.")
    p_ax.add_argument("--to-kind", action="append", dest="to_kinds", default=[],
                      help="Repeatable, aligned by position with --relation. "
                           "Required alongside --to-label. One of "
                           + _vocab_help("to_kind") + " or '-' (live vocabulary, read "
                           "from the column's own CHECK).")
    p_ax.add_argument("--stated", action="append", dest="stateds", default=[],
                      help="Repeatable, aligned by position with --relation. One of "
                           + _vocab_help("stated") + " or '-' (live vocabulary, read "
                           "from the column's own CHECK).")
    p_ax.add_argument("--quote", action="append", dest="quotes", default=[],
                      help="Repeatable, aligned by position with --relation. The "
                           "source's own words for the comparison -- must occur "
                           "byte-for-byte in a persisted retrieval artefact "
                           "(CLAUDE.md 5(c)); a quote from memory is refused.")
    p_ax.add_argument("--input-role", action="append", dest="input_roles", default=[],
                      help="Repeatable, aligned by position with --relation. "
                           "Required iff the paired --relation is derived_from. One of "
                           + _vocab_help("input_role") + " or '-' (live vocabulary, read "
                           "from the column's own CHECK).")
    p_ax.add_argument("--cross-source", action="append", dest="cross_sources",
                      default=[], help="Repeatable, aligned by position with "
                           "--relation. A REASON, required when a condition_on/"
                           "derived_from edge's --to-extraction was extracted from a "
                           "DIFFERENT --ref-id than this row: a condition drawn from "
                           "another document is a synthesis act, made explicit here.")
    p_ax.add_argument("--session", required=True)
    p_ax.add_argument("--dry-run", action="store_true")

    # relate-extraction -- add ONE comparator edge to an EXISTING row (migration 075).
    p_rx = sub.add_parser("relate-extraction",
                          help="Add a comparator edge to an existing extraction row, "
                               "or repoint a label edge onto a newly-extracted row")
    p_rx.add_argument("--from", dest="from_extraction", type=int, required=True,
                      help="source_value_extractions.extraction_id -- the figure "
                           "this edge qualifies")
    p_rx.add_argument("--relation", required=True,
                      choices=dbcore.schema_choices("extraction_relations", "relation"),
                      help="Live vocabulary, read from extraction_relations."
                           "relation's own CHECK")
    p_rx.add_argument("--to-extraction", dest="to_extraction", type=int,
                      help="A row this project already holds")
    p_rx.add_argument("--to-label", dest="to_label",
                      help="Prose naming a referent this project has not captured "
                           "as a row")
    p_rx.add_argument("--to-kind", dest="to_kind",
                      choices=dbcore.schema_choices("extraction_relations", "to_kind"),
                      help="Required alongside --to-label. Live vocabulary, read from "
                           "the column's own CHECK")
    p_rx.add_argument("--stated",
                      choices=dbcore.schema_choices("extraction_relations", "stated"),
                      help="Required unless --repoint. Live vocabulary, read from the "
                           "column's own CHECK")
    p_rx.add_argument("--quote", help="The source's own words, verbatim -- must "
                      "occur byte-for-byte in a persisted retrieval artefact. "
                      "Required unless --repoint")
    p_rx.add_argument("--input-role", dest="input_role",
                      choices=dbcore.schema_choices("extraction_relations", "input_role"),
                      help="Required iff --relation is derived_from. Live vocabulary, "
                           "read from the column's own CHECK")
    p_rx.add_argument("--cross-source", dest="cross_source_reason",
                      help="A reason, required when --relation is condition_on/"
                           "derived_from and --to-extraction was extracted from a "
                           "DIFFERENT ref_id than --from")
    p_rx.add_argument("--notes")
    p_rx.add_argument("--repoint", action="store_true",
                      help="Given an existing --from/--relation LABEL edge, NULL "
                           "the label and kind, point it at --to-extraction instead, "
                           "and ledger the old label into notes. How an 'ADAAG' "
                           "label edge becomes a real row pointer once ADA 405 is "
                           "admitted and extracted.")
    p_rx.add_argument("--old-label", dest="old_label",
                      help="Disambiguates --repoint when --from/--relation matches "
                           "more than one label edge")
    p_rx.add_argument("--session", required=True)
    p_rx.add_argument("--dry-run", action="store_true")

    # amend-extraction -- the amendable columns (_amendable_sve_fields) ONLY. Everything else is a
    # second row and a contest (D-0168), not an overwrite.
    p_amx = sub.add_parser("amend-extraction",
                           help="Change a gradeable field (see --field) on an existing "
                                "row, with a reason ledgered into notes")
    p_amx.add_argument("--extraction-id", dest="extraction_id", type=int,
                       required=True)
    # No choices=: the amendable set is every live column less the named exclusions (GAP-013), so
    # a list here would be the second home it removed; the writer's refusal names the live set.
    p_amx.add_argument("--field", required=True,
                       help="A column of source_value_extractions that is not excluded (the refusal "
                            "lists them). claimed_value, claimed_unit and setting take a reformat "
                            "only (same numbers; a unit already in the cell, or a row of base_units that spells it out; an empty setting; OR-3). "
                            "A different figure is a SECOND ROW and a contest (D-0168).")
    p_amx.add_argument("--value", required=True)
    p_amx.add_argument("--reason", required=True,
                       help="Why. Appended to notes, never overwriting it.")
    p_amx.add_argument("--session", required=True)
    p_amx.add_argument("--dry-run", action="store_true")

    # add-lens-link / retire-lens-link -- a figure's lens is a set of links (OR-1c, migration 131).
    p_all = sub.add_parser("add-lens-link",
                           help="State an existing figure in one more lens code, with the words that "
                                "warrant it (replaces a carried link for the same code in one act)")
    p_all.add_argument("--extraction-id", dest="extraction_id", type=int, required=True)
    p_all.add_argument("--identity", help="base_taxonomy_identity.identity_code")
    p_all.add_argument("--icf", help="base_icf.icf_code — a real ICF b/d code")
    p_all.add_argument("--needs", help="access_needs.need_code")
    p_all.add_argument("--basis", required=True, choices=_lens_basis_choices(),
                       help="Live vocabulary, read from extraction_lens_links.basis's own CHECK ('carried' is "
                            "written only by migration 131)")
    p_all.add_argument("--basis-text", dest="basis_text", required=True,
                       help="The exact words that warrant the link: found in the figure's own words, in a "
                            "file saved for its source, or (study_participants) in a graded study_population")
    p_all.add_argument("--basis-reason", dest="basis_reason",
                       help="With --basis context only: your judgment, in words, of why the figure's context "
                            "warrants the link")
    p_all.add_argument("--connection-ref", dest="connection_ref",
                       help="With --basis context only, optional: the ref_id of a recorded source that establishes "
                            "the connection between the group and the figure; without it the link is THIN (a call "
                            "for targeted research and connection mining, owner 2026-12-14)")
    p_all.add_argument("--session", required=True)
    p_all.add_argument("--dry-run", action="store_true")

    p_rll = sub.add_parser("retire-lens-link",
                           help="Retire one lens link in place (never the figure's last live one)")
    p_rll.add_argument("--link-id", dest="link_id", type=int, required=True)
    p_rll.add_argument("--reason", required=True)
    p_rll.add_argument("--session", required=True)
    p_rll.add_argument("--dry-run", action="store_true")

    p_rx = sub.add_parser("retire-extraction",
                          help="Retire a figure in place (T-078; owner 2026-09-16, retire in place, never "
                               "hard-delete). Refused while a live determination links it.")
    p_rx.add_argument("--extraction-id", dest="extraction_id", type=int, required=True)
    p_rx.add_argument("--reason", required=True, help="Why the figure is withdrawn (misread, corrected, filed wrong)")
    p_rx.add_argument("--session", required=True)
    p_rx.add_argument("--dry-run", action="store_true")

    # derive-extraction -- a figure_role='derived' row, computed base+delta, plus
    # the two derived_from edges v_derived_figure_check re-verifies it against.
    p_dx = sub.add_parser("derive-extraction",
                          help="Write a computed (base+delta) extraction and the "
                               "derived_from edges that prove it")
    p_dx.add_argument("--ref-id", default=None,
                      help="OPTIONAL check only: the derived row is filed under its inputs' source (the base's), "
                           "and a different value is refused")
    p_dx.add_argument("--parameter-id", dest="parameter_id", type=int, required=True)
    _add_lens_flags(p_dx)
    p_dx.add_argument("--base", type=int, required=True,
                      help="extraction_id of the base figure")
    p_dx.add_argument("--delta", type=int, required=True,
                      help="extraction_id of the delta figure")
    p_dx.add_argument("--claimed-value", dest="claimed_value",
                      help="Omit to compute base + delta; a value given is CHECKED against it and refused if it differs. "
                           "The comparator, the unit, the quote, the locator and the source are the inputs' and are "
                           "never asked for")
    p_dx.add_argument("--session", required=True)
    p_dx.add_argument("--dry-run", action="store_true")

    p_adj = sub.add_parser("adjudicate-term",
                           help="Decide whether an observed phrase names our concept "
                                "(judgment stage, D-0173)")
    p_adj.add_argument("--observation-id", required=True, type=int)
    p_adj.add_argument("--outcome", required=True,
                       choices=dbcore.schema_choices("term_adjudications", "outcome"),
                       help="Live vocabulary, read from the column's own CHECK")
    p_adj.add_argument("--term-id",
                       help="Required for NAMES-EXISTING; refused otherwise. NAMES-NEW is "
                            "written only by `add-term --from-observation`, and this verb "
                            "refuses --outcome NAMES-NEW")
    p_adj.add_argument("--rationale", required=True,
                       help="Why. An adjudication that cannot be contested is not one.")
    p_adj.add_argument("--session", required=True)
    p_adj.add_argument("--dry-run", action="store_true")

    p_loc = sub.add_parser("add-locator", help="Write a lead into the clue store")
    p_loc.add_argument("--ref-id", help="omit it: computed by dbcore.next_ref_id "
                       "(CLAUDE.md section 4). Given, it must equal the computed id")
    for f in ("doi", "pmid", "pmcid", "isbn", "issn", "url", "standard-number",
              "title", "authors", "notes", "used-in-bpcs"):
        p_loc.add_argument("--" + f)
    p_loc.add_argument("--pub-year", type=int)
    # TEXT, not int. The column is `tier_claimed TEXT` and its live values include
    # 'Co-1/3', 'Co-2', 'Tier 1', 'INT', 'CA' and 'DE' -- a tier CLAIM is what a
    # lead asserts about itself, not a validated tier. `type=int` made the writer
    # refuse every Co-1 and Co-2 lead, which is the one class CRPD Art 4.3 makes
    # co-primary with T1, and the class this project most needs its clue store to
    # carry. Found 2026-09-02 parking six retracted identities, three of them Co-1.
    p_loc.add_argument("--tier-claimed")
    p_loc.add_argument("--recovered-from", required=True)
    p_loc.add_argument("--status", required=True,
                       choices=dbcore.schema_choices("source_locators", "status"),
                       help="Live vocabulary, read from the column's own CHECK")
    p_loc.add_argument("--session", required=True)
    p_loc.add_argument("--dry-run", action="store_true")

    # next-id
    p_nid = sub.add_parser("next-id", help="Get next available ID")
    p_nid.add_argument("entity",
                       choices=["connections", "gaps", "terms", "conflicts", "ref"])

    # coverage
    p_cs2 = sub.add_parser("cell-status",
                           help="Read-only: where a cell stands at every stage (held, examined empty, never examined, "
                                "owed), each as row ids")
    p_cs2.add_argument("--parameter-id", dest="parameter_id", type=int, required=True)
    p_cs2.add_argument("--identity"); p_cs2.add_argument("--icf"); p_cs2.add_argument("--needs")
    p_cs2.add_argument("--jurisdiction", help="a code base_jurisdictions holds; narrows searches, pairs and figures")
    p_cs2.add_argument("--language", help="narrows searches and pairs")

    p_cov = sub.add_parser("coverage", help="Check search coverage")
    p_cov.add_argument("--slug", required=True)

    # add-gap
    p_ag = sub.add_parser("add-gap", help="Insert a new gap record")
    p_ag.add_argument("--category", required=True,
                      choices=dbcore.schema_choices("gaps", "category"),
                      help="Live vocabulary, read from the column's own CHECK")
    p_ag.add_argument("--priority", required=True, choices=dbcore.schema_choices("gaps", "priority"))
    p_ag.add_argument("--description", required=True)
    p_ag.add_argument("--session", required=True)
    p_ag.add_argument("--skill")
    p_ag.add_argument("--section")
    # What the gap is a gap IN. For a gap with no cell only: the assessment engine's own gap is
    # reached from its cell (specifications.gap_register_id), never copied (rule 5). The flag names
    # are log-search's for the same columns; each value is checked by insert_gap.
    p_ag.add_argument("--parameter", type=int, help="base_parameters.parameter_id the gap is in")
    p_ag.add_argument("--identity", help="base_taxonomy_identity.identity_code the gap is in")
    p_ag.add_argument("--icf", help="base_icf.icf_code the gap is in")
    p_ag.add_argument("--needs", help="access_needs.need_code the gap is in")
    p_ag.add_argument("--jurisdiction", help="the jurisdiction the gap is in (omit for none)")
    p_ag.add_argument("--language", help="ISO 639-1 language the gap is in (omit for none)")
    p_ag.add_argument("--dry-run", action="store_true")

    # close-gap
    p_cg = sub.add_parser("close-gap", help="Close a gap record")
    p_cg.add_argument("--gap-id", required=True)
    p_cg.add_argument("--status", required=True,
                      help="Must start with CLOSED (e.g. CLOSED-FIXED)")
    p_cg.add_argument("--resolution-kind", dest="resolution_kind",
                      choices=dbcore.schema_choices("gaps", "resolution_kind"),
                      help="Required: what kind of thing resolved the gap (gaps.resolution_kind's own CHECK).")
    p_cg.add_argument("--resolution-ref", dest="resolution_ref",
                      help="Required: the pointer, checked by its kind: commit = a sha that exists in this "
                           "repository; ledger = references/project-standards.md :: \"<verbatim quote>\" (found "
                           "once); task = T-nnn with its task file; duplicate = the other gap's id; reason = the "
                           "reason in words. Not a data migration path: the migration that carries the closing is "
                           "emitted after it. Stored with resolved_at and resolved_by_session.")
    p_cg.add_argument("--session", required=True)
    p_cg.add_argument("--dry-run", action="store_true")

    # add-connection
    p_ac = sub.add_parser("add-connection", help="Insert a new connection record")
    p_ac.add_argument("--con-id", help="COMPUTED when omitted (db.py next-id connections); a "
                                       "given value must equal it")
    p_ac.add_argument("--status", default="PENDING",
                      choices=dbcore.schema_choices("connections", "status"))
    p_ac.add_argument("--confidence", required=True,
                      choices=dbcore.schema_choices("connections", "confidence"))
    p_ac.add_argument("--connection-type", required=True,
                      choices=dbcore.schema_choices("connections", "connection_type"))
    p_ac.add_argument("--filed-in", required=True, help="a topic slug (slugs.slug)")
    p_ac.add_argument("--description", required=True)
    p_ac.add_argument("--source-skill", required=True)
    # One flag per kind of target, each repeatable, each a real foreign key (migration 120). At
    # least one in total. There is no free-text target: a spelling that names a parameter, a slug
    # or an identity code is exactly the data-in-the-wrong-cell this replaces.
    p_ac.add_argument("--parameter", dest="t_parameters", type=int, action="append", default=[],
                      help="base_parameters.parameter_id this connection joins")
    p_ac.add_argument("--target-slug", dest="t_slugs", action="append", default=[],
                      help="slugs.slug this connection joins")
    p_ac.add_argument("--identity", dest="t_identities", action="append", default=[],
                      help="base_taxonomy_identity.identity_code (the identity lens)")
    p_ac.add_argument("--extraction", dest="t_extractions", type=int, action="append", default=[],
                      help="source_value_extractions.extraction_id")
    p_ac.add_argument("--methodology", dest="t_methodologies", action="append", default=[],
                      help="a methodological principle by name; the one target kind with no table")
    p_ac.add_argument("--session", required=True)
    p_ac.add_argument("--dry-run", action="store_true")

    # update-connection
    p_uc = sub.add_parser("update-connection", help="Update connection status")
    p_uc.add_argument("--con-id", required=True)
    p_uc.add_argument("--status", required=True,
                      choices=dbcore.schema_choices("connections", "status"),
                      help="Live vocabulary, read from the column's own CHECK")
    p_uc.add_argument("--session", required=True)
    p_uc.add_argument("--dry-run", action="store_true")

    # unmined
    p_um = sub.add_parser("unmined", help="List unmined Tier 1-N sources")
    p_um.add_argument("--slug", help="Filter to specific slug")
    p_um.add_argument("--tier-max", type=int, default=3)

    # log-search
    p_ls = sub.add_parser(
        "log-search",
        help="Append one row to search_executions")
    p_ls.add_argument("--prior-expectation", dest="prior_expectation",
                      help="What you expect this search to find, written BEFORE you run "
                           "it. DR-2026-05-09: logged in advance to expose confirmation "
                           "bias. This is the only moment it can honestly be recorded -- "
                           "a prior written after reading the results is a "
                           "rationalisation wearing the field that prevents one.")
    p_ls.add_argument("--slug", help="the slug searched; omit it for a search that names "
                                     "--parameter or --mined-ref-id instead (R43)")
    p_ls.add_argument("--parameter", type=int,
                      help="base_parameters.parameter_id this search looked for (R43); "
                           "with no --slug, this or --mined-ref-id must name the subject")
    p_ls.add_argument("--language", required=True, help="ISO 639-1, uppercase (EN, FR)")
    p_ls.add_argument("--query-text", required=True,
                      help="the query VERBATIM (R8: log it before screening)")
    p_ls.add_argument("--engine", required=True, help="pubmed, crossref, web, ...")
    # Every choices= list below is copied from the STRICT table's own CHECK
    # constraints, verified against the DDL. The first draft of this command
    # invented `citation-chase` and `targeted` for --depth-method; the column
    # allows only scoping|systematic, so the very first citation-chase search a
    # session logged would have died on `CHECK constraint failed` — a write path
    # that is unexecutable on the day it replaces the one being closed.
    # A citation chase is `--mining-direction backward|forward|both`, which is
    # the column that already means it; the depth axis is scoping vs systematic.
    p_ls.add_argument("--depth-method", required=True,
                      choices=dbcore.schema_choices("search_executions", "depth_method"))
    p_ls.add_argument("--session", required=True)
    p_ls.add_argument("--jurisdiction", help="omit for a search not scoped to one")
    p_ls.add_argument("--target-tier", type=int,
                      choices=dbcore.schema_range("search_executions", "target_tier"))
    p_ls.add_argument("--target-evidence-type",
                      choices=dbcore.schema_choices("search_executions", "target_evidence_type"))
    p_ls.add_argument("--target-scope",
                      choices=dbcore.schema_choices("search_executions", "target_scope"))
    p_ls.add_argument("--form-id", type=int, action="append", dest="form_ids",
                      help="repeatable; the form_id of a term_aliases row this search "
                           "fired. Writes one search_execution_forms row per form")
    p_ls.add_argument("--terms-used",
                      help="REFUSED for a new row (names --form-id); kept so the refusal "
                           "can say why")
    p_ls.add_argument("--mining-direction",
                      choices=dbcore.schema_choices("search_executions", "mining_direction"))
    p_ls.add_argument("--results-found", type=int, default=0)
    p_ls.add_argument("--results-screened", type=int, default=0)
    p_ls.add_argument("--results-admitted", type=int, default=0)
    p_ls.add_argument("--admitted-ref-id", action="append", dest="admitted_ref_ids",
                      help="repeatable; also written to the search_admissions junction")
    p_ls.add_argument("--saturation-signal", choices=dbcore.schema_choices("search_executions", "saturation_signal"))
    p_ls.add_argument("--findings-note")
    p_ls.add_argument("--harm-finding", type=int, default=0,
                      help="R7: failure/harm/inadequacy is first-class evidence")
    p_ls.add_argument("--absence-class",
                      choices=dbcore.schema_choices("search_executions", "absence_class"),
                      help="R14, for a search that found nothing: was the query malformed, the index "
                           "wrong, or is the evidence genuinely absent. REQUIRED when --results-found is 0 "
                           "(unless --deferred-reason says the search was not run); refused otherwise.")
    p_ls.add_argument("--deferred-reason",
                      help="a search DELIBERATELY not run. This is what makes "
                           "'not looked for' different from 'nothing found'.")
    p_ls.add_argument("--backfill", type=int, default=0,
                      help="1 = reconstructed after the fact, not logged as it happened")
    # RC5 (DR-2026-09-26 5.2c). `origin` is INITIATION (why the step ran);
    # `--mining-direction` above stays METHOD (how) -- orthogonal.
    p_ls.add_argument("--origin", default="planned",
                      choices=dbcore.schema_choices("search_executions", "origin"))
    p_ls.add_argument("--mined-ref-id",
                      help="the source this pass mined; required with a "
                           "--mining-direction other than none")
    p_ls.add_argument("--origin-pass-id", type=int,
                      help="required with --origin adversarial-pass")
    p_ls.add_argument("--result-artefact", action="append", dest="result_artefacts",
                      help="repeatable; retrieval-log/<session>/<file> path of a "
                           "payload this search returned (RC1, DR-2026-09-26 2.2b). "
                           "Refused unless the chain resolves to a fetched, 2xx "
                           "artefact this search's own query_text or mined_ref_id "
                           "identifies.")
    # R18: which lens this search covered. Each is optional and checked against the registry
    # its own foreign key names, so no list of codes is restated here.
    p_ls.add_argument("--identity", help="base_taxonomy_identity.identity_code this search covered")
    p_ls.add_argument("--icf", help="base_icf.icf_code this search covered")
    p_ls.add_argument("--needs", help="access_needs.need_code this search covered")
    p_ls.add_argument("--gap-id", dest="gap_id",
                      help="gaps.gap_id this search was run to close (refused unless held)")
    p_ls.add_argument("--dry-run", action="store_true")

    # add-source
    p_as = sub.add_parser("add-source", help="Insert an evidence source")
    p_as.add_argument("--ref-id", help="omit it: computed -- the next id, or the id of the "
                      "staged locator this source matches (same DOI, pmid, pmcid, isbn, "
                      "standard number or URL; else the same title). Given, it must be one "
                      "of those two")
    # AUTHORS ARE ROWS, NOT A STRING (migration 063). evidence_sources.author_display is
    # writer-retired; who wrote a source has one home, evidence_source_authors, and
    # v_evidence_authors renders it. Until 2026-08-24 this CLI could write the display
    # copy and could NOT write the rows at all — the documented filing path wrote the
    # derived form and left the source of truth empty. Both flags below write rows.
    p_as.add_argument("--author", action="append", metavar="LAST|GIVEN",
                      help="Repeatable, in byline order. 'Payne|Sarah R.' for a person, "
                           "'corp|World Health Organization' for a corporate author. "
                           "Preferred: it stores the given name, which --authors cannot.")
    p_as.add_argument("--authors", metavar='"Last I; Last I"',
                      help="Display form, parsed into author rows. Kept because every "
                           "skill and runbook writes it. Each part must be a surname "
                           "followed by initials; anything this cannot parse without "
                           "guessing is REFUSED rather than approximated.")
    # ADDED 2026-08-25 (Act 2): the three columns CLAUDE.md §4 named as unreachable,
    # which forced a hand-written companion UPDATE after every single admission.
    p_as.add_argument("--url")
    p_as.add_argument("--url-accessed")
    p_as.add_argument("--pages")
    p_as.add_argument("--doi-resolution-outcome",
                      choices=dbcore.schema_choices("evidence_sources",
                                                    "doi_resolution_outcome"),
                      help="Read from the column's own CHECK (rule 8), live since "
                           "migration 091")
    # ADDED 2026-09-18 (batch 18): the venue fields that make a REPORT citable.
    # A government report with no institution and no report number cannot be rendered
    # into a bibliography -- see the _ES_COLS note for how REF-01005 exposed this.
    # choices AND help both READ FROM THE COLUMN'S OWN CHECK (rule 8), as of migration
    # 089. Until then this was a free-text flag whose help string listed the vocabulary by
    # hand -- and listed it WRONG, advertising Crossref's `journal-article` where the
    # project's value is `journal_article`. A session copied the hyphen straight out of the
    # help, the writer accepted it because the column declared no CHECK, and a blocking
    # check caught it two steps later. Now argparse refuses it before the command runs and
    # `--help` cannot drift from the schema, because neither is written down here.
    p_as.add_argument("--source-type",
                      choices=dbcore.schema_choices("evidence_sources", "source_type"),
                      help="REQUIRED. Live vocabulary, read from the column's own CHECK")
    p_as.add_argument("--institution", help="the PERFORMING organisation, as ERIC's INSTITUTION field and a report's own title page use the term; the sponsor goes in --publisher")
    p_as.add_argument("--report-number", help="e.g. HUD-PDR 397; the issuer's own number")
    p_as.add_argument("--series")
    p_as.add_argument("--series-number")
    p_as.add_argument("--publisher")
    p_as.add_argument("--publisher-location")
    p_as.add_argument("--book-title")
    # ADDED 2026-11-06. A standard's own number has no payload to verify it against (Crossref carries no
    # such field), so it is typed off the instrument, as --report-number is above. Journal name, edition,
    # ISBN and ISSN are NOT flags here: a Crossref payload carries them, so they are written by
    # `correct-source` from the persisted payload and checked by `--verify-authors` (retrieval_log
    # `_BIBLIO_FIELDS`), which is the 2026-08-19 lesson: a bibliographic field is never typed from memory
    # when a payload is in hand.
    p_as.add_argument("--standard-number", help="the instrument's own number, e.g. 'ISO 21542:2021'")
    p_as.add_argument("--processing-blocked-reason", dest="processing_blocked_reason",
                      choices=dbcore.schema_choices("evidence_sources", "processing_blocked_reason"),
                      help="why the source cannot be read (no full text, paywalled, ...), from "
                           "the column's own CHECK. An unretrievable source is admitted "
                           "UNVERIFIED with this set; v_scan_ledger then shows it BLOCKED, "
                           "not as reading debt. Refused as copies of a typed fact: "
                           + ", ".join(_BLOCK_REASON_COPIES) + ". Nothing clears it: a full "
                           "reading outranks it in v_scan_ledger; the column stays as the "
                           "retrieval record. `amend-source --field processing_blocked_reason` "
                           "re-describes it later")
    p_as.add_argument("--grey-flag", type=int, choices=(0, 1),
                      help="1 for grey literature. evidence_type='grey' with grey_flag=0 "
                           "is the same fact disagreeing with itself across two columns")
    p_as.add_argument("--grey-reason", help="WHY it is grey: the venue, in a phrase")
    p_as.add_argument("--year", required=True, type=int)
    p_as.add_argument("--title", required=True)
    p_as.add_argument("--tier", type=int,
                      help="optional: the tier is derived from --evidence-type and --scope; a value that "
                           "disagrees is refused")
    p_as.add_argument("--doi")
    p_as.add_argument("--pmid")
    p_as.add_argument("--jurisdiction")
    p_as.add_argument("--evidence-type")
    # ADDED 2026-09-10. `scope` is the discriminator schemas/tier_derivation.py derives
    # the ratified tier FROM, and this CLI could say --tier and could not say --scope. So
    # every tier in the corpus was ASSERTED rather than derived: all 9 admitted sources
    # carry scope NULL, and adjudication_integrity.py reports 9 of 9 underivable. Only
    # `clinical` and `standard_eb` have a real choice; the other six types admit exactly
    # one scope, so it is filled in rather than demanded.
    p_as.add_argument("--scope",
                      help="clinical: high_control | lower_control. standard_eb: national | "
                           "international. Every other type takes 'intrinsic', which is "
                           "supplied automatically. The tier is CHECKED against it.")
    # ADDED 2026-09-02. All three columns were ALREADY in _ES_COLS, so
    # insert_evidence_source accepted them; only the CLI had no way to say them. The
    # cost was measured 2026-09-01: two Co-1 sources admitted with co1_provenance NULL,
    # which DR-2026-08-31 (D-0178) calls "unwarranted-pending" — on the one tier whose
    # entire warrant under CRPD Art 4.3 IS the co-production.
    p_as.add_argument("--co1-provenance",
                      help="HOW the co-production is evidenced — name the disabled people or "
                           "organisation. D-0178: 'published_corpus' says where it was PUBLISHED, "
                           "not that disabled people CO-PRODUCED it. Required for --evidence-type co1.")
    p_as.add_argument("--co1-source-type")
    # --prior-expectation was HERE and is gone (2026-09-03). I added it on 2026-09-02
    # reasoning that admission "is the only moment it can honestly be recorded". That was
    # wrong by one stage. add-source runs in the LOG action, AFTER the source is searched,
    # screened, retrieved and read; DR-2026-05-09 defines the field as what was expected
    # BEFORE searching. A flag here could only ever be satisfied by reconstruction, which
    # is the exact artefact the field exists to prevent. It now lives on `log-search`,
    # where the fact exists, and migration 069 gives search_executions the column.
    p_as.add_argument("--synthesis-attribution-required", type=int, choices=[0, 1])
    p_as.add_argument("--lang-detected", help="ISO 639-1 code for the source's actual publication language; folded to the "
                                              "letter case lang_jur_map holds, and refused if the map does not hold it")
    p_as.add_argument("--lang-detection-method",
                      help="How --lang-detected was determined, e.g. 'native_title_verified', "
                           "'journal_family_inference', 'citing_document_language'")
    p_as.add_argument("--metadata-quality",
                      # READ FROM THE COLUMN'S OWN CHECK (rule 8), 2026-11-06. The list here
                      # was typed, and it had drifted: the CHECK also admits 'NULL', and the
                      # 2026-09 note above it recorded one earlier omission (COMPLETE-STATUTORY).
                      choices=dbcore.schema_choices("evidence_sources", "metadata_quality"),
                      help="REQUIRED in practice, not just schema — see adversarial-research skill. "
                           "COMPLETE if DOI/full metadata confirmed via CrossRef/PubMed/Semantic Scholar; "
                           "AUTHOR-TITLE-ONLY if only single-source (citing-document) attestation.")
    p_as.add_argument("--verification-method",
                      # 'direct-render' was missing here until 2026-09-13 even though
                      # evidence_sources.verification_method's own CHECK admits it
                      # (dbcore.check_values(con, "evidence_sources", "verification_method")
                      # returns all five) -- the schema is the authority (CLAUDE.md §4),
                      # so the CLI's list was the thing out of date, not the column.
                      choices=dbcore.schema_choices("evidence_sources", "verification_method"),
                      help="REQUIRED when --verification-status VERIFIED. How the "
                           "standing was established (D-0157).")
    p_as.add_argument("--verified-by-tool",
                      help="REQUIRED when --verification-method tool: which tool "
                           "(crossref, pubmed, semantic-scholar, ...). Invariant I4b.")
    p_as.add_argument("--verification-status",
                      # Read from the column, not restated. Migration 091 gave
                      # verification_status a CHECK, and derived_not_curated_audit went
                      # red on this literal within the same run -- the audit doing
                      # exactly its job: the moment a vocabulary gains a home in the
                      # schema, a hand-written copy of it becomes the second home rule 5
                      # forbids.
                      choices=dbcore.schema_choices("evidence_sources",
                                                    "verification_status"),
                      help="REQUIRED (a missing value is refused; UNVERIFIED is a real value). VERIFIED requires an independent connector/registry hit "
                           "(CrossRef, PubMed, Semantic Scholar, a second citing source). A source found only "
                           "in one citing document's bibliography, with no independent hit, is UNVERIFIED "
                           "with disposition OPEN, "
                           "not VERIFIED — do not upgrade it because the citing document looks authoritative.")
    p_as.add_argument("--slug", help="Link to slug. The slug and the label are resolved "
                                     "before anything is written; a refusal leaves no row.")
    p_as.add_argument("--local-ref-id",
                      help="Per-slug label (with --slug only). Optional: DERIVED from the "
                           "slug's own scheme when omitted. Give it where derivation "
                           "refuses (a slug whose labels mix schemes, GAP-013).")
    p_as.add_argument("--session", required=True)
    p_as.add_argument("--dry-run", action="store_true")

    # validate — RETIRED 2026-08-15 with scripts/validate_db.py. That script was
    # quarantined in the check registry (it queries doi_less_key, a column no
    # live table has) and superseded by scripts/tests/test_db_integrity.py.

    # ── CO-0009 Phase 1 Session 1b ─────────────────────────────────────────

    # add-conflict
    p_aconf = sub.add_parser("add-conflict", help="Insert a conflict record")
    p_aconf.add_argument("--conflict-id", help="CONF-NNNN (auto-generated if omitted)")
    p_aconf.add_argument("--parameter-id", dest="parameter_id", type=int, required=True,
                         help="base_parameters.parameter_id the two populations pull in "
                              "opposite directions on (the key, migration 122)")
    p_aconf.add_argument("--domain", required=True,
                         help="the skill's domain label for the parameter (prose; the key "
                              "is --parameter-id)")
    # Each side is a group in the three disability lenses (owner 2026-08-28), at least one per side (D-0182);
    # the writer orders the two sides, so either order is accepted.
    for _side in _CONFLICT_SIDES:
        p_aconf.add_argument(f"--identity-{_side}", help=f"side {_side}: base_taxonomy_identity.identity_code")
        p_aconf.add_argument(f"--icf-{_side}", help=f"side {_side}: base_icf.icf_code")
        p_aconf.add_argument(f"--needs-{_side}", help=f"side {_side}: access_needs.need_code")
    p_aconf.add_argument("--status", required=True,
                         choices=dbcore.schema_choices("conflicts", "status"))
    p_aconf.add_argument("--resolution")
    p_aconf.add_argument("--evidence")
    p_aconf.add_argument("--gap-id")
    p_aconf.add_argument("--source-skill", default="cross-population-conflict-mapper")
    p_aconf.add_argument("--session", required=True)
    p_aconf.add_argument("--dry-run", action="store_true")

    # update-conflict
    p_uconf = sub.add_parser("update-conflict", help="Update a conflict record")
    p_uconf.add_argument("--conflict-id", required=True)
    p_uconf.add_argument("--status", choices=dbcore.schema_choices("conflicts", "status"))
    p_uconf.add_argument("--resolution")
    p_uconf.add_argument("--evidence")
    p_uconf.add_argument("--gap-id")
    p_uconf.add_argument("--session", required=True)
    p_uconf.add_argument("--dry-run", action="store_true")

    # conflicts
    p_confs = sub.add_parser("conflicts", help="Query conflict records")
    p_confs.add_argument("--domain")
    p_confs.add_argument("--status", choices=dbcore.schema_choices("conflicts", "status"))
    p_confs.add_argument("--parameter-id", dest="parameter_id", type=int,
                         help="conflicts keyed on this base_parameters.parameter_id")
    p_confs.add_argument("--summary", action="store_true")

    # delete-connection
    p_dc = sub.add_parser("delete-connection",
                           help="RETIRE a connection by CON-ID in place (T-050: the row and its targets stay, "
                                "with the reason; a genuine deletion is the owner's to rule on)")
    p_dc.add_argument("--con-id", required=True)
    p_dc.add_argument("--reason", required=True, help="Why the connection is withdrawn. Stored in retirement_reason.")
    p_dc.add_argument("--session", required=True)
    p_dc.add_argument("--dry-run", action="store_true")

    # ── DR-2026-05-24: best-practice supersession protocol (migration 015) ─────
    # add-supersession-check
    p_asc = sub.add_parser("add-supersession-check",
                            help="Record a per-anchor-source supersession outcome (DR-2026-05-24)")
    p_asc.add_argument("--slug", required=True)
    p_asc.add_argument("--local-ref", required=True, help="Local ref id, e.g. RAP-23")
    p_asc.add_argument("--ref", required=True, help="Global ref_id, e.g. REF-00064")
    p_asc.add_argument("--tier", required=True, type=int,
                       choices=dbcore.schema_range("supersession_check", "anchor_tier"))
    # THE LADDER IS THE AUTHORITY HERE, not another table's CHECK. This flag writes
    # `supersession_check.anchor_evidence_type`, which declares NO CHECK -- so the
    # mechanical sweep that derived the other nineteen choices lists had nothing local to
    # read and pointed this one at `search_executions.target_evidence_type`, whose
    # vocabulary happens to be identical. That would have made a foreign column
    # authoritative for one it does not govern: correct today, silently wrong the day
    # either CHECK moves. `TIER_MAP`'s keys ARE the evidence-type vocabulary (the ratified
    # ladder `add-source` already validates against), and verified equal to that column's
    # CHECK when this was written. The real gap -- that `anchor_evidence_type`,
    # `evidence_sources.tier` and `evidence_sources.evidence_type` declare no CHECK at all,
    # so CLAUDE.md rule 8's "vocabularies come from the schema" has nothing to come from --
    # is recorded, not closed here: adding those CHECKs is a schema change against the
    # ladder and wants its own migration.
    p_asc.add_argument("--evidence-type", required=True,
                       choices=_ladder_evidence_types())
    p_asc.add_argument("--outcome", required=True, choices=dbcore.schema_choices("supersession_check", "outcome"))
    p_asc.add_argument("--superseding-refs", default="[]",
                       help="JSON array of FK ref_ids (for already-verified candidates)")
    p_asc.add_argument("--superseding-dois", default="[]",
                       help="JSON array of DOIs (for not-yet-INSERTed candidates per PI rule #10)")
    p_asc.add_argument("--refinement-dimension",
                       help="Required when outcome=refined_by; names the dimension refined")
    p_asc.add_argument("--divergence-notes",
                       help="Required when outcome=divergent_no_supersession; summarizes divergence")
    p_asc.add_argument("--search-strategy", required=True,
                       help="JSON object: {tool, query, date_filter, candidates_returned, candidates_reviewed}")
    p_asc.add_argument("--check-method", required=True, choices=dbcore.schema_choices("supersession_check", "check_method"))
    p_asc.add_argument("--notes")
    p_asc.add_argument("--session", required=True)
    p_asc.add_argument("--dry-run", action="store_true")

    # ── DR-2026-05-26: gap-driven mining protocol (migration 017) ─────
    # add-gap-mining
    p_agm = sub.add_parser("add-gap-mining",
                            help="Record a gap-driven mining attempt (DR-2026-05-26)")
    p_agm.add_argument("--gap-id", required=True, help="Gap ID, e.g. GAP-069")
    p_agm.add_argument("--search-strategy", required=True,
                       help="JSON object: {\"strategies\":[{\"tool\":...,\"query\":...,\"candidates_returned\":N},...]}")
    p_agm.add_argument("--candidates-returned", required=True, type=int)
    p_agm.add_argument("--candidates-reviewed", required=True, type=int)
    p_agm.add_argument("--outcome", required=True, choices=dbcore.schema_choices("gap_mining", "outcome"))
    p_agm.add_argument("--discoveries", default="[]",
                       help="JSON array of FK ref_ids INSERTed this attempt")
    p_agm.add_argument("--candidate-dois", default="[]",
                       help="JSON array of DOIs of unverified candidates (PI rule #10 gate)")
    p_agm.add_argument("--check-method", required=True, choices=dbcore.schema_choices("gap_mining", "check_method"))
    p_agm.add_argument("--notes")
    p_agm.add_argument("--session", required=True)
    p_agm.add_argument("--dry-run", action="store_true")

    # update-gap-addressability
    p_uga = sub.add_parser("update-gap-addressability",
                            help="Set gaps.mining_addressability per DR-2026-05-26")
    p_uga.add_argument("--gap-id", required=True)
    p_uga.add_argument("--addressability", required=True, choices=dbcore.schema_choices("gaps", "mining_addressability"))
    p_uga.add_argument("--session", required=True)
    p_uga.add_argument("--dry-run", action="store_true")

    # unmined-gaps
    p_ung = sub.add_parser("unmined-gaps",
                            help="Query gaps eligible for gap-driven mining")
    p_ung.add_argument("--gap-id", help="Filter to a specific gap_id (returns its state)")
    p_ung.add_argument("--priority", choices=dbcore.schema_choices("gaps", "priority"),
                       help="Filter to priority")
    p_ung.add_argument("--include-not-addressable", action="store_true",
                       help="Include NOT-ADDRESSABLE gaps in results (default: ADDRESSABLE only)")
    p_ung.add_argument("--include-recent", action="store_true",
                       help="Include gaps with created_at within last 6 months (default: skip)")

    # translations (T-049): a typed home for translations, attached by pointer
    def _pointer_args(p, required):
        p.add_argument("--source-table", required=required, help="The table of the cell to translate")
        p.add_argument("--source-column", required=required, help="Its text column")
        p.add_argument("--source-row-id", dest="source_row_key", required=required,
                       help="The row's single-column primary key. The cell is READ by this verb and only its hash "
                            "is stored; the original is never retyped and never touched")
        p.add_argument("--target-language", required=required,
                       help="A language lang_jur_map holds. No default (OD-02)")
        p.add_argument("--stage", required=required,
                       help="The pipeline stage making the request (a stage id of governance/pipeline-contract.yaml)")
        p.add_argument("--due-stage",
                       help="Override: the stage this request falls due at. Omit to let the contract's "
                            "translation rule decide when it is listed")

    p_rqt = sub.add_parser("request-translation",
                           help="Ask for a translation of one cell (a pointer, never a copy)")
    _pointer_args(p_rqt, True)
    p_rqt.add_argument("--session", required=True)
    p_rqt.add_argument("--dry-run", action="store_true")

    p_rct = sub.add_parser("record-translation",
                           help="Record a translation: of a request (--translation-id) or, opening one in the same "
                                "call, of a pointer. Refused if it adds, drops or changes a number of the original")
    p_rct.add_argument("--translation-id", type=int, help="The request to answer. Or give the pointer instead")
    _pointer_args(p_rct, False)
    p_rct.add_argument("--text", required=True, help="The translation")
    p_rct.add_argument("--translator-kind", required=True,
                       help="The kind of translator: the vocabulary of translations.translator_kind")
    p_rct.add_argument("--translator-name", required=True,
                       help="The model id, the tool and version, or the person")
    p_rct.add_argument("--supersedes", type=int,
                       help="A current translation of the same cell and language that this one corrects; "
                            "it is retired in place")
    p_rct.add_argument("--session", required=True)
    p_rct.add_argument("--dry-run", action="store_true")

    p_rvt = sub.add_parser("review-translation",
                           help="Review a translation. One shown to a reader is reviewed by an Opus-class "
                                "instance other than its translator (OD-30)")
    p_rvt.add_argument("--translation-id", type=int, required=True)
    p_rvt.add_argument("--verdict", required=True,
                       help="reviewed (a reader may be shown it) or rejected (--reason required)")
    p_rvt.add_argument("--reviewer-kind", required=True,
                       help="The kind of reviewer: the vocabulary of translations.reviewed_by_kind")
    p_rvt.add_argument("--reviewer-name", required=True,
                       help="Who reviewed it; never the translator. Its class is recorded by name, not verified")
    p_rvt.add_argument("--reason", help="Why; required to reject")
    p_rvt.add_argument("--session", required=True)
    p_rvt.add_argument("--dry-run", action="store_true")

    p_trl = sub.add_parser("translations", help="List the open translation requests due at a stage, or show the "
                                                "reviewed translations beside their originals (read-only)")
    p_trl.add_argument("--due-at",
                       help="A stage id: lists open requests whose due stage is this one, by the row's override "
                            "or else by the translation rule of governance/pipeline-contract.yaml")
    p_trl.add_argument("--show", action="store_true",
                       help="Print every reviewed, current translation beside its original, with who translated "
                            "and who reviewed it: what a reader is shown (OD-30)")

    args = _ARGS = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    # Bare stem in the DB (CLAUDE.md section 7): log-mining and log-search's junction rows
    # write `--session` themselves, past dbcore.audit, so the stem is taken here once (R3-15).
    if getattr(args, "session", None):
        args.session = dbcore.session_stem(args.session)

    if args.command == "migrate":
        import subprocess
        sys.exit(subprocess.call(
            [sys.executable, str(Path(__file__).parent / "migrate_db.py")]
        ))

    if args.command == "gaps":
        rows = get_open_gaps(priority=args.priority, closed=args.closed)
        if args.status:
            rows = [r for r in rows if args.status in r["status"]]
        _emit(rows)

    elif args.command == "connections":
        result = get_connections(
            status=args.status,
            confidence=args.confidence,
            summary=args.summary
        )
        _emit(result)

    elif args.command == "is-mined":
        result = is_mined(args.slug, args.ref)
        # THE OUTPUT SHAPE IS TOTAL, AND IT WAS NOT. `{"mined": False}` was emitted ONLY
        # when no citation_mining row existed; a row whose `executed` is False came back
        # with no `mined` key at all. Both skills branch on `mined: false` to decide
        # whether to invoke a mining pass, so the trigger never fired for exactly the
        # rows the owner ruling of 2026-09-18 says are owed -- REF-01002, REF-01003 and
        # REF-01004 among them. `mined` now always appears and always equals
        # `executed is True`, so a caller reading either key gets the same answer, and
        # `row_exists` distinguishes "no row" from "row says not mined" -- a distinction
        # `executed: null` did NOT carry (null means the ref names a source_locators
        # lead, which is a third thing again).
        if result:
            result = {**result, "mined": result.get("executed") is True,
                      "row_exists": True}
        else:
            result = {"mined": False, "executed": False, "row_exists": False}
        _emit(result)

    elif args.command == "log-mining":
        # PRINT WHAT THE WRITER DID, not a fixed dict. Until 2026-09-18 this reported
        # `logged: true` regardless, so a standing deferral the pass left undischarged
        # was invisible at the call site that created it.
        _emit(log_mining(
            slug=args.slug, ref_id=args.ref,
            direction=args.direction,
            session=args.session,
            dry_run=args.dry_run,
            deferred_reason=args.deferred_reason,
            status=args.mining_status,
            notes=args.notes,
            discharge_deferral=args.discharge_deferral,
        ))

    elif args.command == "next-id":
        id_funcs = {
            "connections": next_con_id,
            "gaps":        next_gap_id,
            "terms":       next_term_id,
            "conflicts":   next_conf_id,
            "ref":         next_ref,
        }
        _emit({"next_id": id_funcs[args.entity]()})

    elif args.command == "coverage":
        _emit(get_coverage_completeness(args.slug))

    elif args.command == "cell-status":
        _emit(cell_status(args.parameter_id, args.identity, args.icf, args.needs,
                          args.jurisdiction, args.language))

    elif args.command == "add-gap":
        gap_id = next_gap_id()
        data = {
            "gap_id": gap_id,
            "category": args.category,
            "priority": args.priority,
            "status": "OPEN",
            "description": args.description,
        }
        if args.skill:
            data["skill"] = args.skill
        if args.section:
            data["section"] = args.section
        for col, val in (("parameter_id", args.parameter), ("identity_code", args.identity),
                         ("icf_code", args.icf), ("needs_code", args.needs),
                         ("jurisdiction", args.jurisdiction),
                         ("language", args.language)):
            if val is not None:          # a blank is refused by insert_gap, not dropped here
                data[col] = val
        insert_gap(data, session=args.session, dry_run=args.dry_run)
        _emit({"gap_id": gap_id, "dry_run": args.dry_run})

    elif args.command == "close-gap":
        _emit(close_gap(args.gap_id, args.status, args.resolution_ref,
                        session=args.session, dry_run=args.dry_run, resolution_kind=args.resolution_kind))

    elif args.command == "add-connection":
        targets = ([("parameter_id", v) for v in args.t_parameters]
                   + [("slug", v) for v in args.t_slugs]
                   + [("identity_code", v) for v in args.t_identities]
                   + [("extraction_id", v) for v in args.t_extractions]
                   + [("methodology", v) for v in args.t_methodologies])
        data = {
            "con_id": args.con_id,
            "status": args.status,
            "confidence": args.confidence,
            "connection_type": args.connection_type,
            "filed_in": args.filed_in,
            "description": args.description,
            "source_skill": args.source_skill,
        }
        insert_connection(data, targets,
                          session=args.session, dry_run=args.dry_run)
        _emit({"con_id": data["con_id"], "dry_run": args.dry_run})

    elif args.command == "update-connection":
        update_connection_status(args.con_id, args.status,
                                 session=args.session, dry_run=args.dry_run)
        _emit({"updated": args.con_id, "status": args.status})

    elif args.command == "unmined":
        if args.slug:
            rows = get_unmined_sources(args.slug)
        else:
            rows = get_unmined_for_all_slugs(tier_max=args.tier_max)
        _emit(rows)

    elif args.command == "log-search":
        exec_id = log_search(
            slug=args.slug, language=args.language, query_text=args.query_text,
            engine=args.engine, depth_method=args.depth_method,
            session=args.session, jurisdiction=args.jurisdiction,
            target_tier=args.target_tier,
            target_evidence_type=args.target_evidence_type,
            target_scope=args.target_scope, terms_used=args.terms_used,
            mining_direction=args.mining_direction,
            results_found=args.results_found,
            results_screened=args.results_screened,
            results_admitted=args.results_admitted,
            saturation_signal=args.saturation_signal,
            admitted_ref_ids=args.admitted_ref_ids,
            deferred_reason=args.deferred_reason, backfill=args.backfill,
            findings_note=args.findings_note, harm_finding=args.harm_finding,
            prior_expectation=args.prior_expectation,
            origin=args.origin, mined_ref_id=args.mined_ref_id,
            origin_pass_id=args.origin_pass_id,
            result_artefacts=args.result_artefacts,
            identity_code=args.identity, icf_code=args.icf,
            needs_code=args.needs,
            parameter_id=args.parameter, absence_class=args.absence_class,
            gap_id=args.gap_id, form_ids=args.form_ids, dry_run=args.dry_run)
        _emit({"exec_id": exec_id, "slug": args.slug,
               "forms": len(set(args.form_ids or [])),
               "in_research_scope": _in_research_scope(args.language, args.jurisdiction),
               "admitted": len(args.admitted_ref_ids or []),
               "linked_artefacts": len(args.result_artefacts or []),
               "dry_run": args.dry_run})

    elif args.command == "add-candidate":
        cid = insert_search_candidate({
            "exec_id": args.exec_id, "found_under_slug": args.found_under_slug,
            "suggested_slug": args.suggested_slug, "disposition": args.disposition,
            "title": args.title, "locator": args.locator,
            "locator_status": args.locator_status, "tier_guess": args.tier_guess,
            "harm_finding": args.harm_finding, "why_not_admitted": args.why_not_admitted,
            "notes": args.notes, "surfaced_in": args.surfaced_in,
            "surfaced_quote": args.surfaced_quote,
        }, session=args.session, dry_run=args.dry_run)
        _emit({"candidate_id": cid, "dry_run": args.dry_run})

    elif args.command == "add-population-match":
        mid = insert_population_match({
            "ref_id": args.ref_id, "target_population": args.target_population,
            "study_population": args.study_population, "sample_size": args.sample_size,
            "match_grade": args.match_grade, "mismatch_note": args.mismatch_note,
            "gap_id": args.gap_id,
        }, session=args.session, dry_run=args.dry_run)
        _emit({"match_id": mid, "dry_run": args.dry_run})

    elif args.command == "add-economics-entry":
        eid = insert_economics_entry({
            "entry_id": args.entry_id, "pillar": args.pillar,
            "entry_type": args.entry_type, "ref_id": args.ref_id, "source": args.source,
            "finding": args.finding, "status": args.status,
            "value_numeric": args.value_numeric, "value_unit": args.value_unit,
            "currency": args.currency, "jurisdiction": args.jurisdiction,
            "notes": args.notes,
        }, session=args.session, dry_run=args.dry_run)
        _emit({"entry_id": eid, "dry_run": args.dry_run})

    elif args.command == "add-case-study":
        cs = insert_case_study({
            "case_study_id": args.case_study_id, "slug": args.slug, "title": args.title,
            "building_type": args.building_type, "location": args.location,
            "year": args.year, "harm_finding": args.harm_finding, "status": args.status,
            "sources": args.sources, "notes": args.notes,
        }, session=args.session, dry_run=args.dry_run)
        _emit({"case_study_id": cs, "dry_run": args.dry_run})

    elif args.command == "add-code-lead":
        lid = insert_code_lead({
            "jurisdiction": args.jurisdiction, "standard_name": args.standard_name,
            "clause": args.clause, "status": args.status,
            "recovered_from": args.recovered_from, "notes": args.notes,
        }, session=args.session, dry_run=args.dry_run,
            distinct_from=args.distinct_from, reason=args.reason)
        _emit({"lead_id": lid, "dry_run": args.dry_run})

    elif args.command == "update-code-lead":
        _emit(update_code_lead(args.lead_id, args.append_note, session=args.session,
                               status=args.status, clause=args.clause,
                               dry_run=args.dry_run))

    elif args.command == "correct-source":
        ch = correct_source(args.ref_id, args.fields, session=args.session,
                            log_session=args.log_session, dry_run=args.dry_run,
                            contributors=args.contributors)
        _emit({"ref_id": args.ref_id, "corrected": ch, "dry_run": args.dry_run})

    elif args.command == "amend-search":
        _emit(amend_search(args.exec_id, args.append_note, session=args.session,
                           dry_run=args.dry_run,
                           set_harm_finding=args.set_harm_finding,
                           set_target_evidence_type=args.set_target_evidence_type,
                           set_origin=args.set_origin,
                           set_mined_ref_id=args.set_mined_ref_id,
                           set_origin_pass_id=args.set_origin_pass_id,
                           add_result_artefacts=args.add_result_artefacts,
                           clear_target=args.clear_target,
                           set_absence_class=args.set_absence_class,
                           set_deferred_reason=args.set_deferred_reason))

    elif args.command == "amend-gap":
        # _emit, not a bare assignment: until 2026-09-25 both of these assigned the
        # writer's result to `out` and never printed it, so a successful amendment and a
        # no-op ("already on the row") were indistinguishable from the shell.
        _emit(amend_gap(args.gap_id, args.append_note, args.session, args.dry_run))
    elif args.command == "reattribute-candidate":
        _emit(reattribute_candidate(args.candidate_id, args.exec_id, args.reason,
                                    args.session, args.dry_run,
                                    surfaced_in=args.surfaced_in,
                                    surfaced_quote=args.surfaced_quote))
    elif args.command == "record-adversarial-pass":
        _emit(record_adversarial_pass(args.subject_session, args.subject_commit,
                                      args.reviewer_transcript, args.author_transcript,
                                      args.session, args.dry_run))
    elif args.command == "dispose-adversarial-finding":
        _emit(dispose_adversarial_finding(args.finding_id, args.disposition, args.ref,
                                          args.session, reason=args.reason,
                                          dry_run=args.dry_run))
    elif args.command == "close-adversarial-pass":
        result = close_adversarial_pass(args.pass_id, args.session, args.dry_run)
        for fid, toks in sorted(result["unresolved"].items()):
            print(f"REPORTED: finding {fid}: path token(s) that did not resolve to a "
                  f"file under the repo: {toks}", file=sys.stderr)
        for fid, toks in sorted(result["database_only"].items()):
            print(f"REPORTED: finding {fid} was admitted only on {toks}, inside the "
                  f"database's directory; the database is not an artefact of attack.",
                  file=sys.stderr)
        _emit(result)
    elif args.command == "resolve-candidate":
        _emit(resolve_candidate(args.candidate_id, args.disposition, args.redescription,
                                session=args.session, admitted_ref_id=args.admitted_ref_id,
                                dry_run=args.dry_run, suggested_slug=args.suggested_slug,
                                clear_suggested_slug=args.clear_suggested_slug,
                                why_not_admitted=args.why_not_admitted))
    elif args.command == "link-admission":
        _emit(link_admission(args.exec_id, args.ref_id, args.reason,
                             session=args.session, dry_run=args.dry_run))
    elif args.command == "unlink-admission":
        _emit(unlink_admission(args.exec_id, args.ref_id, args.reason,
                               session=args.session, dry_run=args.dry_run))
    elif args.command == "amend-population-match":
        _emit(amend_population_match(args.match_id, args.match_grade, args.reason,
                                     session=args.session, dry_run=args.dry_run))
    elif args.command == "amend-term":
        _emit(amend_term(args.term_id, args.field, args.replacement, args.reason,
                         session=args.session, dry_run=args.dry_run))

    elif args.command == "amend-source":
        _emit(amend_source(args.ref_id, args.field, args.replacement, args.reason,
                           session=args.session, dry_run=args.dry_run,
                           tier=args.tier, scope=args.scope,
                           co1_provenance=args.co1_provenance,
                           co1_source_type=args.co1_source_type))

    elif args.command == "retire-specification":
        _emit(retire_specification(args.specification_id, reason=args.reason,
                                   superseded_by=args.superseded_by,
                                   session=args.session, dry_run=args.dry_run))
    elif args.command == "link-source-slug":
        _emit(link_source_slug(args.ref_id, args.slug, args.rationale,
                               session=args.session, dry_run=args.dry_run,
                               local_ref_id=args.local_ref_id))

    elif args.command == "supersede-source":
        _emit(supersede_source(args.ref_id, args.by, args.reason,
                               session=args.session, dry_run=args.dry_run))

    elif args.command == "update-locator":
        _emit(update_locator(args.ref_id, args.status, session=args.session,
                             reason=args.reason, dry_run=args.dry_run))

    elif args.command == "observe-term":
        _emit(observe_term({
            "ref_id": args.ref_id, "surface_form": args.surface_form,
            "language": args.language, "locator": args.locator,
            "context_quote": args.context_quote, "notes": args.notes,
            "verbatim_exempt": args.verbatim_exempt,
        }, session=args.session, dry_run=args.dry_run))

    elif args.command == "add-term":
        _emit(insert_term(
            from_observation=args.from_observation,
            canonical_en=args.canonical_en,
            rationale=args.rationale,
            definition=args.definition,
            domain=args.domain,
            scope_note=args.scope_note,
            session=args.session,
            dry_run=args.dry_run,
            distinct_from=args.distinct_from,
            attestation=args.attestation, first_form=args.first_form,
            form_language=args.form_language, form_jurisdiction=args.form_jurisdiction,
            source_url=args.source_url, source_page=args.source_page,
            source_line=args.source_line, source_clause=args.source_clause,
            usage_type=args.usage_type, judge=args.judge,
        ))

    elif args.command == "set-parameter-direction":
        _emit(set_parameter_direction(
            parameter_id=args.parameter_id, direction=args.direction,
            rationale=args.rationale, ref_id=args.ref_id, session=args.session,
            dry_run=args.dry_run))

    elif args.command == "add-parameter":
        _emit(insert_parameter(
            term_id=args.term_id,
            notes=args.notes,
            session=args.session,
            quantity_kind=args.quantity_kind,
            dry_run=args.dry_run,
            **_kind_warrant_args(args),
        ))

    elif args.command == "set-parameter-kind":
        _emit(set_parameter_kind(
            parameter_id=args.parameter_id, quantity_kind=args.quantity_kind, session=args.session,
            dry_run=args.dry_run, **_kind_warrant_args(args)))

    elif args.command == "add-quantity-kind":
        _emit(insert_quantity_kind(
            kind_id=args.kind_id, definition=args.definition, approval_ref=args.approval_ref,
            session=args.session, dry_run=args.dry_run))

    elif args.command == "decline-parameter":
        _emit(decline_parameter(
            term_id=args.term_id,
            reason=args.reason,
            session=args.session,
            dry_run=args.dry_run,
        ))

    elif args.command == "add-term-relation":
        _emit(add_term_relation(
            args.from_term, args.kind, args.to_term, args.reason, args.session,
            source_url=args.source_url, source_page=args.source_page, source_line=args.source_line,
            source_clause=args.source_clause, ref_id=args.ref_id, dry_run=args.dry_run))

    elif args.command == "retire-term-relation":
        _emit(retire_term_relation(args.relation_id, args.reason, args.session, dry_run=args.dry_run))

    elif args.command == "element-parameters":
        _emit(element_parameters(args.element))

    elif args.command == "propose-identity-need-icf":
        _emit(propose_identity_need_icf(
            args.identity, args.need, args.icf_code, args.warrant, args.session,
            not_applicable=args.not_applicable, dry_run=args.dry_run))

    elif args.command == "review-identity-need-icf":
        _emit(review_identity_need_icf(
            args.triple_ids, args.decision, args.approval_ref, args.reason, args.session, dry_run=args.dry_run))

    elif args.command == "lens-crosswalk":
        _emit(lens_crosswalk(args.identity, args.need, args.icf_code, args.uncovered, args.retired))

    elif args.command == "record-scan":
        _emit(record_scan({
            "ref_id": args.ref_id, "mode": args.mode,
            "target_parameter_id": args.target_parameter_id,
            "text_scope": args.text_scope, "file_sha256": args.file_sha256,
            "method": args.method, "open_pass_done": args.open_pass_done,
            "catalogue_version": args.catalogue_version, "notes": args.notes,
            "clauses": _clauses_file(args.clauses) if args.clauses else None,
        }, session=args.session, dry_run=args.dry_run))

    elif args.command == "defer-reading":
        _emit(defer_reading(args.ref_id, args.parameter_id, args.reason, session=args.session,
                            dry_run=args.dry_run))

    elif args.command == "retire-parameter":
        _emit(retire_parameter(args.parameter_id, args.reason, session=args.session,
                               dry_run=args.dry_run))

    elif args.command == "merge-parameter":
        _emit(merge_parameter(args.from_id, args.into_id, args.reason,
                              session=args.session, dry_run=args.dry_run))

    elif args.command == "rename-term":
        _emit(rename_term(args.term_id, args.canonical_en, args.reason,
                          session=args.session, from_observation=args.from_observation,
                          ruling_quote=args.ruling_quote, dry_run=args.dry_run,
                          from_form=args.from_form, judge=args.judge))

    elif args.command == "revoke-declination":
        _emit(revoke_declination(args.term_id, args.reason, args.decision_ref,
                                 session=args.session, dry_run=args.dry_run))

    elif args.command == "annotate-parameter":
        _emit(annotate_parameter(args.parameter_id, args.note, session=args.session,
                                 dry_run=args.dry_run))

    elif args.command == "add-alias":
        _emit(add_alias(args.term_id, args.observation_id, args.alias_type,
                        session=args.session, dry_run=args.dry_run, alias=args.alias,
                        language=args.language, jurisdiction=args.jurisdiction,
                        source_url=args.source_url, source_page=args.source_page,
                        source_line=args.source_line, source_clause=args.source_clause,
                        attestation=args.attestation, seed=args.seed,
                        approval_ref=args.approval_ref, usage_type=args.usage_type))

    elif args.command == "mint-term-from-catalogue":
        _emit(mint_term_from_catalogue(
            args.catalogue, args.entry_ref, args.canonical_en, args.definition,
            args.approval_ref, session=args.session,
            domain=args.domain, scope_note=args.scope_note, dry_run=args.dry_run))

    elif args.command == "add-jurisdiction":
        _emit(add_jurisdiction(args.code, args.kind, args.parent, args.approval_ref,
                               session=args.session, dry_run=args.dry_run, name=args.name))

    elif args.command == "name-jurisdiction":
        _emit(name_jurisdiction(args.code, args.name, session=args.session, dry_run=args.dry_run))

    elif args.command == "add-lang-jur-pair":
        _emit(add_lang_jur_pair(args.language, args.jurisdiction, args.role, args.notes, args.approval_ref,
                                session=args.session, dry_run=args.dry_run))

    elif args.command == "set-pair-scope":
        _emit(set_pair_scope(args.language, args.jurisdiction, args.scope_status, args.approval_ref,
                             session=args.session, dry_run=args.dry_run))

    elif args.command == "add-identity":
        _emit(add_identity(args.code, args.display_name, args.category, args.description, args.parent,
                           args.approval_ref, session=args.session, dry_run=args.dry_run))

    elif args.command == "amend-identity":
        _emit(amend_identity(args.code, args.display_name, args.description, args.category, args.approval_ref,
                             args.reason, session=args.session, dry_run=args.dry_run))

    elif args.command == "register-root":
        _emit(register_root(args.root_id, args.description, args.root_type, args.provenance,
                            args.population_note, args.notes, session=args.session, dry_run=args.dry_run))

    elif args.command == "retire-identity":
        _emit(retire_identity(args.code, args.need, args.to_identity, args.approval_ref, args.reason,
                              session=args.session, dry_run=args.dry_run))

    elif args.command == "retire-population-icf-link":
        _emit(retire_population_icf_link(args.link_id, args.reason, session=args.session, dry_run=args.dry_run))

    elif args.command == "raise-follow-up":
        _emit(raise_follow_up(args.extraction_id, args.reason, args.warrant,
                              session=args.session, dry_run=args.dry_run))

    elif args.command == "resolve-follow-up":
        _emit(resolve_follow_up(args.follow_up_id, args.resolution,
                                session=args.session, dry_run=args.dry_run))

    elif args.command == "add-icf-code":
        _emit(insert_icf_code(
            icf_code=args.icf_code, title=args.title,
            title_payload=args.title_payload, notes=args.notes,
            session=args.session, dry_run=args.dry_run))

    elif args.command == "set-icf-title":
        _emit(set_icf_title(
            icf_code=args.icf_code, title=args.title,
            title_payload=args.title_payload, session=args.session, dry_run=args.dry_run))

    elif args.command == "import-icf-tree":
        _emit(import_icf_tree(payload=args.payload, session=args.session, dry_run=args.dry_run))

    elif args.command == "icf-glossary":
        _emit(icf_glossary(args.umbrella))

    elif args.command == "add-population-icf-link":
        _emit(insert_population_icf_link(
            population=args.population, icf_code=args.icf_code,
            mechanism=args.mechanism, mapping_confidence=args.mapping_confidence,
            provenance=args.provenance, notes=args.notes,
            session=args.session, dry_run=args.dry_run))

    elif args.command == "raise-determination-gate":
        _emit(raise_determination_gate(
            parameter_id=args.parameter_id, identity=args.identity,
            icf=args.icf, needs=args.needs,
            verdict=args.verdict, trigger_ref_id=args.trigger_ref_id,
            trigger_tier=args.trigger_tier,
            trigger_evidence_type=args.trigger_evidence_type,
            detail=args.detail, session=args.session, dry_run=args.dry_run))

    elif args.command == "resolve-determination-gate":
        _emit(resolve_determination_gate(
            gate_id=args.gate_id, rationale=args.rationale,
            session=args.session, dry_run=args.dry_run))

    elif args.command == "add-extraction":
        # The lens flags are named for the LENS and stored in the COLUMN; the mapping
        # is stated once, here, and mirrors db._LENS_COLUMNS' key order.
        _ax = {"ref_id": args.ref_id,
               "parameter_id": args.parameter_id, "provision_term_id": args.provision_term_id,
               "identity_code": args.identity, "icf_code": args.icf,
               "needs_code": args.needs,
               "lens_basis": args.lens_basis, "lens_basis_text": args.lens_basis_text,
               "lens_basis_reason": args.lens_basis_reason,
               "lens_connection_ref": args.lens_connection_ref,
               "claim_type": args.claim_type, "claimed_value": args.claimed_value,
               "claimed_unit": args.claimed_unit, "claim_text": args.claim_text,
               "value_as_written": args.value_as_written,
               "source_section": args.source_section,
               "jurisdiction": args.jurisdiction, "setting": args.setting,
               "extraction_method": args.extraction_method,
               "extraction_status": args.extraction_status,
               "root_id": args.root_id, "root_type": args.root_type,
               "root_ref_id": args.root_ref_id, "echo_of": args.echo_of,
               "measurement_paradigm": args.measurement_paradigm,
               "device_class": args.device_class,
               "root_population_note": args.root_population_note,
               "root_classification_basis": args.root_classification_basis,
               "contested": args.contested, "file_anchor": args.file_anchor,
               "locator_scheme": args.locator_scheme, "loc_note": args.loc_note,
               "clause_id": args.clause_id, "notes": args.notes,
               "figure_role": args.figure_role, "comparator": args.comparator,
               "harm_finding": 1 if args.harm_finding else None}
        for _lvl in ("division", "part", "section", "subsection", "paragraph",
                     "clause", "subclause"):
            _ax[f"loc_{_lvl}"] = getattr(args, f"loc_{_lvl}")
            _ax[f"loc_{_lvl}_end"] = getattr(args, f"loc_{_lvl}_end")
        _relations = _build_relation_groups(
            args.relations, args.to_extractions, args.to_labels, args.to_kinds,
            args.stateds, args.quotes, args.input_roles, args.cross_sources)
        _emit(insert_extraction(_ax, session=args.session, dry_run=args.dry_run,
                                relations=_relations,
                                verbatim_exempt=args.verbatim_exempt))

    elif args.command == "relate-extraction":
        if args.repoint:
            # REFUSE THE FLAGS --repoint CANNOT HONOUR, rather than dropping them.
            # `repoint_extraction_relation` takes from/relation/to-extraction/old-label
            # and nothing else -- it NULLs the label and kind and ledgers the old label,
            # by definition leaving the edge's own assertion untouched. The subparser is
            # shared with the create path, so seven of its flags were accepted here and
            # silently discarded: an operator typing `--repoint --quote "..."` got no
            # quote and no complaint. CLAUDE.md section 8: "an unread field, an uncalled
            # script and an unregistered check are the same defect."
            _ignored = [n for n, v in (
                ("--to-label", args.to_label), ("--to-kind", args.to_kind),
                ("--stated", args.stated), ("--quote", args.quote),
                ("--input-role", args.input_role), ("--notes", args.notes),
                ("--cross-source", args.cross_source_reason)) if v]
            if _ignored:
                raise Refusal(
                    f"relate-extraction --repoint does not accept "
                    f"{', '.join(_ignored)}. Repointing turns an existing LABEL edge "
                    f"into a ROW pointer; it does not restate what the edge asserts, "
                    f"so those values would be silently dropped. Repoint first, then "
                    f"amend the edge if its assertion is also wrong. Nothing was "
                    f"written.")
            _emit(repoint_extraction_relation(
                args.from_extraction, args.relation, args.to_extraction,
                old_label=args.old_label, session=args.session, dry_run=args.dry_run))
        else:
            _emit(relate_extraction(
                args.from_extraction, args.relation, session=args.session,
                dry_run=args.dry_run, to_extraction=args.to_extraction,
                to_label=args.to_label, to_kind=args.to_kind, stated=args.stated,
                quote=args.quote, input_role=args.input_role, notes=args.notes,
                cross_source_reason=args.cross_source_reason))

    elif args.command == "amend-extraction":
        _emit(amend_extraction(args.extraction_id, args.field, args.value,
                               args.reason, session=args.session,
                               dry_run=args.dry_run))

    elif args.command == "add-lens-link":
        _emit(add_lens_link(args.extraction_id, args.session, identity=args.identity, icf=args.icf,
                            needs=args.needs, basis=args.basis, basis_text=args.basis_text,
                            basis_reason=args.basis_reason, connection_ref=args.connection_ref,
                            dry_run=args.dry_run))

    elif args.command == "retire-lens-link":
        _emit(retire_lens_link(args.link_id, args.reason, args.session, dry_run=args.dry_run))

    elif args.command == "retire-extraction":
        _emit(retire_extraction(args.extraction_id, args.reason, args.session, dry_run=args.dry_run))

    elif args.command == "derive-extraction":
        _emit(derive_extraction(
            ref_id=args.ref_id, parameter_id=args.parameter_id,
            identity=args.identity, icf=args.icf, needs=args.needs,
            lens_basis=args.lens_basis, lens_basis_text=args.lens_basis_text,
            lens_basis_reason=args.lens_basis_reason, lens_connection_ref=args.lens_connection_ref,
            base=args.base, delta=args.delta,
            claimed_value=args.claimed_value, session=args.session, dry_run=args.dry_run))

    elif args.command == "adjudicate-term":
        _emit(adjudicate_term(args.observation_id, args.outcome, args.rationale,
                              session=args.session, term_id=args.term_id,
                              dry_run=args.dry_run))

    elif args.command == "add-locator":
        rid = insert_locator({
            "ref_id": args.ref_id, "doi": args.doi, "pmid": args.pmid,
            "pmcid": args.pmcid, "isbn": args.isbn, "issn": args.issn, "url": args.url,
            "standard_number": args.standard_number, "title": args.title,
            "authors": args.authors, "pub_year": args.pub_year,
            "tier_claimed": args.tier_claimed, "recovered_from": args.recovered_from,
            "status": args.status, "used_in_bpcs": args.used_in_bpcs, "notes": args.notes,
        }, session=args.session, dry_run=args.dry_run)
        _emit({"ref_id": rid, "dry_run": args.dry_run})

    elif args.command == "add-source":
        if not args.author and not args.authors:
            parser.error("add-source needs --author (repeatable, preferred) or --authors")
        if args.author and args.authors:
            parser.error("give --author or --authors, not both: two spellings of the "
                         "author list is the copy this migration removes")
        data = {
            "ref_id": args.ref_id,
            "year": args.year,
            "title": args.title,
            "tier": args.tier,
        }
        if args.doi:
            data["doi"] = args.doi
        if args.pmid:
            data["pmid"] = args.pmid
        if args.jurisdiction:
            data["jurisdiction"] = args.jurisdiction
        if args.evidence_type:
            data["evidence_type"] = args.evidence_type
        if args.lang_detected:
            data["lang_detected"] = args.lang_detected
        if args.lang_detection_method:
            data["lang_detection_method"] = args.lang_detection_method
        if args.metadata_quality:
            data["metadata_quality"] = args.metadata_quality
        if args.verification_status:
            data["verification_status"] = args.verification_status
        if args.verification_method:
            data["verification_method"] = args.verification_method
        if args.verified_by_tool:
            data["verified_by_tool"] = args.verified_by_tool
        for _flag, _col in (("url", "url"), ("url_accessed", "url_accessed"),
                            ("pages", "pages"),
                            ("doi_resolution_outcome", "doi_resolution_outcome"),
                            # The Co-1 warrant and its companions. Omitting these here on
                            # 2026-09-02 made the flag parse, the refusal pass, and the value
                            # silently never reach the row — a worse failure than no flag at
                            # all, because the CLI would have reported success on a Co-1
                            # admission whose warrant was dropped on the floor.
                            ("co1_provenance", "co1_provenance"),
                            ("co1_source_type", "co1_source_type"),
                            ("synthesis_attribution_required",
                             "synthesis_attribution_required"),
                            # Added 2026-09-02: research_protocol_audit CHECK 7 asks for
                            # this on every verified citation and nothing could write it,
                            # so all nine of batch 05's sources failed it and none could
                            # be fixed honestly -- a prior recorded after reading the
                            # source is not a prior.
                            # Added 2026-09-18 (batch 18): the report/venue set. Same
                            # failure shape as the 2026-09-02 note above -- a flag that
                            # parses and never reaches the row reports success on a write
                            # that did not happen.
                            ("source_type", "source_type"),
                            ("institution", "institution"),
                            ("report_number", "report_number"),
                            ("series", "series"),
                            ("series_number", "series_number"),
                            ("publisher", "publisher"),
                            ("publisher_location", "publisher_location"),
                            ("book_title", "book_title"),
                            ("grey_flag", "grey_flag"),
                            ("grey_reason", "grey_reason"),
                            ("standard_number", "standard_number"),
                            ("processing_blocked_reason", "processing_blocked_reason"),
                            ):
            _v = getattr(args, _flag, None)
            # `is not None`, not truthiness: synthesis_attribution_required is an int flag
            # and 0 is a real, meaningful value that `if _v` would discard.
            if _v is not None:
                data[_col] = _v
        # THE TIER IS DERIVED, NOT ASKED FOR (2026-09-10; --tier made optional in step 3 evidence).
        # schemas/tier_derivation.py's TIER_MAP is the ratified ladder as a total function of
        # (evidence_type, scope); the column stays (committed data migrations insert it: `grep -lE 'INSERT INTO "?evidence_sources"? \([^)]*\btier\b' scripts/migrations/data_*.sql`) but
        # no operator retypes it. A --tier that disagrees is refused. Six of the eight types
        # admit exactly one scope, which is supplied; clinical and standard_eb carry a real
        # judgment and must say it. The ladder is IMPORTED, never restated here.
        #
        # LAYER: this is a Layer 1 refusal in a Layer 1 writer, deriving from the Layer 1
        # model. The ladder is IMPORTED from schemas/tier_derivation.py, never restated
        # here — a second copy of a ratified rule is the dual home rule 5 forbids, and a
        # CLI whose refusals come from its own list rather than the one authority is the
        # thing this file exists not to be.
        _etype = (args.evidence_type or "").lower()
        if not _etype:
            # BYPASS CLOSED 2026-09-10. The guard below used to be `if _etype:`, so
            # omitting --evidence-type skipped it entirely and a bare `--tier 1` landed
            # a row with type NULL and scope NULL — underivable by construction, which
            # is the precise thing the guard exists to prevent. Proven on a scratch
            # copy: REF-90001 (tier 1, type NULL, scope NULL) accepted.
            raise Refusal(
                "--evidence-type is REQUIRED. The tier is derived from "
                "(evidence_type, scope) — with no type there is nothing to derive it "
                "from, and --tier alone is an assertion.\n"
                "Types: clinical, co1, co2, sr_meta, grey, standard_eb, national_fw, code.")
        # STORE THE NORMALISED FORM. --evidence-type CLINICAL used to derive from the
        # lowercased value and then store the raw string, so the row satisfied the ladder
        # at write time and was invisible to every reader afterwards —
        # assess_cell.classify() compares against lowercase literals, so a 'CLINICAL'
        # source falls into the `other` bucket and silently stops anchoring anything.
        args.evidence_type = _etype
        data["evidence_type"] = _etype
        if True:
            from schemas.tier_derivation import (  # noqa: E402
                TIER_MAP, VALID_SCOPES_BY_TYPE, derive_tier)
            _valid = VALID_SCOPES_BY_TYPE.get(_etype)
            if _valid is None:
                raise Refusal(
                    f"--evidence-type {_etype!r} is not on the ratified ladder. "
                    f"Known types: {sorted(VALID_SCOPES_BY_TYPE)}")
            _scope = args.scope
            if _scope is None and len(_valid) == 1:
                _scope = next(iter(_valid))          # forced by the type; not a judgment
            if _scope is None:
                raise Refusal(
                    f"--scope is REQUIRED for --evidence-type {_etype!r}: it is the "
                    f"discriminator the ratified tier is derived from, and this type "
                    f"spans more than one tier. Choose {sorted(_valid)}.\n"
                    f"Without it the tier is an assertion, and a tier that cannot be "
                    f"derived cannot be contested.")
            if _scope not in _valid:
                raise Refusal(
                    f"--scope {_scope!r} is not admissible for --evidence-type "
                    f"{_etype!r}; valid: {sorted(_valid)}")
            _derived = derive_tier(_etype, _scope)
            if args.tier is not None and args.tier != _derived:
                raise Refusal(
                    f"--tier {args.tier} contradicts the ratified ladder: "
                    f"({_etype}, {_scope}) derives tier {_derived}.\n"
                    f"The tier is not a free integer — it is a function of the evidence "
                    f"type and its scope. Either the scope is wrong or the tier is; "
                    f"say which, do not assert past it.")
            data["scope"] = _scope
            data["tier"] = _derived

        # THE CO-1 WARRANT REFUSAL (D-0178, ratified 2026-08-31). A Co-1 admission whose
        # warrant is not stated is "unwarranted-pending", and Co-1 is co-primary with T1
        # under CRPD Art 4.3 — this is the tier where the claim rests entirely on disabled
        # people having produced the work. CLAUDE.md §6: "Erasing them while claiming the
        # tier is the worst failure available here." On 2026-09-01 two Co-1 rows were
        # written with co1_provenance NULL because the CLI could not say it; nothing
        # refused them. Now something does.
        if (args.evidence_type or "").lower() == "co1" and not args.co1_provenance:
            raise Refusal(
                "--co1-provenance is REQUIRED for --evidence-type co1. "
                + CO1_WARRANT_REQUIRED
                + "admit it at its actual tier and say why in --notes.")
        if args.co1_source_type is not None:
            from schemas.enums import Co1SourceType  # noqa: E402
            _members = sorted(m.value for m in Co1SourceType)
            if args.co1_source_type not in _members:
                raise Refusal(
                    f"--co1-source-type {args.co1_source_type!r} is not a member of "
                    f"schemas.enums.Co1SourceType: {_members}. The column declares no CHECK, "
                    f"so the enum is its vocabulary. Nothing was written.")
        # THE SLUG AND ITS LABEL ARE RESOLVED READ-ONLY BEFORE ANY WRITE, and the
        # source and its link are then written in ONE transaction.
        #
        # History, because each step was a defect. (1) The link INSERT sat inside
        # `if args.slug and args.local_ref_id:` while the _emit announced
        # "linked_slug" unconditionally, so `--slug X` without a label wrote no
        # link and said it had. (2) The guard added for that was written AFTER
        # insert_evidence_source, so its refusal left an ORPHAN admission (REF-09999,
        # 2026-09-17). (3) --local-ref-id then became optional and derived -- and the
        # derivation's own refusal (a slug whose labels mix schemes) still fired only
        # inside insert_source_slug_link, after the source had committed. A comment
        # here claimed "refuse before any write" while that was false: batch 23 left
        # an orphan this way and had to hand-delete it (GAP-058). (4) Under --dry-run
        # the second block's foreign key could not see the rolled-back source, so
        # `add-source --slug ... --dry-run` crashed with a traceback.
        #
        # The pre-check below calls the same guards insert_source_slug_link runs, so
        # there is one rule; the shared transaction means that if anything still
        # refuses after the source INSERT, nothing is committed.
        if args.local_ref_id is not None and not args.slug:
            raise Refusal(
                "--local-ref-id was given without --slug. The label is per-slug and "
                "would not be written. Nothing was written.")
        label = None
        if args.slug:
            with connect(readonly=True) as _c:
                _check_slug_filable(_c, args.slug)
                # `or ""`: a source with no id yet holds no label, so any holder refuses
                # (`ref_id<>NULL` would match nothing and never refuse).
                label = _check_link_label(_c, args.slug, args.local_ref_id,
                                          args.ref_id or "")
        authors = (parse_author_flags(args.author) if args.author
                   else parse_author_display(args.authors))
        local_ref_id = None
        with connect(args.dry_run) as _w:
            ref_id = insert_evidence_source(data, session=args.session,
                                            dry_run=args.dry_run, authors=authors,
                                            conn=_w)
            if args.slug:
                wrote, local_ref_id = insert_source_slug_link(
                    ref_id, args.slug, label, session=args.session, conn=_w)
                if not wrote:
                    raise Refusal(
                        f"the slug link {ref_id} -> '{args.slug}' affected no row, so "
                        f"neither it nor the source was written. Re-run and read the "
                        f"refusal.")
        _emit({"ref_id": ref_id, "linked_slug": args.slug,
               "local_ref_id": local_ref_id, "dry_run": args.dry_run})


    # ── CO-0009 Phase 1 Session 1b ─────────────────────────────────────────

    elif args.command == "add-conflict":
        conf_id = args.conflict_id if args.conflict_id else next_conf_id()
        data = {
            "conflict_id": conf_id,
            "parameter_id": args.parameter_id,
            "domain":      args.domain,
            **{f"{col}_{side}": getattr(args, f"{col.split('_')[0]}_{side}")
               for side in _CONFLICT_SIDES for col in _LENS_COLUMNS},
            "status":      args.status,
            "source_skill": args.source_skill,
        }
        if args.resolution:  data["resolution"] = args.resolution
        if args.evidence:    data["evidence"]   = args.evidence
        if args.gap_id:      data["gap_id"]     = args.gap_id
        insert_conflict(data, session=args.session, dry_run=args.dry_run)
        _emit({"conflict_id": conf_id, "dry_run": args.dry_run})

    elif args.command == "update-conflict":
        update_conflict(
            args.conflict_id, session=args.session,
            status=args.status, resolution=args.resolution,
            evidence=args.evidence, gap_id=args.gap_id,
            dry_run=args.dry_run,
        )
        _emit({"updated": args.conflict_id})

    elif args.command == "conflicts":
        result = get_conflicts(
            domain=args.domain,
            status=args.status, summary=args.summary,
            parameter_id=args.parameter_id,
        )
        _emit(result)

    elif args.command == "delete-connection":
        delete_connection(args.con_id, args.reason, session=args.session, dry_run=args.dry_run)
        _emit({"retired": args.con_id, "dry_run": args.dry_run})

    elif args.command == "add-supersession-check":
        # DR-2026-05-24 — per-anchor-source supersession outcome
        sup_refs = json.loads(args.superseding_refs) if args.superseding_refs else []
        sup_dois = json.loads(args.superseding_dois) if args.superseding_dois else []
        # Validate strategy is parseable JSON
        try:
            strategy = json.loads(args.search_strategy)
        except json.JSONDecodeError as e:
            _json_refusal(f"--search-strategy is not valid JSON: {e}")
        # Validate outcome-specific required args (mirrors SQL CHECK)
        if args.outcome == "refined_by" and not args.refinement_dimension:
            _json_refusal("outcome=refined_by requires --refinement-dimension")
        if args.outcome == "divergent_no_supersession" and not args.divergence_notes:
            _json_refusal("outcome=divergent_no_supersession requires --divergence-notes")
        if args.outcome in ("superseded_by", "refined_by", "divergent_no_supersession") and not (sup_refs or sup_dois):
            _json_refusal(f"outcome={args.outcome} requires --superseding-refs or --superseding-dois")
        if args.outcome == "co1_addition_logged" and args.evidence_type != "co1":
            _json_refusal("outcome=co1_addition_logged only valid for evidence_type=co1")
        check_id = add_supersession_check(
            slug=args.slug, local_ref_id=args.local_ref, ref_id=args.ref,
            anchor_tier=args.tier, anchor_evidence_type=args.evidence_type,
            outcome=args.outcome,
            superseding_ref_ids=sup_refs, superseding_dois=sup_dois,
            refinement_dimension=args.refinement_dimension,
            divergence_notes=args.divergence_notes,
            search_strategy_record=json.dumps(strategy),
            candidates_returned=int(strategy.get("candidates_returned", 0)),
            candidates_reviewed=int(strategy.get("candidates_reviewed", 0)),
            check_method=args.check_method,
            notes=args.notes,
            session=args.session, dry_run=args.dry_run,
        )
        _emit({"check_id": check_id, "dry_run": args.dry_run})

    elif args.command == "add-gap-mining":
        # DR-2026-05-26 — per-gap mining attempt (migration 017)
        # Validate JSON fields up-front
        try:
            strategy = json.loads(args.search_strategy)
        except json.JSONDecodeError as e:
            _json_refusal(f"--search-strategy is not valid JSON: {e}")
        try:
            discoveries = json.loads(args.discoveries) if args.discoveries else []
            if not isinstance(discoveries, list):
                raise Refusal("--discoveries must be a JSON array")
        except (json.JSONDecodeError, ValueError) as e:
            _json_refusal(f"--discoveries: {e}")
        try:
            cand_dois = json.loads(args.candidate_dois) if args.candidate_dois else []
            if not isinstance(cand_dois, list):
                raise Refusal("--candidate-dois must be a JSON array")
        except (json.JSONDecodeError, ValueError) as e:
            _json_refusal(f"--candidate-dois: {e}")
        # Validate outcome-specific required args (mirrors SQL CHECK)
        if args.outcome == "closure_evidence_found" and not discoveries:
            _json_refusal("outcome=closure_evidence_found requires at least one entry in --discoveries")
        if args.outcome == "gap_recategorized" and (not args.notes or len(args.notes) < 20):
            _json_refusal("outcome=gap_recategorized requires --notes (>=20 chars)")
        if args.outcome == "deferred" and (not args.notes or len(args.notes) < 10):
            _json_refusal("outcome=deferred requires --notes (>=10 chars)")
        gap_mining_id = add_gap_mining(
            gap_id=args.gap_id,
            search_strategy_record=json.dumps(strategy),
            candidates_returned=args.candidates_returned,
            candidates_reviewed=args.candidates_reviewed,
            outcome=args.outcome,
            discoveries_logged=discoveries,
            candidate_dois=cand_dois,
            check_method=args.check_method,
            notes=args.notes,
            session=args.session, dry_run=args.dry_run,
        )
        _emit({"gap_mining_id": gap_mining_id, "dry_run": args.dry_run})

    elif args.command == "update-gap-addressability":
        # DR-2026-05-26 — set gaps.mining_addressability
        update_gap_addressability(
            gap_id=args.gap_id,
            addressability=args.addressability,
            session=args.session,
            dry_run=args.dry_run,
        )
        _emit({"gap_id": args.gap_id, "mining_addressability": args.addressability,
               "dry_run": args.dry_run})

    elif args.command == "unmined-gaps":
        # DR-2026-05-26 — query mining-eligible gaps
        rows = get_unmined_gaps(
            gap_id=args.gap_id,
            priority=args.priority,
            include_not_addressable=args.include_not_addressable,
            include_recent=args.include_recent,
        )
        _emit(rows)

    elif args.command == "request-translation":
        _emit(request_translation(args.source_table, args.source_column, args.source_row_key,
                                  args.target_language, args.stage, args.due_stage,
                                  session=args.session, dry_run=args.dry_run))

    elif args.command == "record-translation":
        _emit(record_translation(args.text, args.translator_kind, args.translator_name,
                                 translation_id=args.translation_id, source_table=args.source_table,
                                 source_column=args.source_column, source_row_key=args.source_row_key,
                                 target_language=args.target_language, stage=args.stage,
                                 due_stage=args.due_stage, supersedes=args.supersedes,
                                 session=args.session, dry_run=args.dry_run))

    elif args.command == "review-translation":
        _emit(review_translation(args.translation_id, args.verdict, args.reviewer_kind, args.reviewer_name,
                                 args.reason, session=args.session, dry_run=args.dry_run))

    elif args.command == "translations":
        if bool(args.due_at) == bool(args.show):
            raise Refusal("translations: pass exactly one of --due-at STAGE or --show. Nothing was read.")
        _emit(translations_shown() if args.show else translations_due(args.due_at))



# --- Additional Python functions ---


def parse_author_flags(flags: list[str]) -> list[dict]:
    """Turn repeated --author values into evidence_source_authors rows, in byline order.

    'Payne|Sarah R.'                 -> person, last_name='Payne', first_name='Sarah R.'
    'corp|World Health Organization' -> corporate author
    A surname alone is allowed; a given name alone is not, because position in the
    byline is what a citation renders and a nameless surname cannot be rendered.
    """
    out = []
    for i, raw in enumerate(flags, start=1):
        part = (raw or "").strip()
        if not part:
            raise Refusal("--author was given an empty value")
        if "|" in part:
            head, tail = part.split("|", 1)
        else:
            head, tail = part, ""
        head, tail = head.strip(), tail.strip()
        if head.lower() in ("corp", "corporate"):
            if not tail:
                raise Refusal(f"--author {raw!r}: corporate author has no name")
            out.append({"position": i, "is_corporate": 1, "corporate_name": tail,
                        "last_name": None, "first_name": None})
        else:
            if not head:
                raise Refusal(f"--author {raw!r}: no surname. Give 'Last|Given'.")
            out.append({"position": i, "is_corporate": 0, "corporate_name": None,
                        "last_name": head, "first_name": tail or None})
    return out


# A display part is a surname (which may be hyphenated, accented or multi-word, as in
# 'van der Meer') followed by initials: 'Payne S', 'Rosas-Perez C', 'MARKUSSEN A'.
# The initials group is capped at three letters DELIBERATELY. Uncapped, it swallowed a
# genuine multi-word uppercase surname: 'SENTOP DUMEN' parsed as surname 'SENTOP' with
# initials 'DUMEN', silently inventing a name split. Three initials is already generous,
# and anything past it is refused into --author rather than guessed at.
_DISPLAY_PART = re.compile(
    r"^(?P<last>.+?)\s+(?P<initials>[A-Z](?:[.\-]?[A-Z]){0,2}\.?)$")


def parse_author_display(display: str) -> list[dict]:
    """Parse the "Last I; Last I" display form back into author rows.

    THIS REFUSES RATHER THAN GUESSES, and that is the point. The display form is lossy:
    it holds initials where the row holds a given name, so a part it cannot split into
    surname + initials is not approximated. On 2026-08-19 five sources in this repository
    were stored with invented co-authors and passed six gates (CLAUDE.md §2(c)); a parser
    that filled in a plausible reading would be the same failure with a smaller blast
    radius. Use --author, which needs no parsing, for anything this rejects.

    What is stored: first_name holds exactly the initials supplied and nothing more. It
    is not expanded into a given name, because the display form does not contain one.
    """
    rows, bad = [], []
    parts = [p.strip() for p in (display or "").split(";")]
    parts = [p for p in parts if p]
    if not parts:
        raise Refusal("--authors is empty")
    for i, part in enumerate(parts, start=1):
        m = _DISPLAY_PART.match(part)
        if m:
            rows.append({"position": i, "is_corporate": 0, "corporate_name": None,
                         "last_name": m.group("last").strip(),
                         "first_name": m.group("initials").strip()})
        else:
            bad.append(part)
    if bad:
        raise Refusal(
            "--authors could not be parsed without guessing: "
            + "; ".join(repr(b) for b in bad)
            + ". Each part must be a surname followed by initials ('Payne S'). "
              "For a corporate author or a full given name use the repeatable "
              "--author flag: --author 'corp|World Health Organization', "
              "--author 'Payne|Sarah R.'. Nothing was written.")
    return rows


# processing_blocked_reason values the CHECK admits that are COPIES of a typed fact, so a writer
# refuses them by pointer (CLAUDE.md rule 5). Judgement, named as such: which value duplicates which
# fact is what the CHECK comment (migration 091) says, not something the schema computes. Whether a
# value is still admitted IS computed (dbcore.check_values), so this cannot fire on a retired value.
_BLOCK_REASON_COPIES = {
    "no-quantified-claims": (
        "a reading is recorded with `db.py record-scan --text-scope full`; the ledger derives "
        "READ-NOTHING-FOUND from the reading and the absence of a row, so the reason would be "
        "a copy (CLAUDE.md rule 5)"),
    "superseded": (
        "the typed home is `evidence_sources.superseded_by_ref_id`, written by "
        "`db.py supersede-source --ref-id A --by B` (`supersede_source`), so the reason would "
        "be a copy (CLAUDE.md rule 5)"),
}


def _refuse_copied_block_reason(conn, value, context):
    """Refuse a processing_blocked_reason that restates a typed fact, naming the typed home."""
    if value in _BLOCK_REASON_COPIES and value in dbcore.check_values(
            conn, "evidence_sources", "processing_blocked_reason"):
        raise Refusal(f"{context}: processing_blocked_reason {value!r} is refused: "
                      f"{_BLOCK_REASON_COPIES[value]}. Nothing was written.")


#: The typed identifiers a staged lead (source_locators) and a new source can both carry.
_LOCATOR_IDS = ("doi", "pmid", "pmcid", "isbn", "standard_number", "url")


def _fold_locator_id(kind: str, value) -> str:
    """One identifier in the form two homes of it compare equal in; "" when absent."""
    v = str(value or "").strip()
    if kind == "doi":
        return dbcore.norm_doi(v) or ""
    return v.lower().rstrip("/") if kind == "url" else v


def _staged_locators_matching(conn, data: dict) -> list:
    """(ref_id, title) of every staged lead this source IS, derived from its identity.

    A lead matches when a typed identifier both carry is equal after folding (_LOCATOR_IDS),
    or, when they share no identifier TYPE with differing values, when the normalised titles
    (`retrieval_log._norm_title`) are equal and not empty. RETIRED leads are tombstones and a
    lead whose id already names an admitted source is not staged; neither matches. The id of
    a promotion is the id `add-locator` minted, so it is derived from this, never typed."""
    norm_title = _retrieval_log()._norm_title
    mine = {k: f for k in _LOCATOR_IDS if (f := _fold_locator_id(k, data.get(k)))}
    title = norm_title(data.get("pub_title"))
    out = []
    for r in conn.execute(
            f"SELECT ref_id, title, {', '.join(_LOCATOR_IDS)} FROM source_locators "
            "WHERE COALESCE(status,'') <> 'RETIRED' "
            "AND ref_id NOT IN (SELECT ref_id FROM evidence_sources)"):
        theirs = {k: f for k in _LOCATOR_IDS if (f := _fold_locator_id(k, r[k]))}
        shared = [k for k in mine if k in theirs]
        if any(mine[k] == theirs[k] for k in shared) or (
                title and title == norm_title(r["title"])
                and all(mine[k] == theirs[k] for k in shared)):
            out.append((r["ref_id"], r["title"]))
    return out


def insert_evidence_source(data: dict, session: str,
                           dry_run: bool = False,
                           authors: list[dict] | None = None,
                           conn=None) -> str:
    """Insert a new evidence source and its author rows. Returns ref_id.

    `authors` is a list of evidence_source_authors rows, from parse_author_flags or
    parse_author_display. It is written in the SAME transaction as the source, so a
    source can never exist without the authors it was filed with.

    `conn`, when given, is a write transaction the caller owns (see _txn): the rows
    land in it and commit or roll back with whatever else the caller writes there.
    """
    # Map legacy logical field names to the real evidence_sources columns and drop
    # doi_less_key (no such column in the current schema). Without this the CLI crashed
    # with "table evidence_sources has no column named authors" (audit F-17, 2026-06-22).
    _LEGACY = {"year": "pub_year", "title": "pub_title"}
    data = {_LEGACY.get(k, k): v for k, v in data.items() if k != "doi_less_key"}

    # `authors` USED TO MAP TO author_display HERE, and that was the whole defect.
    # This writer could set the derived display string and had no way to write
    # evidence_source_authors at all, so the documented filing path populated the copy
    # and left the source of truth empty. Migration 063 writer-retires the copy; refuse
    # it explicitly rather than let a caller quietly write a column nothing reads.
    _DERIVED_AUTHOR_COPIES = ("author_display", "authors", "first_author_last",
                              "first_author_first", "author_count", "is_corporate_primary")
    _given = [c for c in _DERIVED_AUTHOR_COPIES if c in data]
    if _given:
        raise Refusal(
            f"{_given} is/are writer-retired (migration 063). Authors are rows in "
            "evidence_source_authors, derived for display by v_evidence_authors. Pass "
            "the `authors` argument (parse_author_flags / parse_author_display), or on "
            "the CLI use --author / --authors.")
    _ES_COLS = frozenset({
        # ADDED 2026-08-25 (Act 2). CLAUDE.md §4 named url, pages and
        # doi_resolution_outcome as columns `add-source` could not write, which is why
        # a companion hand-written UPDATE was mandatory after every admission -- and
        # DR-2026-08-19 §12.1 step 7 bolds the consequence: "Without
        # doi_resolution_outcome='RESOLVED', every VERIFIED DOI-bearing source fails
        # R10." The hand half of step 7 is where H03/H04/H05 parity was won or lost.
        "url", "url_accessed", "pages", "doi_resolution_outcome",
        "ref_id", "pub_year", "pub_title", "doi",
        "pmid", "tier", "evidence_type", "jurisdiction", "metadata_quality",
        "verification_status", "co1_provenance", "co1_source_type",
        "synthesis_attribution_required", "notes", "lang_detected",
        "lang_detection_method",
        # D-0157's other three columns. Their absence here was not cosmetic: the
        # CLI could write verification_status='VERIFIED' and nothing else, which
        # is a row with a standing and no evidence of how it was reached. That
        # violates I1 (VERIFIED needs a method) and I2 (VERIFIED needs a recorded
        # attempt) the moment it lands — both blocking checks. The two scheduled
        # jobs were swept for D-0157; this third writer was not, and it is the
        # one the skills tell sessions to use.
        "verification_disposition", "verification_method",
        "verification_closure_reason", "verification_attempt_count",
        "verification_note", "verified_by_tool",
        # ADDED 2026-09-10, and its absence explains the corpus rather than excusing it.
        # `scope` is the discriminator schemas/tier_derivation.py derives the ratified
        # tier FROM. It was not on this list, so the sanctioned writer COULD NOT WRITE IT
        # — which is why all 9 admitted sources carry scope NULL and adjudication_integrity
        # reports 9 of 9 stored tiers underivable. That was never operator oversight: the
        # only path that was allowed to write a source had no column for the one field the
        # tier is a function of. Sixth time the capture path has been blind to a live
        # column, after evidence_source_authors, source_locators, observed_terms /
        # term_adjudications, terms, and base_parameters.
        "scope",
        # ADDED 2026-09-18 (batch 18), and this is the SEVENTH entry in the list of
        # blindnesses the comments above enumerate -- the sixth is recorded two
        # paragraphs up, in the same block, by an author who was reading it.
        #
        # What exposed it: REF-01005 is a US government research report (HUD-PDR 397,
        # ERIC ED184280). Every field that makes a report CITABLE -- the issuing
        # institution, the report number, the series, the publisher -- was unreachable
        # through the only sanctioned writer, so the row landed with nine
        # payload-supplied fields NULL under `metadata_quality='COMPLETE'`. A
        # bibliography compiled from that row cannot name what the document IS.
        #
        # The owner rule of 2026-09-18 22:55 is the one that forced this rather than a
        # companion UPDATE: "WHEN THE CLI CANNOT REACH A COLUMN, ADD THE VERB -- DO NOT
        # CLAIM THE WRITE HAPPENED." CLAUDE.md section 4 had already said a table the CLI
        # cannot reach is a coverage bug and not a licence to bypass; what the rule adds
        # is the third option, which is writing the claim without the write.
        #
        # grey_flag/grey_reason ride along deliberately. `evidence_type='grey'` and
        # `grey_flag=0` was the state this row landed in, and the two say the same thing
        # in different columns -- so the writer that can set one must be able to set the
        # other, or they drift by construction.
        "source_type", "publisher", "publisher_location", "book_title",
        "series", "series_number", "report_number", "institution",
        "grey_flag", "grey_reason",
        # ADDED 2026-11-06: see the --standard-number note at the argparse block.
        "standard_number",
        # ADDED 2026-11-06 (run-pipeline repair): WHY a source cannot be processed, in the
        # column's own CHECK vocabulary. The skill said "unretrievable: admit UNVERIFIED",
        # conflating standing (D-0157) with a block; v_scan_ledger reads this column to
        # show such a source as BLOCKED rather than as reading debt (migration 122).
        "processing_blocked_reason",
    })
    _validate_cols(data.keys(), _ES_COLS, "insert_evidence_source")

    # THE REF_ID MUST BE A GLOBAL REFERENCE ID, and nothing else enforced that.
    # `evidence_sources.ref_id` is a bare TEXT PRIMARY KEY with no CHECK, so
    # `add-source --ref-id RAP-04` inserted silently — and until 2026-08-24 the two
    # skills that document this call told sessions to do exactly that, both writing
    # `--ref-id {local_ref_id}` beside `--local-ref-id {local_ref_id}`.
    #
    # What that costs: a source filed under a per-slug label is invisible to the
    # high-water mark ref_ids are minted above, collides with the
    # next slug that mints the same label, and renders a citation keyed to a string
    # that means nothing outside one slug. It is the copy-versus-pointer confusion that
    # already put RAP-F61/F69/F70 in citation_mining against RAP-06/09/10 in
    # source_slug_links and reported three fully-mined sources UNMINED.
    #
    # Shapes accepted: REF-NNNNN (924 live), REF-VERIFIED-NNN (11 live, human-verified
    # standards predating the DOI pipeline), Co1-NN/NNN (schemas/evidence_source.py).
    # OMITTED, THE ID IS COMPUTED inside the transaction (dbcore.next_ref_id); GIVEN, it is
    # checked for shape here and for being the next id or its locator's id below.
    _derive_ref = not data.get("ref_id")
    rid = str(data.get("ref_id") or "")
    if not _derive_ref and not re.fullmatch(r"REF-\d{5}|REF-VERIFIED-\d{3}|Co1-\d{2,3}", rid):
        hint = ""
        if re.fullmatch(r"[A-Z]{2,6}-[A-Z]?\d{1,4}", rid):
            hint = (f" {rid!r} looks like a per-slug LOCAL label, which belongs in "
                    f"--local-ref-id, not --ref-id. They are different values: the "
                    f"global id is unique across the repository, the label is "
                    f"meaningful only inside one slug.")
        raise Refusal(
            f"--ref-id {rid!r} is not a global reference id.{hint} Expected REF-NNNNN "
            f"(or REF-VERIFIED-NNN / Co1-NN). Omit --ref-id to have it computed: "
            f"`db.py next-id ref` shows the value, the high-water mark across the UNION of "
            f"every table holding a ref_id. Nothing was written.")

    # THE DECLARED JURISDICTION VOCABULARY (I7, 2026-10-01). Before this the column took
    # any string, and the blocking jurisdiction_db_vocabulary audit found it afterwards.
    dbcore.check_jurisdiction(data.get("jurisdiction"), "add-source --jurisdiction")

    # A SOURCE WITH NO STANDING OR NO TYPE (T-007). Both columns admit NULL, and a NULL
    # standing is neither "verified" nor "unverified": assess_cell._verified and the blocking
    # integrity check read it to decide whether a value may rest on the source, and research_batch_dod R5
    # reads source_type. So REFUSE,
    # and never default -- a default would be an invented fact. The vocabulary is read from
    # the column's own CHECK, not restated here (CLAUDE.md rule 8).
    for _col, _flag, _meaning in (
            ("verification_status", "--verification-status",
             "whether the source was verified; UNVERIFIED is a real value, say it if the "
             "standing is not established"),
            ("source_type", "--source-type", "what kind of document the source is")):
        if not data.get(_col):
            raise Refusal(
                f"add-source needs {_flag} ({_meaning}). Live vocabulary, from the column's "
                f"own CHECK: {', '.join(dbcore.schema_choices('evidence_sources', _col) or ('(could not be read)',))}. "
                f"Nothing was written.")
    _refuse_code_below_regulatory(data.get("ref_id"), data.get("source_type"), data.get("evidence_type"),
                                  data.get("tier"), data.get("scope"))

    # A verification standing implies its evidence — so REFUSE the write when the
    # evidence is absent. Do not fill it in.
    #
    # The first version of this defaulted verification_method='tool' and
    # attempt_count=1 for any VERIFIED row, reasoning that it was avoiding a row
    # the blocking invariants reject. It did the opposite twice over: `tool`
    # carries the contract "verified_by_tool names which", so the row failed I4b
    # anyway — and, worse, the defaults were INVENTED FACTS. No tool ran; no
    # attempt happened. A write path that manufactures an audit trail to satisfy
    # an audit is a doctrine violation in a project whose stated epistemics are
    # "I don't know" over invention, and it would have laundered fabricated
    # provenance into the one column that exists to record how a standing was
    # reached. Refusal is symmetrical with the R9 duplicate errors below.
    vs = data.get("verification_status")
    if vs == "VERIFIED":
        if not data.get("verification_method"):
            raise Refusal(
                "VERIFIED requires --verification-method (how it was established: "
                "tool / corroborated-not-retrieved / co1-attestation / "
                "citing-bibliography). D-0157: a standing without its method is "
                "not a standing. Filing it as UNVERIFIED with disposition OPEN is "
                "the honest move if you have not established it.")
        if data["verification_method"] == "tool" and not data.get("verified_by_tool"):
            raise Refusal(
                "verification_method='tool' requires --verified-by-tool naming "
                "which tool established it (invariant I4b).")
        _refuse_unlogged_verified(data.get("ref_id"), data.get("url"), data.get("doi"), "add-source")
        data.setdefault("verification_attempt_count", 1)
        # D-0157 invariant I1: "verification is finished or it did not happen."
        # insert_source set OPEN unconditionally, so EVERY verified source it wrote
        # failed I1 the moment anything looked. That went unnoticed while
        # evidence_sources held 0 rows and I1 was vacuous; this batch is the first to
        # repopulate it, and all nine rows failed together. A default that no row can
        # satisfy is not a default, it is a trap.
        data.setdefault("verification_disposition", "CLOSED")
    elif vs == "UNVERIFIED":
        data.setdefault("verification_disposition", "OPEN")
        data.setdefault("verification_attempt_count", 1)

    row = {**data, **audit(session)}
    with _txn(conn, dry_run) as conn:
        # THE SOURCE'S LANGUAGE IS ONE OF THE MAP'S (T-015): folded to the letter case lang_jur_map holds, and refused if the
        # map does not hold it (a new language is a doctrine change, not a flag), as log-search refuses its own.
        if data.get("lang_detected"):
            data["lang_detected"] = row["lang_detected"] = _check_language(conn, data["lang_detected"], "source",
                                                                           "--lang-detected")
        _refuse_copied_block_reason(conn, data.get("processing_blocked_reason"),
                                    "add-source --processing-blocked-reason")
        # THE ID IS DERIVED FROM THE DOCUMENT'S IDENTITY, never from the flag: the id of the
        # staged lead this source matches (a promotion keeps it), else the next id.
        _nxt = dbcore.next_ref_id(conn)
        _matches = _staged_locators_matching(conn, data)
        if _derive_ref:
            if len(_matches) > 1:
                raise Refusal(
                    f"add-source: this source matches {len(_matches)} staged leads in "
                    f"source_locators ({'; '.join(f'{r} {t!r}' for r, t in _matches)}), so its "
                    f"id cannot be derived. Retire the duplicate lead (db.py update-locator "
                    f"--status RETIRED) or give --ref-id the id of the lead this is. "
                    f"Nothing was written.")
            data["ref_id"] = row["ref_id"] = _matches[0][0] if _matches else _nxt
        # NOT `INSERT OR IGNORE`. That silently no-opped on a colliding ref_id
        # and still returned the ref_id as though the write had happened — so a
        # session could file a source, be told it succeeded, and have written
        # nothing. R9 says pre-check the DOI and cross-file an existing ref_id
        # rather than duplicating; a silent no-op is neither.
        existing = conn.execute(
            "SELECT ref_id FROM evidence_sources WHERE ref_id = ?",
            [data["ref_id"]]).fetchone()
        if existing:
            raise Refusal(
                f"{data['ref_id']} already exists. R9: cross-file the existing "
                f"ref_id rather than duplicating. To amend it, ship a migration.")
        # THE ID IS THE NEXT ONE, OR THE ONE OF THE STAGED LEAD THIS SOURCE MATCHES. Anything
        # else is a hand-typed id: a walk-through on 2026-11-06 landed REF-01100 above the mark
        # (derive the mark: `db.py next-id ref`), and a given id equal to ANY staged id filed
        # one document under another lead's identity (two identities for one document).
        if data["ref_id"] != _nxt and data["ref_id"] not in {r for r, _t in _matches}:
            lead = conn.execute("SELECT title FROM source_locators WHERE ref_id = ?",
                                (data["ref_id"],)).fetchone()
            raise Refusal(
                f"--ref-id {data['ref_id']} is neither the next reference id ({_nxt}, from "
                f"`db.py next-id ref`) nor the id of a staged lead this source matches. "
                + (f"{data['ref_id']} is staged for {lead[0]!r} (source_locators), not for "
                   f"this source; a promotion keeps its own lead's id and nothing else does. "
                   if lead else "")
                + "A reference id is never computed by hand (CLAUDE.md section 4): omit "
                  "--ref-id. Nothing was written.")
        # And when exactly one staged lead IS this source, the next id is no longer an option
        # either: it would admit the document under a second identity and leave the lead
        # REFERENCE-ONLY beside it (the A3a follow-up).
        if len(_matches) == 1 and data["ref_id"] != _matches[0][0]:
            _other = conn.execute("SELECT title FROM source_locators WHERE ref_id = ?",
                                  (data["ref_id"],)).fetchone()
            raise Refusal(
                f"--ref-id {data['ref_id']} is not the id of the staged lead this source "
                f"matches: {_matches[0][0]} is staged for {_matches[0][1]!r} (source_locators), "
                f"and a promotion keeps its own lead's id, so one document is never given two "
                + (f"identities ({data['ref_id']} is staged for {_other[0]!r}, a different lead). "
                   if _other else "identities. ")
                + f"Omit --ref-id and it lands on {_matches[0][0]}. Nothing was written.")
        if data.get("doi"):
            # THE DUPLICATE-IDENTITY REFUSAL, case-folded and cross-filed against BOTH
            # ref_id homes. Measured 2026-09-13 (REF-00784's DOI): this compared
            # `doi = ?` on the RAW argument, so a case-variant DOI -- `= upper(doi)`
            # matches 0 rows, `lower()=lower()` matches 1 -- passed the check as a new
            # DOI and filed a duplicate, exactly the identity split dbcore.norm_doi's
            # own docstring warns about ("stored as two ... case-folded they match; to
            # `=` they do not"). It also queried evidence_sources alone, so a DOI
            # already staged in the clue store (source_locators, via add-locator) was
            # invisible here -- and a promotion (the SAME ref_id being inserted here
            # after add-locator staged it) must not trip on its own locator row, which
            # is what the `ref_id<>?` exclusion is for. insert_locator (add-locator,
            # below) already gets this right; this copies that shape rather than
            # inventing a second one.
            doi = dbcore.norm_doi(data["doi"])
            # A RETIRED LOCATOR IS A TOMBSTONE, NOT A FILING, and the exemption is the
            # exact analogue of `superseded_by_ref_id` on the row above: neither row is a
            # live claim on the DOI, so neither can be the "existing ref_id" this refusal
            # tells the caller to cross-file to. Migration 076 retains the thirteen refs
            # the 2026-09-13 clear deleted as RETIRED `source_locators` rows precisely so
            # their ids are never reissued; without this clause, cross-filing to one is
            # both the only route this refusal offers AND the one thing 076 forbids, so
            # the re-run that same ruling ordered cannot admit a single cleared source.
            # Found by batch 08 on REF-00973/REF-00974 (`research_batch_dod.py` R9a carried
            # the identical hole and is fixed in the same commit).
            for table, extra in (
                ("evidence_sources", "AND COALESCE(superseded_by_ref_id,'') = ''"),
                ("source_locators", "AND COALESCE(status,'') <> 'RETIRED'"),
            ):
                dupe = conn.execute(
                    'SELECT ref_id FROM "%s" WHERE LOWER(TRIM(doi))=? AND ref_id<>? %s'
                    % (table, extra),
                    (doi, data["ref_id"])).fetchone()
                if dupe:
                    raise Refusal(
                        f"DOI {data['doi']!r} is already filed as {dupe[0]} in {table} "
                        f"({R9_REMEDY}). Link "
                        f"that ref_id to your slug instead. Nothing was written.")
        # ONE WORK, ONE LIVE SOURCE, WITH OR WITHOUT A DOI (owner 2026-08-23, "we need to deduplicate"; premise
        # check F24). A source without a DOI escaped the refusal above, so one decree was admitted twice under two URLs
        # (REF-01026, REF-01032). The title is compared by its words (retrieval_log._norm_title), with the same year.
        # A superseded row is a tombstone and claims nothing.
        _title = _retrieval_log()._norm_title(data.get("pub_title"))
        _same = _title and next((r for r in conn.execute(
            "SELECT ref_id, pub_title, pub_year FROM evidence_sources WHERE COALESCE(superseded_by_ref_id,'') = '' "
            "AND ref_id <> ? AND CAST(pub_year AS TEXT) IS CAST(? AS TEXT)", [data["ref_id"], data.get("pub_year")])
            if _retrieval_log()._norm_title(r["pub_title"]) == _title), None)
        if _same:
            raise Refusal(
                f"this source is already admitted as {_same['ref_id']} ({_same['pub_title']!r}, {_same['pub_year']}): "
                f"the same title in the same year. One work is counted once (owner 2026-08-23: \"we need to "
                f"deduplicate\"). {R9_REMEDY}. If the held row points at the wrong copy of the work, admit nothing "
                f"here and retire the wrong copy with `db.py supersede-source`. Nothing was written.")
        cols = ", ".join(row)
        ph = ", ".join(["?"] * len(row))
        conn.execute(
            f"INSERT INTO evidence_sources ({cols}) VALUES ({ph})",
            list(row.values())
        )
        # A source with no authors renders as a blank byline everywhere, and the
        # display column that used to paper over that is gone. Refuse the write.
        if not authors:
            raise Refusal(
                f"{data['ref_id']}: no authors given. Every source needs its authors "
                f"as rows (--author / --authors); there is no display column to write "
                f"instead. If the work genuinely has no named author, file the issuing "
                f"body as a corporate author: --author 'corp|<name>'.")
        stamp = audit(session)
        for a in authors:
            conn.execute(
                "INSERT INTO evidence_source_authors "
                "(ref_id, position, last_name, first_name, is_corporate, "
                " corporate_name, role, created_at, created_by_session) "
                "VALUES (?,?,?,?,?,?,'author',?,?)",
                [data["ref_id"], a["position"], a.get("last_name"), a.get("first_name"),
                 a.get("is_corporate", 0), a.get("corporate_name"),
                 stamp["created_at"], stamp["created_by_session"]])
        # THE RECORD AGAINST ITS BYTES, AT ADMISSION (CLAUDE.md three things (1), section 5(c)). A VERIFIED source's
        # stored surnames and title must occur in the text logged for it: the corpus pass (author_fidelity) found an
        # invented one only afterwards, and advisorily. Same core (retrieval_log._presence_missing); a source whose
        # bytes are unreadable here (a PDF with no text extraction) is left to that pass, as it reports them.
        if data.get("verification_status") == "VERIFIED":
            for _line in _verified_against_bytes(conn, data["ref_id"], "add-source"):
                print(_line, file=sys.stderr)
        if data.get("evidence_type") == "co1":
            _refuse_co1_uncredited(conn, data["ref_id"])
    return data["ref_id"]


# Fields `correct-source` can rewrite. The boundary is not a taste judgement: it is
# EXACTLY what retrieval_log --verify-authors can prove against a payload. A field the
# verifier cannot check is a field this writer must not touch, or the repository gains
# a way to assert a bibliographic value that nothing can ever contradict.
def _correctable():
    """The payload-backed columns, DERIVED from the verifier's own map.

    Not a second list. `_BIBLIO_FIELDS` in retrieval_log is what --verify-authors can
    actually prove against a payload, and this dict's contract is to be exactly that set
    -- so it is that set, plus `pub_title`, which the verifier checks through `_TITLE_COLS`
    instead (the verifier compares a SET of title columns where this writer targets one).
    That exception is stated here rather than left implicit.
    """
    retrieval_log = _retrieval_log()
    out = {"pub_title": lambda m: next((t for t in (m.get("title") or []) if t), None)}
    out.update(dict(retrieval_log.PAYLOAD_FIELDS))
    return out


_CORRECTABLE = _correctable()


def _payload_for(ref_id, doi, log_session):
    """The logged payload for one DOI, or a refusal explaining what is missing."""
    retrieval_log = _retrieval_log()
    payloads = retrieval_log._logged_payloads(log_session)
    if not payloads:
        raise Refusal(
            f"{ref_id}: no retrieval log for session {log_session!r}. A correction is "
            f"only as good as the bytes behind it; re-retrieve first (R10).")
    msg = retrieval_log._index_by_doi(payloads).get((doi or "").lower())
    if msg is None:
        raise Refusal(
            f"{ref_id}: nothing logged for DOI {doi!r} in session {log_session!r}. "
            f"This writer cannot be told a value, only shown one — re-retrieve the "
            f"locator so there is a payload to read (R10).")
    return msg


def correct_source(ref_id: str, fields: list, session: str, log_session: str,
                   dry_run: bool = False, contributors: list = None):
    """Rewrite bibliographic fields from the LOGGED PAYLOAD, never from an argument.

    There is deliberately no way to pass a value. On 2026-09-02 three bibliographic
    fields in this batch were wrong in the same direction — REF-00976 stored a title
    and a co-author's given name that no payload asserted, and REF-00973 stored a
    title bent toward the slug it was admitted for ('... During Manual Wheelchair
    Propulsion on Different Slopes' for a paper actually subtitled 'A Study of Manual
    Wheelchair Propulsion'). Every one of them was typed by a writer who had the
    payload on disk.

    A `--title` flag here would rebuild that hole one level up. So the argument names
    WHICH field to take from the payload, and the payload supplies WHAT. Fabricating a
    bibliographic field through this path requires forging the retrieval log first.

    `contributors` (--contributor, repeatable, 'Last|Given' or 'corp|Name') credits co-researchers the source names
    as contributors rather than as authors, as academia credits them (owner 2026-12-14, "Co-researchers as per
    academia"; delegated resolution 2026-12-14, OD-146 remainder). Each name must occur in the bytes logged for the
    source in any session, so a contributor is read, never remembered; a name already credited is left as it is.
    """
    fields, contributors = list(fields or []), list(contributors or [])
    if not fields and not contributors:
        raise Refusal(f"{ref_id}: name a --field to take from the payload, or a --contributor to credit. "
                      f"Nothing was written.")
    if fields and not log_session:
        raise Refusal(f"{ref_id}: --field needs --log-session, the retrieval-log session holding the payload. "
                      f"Nothing was written.")
    unknown = [f for f in fields if f not in _CORRECTABLE and f != "authors"]
    if unknown:
        raise Refusal(
            f"{ref_id}: cannot correct {', '.join(unknown)} — this writer rewrites only "
            f"fields retrieval_log --verify-authors can prove: "
            f"{', '.join(sorted(_CORRECTABLE))}, authors.")
    with connect(dry_run) as conn:
        row = conn.execute(
            "SELECT ref_id, doi FROM evidence_sources WHERE ref_id=?", [ref_id]).fetchone()
        if row is None:
            raise Refusal(f"{ref_id}: no such evidence source.")
        stamp = audit(session)
        changed = []
        if contributors:
            want = [dict(a, role="contributor") for a in parse_author_flags(contributors)]
            source = conn.execute("SELECT * FROM evidence_sources WHERE ref_id=?", [ref_id]).fetchone()
            _missing, found, unread = _retrieval_log().bytes_check(source, want)
            absent = [a["corporate_name"] or a["last_name"] for a in want if a not in found]
            if absent:
                raise Refusal(
                    f"{ref_id}: {', '.join(repr(n) for n in absent)} does not occur in the text logged for this "
                    f"source" + (f" (not read: {'; '.join(unread)})" if unread else "") + ". A contributor is "
                    f"credited from the bytes, never from memory (CLAUDE.md section 5(c); delegated resolution "
                    f"2026-12-14, OD-146 remainder (3)). Log the retrieval that names them (retrieval_log.fetch, with a "
                    f"text extraction for a PDF), then credit them again. Nothing was written.")
            held = {(p["is_corporate"], p["corporate_name"] or p["last_name"]) for p in conn.execute(
                "SELECT is_corporate, corporate_name, last_name FROM evidence_source_authors "
                "WHERE ref_id=? AND role='contributor'", [ref_id])}
            pos = conn.execute("SELECT COALESCE(MAX(position), 0) FROM evidence_source_authors "
                               "WHERE ref_id=? AND role='contributor'", [ref_id]).fetchone()[0]
            for a in want:
                if (a["is_corporate"], a["corporate_name"] or a["last_name"]) in held:
                    continue
                pos += 1
                conn.execute(
                    "INSERT INTO evidence_source_authors (ref_id, position, last_name, first_name, is_corporate, "
                    "corporate_name, role, created_at, created_by_session) VALUES (?,?,?,?,?,?,'contributor',?,?)",
                    [ref_id, pos, a["last_name"], a["first_name"], a["is_corporate"], a["corporate_name"],
                     stamp["created_at"], stamp["created_by_session"]])
                changed.append({"field": "contributor", "was": None, "now": a["corporate_name"] or
                                f"{a['last_name']}, {a['first_name'] or ''}".strip(", ")})
        if not fields:
            return changed
        if not row["doi"]:
            raise Refusal(
                f"{ref_id}: no DOI, so no payload can be keyed to it. Corrections to a "
                f"DOI-less source have no byte-level authority and are refused here.")
        msg = _payload_for(ref_id, row["doi"], log_session)

        for f in [x for x in fields if x != "authors"]:
            want = _CORRECTABLE[f](msg)
            if want in (None, ""):
                raise Refusal(
                    f"{ref_id}: the payload states nothing for {f!r}. A silence is not a "
                    f"correction — leave the column NULL rather than inventing one.")
            have = conn.execute(
                f"SELECT {f} FROM evidence_sources WHERE ref_id=?", [ref_id]).fetchone()[0]
            if str(have or "").strip() == str(want).strip():
                continue
            conn.execute(f"UPDATE evidence_sources SET {f}=?, updated_at=?, "
                         f"updated_by_session=? WHERE ref_id=?",
                         [want, stamp["created_at"], stamp["created_by_session"], ref_id])
            changed.append({"field": f, "was": have, "now": want})

        if "authors" in fields:
            real = [a for a in (msg.get("author") or []) if isinstance(a, dict)]
            if not real:
                raise Refusal(
                    f"{ref_id}: the payload names no authors. Refusing to empty the "
                    f"byline on the strength of a payload that simply does not say.")
            repeated = _retrieval_log().repeated_author_name(real)
            if repeated:
                # A BYLINE NEVER REPEATS AN AUTHOR. Crossref's record for REF-01034
                # (2026-11-06) carries the same institution repeatedly as `name`-only
                # author entries -- the depositor's affiliations filed as authors (derive:
                # the `author` array of its logged payload) -- and this writer would have
                # stored each of them as a corporate co-author. The
                # payload is the authority for what it STATES; a payload that states an
                # impossibility is malformed, and nothing is written from it.
                raise Refusal(
                    f"{ref_id}: the payload's author array repeats {repeated!r}, which a "
                    f"byline never does -- the deposit lists affiliations as authors. "
                    f"Refusing to write authors from a malformed payload; the stored rows "
                    f"stand (--verify-authors reports this source as MALFORMED-PAYLOAD). "
                    f"Record the defect on the source's notes (db.py amend-source).")
            was = [f"{r['last_name']}, {r['first_name'] or ''}".strip(", ") for r in
                   conn.execute("SELECT last_name, first_name FROM evidence_source_authors "
                                "WHERE ref_id=? AND role='author' ORDER BY position", [ref_id])]
            # The byline only: a credited contributor is not in the payload's author array and stays credited.
            conn.execute("DELETE FROM evidence_source_authors WHERE ref_id=? AND role='author'", [ref_id])
            for i, a in enumerate(real, start=1):
                fam = (a.get("family") or "").strip()
                giv = (a.get("given") or "").strip() or None
                corp = 1 if not fam else 0
                conn.execute(
                    "INSERT INTO evidence_source_authors "
                    "(ref_id, position, last_name, first_name, is_corporate, "
                    " corporate_name, role, created_at, created_by_session) "
                    "VALUES (?,?,?,?,?,?,'author',?,?)",
                    [ref_id, i, fam or None, giv, corp,
                     (a.get("name") or "").strip() or None if corp else None,
                     stamp["created_at"], stamp["created_by_session"]])
            now = [f"{(a.get('family') or a.get('name') or '')}, {a.get('given') or ''}"
                   .strip(", ") for a in real]
            if was != now:
                changed.append({"field": "authors", "was": "; ".join(was),
                                "now": "; ".join(now)})
            conn.execute("UPDATE evidence_sources SET updated_at=?, updated_by_session=? "
                         "WHERE ref_id=?",
                         [stamp["created_at"], stamp["created_by_session"], ref_id])
        return changed


def amend_search(exec_id: int, note: str, session: str, dry_run: bool = False,
                 set_harm_finding: bool = False,
                 set_target_evidence_type: str = None,
                 set_origin: str = None, set_mined_ref_id: str = None,
                 set_origin_pass_id: int = None, add_result_artefacts=None,
                 clear_target: bool = False, set_absence_class: str = None,
                 set_deferred_reason: str = None):
    """APPEND a correction to a logged search's findings_note, and set the typed columns its flags name. Never
    rewrite the note.

    --set-deferred-reason (OD-45 ACTION (1), (2) and (4)). A search logged as run whose request returned no result
    list (a block, a rate limit, a reset, a stub page) was not run, and every zero-result reader counts it as a search
    that found nothing until deferred_reason says otherwise. Write-once, and refused on a row that ran: one with
    results, an admission edge or an absence class. The re-run it is owed is a new row (R8).

    --clear-target (2026-09-27, exec 77 / DR-2026-09-26 5.2d). --set-origin's own
    refusal below requires target_tier/target_evidence_type/target_scope to be NULL
    before an origin can move off 'planned' -- correctly, per OQ-7 (R1: no) -- but
    until now nothing could NULL them: --set-target-evidence-type only ever swaps one
    declared value for another. That left a ratified correction unexecutable through
    the CLI, which CLAUDE.md names as a coverage bug to fix, not a licence to hand-write
    SQL. Clears all three together, because the refusal tests them as a group ("a
    lookup targets no tier") and a partial clear would leave the row in the same
    refused state. Combinable with --set-origin in one call: the refusal below reads
    the EFFECTIVE post-clear values, not the stale pre-call row, so
    `--clear-target --set-origin incidental` in one call is how a lookup is corrected --
    there is no ordering in which two separate calls would both succeed.

    R8 makes search_executions an append-only log: a query is logged verbatim before
    screening and empties are kept, so no writer may edit what a search recorded at
    the time. But a note can be WRONG, and leaving a wrong one standing is worse than
    the rule it protects. On 2026-09-02 exec 34 recorded that the Euan's Guide Access
    Survey is "predominantly information provision, toilets and staff attitude rather
    than circulation geometry" — a characterisation written from a 404 page, and false
    on the actual report, whose most-cited barrier is "could not get around the venue
    (lack of lifts, narrow corridors, too little space or poor layout)" at 56%. That
    sentence was the whole reason the batch's one disability-led source was not
    admitted, and until now nothing in the CLI could correct it.

    So: append, with a dated marker, in the '|| CORRECTED <date>:' form the record
    already uses. The original text is never touched, which is what R8 protects, and
    the next reader sees both what was believed and what was established.
    """
    note = (note or "").strip()
    if not note:
        raise Refusal(f"exec {exec_id}: refusing to append an empty amendment.")
    with connect(dry_run) as conn:
        row = conn.execute("SELECT exec_id, findings_note, harm_finding, "
                           "target_evidence_type, mining_direction, origin, "
                           "mined_ref_id, origin_pass_id, query_text, "
                           "target_tier, target_scope, results_found, results_admitted, absence_class, "
                           "deferred_reason FROM search_executions WHERE exec_id=?", [exec_id]).fetchone()
        if row is None:
            raise Refusal(f"exec {exec_id}: no such search execution.")
        stamp = audit(session)
        marker = f" || CORRECTED {stamp['created_at'][:10]}: "
        any_setter = (set_harm_finding or set_target_evidence_type or set_origin
                     or set_mined_ref_id or set_origin_pass_id is not None
                     or add_result_artefacts or clear_target or set_absence_class
                     or set_deferred_reason is not None)
        duplicate = note in (row["findings_note"] or "")
        if duplicate and not any_setter:
            return {"exec_id": exec_id, "appended": False,
                    "reason": "this amendment is already on the row"}
        merged = row["findings_note"] or ""
        if not duplicate:
            merged = merged.rstrip() + marker + note
            conn.execute("UPDATE search_executions SET findings_note=? WHERE exec_id=?",
                         [merged, exec_id])

        # Effective target_* values AFTER this call, used by --set-origin's refusal
        # below instead of the stale pre-call `row` -- so --clear-target and
        # --set-origin combine in one call rather than deadlocking across two.
        eff_target_tier = row["target_tier"]
        eff_target_evidence_type = row["target_evidence_type"]
        eff_target_scope = row["target_scope"]
        cleared = None
        if clear_target:
            if set_target_evidence_type:
                raise Refusal(
                    f"exec {exec_id}: --clear-target and --set-target-evidence-type "
                    f"together -- clear removes the value, set retypes it. Pick one.")
            was = (row["target_tier"], row["target_evidence_type"], row["target_scope"])
            if was == (None, None, None):
                raise Refusal(
                    f"exec {exec_id}: target_tier/target_evidence_type/target_scope "
                    f"are already NULL. Nothing to clear.")
            conn.execute(
                "UPDATE search_executions SET target_tier=NULL, "
                "target_evidence_type=NULL, target_scope=NULL WHERE exec_id=?",
                [exec_id])
            trail = (f"{marker}target_tier {was[0]!r} -> NULL, target_evidence_type "
                     f"{was[1]!r} -> NULL, target_scope {was[2]!r} -> NULL (a lookup "
                     f"targets no tier; the replaced values are kept here because the "
                     f"columns no longer hold them)")
            conn.execute("UPDATE search_executions SET findings_note=? WHERE exec_id=?",
                         [(merged or "").rstrip() + trail, exec_id])
            merged = (merged or "").rstrip() + trail
            eff_target_tier = eff_target_evidence_type = eff_target_scope = None
            cleared = {"was_target_tier": was[0], "was_target_evidence_type": was[1],
                      "was_target_scope": was[2]}

        retyped = None
        if set_target_evidence_type:
            # The vocabulary comes from the column's own CHECK, never a list here
            # (CLAUDE.md rule 8). check_declared raises with the live set on a bad value.
            dbcore.check_declared(conn, "search_executions", "target_evidence_type",
                                  set_target_evidence_type, f"exec {exec_id}")
            was = row["target_evidence_type"]
            if was == set_target_evidence_type:
                raise Refusal(
                    f"exec {exec_id}: target_evidence_type is already "
                    f"{set_target_evidence_type!r}. Nothing to correct.")
            conn.execute("UPDATE search_executions SET target_evidence_type=? "
                         "WHERE exec_id=?", [set_target_evidence_type, exec_id])
            trail = (f"{marker}target_evidence_type {was!r} -> "
                     f"{set_target_evidence_type!r} (misclassification corrected; the "
                     f"replaced value is kept here because the column no longer holds it)")
            conn.execute("UPDATE search_executions SET findings_note=? WHERE exec_id=?",
                         [(merged or "").rstrip() + trail, exec_id])
            merged = (merged or "").rstrip() + trail
            retyped = {"was": was, "now": set_target_evidence_type}

        origin_set = None
        if set_origin:
            # RC5 (DR-2026-09-26 5.2d). `--set-origin adversarial-pass` is accepted
            # here with no pass id -- unlike log-search's hard requirement -- because
            # history can predate adversarial_passes entirely (exec 100, batch 19's
            # own pass). --append-note is already required on every call and carries
            # the warrant; nothing here can verify prose for truth (CLAUDE.md 5(b)).
            dbcore.check_declared(conn, "search_executions", "origin", set_origin,
                                  f"exec {exec_id}")
            was = row["origin"]
            if was == set_origin:
                raise Refusal(f"exec {exec_id}: origin is already {set_origin!r}. "
                              f"Nothing to correct.")
            # THE SAME REFUSAL log-search MAKES AT INSERT, applied to history too --
            # without it, `--set-origin incidental` silently pulls a row with a live
            # target_tier/target_evidence_type/target_scope out of v_coverage_branch's
            # Co-1 count after the fact, which is exactly what OQ-7 (R1: no) exists to
            # prevent (2026-09-27 ruling). Reads the EFFECTIVE post-clear values (a
            # same-call --clear-target already nulled them above), not the stale
            # pre-call `row` -- see --clear-target's docstring note.
            if (set_origin != "planned"
                    and (eff_target_tier or eff_target_evidence_type
                         or eff_target_scope)):
                raise Refusal(
                    f"exec {exec_id}: --set-origin {set_origin} on a row carrying "
                    f"target_tier/target_evidence_type/target_scope. A lookup targets "
                    f"no tier; correct those first (--clear-target), or this row is "
                    f"not a lookup.")
            conn.execute("UPDATE search_executions SET origin=? WHERE exec_id=?",
                         [set_origin, exec_id])
            trail = f"{marker}origin {was!r} -> {set_origin!r}"
            conn.execute("UPDATE search_executions SET findings_note=? WHERE exec_id=?",
                         [(merged or "").rstrip() + trail, exec_id])
            merged = (merged or "").rstrip() + trail
            origin_set = {"was": was, "now": set_origin}

        mined_ref_set = None
        if set_mined_ref_id:
            if (row["mining_direction"] or "none") == "none":
                raise Refusal(
                    f"exec {exec_id}: --set-mined-ref-id with mining_direction "
                    f"{row['mining_direction'] or 'none'!r}. A mined source with no "
                    f"mining direction is incoherent.")
            if row["mined_ref_id"] is not None:
                raise Refusal(
                    f"exec {exec_id}: mined_ref_id is already {row['mined_ref_id']!r}. "
                    f"Only NULL -> a value is a correction; a different value already "
                    f"set needs a new exec.")
            if not conn.execute("SELECT 1 FROM evidence_sources WHERE ref_id=?",
                                [set_mined_ref_id]).fetchone():
                raise Refusal(
                    f"exec {exec_id}: --set-mined-ref-id {set_mined_ref_id} is not in "
                    f"evidence_sources.")
            conn.execute("UPDATE search_executions SET mined_ref_id=? WHERE exec_id=?",
                         [set_mined_ref_id, exec_id])
            trail = f"{marker}mined_ref_id set to {set_mined_ref_id!r}"
            conn.execute("UPDATE search_executions SET findings_note=? WHERE exec_id=?",
                         [(merged or "").rstrip() + trail, exec_id])
            merged = (merged or "").rstrip() + trail
            mined_ref_set = set_mined_ref_id

        origin_pass_set = None
        if set_origin_pass_id is not None:
            if row["origin_pass_id"] is not None:
                raise Refusal(
                    f"exec {exec_id}: origin_pass_id is already "
                    f"{row['origin_pass_id']}. Only NULL -> a value is a correction.")
            if not conn.execute("SELECT 1 FROM adversarial_passes WHERE pass_id=?",
                                [set_origin_pass_id]).fetchone():
                raise Refusal(
                    f"exec {exec_id}: --set-origin-pass-id {set_origin_pass_id} is "
                    f"not in adversarial_passes.")
            effective_origin = set_origin or row["origin"]
            if effective_origin != "adversarial-pass":
                raise Refusal(
                    f"exec {exec_id}: --set-origin-pass-id with origin "
                    f"{effective_origin!r}. The CHECK permits a pass id only with "
                    f"origin='adversarial-pass' -- pass --set-origin too.")
            conn.execute("UPDATE search_executions SET origin_pass_id=? WHERE exec_id=?",
                         [set_origin_pass_id, exec_id])
            trail = f"{marker}origin_pass_id set to {set_origin_pass_id}"
            conn.execute("UPDATE search_executions SET findings_note=? WHERE exec_id=?",
                         [(merged or "").rstrip() + trail, exec_id])
            merged = (merged or "").rstrip() + trail
            origin_pass_set = set_origin_pass_id

        if add_result_artefacts:
            # RC1 (DR-2026-09-26 2.2b). History, or a payload fetched after logging.
            # --append-note (required on every call) is the warrant; the link itself
            # is appended to findings_note, matching every other setter's trail.
            effective_mined_ref = (set_mined_ref_id if set_mined_ref_id is not None
                                   else row["mined_ref_id"])
            _link_result_artefacts(conn, exec_id, add_result_artefacts,
                                   mined_ref_id=effective_mined_ref,
                                   query_text=row["query_text"],
                                   session=session, ts=stamp["created_at"])
            trail = f"{marker}result artefact(s) added: {', '.join(add_result_artefacts)}"
            conn.execute("UPDATE search_executions SET findings_note=? WHERE exec_id=?",
                         [(merged or "").rstrip() + trail, exec_id])
            merged = (merged or "").rstrip() + trail

        absence_set = None
        if set_absence_class:
            # WRITE-ONCE, and only for a search that found nothing (R14; the column's CHECK says the
            # second half too). log-search now takes the class at log time (T-080); this amends a search
            # logged before that, or one whose class was judged later. Correcting a wrong one costs a
            # compensating migration, as with a lens.
            dbcore.check_declared(conn, "search_executions", "absence_class", set_absence_class,
                                  "amend-search --set-absence-class")
            if row["results_found"] != 0:
                raise Refusal(f"exec {exec_id}: results_found={row['results_found']}; only a search "
                              f"that found nothing can be classed as an absence.")
            if row["absence_class"]:
                raise Refusal(f"exec {exec_id}: absence_class is already {row['absence_class']!r}. "
                              f"It is write-once.")
            if row["deferred_reason"] is not None or set_deferred_reason is not None:
                raise Refusal(f"exec {exec_id}: deferred_reason says this search was not run, and an absence class says "
                              f"it ran and found nothing. A row cannot assert both (OD-45): pass the one that is true, "
                              f"and log a re-run as a new row with log-search. Nothing was written.")
            conn.execute("UPDATE search_executions SET absence_class=? WHERE exec_id=?",
                         [set_absence_class, exec_id])
            absence_set = set_absence_class

        deferral_set = None
        if set_deferred_reason is not None:
            reason = set_deferred_reason.strip()
            if not reason:
                raise Refusal(f"exec {exec_id}: a blank --set-deferred-reason states no cause. Name the failure the "
                              f"request met (a 403, a 429, a reset, a stub page). Nothing was written.")
            if row["deferred_reason"] is not None:
                raise Refusal(f"exec {exec_id}: deferred_reason is already set. It is write-once; log the re-run as a "
                              f"new row with log-search. Nothing was written.")
            admitted = [r[0] for r in conn.execute(
                "SELECT ref_id FROM search_admissions WHERE exec_id=? ORDER BY ref_id", [exec_id])]
            if row["results_found"] != 0 or admitted or row["results_admitted"]:
                raise Refusal(f"exec {exec_id}: results_found={row['results_found']}, search_admissions "
                              f"{admitted or 'none'}, results_admitted={row['results_admitted']}: this search ran. "
                              f"deferred_reason means not run, never a findings channel "
                              f"(DR-2026-08-19 section 12.4 item 7); correct what it found with --append-note. "
                              f"Nothing was written.")
            if row["absence_class"]:
                raise Refusal(f"exec {exec_id}: absence_class is {row['absence_class']!r}: the row says it ran and found "
                              f"nothing. A row cannot assert both (OD-45); the class is write-once, so a wrong one is "
                              f"corrected by a compensating migration. Nothing was written.")
            conn.execute("UPDATE search_executions SET deferred_reason=? WHERE exec_id=?", [reason, exec_id])
            trail = f"{marker}deferred_reason set: the request returned no result list, so the search was not run (OD-45)"
            merged = (merged or "").rstrip() + trail
            conn.execute("UPDATE search_executions SET findings_note=? WHERE exec_id=?", [merged, exec_id])
            deferral_set = reason

        raised = False
        if set_harm_finding:
            # MONOTONIC, 0 -> 1 ONLY. R7 makes failure, harm and inadequacy first-class
            # evidence rather than a by-product, so a search that turned some up and was
            # logged with the flag down has an INCOMPLETE record, not a historical one --
            # completing it is not rewriting what the search found. Lowering the flag
            # would be, and is refused: that would erase a harm finding.
            if row["harm_finding"]:
                raise Refusal(
                    f"exec {exec_id}: harm_finding is already 1. This flag only rises.")
            conn.execute("UPDATE search_executions SET harm_finding=1 WHERE exec_id=?",
                         [exec_id])
            raised = True

        # GAP-053 (DR-2026-09-26 phase 2b, migration 100). Every path that reaches
        # here has written at least the findings_note append above (the early return
        # a few lines up is the only no-op path), so one trailing stamp covers every
        # setter this call ran, rather than repeating it on each of the individual
        # UPDATEs above.
        conn.execute("UPDATE search_executions SET updated_at=?, updated_by_session=? "
                     "WHERE exec_id=?",
                     [stamp["updated_at"], stamp["updated_by_session"], exec_id])
        return {"exec_id": exec_id, "appended": not duplicate, "chars": len(merged),
                "harm_finding_raised": raised, "target_evidence_type": retyped,
                "origin": origin_set, "mined_ref_id": mined_ref_set,
                "origin_pass_id": origin_pass_set, "cleared_target": cleared,
                "result_artefacts_added": len(add_result_artefacts or []),
                "absence_class": absence_set, "deferred_reason": deferral_set}


def amend_gap(gap_id: str, note: str, session: str, dry_run: bool = False):
    """APPEND a dated correction to a gap's description. Never rewrite it.

    `close-gap` moves `status` and records what resolved the gap (migration 162's
    resolution_ref), never a correction of its text -- so a gap whose DESCRIPTION
    states something since falsified has no other repair path. Measured on batch 17: GAP-027's text still
    opened "GAP-018 PREDICTOR PASSED ITS FIRST PROSPECTIVE TEST" after GAP-029
    retracted that result as a screen artefact, and GAP-026 still asserted a
    "SafetyLit 503" its own persisted artefact does not hold. A register whose
    entries state retracted findings is worse than one that is merely incomplete:
    the reader who consults it is misled by the document built to prevent that.

    Append-only, in the same '|| CORRECTED <date>:' form `amend-search` uses, for the
    same reason -- what was believed at filing time is part of the record.
    """
    note = (note or "").strip()
    if not note:
        raise Refusal(f"{gap_id}: refusing to append an empty amendment.")
    with connect(dry_run) as conn:
        row = conn.execute("SELECT gap_id, description, status FROM gaps "
                           "WHERE gap_id=?", [gap_id]).fetchone()
        if row is None:
            raise Refusal(f"{gap_id}: no such gap.")
        if note in (row["description"] or ""):
            return {"gap_id": gap_id, "appended": False,
                    "reason": "this amendment is already on the row"}
        stamp = audit(session)
        merged = ((row["description"] or "").rstrip()
                  + f" || CORRECTED {stamp['created_at'][:10]}: " + note)
        conn.execute("UPDATE gaps SET description=?, updated_at=?, updated_by_session=? "
                     "WHERE gap_id=?",
                     [merged, stamp["created_at"], session, gap_id])
        return {"gap_id": gap_id, "appended": True, "status": row["status"],
                "chars": len(merged)}


def reattribute_candidate(candidate_id: int, exec_id: int, reason: str, session: str,
                          dry_run: bool = False, surfaced_in: str = None,
                          surfaced_quote: str = None):
    """Repoint a staged candidate at the search that actually surfaced it.

    `search_candidates.exec_id` is the provenance edge from a candidate back to the
    query that found it, and NOTHING could write it after the insert. Batch 17 staged
    two candidates against exec 71 -- a Co-1 web search whose own note reads ZERO
    YIELD -- when an unlogged Consensus search had produced them, then recorded in a
    committed migration that it had "corrected" the attribution. It had not: no verb
    existed, so the claim was structurally impossible through the sanctioned path and
    was made anyway. CLAUDE.md section 4: a table the CLI cannot reach is a coverage
    bug to fix, not a licence to hand-write SQL.

    The old exec_id is carried into `notes`, so the repointing is itself on the record
    and a reader can see where the candidate was first filed.
    """
    reason = (reason or "").strip()
    if not reason:
        raise Refusal(
            f"candidate {candidate_id}: --reason is required. Moving a provenance edge "
            f"without saying why replaces one unexplained attribution with another.")
    with connect(dry_run) as conn:
        row = conn.execute("SELECT candidate_id, exec_id, notes, locator, surfaced_in "
                           "FROM search_candidates "
                           "WHERE candidate_id=?", [candidate_id]).fetchone()
        if row is None:
            raise Refusal(f"candidate {candidate_id}: no such candidate.")
        if conn.execute("SELECT 1 FROM search_executions WHERE exec_id=?",
                        [exec_id]).fetchone() is None:
            raise Refusal(
                f"exec {exec_id}: no such search execution. A candidate cannot be "
                f"attributed to a search that was never logged -- log it first (R8 "
                f"keeps every query, backfills included).")

        # Computed once and reused at every write site below (GAP-053, migration 100):
        # was two separate `audit(session)` calls, one per branch that could write.
        stamp = audit(session)

        surfaced_set = None
        if surfaced_in:
            # RC1 (DR-2026-09-26 2.2d). Only NULL -> a value is a correction; a value
            # already set is a reattribution and needs a new exec, same discipline as
            # amend-search's --set-mined-ref-id.
            if row["surfaced_in"] is not None:
                raise Refusal(
                    f"candidate {candidate_id}: surfaced_in is already "
                    f"{row['surfaced_in']!r}. Changing a value already set is a "
                    f"reattribution and needs a new exec.")
            _check_surfaced_in(conn, exec_id, surfaced_in, surfaced_quote,
                               row["locator"], "reattribute-candidate")
            # No updated_* stamp here: whichever of the two branches below runs next
            # always fires (same-exec-with-surfaced always writes when surfaced_set is
            # set; the true-reattribution branch is unconditional), and stamps once
            # there. Stamping here too would write the identical value twice per call.
            conn.execute(
                "UPDATE search_candidates SET surfaced_in=?, surfaced_quote=? "
                "WHERE candidate_id=?",
                [surfaced_in, surfaced_quote, candidate_id])
            surfaced_set = {"surfaced_in": surfaced_in, "surfaced_quote": surfaced_quote}

        if row["exec_id"] == exec_id:
            if surfaced_set is not None:
                # --reason is required and validated above; on THIS path (exec_id
                # unchanged) nothing below writes it anywhere, so an earlier version
                # of this function validated it and then discarded it -- the judge's
                # warrant (rule 8) went unrecorded. Carried into notes exactly as the
                # true-reattribution branch below does for its own --reason.
                carried = (f"SURFACED-IN SET {stamp['created_at'][:10]} by {session}: "
                          f"{reason}")
                merged = "\n\n".join([x for x in ((row["notes"] or "").strip() or None,
                                                   carried) if x])
                conn.execute(
                    "UPDATE search_candidates SET notes=?, updated_at=?, "
                    "updated_by_session=? WHERE candidate_id=?",
                    [merged, stamp["updated_at"], stamp["updated_by_session"],
                     candidate_id])
            return {"candidate_id": candidate_id, "changed": False,
                    "exec_id": exec_id, "surfaced": surfaced_set}
        carried = (f"REATTRIBUTED {stamp['created_at'][:10]} from exec "
                   f"{row['exec_id']} to exec {exec_id} by {session}: {reason}")
        merged = "\n\n".join([x for x in ((row["notes"] or "").strip() or None,
                                           carried) if x])
        # search_candidates carries created_at/created_by_session and NO updated_*
        # pair, so the reattribution's date and author live in the carried note -- which
        # is why `carried` above stamps both. Do not "tidy" this into an updated_at:
        # the column does not exist, and adding one to record a repair would be a
        # second home for a fact the note already holds.
        #
        # SUPERSEDED IN PART 2026-09-28 BY OWNER RULING (references/project-standards.md;
        # GAP-053) -- appended, not rewritten, because the paragraph above is why this
        # comment stood for as long as it did and a superseded record is evidence of what
        # was true when. The tidiness objection above is still correct on its own terms:
        # `updated_at`/`updated_by_session` would restate what `carried` already narrates
        # for a HUMAN reader. GAP-053's need is a different one -- a MACHINE reader.
        # `adversarial_pass_audit.py` scopes a session's subject rows by matching every
        # column ending `_by_session` on the RULE's named tables (CLAUDE.md rule 8:
        # derived, not curated), and `search_candidates` carrying only
        # `created_by_session` made every UPDATE this function issues invisible to it --
        # EXAMINED: 0 over rows a session had, in fact, touched. Migration 100 adds the
        # pair; this function now stamps it below, alongside the narrative note, not
        # instead of it. Two homes of the same fact for two different readers is not the
        # drift rule 5 forbids -- both are written by this one call, from this one
        # `stamp`, so they cannot disagree.
        # BY: `The fix folds into phase 2b's tooling PR (DR-2026-09-26 §7) when that lands.`
        conn.execute("UPDATE search_candidates SET exec_id=?, notes=?, updated_at=?, "
                     "updated_by_session=? WHERE candidate_id=?",
                     [exec_id, merged, stamp["updated_at"], stamp["updated_by_session"],
                      candidate_id])
        return {"candidate_id": candidate_id, "changed": True,
                "from_exec": row["exec_id"], "exec_id": exec_id,
                "surfaced": surfaced_set}


_MODEL_SUFFIX_RE = re.compile(r"\[[^\]]*\]$")
_FINDINGS_BLOCK_RE = re.compile(
    r"^[ \t]*```[ \t]*json[ \t]+adversarial-findings[ \t]*\n(.*?)\n[ \t]*```", re.S | re.M)
_HANDBACK_TOOL_NAMES = frozenset({"SubagentHandback"})


def _resolve_transcript_path(rel_path: str, label: str) -> tuple:
    """(resolved absolute Path, normalised repo-relative str), confirmed under transcripts/.

    Containment is checked on the RESOLVED path via `dbcore.resolve_under`, never on the
    raw string -- see that function's docstring for the two bypasses this closes.
    """
    resolved = dbcore.resolve_under(dbcore.REPO_ROOT / "transcripts", rel_path)
    if resolved is None:
        raise Refusal(f"{label} {rel_path!r} does not resolve under transcripts/. Give a path of a "
                      f"tracked file relative to the repository root (git ls-files transcripts/).")
    return resolved, os.path.normpath(rel_path).replace(os.sep, "/")


def _read_transcript(path: Path) -> tuple:
    """(sorted distinct assistant-turn models, the reviewer's final report text), in
    ONE pass over the file -- it is a full session log and can be large, and this used
    to be two separate functions each streaming and json.loads-ing every line.

    MODELS: reads ONLY `message.model` on records whose `type` is `assistant` -- not
    every `"model"` substring in the file, which over-counted an attachment record's
    `claude-opus-5-5[1m]` alongside the real assistant turns in batch 20's own
    transcript. One trailing bracketed suffix (a context-window annotation, not a
    different model) is stripped from each result before it is deduplicated.

    FINAL REPORT: THE LAST PLAIN TEXT BLOCK IS THE WRONG THING TO READ. In this harness
    a subagent's final report is delivered through a `SubagentHandback` TOOL CALL, not
    as trailing assistant prose -- a real reviewer transcript inspected during this
    feature's own adversarial review carried its whole findings report inside a
    `SubagentHandback` tool_use's `input.message`, followed by a separate, shorter
    plain-text turn ("I've sent the full adversarial pass ... back to the orchestrating
    session") that a last-text-block reader would return instead. The LAST
    `SubagentHandback` call in the transcript is preferred; only if none exists does
    this fall back to the last plain text block, for a reviewer run without that tool.
    """
    models = set()
    last_text, last_handback = "", None
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                rec = json.loads(line)
            except json.JSONDecodeError:
                continue
            if rec.get("type") != "assistant":
                continue
            msg = rec.get("message")
            if not isinstance(msg, dict):
                continue
            model = msg.get("model")
            if model:
                models.add(_MODEL_SUFFIX_RE.sub("", model))
            content = msg.get("content")
            if isinstance(content, str):
                last_text = content
            elif isinstance(content, list):
                texts = [b.get("text", "") for b in content
                         if isinstance(b, dict) and b.get("type") == "text"]
                if texts:
                    last_text = "\n".join(texts)
                for b in content:
                    if (isinstance(b, dict) and b.get("type") == "tool_use"
                            and b.get("name") in _HANDBACK_TOOL_NAMES):
                        inp = b.get("input") or {}
                        parts = [v for v in inp.values() if isinstance(v, str)]
                        if parts:
                            last_handback = "\n".join(parts)
    return sorted(models), (last_handback if last_handback is not None else last_text)


def _extract_findings_block(text: str):
    """The parsed JSON array inside a ```json adversarial-findings``` fence, or None.

    See .claude/agents/antagonist.md, "Report shape". The record is derived
    from the reviewer's own words -- this function never fabricates a finding
    the block did not carry.
    """
    m = _FINDINGS_BLOCK_RE.search(text or "")
    if not m:
        return None
    try:
        data = json.loads(m.group(1))
    except json.JSONDecodeError:
        return None
    return data if isinstance(data, list) else None


def record_adversarial_pass(subject_session: str, subject_commit: str,
                            reviewer_transcript: str, author_transcript: str,
                            session: str, dry_run: bool = False) -> dict:
    """Record a completed antagonist pass and its findings (RC4).

    The requirement already existed three times -- the 2026-08-19 RULE, DR-2026-09-11
    clause 2, and pipeline-contract.yaml's cross_stage/definition-of-done -- and none of
    the three was enforced: nothing recorded a pass in checkable form, so batch 20's own
    antagonist pass ran the SAME model as its author while its record called it
    independent, and nothing caught that until this writer's own derivation could.

    Refuses: a second pass for the same subject_session (RULE ACTION 5: at most one
    adversarial pass per research batch); a self-administered pass (the two transcripts
    resolve to the same file); a transcript outside `transcripts/` or not tracked; a
    transcript with no assistant-turn model; a reviewer transcript whose final report
    carries no findings block; a SUSTAINED finding with no severity, or a non-SUSTAINED
    finding with one (RULE ACTION 2: severity grades a confirmed defect, and only that).
    Writes one findings row per block entry -- it never retypes a finding by hand.
    """
    if subject_session.endswith(".md"):
        subject_session = subject_session[:-3]
    reviewer_path, reviewer_rel = _resolve_transcript_path(reviewer_transcript,
                                                           "reviewer_transcript")
    author_path, author_rel = _resolve_transcript_path(author_transcript,
                                                       "author_transcript")
    if reviewer_path == author_path:
        raise Refusal(
            "reviewer_transcript and author_transcript resolve to the same file. A "
            "self-administered pass is not a pass -- batch 20 section 0 says this "
            "about its own.")
    for label, rel in (("reviewer_transcript", reviewer_rel), ("author_transcript", author_rel)):
        if not dbcore.is_tracked(rel):
            raise Refusal(
                f"{label} {rel!r} is not a tracked file. Commit it first (CLAUDE.md "
                f"rule 6) -- an untracked transcript is not an artefact.")
    reviewer_models, reviewer_text = _read_transcript(reviewer_path)
    author_models, _ = _read_transcript(author_path)
    if not reviewer_models:
        raise Refusal(f"{reviewer_rel}: no assistant turn carries a model.")
    if not author_models:
        raise Refusal(f"{author_rel}: no assistant turn carries a model.")
    findings_block = _extract_findings_block(reviewer_text)
    if findings_block is None:
        raise Refusal(
            f"{reviewer_rel}: the reviewer's final report carries no "
            f"```json adversarial-findings``` block. See .claude/agents/antagonist.md, "
            f"'Report shape'.")
    for i, f in enumerate(findings_block):
        if not isinstance(f, dict):
            raise Refusal(f"findings block entry {i}: not an object.")

    with connect(dry_run) as conn:
        existing = conn.execute(
            "SELECT pass_id FROM adversarial_passes WHERE subject_session=?",
            [subject_session]).fetchone()
        if existing:
            raise Refusal(
                f"a pass already exists for {subject_session} (pass_id "
                f"{existing['pass_id']}). RULE ACTION (5): at most one adversarial pass "
                f"per research batch; a pass on a pass is forbidden.")
        # The allowed key set is DERIVED from the table's own columns, minus the ones
        # a writer stamps or a later verb sets (rule 8: a hand-typed mirror of the
        # schema is exactly the shape this DR's RC2 closes for a value vocabulary; this
        # is the same shape for a column-name set).
        writer_stamped = {"finding_id", "pass_id", "disposition", "disposition_ref",
                          "disposed_by_session", "disposed_at",
                          "created_by_session", "created_at"}
        allowed_finding_cols = frozenset(dbcore.columns(conn, "adversarial_findings")) - writer_stamped
        for i, f in enumerate(findings_block):
            dbcore.validate_cols(f.keys(), allowed_finding_cols, "record-adversarial-pass")
            if not (f.get("claim_attacked") or "").strip():
                raise Refusal(f"findings block entry {i}: claim_attacked is required.")
            if not (f.get("method") or "").strip():
                raise Refusal(f"findings block entry {i}: method is required.")
            verdict, severity = f.get("verdict"), f.get("severity")
            if verdict == "SUSTAINED" and not (severity or "").strip():
                raise Refusal(f"findings block entry {i}: verdict=SUSTAINED requires "
                              f"severity (RULE ACTION 2).")
            if verdict != "SUSTAINED" and severity:
                raise Refusal(f"findings block entry {i}: severity is set but verdict is "
                              f"{verdict!r}, not SUSTAINED -- only a confirmed defect is graded.")
            dbcore.check_declared(conn, "adversarial_findings", "lens", f.get("lens"),
                                  f"findings block entry {i}")
            dbcore.check_declared(conn, "adversarial_findings", "verdict", f.get("verdict"),
                                  f"findings block entry {i}")
            if severity:
                dbcore.check_declared(conn, "adversarial_findings", "severity",
                                      severity, f"findings block entry {i}")
        row = {
            "subject_session": subject_session, "subject_commit": subject_commit,
            "reviewer_transcript": reviewer_rel,
            "reviewer_models": json.dumps(reviewer_models),
            "author_transcript": author_rel,
            "author_models": json.dumps(author_models),
        }
        row.update(dbcore.stamp_for(conn, "adversarial_passes", session))
        cols = ", ".join(row)
        cur = conn.execute(
            f"INSERT INTO adversarial_passes ({cols}) VALUES ({', '.join('?' * len(row))})",
            list(row.values()))
        pass_id = cur.lastrowid
        finding_ids = []
        for f in findings_block:
            frow = {
                "pass_id": pass_id, "lens": f.get("lens"),
                "subject_table": f.get("subject_table"), "subject_key": f.get("subject_key"),
                "claim_attacked": f["claim_attacked"], "method": f["method"],
                "artefact": f.get("artefact"), "verdict": f.get("verdict"),
                "severity": f.get("severity"),
            }
            frow.update(dbcore.stamp_for(conn, "adversarial_findings", session))
            fcols = ", ".join(frow)
            fcur = conn.execute(
                f"INSERT INTO adversarial_findings ({fcols}) VALUES ({', '.join('?' * len(frow))})",
                list(frow.values()))
            finding_ids.append(fcur.lastrowid)
    return {"pass_id": pass_id, "finding_ids": finding_ids,
            "reviewer_models": reviewer_models, "author_models": author_models,
            "same_model": bool(set(reviewer_models) & set(author_models))}


def dispose_adversarial_finding(finding_id: int, disposition: str, ref: str, session: str,
                                reason: str = None, dry_run: bool = False) -> dict:
    """Set a finding's disposition (RC4). Disposition resolves a CONFIRMED defect, so it
    applies only to a SUSTAINED finding, and only once -- a second call is refused rather
    than silently overwriting the first judge's record (CLAUDE.md rule 8: name who judged
    it, permanently, not whoever called last).

    REPAIRED requires `ref` to be an existing data migration path under
    scripts/migrations/. OWNER-RULED requires `ref` of the form
    `references/project-standards.md :: "<verbatim quote>"`, the quote occurring
    exactly once in the ledger's SUBSTANTIVE prose under the RC3 normalisation
    (`dbcore.count_ledger_quote`, excluding SUPERSEDES/BY citation lines) -- the same
    anchor the SUPERSEDES/BY grammar uses. REJECTED and PROVISIONAL-DISPUTED require
    --reason.
    """
    with connect(dry_run) as conn:
        row = conn.execute(
            "SELECT finding_id, verdict, disposition FROM adversarial_findings "
            "WHERE finding_id=?", [finding_id]).fetchone()
        if row is None:
            raise Refusal(f"finding {finding_id}: no such finding.")
        if row["verdict"] != "SUSTAINED":
            raise Refusal(
                f"finding {finding_id}: verdict is {row['verdict']!r}, not SUSTAINED. "
                f"Disposition resolves a confirmed defect; nothing to dispose here.")
        if row["disposition"] is not None:
            raise Refusal(
                f"finding {finding_id}: already disposed as {row['disposition']!r}. "
                f"A disposition is not amended by a second call: read the recorded one with SELECT "
                f"disposition FROM adversarial_findings WHERE finding_id = {finding_id!r}, and "
                f"record any correction in the pull request.")
        dbcore.check_declared(conn, "adversarial_findings", "disposition", disposition,
                              f"finding {finding_id}")
        if disposition == "REPAIRED":
            import migrate_db
            valid = bool(
                ref and ref.startswith("scripts/migrations/")
                and migrate_db.DATA_PATTERN.match(Path(ref).name)
                and (dbcore.REPO_ROOT / ref).exists())
            if not valid:
                raise Refusal(
                    f"finding {finding_id}: disposition=REPAIRED requires --ref to be an "
                    f"existing file under scripts/migrations/ matching "
                    f"migrate_db.DATA_PATTERN; got {ref!r}.")
        elif disposition == "OWNER-RULED":
            m = dbcore.LEDGER_REF_RE.match(ref or "")
            if not m:
                raise Refusal(
                    f"finding {finding_id}: disposition=OWNER-RULED requires --ref of the "
                    f"form 'references/project-standards.md :: \"<verbatim quote>\"'.")
            dbcore.require_ledger_quote_once(m.group(1), f"finding {finding_id}: the quote")
        elif disposition in ("REJECTED", "PROVISIONAL-DISPUTED"):
            reason = dbcore.require_reason(reason, f"finding {finding_id}")
            ref = reason
        stamp = audit(session)
        conn.execute(
            "UPDATE adversarial_findings SET disposition=?, disposition_ref=?, "
            "disposed_by_session=?, disposed_at=? WHERE finding_id=?",
            [disposition, ref, session, stamp["created_at"], finding_id])
        return {"finding_id": finding_id, "disposition": disposition, "disposition_ref": ref,
                "disposed_by_session": session, "disposed_at": stamp["created_at"]}


#: Wrapping punctuation stripped from an artefact token before it is resolved: brackets
#: and list separators from prose ("(and the other 11)", "a.json;"), quotes and the
#: backtick an agent puts round a path. A trailing full stop is stripped separately so a
#: leading "../" keeps its dots and still meets the containment check.
_ARTEFACT_TOKEN_WRAP = "()[]{},;:'\"`"


def _artefact_path_tokens(artefact: str) -> list:
    """The path-shaped tokens of a finding's artefact string: each whitespace-separated
    token containing '/', stripped of wrapping punctuation, de-duplicated in order."""
    out = []
    for tok in (artefact or "").split():
        if "/" not in tok:
            continue
        prev = None
        while tok != prev:          # "`a/b.md`." needs both strips, in either order
            prev = tok
            tok = tok.strip(_ARTEFACT_TOKEN_WRAP).rstrip(".")
        if tok and tok not in out:
            out.append(tok)
    return out


def close_adversarial_pass(pass_id: int, session: str, dry_run: bool = False) -> dict:
    """Close a pass (RC4). Refuses unless every lens has a row, at least one row is
    SURVIVED, every NOT-ATTACKED row's method says why, and every SURVIVED row's
    artefact resolves to at least one existing file under the repo.

    THE ARTEFACT IS PARSED, NOT MATCHED WHOLE (GAP-055). The antagonist brief asks for
    the artefact a claim was attacked WITH, and the antagonist writes it as a citation:
    "<file> page 15", "<file>; <file>", "<file> and the other five". The literal
    single-file check refused every one of those, so a good-faith pass could not close
    and nothing could amend a finding afterwards (the 2026-09-27 ruling forbids building
    that verb). The candidates are the whole string, then each path-shaped token
    (_artefact_path_tokens); one that resolves through dbcore.resolve_under to an
    existing file satisfies the finding. Containment is still checked on the RESOLVED
    path, so "../outside/x" is refused however it is wrapped. Path-shaped tokens that do
    not resolve are returned as `unresolved` (the CLI prints them as REPORTED): one real
    file admits the finding, and the others it cites stay visible rather than vanish.

    THE DATABASE IS NOT AN ARTEFACT OF ATTACK. A token that resolves only inside the
    directory holding the canonical database (dbcore.CANONICAL_DB's parent) proves that a
    file exists, not what a claim was attacked with: "data/guidebook.db <a query>" names
    every finding's subject at once. Such a finding still closes -- refusing it would
    re-open the GAP-055 trap for a good-faith citation -- but it is returned as
    `database_only` and the CLI prints it as REPORTED, so the weakness stays visible.

    PASSES THIS VERB MUST NOT BE USED ON. Pass 1 is held OPEN by the owner ruling of
    2026-09-27 (second, "exec 77 executed ...; further tooling on pass 1 stood down",
    references/project-standards.md), ACTION (2): "Do not build `amend-adversarial-finding`
    or otherwise chase pass 1 closed as its own effort; it stays open." Pass 2 was left
    OPEN by its own session (sessions/session_2026-09-28-research-batch-21-selection.md);
    the process-gap remediation plan the owner approved on 2026-10-01 says not to close it
    either, citing the same ruling -- which names only pass 1.
    Nothing here refuses them: a curated list of pass ids beside the passes table is what
    rule 8 forbids. The operator is the gate, and this is where they are told.
    """
    with connect(dry_run) as conn:
        prow = conn.execute(
            "SELECT pass_id, closed_at FROM adversarial_passes WHERE pass_id=?",
            [pass_id]).fetchone()
        if prow is None:
            raise Refusal(f"pass {pass_id}: no such pass.")
        if prow["closed_at"]:
            raise Refusal(f"pass {pass_id}: already closed at {prow['closed_at']}.")
        findings = conn.execute(
            "SELECT finding_id, lens, verdict, method, artefact FROM adversarial_findings "
            "WHERE pass_id=?", [pass_id]).fetchall()
        all_lenses = dbcore.check_values(conn, "adversarial_findings", "lens")
        missing = sorted(all_lenses - {f["lens"] for f in findings})
        if missing:
            raise Refusal(f"pass {pass_id}: no finding for lens(es) {missing}.")
        if not any(f["verdict"] == "SURVIVED" for f in findings):
            raise Refusal(
                f"pass {pass_id}: no SURVIVED row. A zero-finding pass must be able to "
                f"show what it attacked (2026-08-19 RULE), or it is indistinguishable "
                f"from a pass that never ran.")
        def _is_file(tok):
            p = dbcore.resolve_under(dbcore.REPO_ROOT, tok)
            return p is not None and p.is_file()

        db_dir = dbcore.CANONICAL_DB.resolve().parent

        def _in_db_dir(tok):
            p = dbcore.resolve_under(dbcore.REPO_ROOT, tok)
            return p is not None and db_dir in p.resolve().parents

        unresolved, database_only = {}, {}
        for f in findings:
            if (f["verdict"] == "NOT-ATTACKED"
                    and len((f["method"] or "").strip()) < 10):
                raise Refusal(
                    f"finding {f['finding_id']}: verdict=NOT-ATTACKED but method "
                    f"({f['method']!r}) is too short to say why. A placeholder is not "
                    f"a reason.")
            if f["verdict"] == "SURVIVED":
                artefact = (f["artefact"] or "").strip()
                path_tokens = _artefact_path_tokens(artefact)
                tried = ([artefact] if artefact else []) + [
                    t for t in path_tokens if t != artefact]
                if not any(_is_file(t) for t in tried):
                    raise Refusal(
                        f"finding {f['finding_id']}: verdict=SURVIVED names artefact "
                        f"{artefact!r}, and no candidate resolves to an existing file "
                        f"under the repo. Tried: {tried}. Lead the artefact with one "
                        f"repo-relative path to an existing (committed) file; anything "
                        f"after it is a qualifier.")
                missed = [t for t in path_tokens if not _is_file(t)]
                if missed:
                    unresolved[f["finding_id"]] = missed
                admitting = [t for t in tried if _is_file(t)]
                if admitting and all(_in_db_dir(t) for t in admitting):
                    database_only[f["finding_id"]] = admitting
        stamp = audit(session)
        conn.execute("UPDATE adversarial_passes SET closed_at=? WHERE pass_id=?",
                     [stamp["created_at"], pass_id])
        return {"pass_id": pass_id, "closed_at": stamp["created_at"], "findings": len(findings),
                "unresolved": unresolved, "database_only": database_only}


def _check_rehome_destination(conn, subject: str, suggested_slug, found_under_slug):
    """Refuse a REHOME that does not say, validly, where the candidate belongs.

    A REHOME disposition means "this belongs under another slug", and suggested_slug is
    the only joinable statement of WHICH. Batch 20 (2026-09-25) gave resolve-candidate an
    OPTIONAL --suggested-slug checked only for existence, and a review the next day found
    it closed nothing: REHOME rows could still sit at NULL -- undecided -- or point at
    the slug they were found under, which is not a rehome at all (candidate 117 was in
    exactly that state while its prose said "rehomed"); and a MERGED slug passed a bare
    existence check although _check_slug_filable refuses it everywhere else in this file.
    Derive the legacy rows this now refuses rather than trusting any list:

        select candidate_id, found_under_slug, suggested_slug from search_candidates
         where disposition='REHOME'
           and (suggested_slug is null or suggested_slug = found_under_slug);

    Called by BOTH writers that can set a REHOME -- add-candidate at staging and
    resolve-candidate at resolution -- for the reason _check_slug_filable gives: a guard
    on one verb leaves the other able to create the row it refuses.
    """
    if not suggested_slug:
        raise Refusal(
            f"{subject}: a REHOME must name where the candidate belongs -- pass "
            f"--suggested-slug. A REHOME with no destination is the undecided state the "
            f"disposition exists to end.")
    if suggested_slug == found_under_slug:
        raise Refusal(
            f"{subject}: --suggested-slug {suggested_slug!r} is the slug it was found "
            f"under. A REHOME pointing at its own origin is not a rehome; if it belongs "
            f"where it was found, it is not REHOME.")
    _check_slug_filable(conn, suggested_slug)


def resolve_candidate(candidate_id: int, disposition: str, redescription: str,
                      session: str, admitted_ref_id: str = None, dry_run: bool = False,
                      suggested_slug: str = None, clear_suggested_slug: bool = False,
                      why_not_admitted: str = None):
    """Close a staged candidate by RE-DESCRIBING it from the source (R15).

    A candidate resolved OUT-OF-SCOPE or EXHAUSTED says why it was set aside, as staging it so does (premise check F45;
    OM-11:8): `why_not_admitted`, unless the row already holds one. It is written to its column.

    R15: "A staged candidate description is a HYPOTHESIS. On resolution, re-describe
    it from the source and CORRECT it if you over-claimed. Do not let your own guess
    harden into fact." Until now nothing in the CLI could do that -- search_candidates
    had an insert and no way to close a row -- so a resolved candidate kept whatever
    was guessed about it when it was staged.

    Candidate 73 is why this exists. Staged from a 404 page, it asserted that the
    Euan's Guide Access Survey has "6000+ respondents in 2023" and that its content
    "skews to information provision, toilets and staff attitude rather than
    circulation". The retrieved report says over 4,400 respondents, and its
    second-most-cited barrier of twelve is inability to get around the venue for want
    of lifts, corridor width, space or layout.

    The hypothesis is APPENDED TO, never overwritten. R15 asks that a guess not harden
    into fact, and the way to guarantee that is to leave the guess legible beside what
    the source actually said -- an overwrite would erase the evidence that anyone
    guessed at all.

    suggested_slug (2026-09-25/26). REHOME REQUIRES a valid destination
    (_check_rehome_destination). On any other disposition --suggested-slug is refused --
    a moved slug riding on a resolution about something else would be an unexplained
    second change -- and --clear-suggested-slug is the one way to empty a stale value
    (say, a REHOME later found OUT-OF-SCOPE): the UPDATE below cannot write NULL through
    a COALESCE, and db.py has no general "clear this field" idiom to borrow. Either move
    is recorded in the RESOLVED line, because the column keeps only the current value.
    """
    redescription = (redescription or "").strip()
    if not redescription:
        raise Refusal(
            f"candidate {candidate_id}: R15 requires a re-description FROM THE SOURCE "
            f"to resolve a candidate. Refusing to close a hypothesis without one.")
    subject = f"candidate {candidate_id}"
    if suggested_slug is not None and clear_suggested_slug:
        raise Refusal(f"{subject}: --suggested-slug and --clear-suggested-slug contradict "
                      f"each other. Pass one.")
    with connect(dry_run) as conn:
        row = conn.execute("SELECT candidate_id, disposition, notes, title, suggested_slug, "
                           "found_under_slug, why_not_admitted FROM search_candidates WHERE candidate_id=?",
                           [candidate_id]).fetchone()
        if row is None:
            raise Refusal(f"{subject}: no such staged candidate.")
        why_not_admitted = (why_not_admitted or "").strip() or None
        if disposition in ("OUT-OF-SCOPE", "EXHAUSTED") and not (why_not_admitted
                                                                 or (row["why_not_admitted"] or "").strip()):
            raise Refusal(
                f"{subject}: disposition {disposition} with no --why-not-admitted. A candidate set aside records why "
                f"(OM-11:8: record every issue), so the next search does not take it up again or read the gap as "
                f"empty; staging it so (add-candidate) is refused the same way. Give --why-not-admitted. Nothing was "
                f"written.")
        allowed = dbcore.check_values(conn, "search_candidates", "disposition")
        if allowed and disposition not in allowed:
            raise Refusal(
                f"{subject}: disposition {disposition!r} is not in the "
                f"column's own vocabulary {sorted(allowed)}.")
        if disposition == "REHOME":
            if clear_suggested_slug:
                raise Refusal(
                    f"{subject}: --clear-suggested-slug with REHOME would leave a rehome "
                    f"with no destination. Name the destination with --suggested-slug.")
            _check_rehome_destination(conn, subject, suggested_slug, row["found_under_slug"])
        elif suggested_slug is not None:
            raise Refusal(
                f"{subject}: --suggested-slug is only accepted with --disposition REHOME. "
                f"It names where a rehomed candidate belongs; on any other disposition it "
                f"would be an unexplained second change. To empty a stale value, pass "
                f"--clear-suggested-slug.")
        if disposition == "ADMITTED" and not admitted_ref_id:
            raise Refusal(
                f"{subject}: ADMITTED without --admitted-ref-id names no "
                f"evidence row. Say which source it became.")
        if admitted_ref_id and not conn.execute(
                "SELECT 1 FROM evidence_sources WHERE ref_id=?", [admitted_ref_id]).fetchone():
            raise Refusal(
                f"{subject}: --admitted-ref-id {admitted_ref_id} is not in "
                f"evidence_sources. File the source first.")
        new_slug = (None if clear_suggested_slug
                    else suggested_slug if suggested_slug is not None
                    else row["suggested_slug"])
        detail = "R15, re-described from the source"
        detail += f"; admitted as {admitted_ref_id}" if admitted_ref_id else ""
        if new_slug != row["suggested_slug"]:
            detail += f"; suggested_slug {row['suggested_slug']} -> {new_slug}"
        # THE EDGE GOES IN THE COLUMN. --admitted-ref-id was required for ADMITTED and
        # then written ONLY into the `notes` tail, so the candidate-to-source link
        # existed as prose and nothing could join on it. Migration 088 gives the table
        # `resolved_ref_id`; writing it here is what lets integrity check S01 compare a
        # candidate's exec_id against the exec that actually admitted its source. The
        # line still names it too -- that is the human-readable record, not the edge.
        # search_candidates has no updated_* pair, so the dated, attributed line IS the
        # audit record of the resolution (the literal RESOLVED is R15's predicate).
        #
        # SUPERSEDED IN PART 2026-09-28 BY OWNER RULING (references/project-standards.md;
        # GAP-053) -- appended, not rewritten, per the paragraph immediately above. The
        # pair now exists, for a different reader than the one that paragraph addressed:
        # see reattribute_candidate's own SUPERSEDED note for the full reasoning (same
        # fact, same fix, sibling function). Both the note and the pair are written below,
        # from one stamp, so they cannot disagree.
        # BY: `The fix folds into phase 2b's tooling PR (DR-2026-09-26 §7) when that lands.`
        stamp = dbcore.upd(session)
        conn.execute("UPDATE search_candidates SET disposition=?, notes=?, "
                     "resolved_ref_id=COALESCE(?, resolved_ref_id), suggested_slug=?, "
                     "why_not_admitted=COALESCE(?, why_not_admitted), "
                     "updated_at=?, updated_by_session=? "
                     "WHERE candidate_id=?",
                     [disposition,
                      dbcore.append_dated_note(row["notes"], "RESOLVED", session,
                                               f"{detail}: {redescription}",
                                               stamp["updated_at"]),
                      admitted_ref_id, new_slug, why_not_admitted,
                      stamp["updated_at"], stamp["updated_by_session"], candidate_id])
        return {"candidate_id": candidate_id, "was": row["disposition"],
                "now": disposition, "admitted_ref_id": admitted_ref_id,
                "suggested_slug": new_slug}


def _results_admitted_after(was, edges: int, linked: bool) -> int:
    """The results_admitted value after an admission edge is added (linked) or removed.

    WHY THIS WRITES A COLUMN THE 2026-09-02 REPAIR CALLED WRITER-RETIRED. That session
    deleted invariant H05 (test_db_integrity) because enforcing count == edges after the
    fact had CAUSED harm: a retraction emptied search_admissions and, to keep H05 green,
    rewrote seven searches' results_admitted to 0 -- erasing admissions those searches
    really made. Its resolution: log-search sets the count from its edges at insert, and
    "nothing updates it thereafter".

    link-admission and unlink-admission are the first writers of an admission edge on an
    EXISTING search, and leaving the count alone produced the opposite defect: exec 90
    read 0 admitted with 1 edge, exec 91 read 1 with 2, and v_coverage_language /
    _jurisdiction / _branch -- which SUM this column -- under-counted what those
    searches yielded. DR-2026-08-19 step 7 prescribes updating the count in the same
    transaction as the edge.

    THE RULE BELOW IS AN OWNER RULING (2026-09-26, recorded in
    references/project-standards.md and on GAP-051), not a session's compromise. It first
    landed as a reconciliation of the two records above; the owner confirmed it as the
    answer, superseding for post-insert writes both step 7's "must agree exactly" and the
    2026-09-02 repair's "nothing updates it thereafter":

      * never lowered to agree with the edges (the harm): a link gives max(was, edges),
        so the seven restored historical counts -- count above edges, by design -- are
        never touched; an unlink gives max(edges, was - 1), one fewer and never below
        the edges that remain;
      * moved only by an edge this writer itself adds or removes, the same event-driven,
        monotonic completion amend-search applies to harm_finding ("completing an
        incomplete record is not rewriting what the search found").

    The one place the rule lives; its cases are L03, L06 and U03 in
    scripts/tests/test_db_amend_writers.py.
    """
    was = was or 0
    return max(was, edges) if linked else max(edges, was - 1)


def link_admission(exec_id: int, ref_id: str, reason: str, session: str,
                   dry_run: bool = False):
    """Record that an EXISTING search admitted a source, when a resolved candidate says so.

    ADDED 2026-09-25 (batch 20), and it closes a coverage gap rather than adding a new
    kind of fact. `search_admissions` is the one carrier of "which search admitted this
    source", and its only writer was `log-search --admitted-ref-id`, which can only
    attach an admission to a search logged IN THE SAME CALL. A source admitted in a
    later batch from a staged candidate therefore had no sanctioned way to point back at
    the search that surfaced it, and research_protocol_audit reported batch 20's two
    such sources (REF-01007, REF-01008) as admitted by no search at all.

    WHAT THE REFUSAL PROVES, AND WHAT IT DOES NOT (corrected 2026-09-26). It writes the
    edge only when a search_candidates row already records BOTH ends -- that candidate's
    exec_id is this exec, its resolved_ref_id is this source, disposition ADMITTED. That
    stops an attribution nobody recorded. It does NOT establish that the recorded one is
    TRUE. The edge copies the candidate's exec_id, so integrity check S01, which compares
    exactly those two columns, cannot fail on an edge written here: a green S01 over it
    is two tables agreeing about one fact, not a verification of the fact. And
    search_candidates.exec_id has been wrong before -- candidates 107, 108 and 114 (see
    reattribute_candidate). The truth of the edge rests on the session that logged the
    candidate against this search. A wrong edge is retired with unlink-admission (T-050: it stays
    as a row, and link-admission then refuses it and names log-search). This
    is not hypothetical: both edges batch 20 first wrote with this verb copied proxy
    filings (batch 19 had put candidates 124 and 125 on the nearest logged search because
    the steps that surfaced them were never logged). They were moved on 2026-09-26 --
    backfill the real step, reattribute-candidate, unlink-admission, link-admission --
    and GAP-050 records the chain.

    A SECOND ADMITTING SEARCH IS ALLOWED. The first version refused a source that another
    exec already admitted. log-search refuses no such thing -- a source surfaced by two
    searches is ordinary -- and the refusal pointed at reattribute-candidate, which
    would have falsified which search surfaced it. Removed 2026-09-26.

    The reason and any change to results_admitted are appended to the search's
    findings_note (search_admissions has no column for either); see
    _results_admitted_after for why the count moves at all. Re-running it on an edge that
    already exists writes nothing unless the count is behind the edges, in which case it
    raises the count and records why.
    """
    reason = dbcore.require_reason(
        reason, f"exec {exec_id} -> {ref_id}",
        "A provenance edge written after the fact must say why it was not written when "
        "the search was logged.")
    with connect(dry_run) as conn:
        ref = dbcore.fold_ref(ref_id)
        ex = conn.execute("SELECT exec_id, findings_note, results_admitted "
                          "FROM search_executions WHERE exec_id=?", [exec_id]).fetchone()
        if ex is None:
            raise Refusal(f"exec {exec_id}: no such search execution.")
        if not dbcore.exists(conn, "evidence_sources", "ref_id", ref):
            raise Refusal(f"{ref}: not an admitted source.")
        cand = [r[0] for r in conn.execute(
            "SELECT candidate_id FROM search_candidates WHERE exec_id=? "
            "AND resolved_ref_id=? AND disposition='ADMITTED'", [exec_id, ref])]
        if not cand:
            raise Refusal(
                f"exec {exec_id} -> {ref}: REFUSED. No search_candidates row records that "
                f"this search surfaced a candidate which was admitted as this source "
                f"(exec_id = {exec_id}, resolved_ref_id = {ref}, disposition ADMITTED). An "
                f"admission edge written without that is an attribution nobody recorded -- "
                f"the fabrication research_protocol_audit names. If the search that "
                f"admitted it was never logged, log it with log-search --admitted-ref-id.")
        withdrawn = conn.execute("SELECT retired_at FROM search_admissions WHERE exec_id=? AND ref_id=? "
                                 "AND retired_at IS NOT NULL", [exec_id, ref]).fetchone()
        if withdrawn:
            raise Refusal(
                f"exec {exec_id} -> {ref}: REFUSED. This edge was retired at {withdrawn[0]}: it is the record of a "
                f"claim that was withdrawn, and a retired edge is never un-retired in place. If this search did "
                f"surface the source, log that as a new search (db.py log-search ... --admitted-ref-id {ref}) and "
                f"link it there. Nothing was written.")
        admitting = [r[0] for r in conn.execute(
            "SELECT exec_id FROM search_admissions WHERE ref_id=? AND retired_at IS NULL", [ref])]
        stamp = dbcore.now()
        added = exec_id not in admitting
        if added:
            edge = {"exec_id": exec_id, "ref_id": ref}
            edge.update(dbcore.stamp_for(conn, "search_admissions", session))
            conn.execute(f"INSERT INTO search_admissions ({','.join(edge)}) "
                         f"VALUES ({','.join('?' * len(edge))})", list(edge.values()))
        edges = conn.execute("SELECT COUNT(*) FROM search_admissions WHERE exec_id=? AND retired_at IS NULL",
                             [exec_id]).fetchone()[0]
        was = ex["results_admitted"] or 0
        count = _results_admitted_after(was, edges, linked=True)
        if not added and count == was:
            return {"exec_id": exec_id, "ref_id": ref, "changed": False,
                    "reason": "edge already present and results_admitted already level"}
        note = ex["findings_note"]
        if added:
            note = dbcore.append_dated_note(
                note, "ADMISSION LINKED", session,
                f"{ref} (candidate {', '.join(map(str, cand))}): {reason}", stamp)
        if count != was:
            note = dbcore.append_dated_note(
                note, "RESULTS_ADMITTED RAISED", session,
                f"{was} -> {count}, level with this search's admission edges"
                + ("" if added else f". {reason}"), stamp)
        # GAP-053 (migration 100): stamped from the same `stamp` the note above dates
        # itself by, so the two cannot disagree.
        conn.execute("UPDATE search_executions SET results_admitted=?, findings_note=?, "
                     "updated_at=?, updated_by_session=? WHERE exec_id=?",
                     [count, note, stamp, session, exec_id])
        return {"exec_id": exec_id, "ref_id": ref, "changed": True, "edge_added": added,
                "candidates": cand, "results_admitted": {"was": was, "now": count},
                "other_admitting_execs": [e for e in admitting if e != exec_id]}


def unlink_admission(exec_id: int, ref_id: str, reason: str, session: str,
                     dry_run: bool = False):
    """Retire an admission edge that is wrong, IN PLACE. The corrective half of link-admission.

    ADDED 2026-09-26 as a DELETE; CHANGED T-050 (OD-29) to a retirement, under the owner's ruling of 2026-09-16
    ("RETIRE IN PLACE, NEVER HARD-DELETE"). A wrong edge -- a mis-typed --admitted-ref-id, or a link-admission that
    faithfully copied a candidate's wrong exec_id -- stays a row with `retired_at`, `retired_by_session` and
    `retirement_reason` set: the record that the claim was made, when, and why it was withdrawn. It is no longer
    copied into the search's findings_note. Every reader of the table filters on `retired_at IS NULL`
    (v_source_admission, v_coverage_parameter_via_admission, and the scripts that read the table), and
    link-admission refuses a retired edge and names log-search. A genuine deletion is an exception only the owner
    rules on, and no writer deletes from search_admissions, so emit_batch_sql refuses --allow-delete for it by itself.

    results_admitted drops by the edge retired, never below the unretired edges that remain (the rule
    _results_admitted_after states). It does not touch the candidate row: if the candidate's own exec_id is what
    was wrong, correct it with reattribute-candidate as well -- the result names any candidate that still points
    at this search, so the second half is not forgotten.
    """
    reason = dbcore.require_reason(
        reason, f"exec {exec_id} -> {ref_id}",
        "Retiring a provenance edge without saying why erases an attribution without "
        "a trace of what replaced it.")
    with connect(dry_run) as conn:
        ref = dbcore.fold_ref(ref_id)
        ex = conn.execute("SELECT exec_id, results_admitted "
                          "FROM search_executions WHERE exec_id=?", [exec_id]).fetchone()
        if ex is None:
            raise Refusal(f"exec {exec_id}: no such search execution.")
        edge = conn.execute("SELECT retired_at FROM search_admissions WHERE exec_id=? AND ref_id=?",
                            [exec_id, ref]).fetchone()
        if edge is None:
            raise Refusal(f"exec {exec_id} -> {ref}: no such admission edge to retire. List the "
                          f"edges a source holds with SELECT exec_id FROM search_admissions "
                          f"WHERE ref_id = '{ref}' AND retired_at IS NULL.")
        if edge[0] is not None:
            raise Refusal(f"exec {exec_id} -> {ref}: this edge is already retired (since {edge[0]}); its first "
                          f"reason stands. Nothing was written.")
        stamp = dbcore.now()
        conn.execute("UPDATE search_admissions SET retired_at=?, retired_by_session=?, retirement_reason=? "
                     "WHERE exec_id=? AND ref_id=?",
                     [stamp, dbcore.session_stem(session), reason, exec_id, ref])
        edges = conn.execute("SELECT COUNT(*) FROM search_admissions WHERE exec_id=? AND retired_at IS NULL",
                             [exec_id]).fetchone()[0]
        was = ex["results_admitted"] or 0
        count = _results_admitted_after(was, edges, linked=False)
        if count != was:
            conn.execute("UPDATE search_executions SET results_admitted=?, updated_at=?, updated_by_session=? "
                         "WHERE exec_id=?", [count, stamp, session, exec_id])
        still = [r[0] for r in conn.execute(
            "SELECT candidate_id FROM search_candidates WHERE exec_id=? "
            "AND resolved_ref_id=?", [exec_id, ref])]
        return {"exec_id": exec_id, "ref_id": ref, "changed": True,
                "results_admitted": {"was": was, "now": count},
                "candidates_still_naming_this_search": still}


def amend_population_match(match_id: str, match_grade: str, reason: str, session: str,
                           dry_run: bool = False):
    """Re-grade an R13 population match in place, recording the grade it replaces.

    ADDED 2026-09-25 (batch 20) because an owner ruling re-graded REF-01007 and no verb
    could apply it. add-population-match deliberately permits a SECOND row -- a
    dissenting grade reads as a contest (DR-2026-08-19 section 7) -- and that mechanic
    stays. But a ruling is not a dissent: two rows, PROXY and PARTIAL, would tell a
    reader the question is open when it has been decided. So the grade moves, and the
    replaced grade and the reason are appended to mismatch_note, which is the row's
    warrant text. The table has no updated_* columns, so the stamp lives in that note.
    """
    reason = dbcore.require_reason(reason, match_id, "A re-grade must say why.")
    with connect(dry_run) as conn:
        row = conn.execute("SELECT match_id, match_grade, mismatch_note FROM "
                           "evidence_population_match WHERE match_id=?",
                           [match_id]).fetchone()
        if row is None:
            raise Refusal(f"{match_id}: no such population match. List a source's with SELECT match_id, "
                           f"target_population FROM evidence_population_match WHERE ref_id = '<REF>' "
                           f"(read-only); a new one is written with `db.py add-population-match`.")
        dbcore.check_vocab(conn, "evidence_population_match", "match_grade",
                           match_grade, "--match-grade")
        if row["match_grade"] == match_grade:
            return {"match_id": match_id, "changed": False, "match_grade": match_grade}
        conn.execute("UPDATE evidence_population_match SET match_grade=?, "
                     "mismatch_note=? WHERE match_id=?",
                     [match_grade,
                      dbcore.append_dated_note(row["mismatch_note"], "REGRADED", session,
                                               f"{row['match_grade']} -> {match_grade}. "
                                               f"{reason}"),
                      match_id])
        return {"match_id": match_id, "changed": True, "was": row["match_grade"],
                "now": match_grade}


_AMENDABLE_TERM_FIELDS = ("definition", "scope_note", "domain")
_TERM_TRAILER = "AMENDED"


def amend_term(term_id: str, field: str, replacement: str, reason: str, session: str,
               dry_run: bool = False):
    """Replace a term's definition, scope note or domain, recording the value it replaces.

    `domain` (T-010) is the way out of add-parameter's domain refusal for a quantity filed under
    the wrong domain. `terms.domain` has no CHECK, so there is no vocabulary to read; the guard is
    that the replacement is a domain another term already carries (refused otherwise, listing them),
    and that a term which is already a parameter is never moved into a domain add-parameter refuses.

    ADDED 2026-09-25 (batch 20) to apply an owner ruling that narrowed TERM-089's
    definition; nothing could write `terms` after add-term minted a row. canonical_en is
    deliberately NOT amendable: renaming a term is a vocabulary decision with callers
    (term_aliases, adjudications, parameters), not a wording fix. `terms` has no notes
    column, so the replaced text and the reason are appended to scope_note -- the only
    free-text column on the row -- as ' || AMENDED <date> by <session>: ...' lines, and
    the stamp goes in updated_*.

    NO-OP DETECTION IS FOR `definition` AND `domain` (corrected 2026-09-26; `domain` added by T-010). The first version
    compared the stored scope_note with the replacement -- but the stored value carries
    the previous trailers, so an identical second call never matched, and it quoted the
    whole old column (trailers included) inside the new trailer, nesting one audit line
    inside the next. Now a scope_note amendment splits the column into its body and the
    audit lines after it, replaces the body, keeps the lines, and adds one more: a
    repeated identical amendment is a second dated line, which is honest, not a bug.
    """
    if field not in _AMENDABLE_TERM_FIELDS:
        raise Refusal(f"--field {field!r}: only {list(_AMENDABLE_TERM_FIELDS)} are "
                      f"amendable. canonical_en is a vocabulary decision, not a wording fix.")
    replacement = (replacement or "").strip()
    if not replacement:
        raise Refusal(f"{term_id}: --replacement is required and may not be blank.")
    marker = f" || {_TERM_TRAILER} "
    if marker in replacement:
        raise Refusal(f"{term_id}: --replacement contains the audit marker {marker.strip()!r}, "
                      f"which would make the body and its history inseparable.")
    reason = dbcore.require_reason(reason, term_id)
    with connect(dry_run) as conn:
        row = conn.execute("SELECT term_id, definition, scope_note, domain FROM terms "
                           "WHERE term_id=?", [term_id]).fetchone()
        if row is None:
            raise Refusal(f"{term_id}: no such term.")
        # Both gates, derived, on every amendable field -- as amend-source and
        # amend-extraction apply them. No-ops today (neither column declares a CHECK or
        # an FK); the first migration that gives one a vocabulary arms this with nothing
        # to update here.
        dbcore.fk_declared(conn, "terms", field, replacement, f"amend-term --field {field}")
        dbcore.check_declared(conn, "terms", field, replacement,
                              f"amend-term --field {field}")
        stamp = dbcore.upd(session)
        old_note = row["scope_note"] or ""
        domain = row["domain"]
        if field == "domain":
            if replacement == domain:
                return {"term_id": term_id, "field": field, "changed": False}
            held = [r[0] for r in conn.execute(
                "SELECT DISTINCT domain FROM terms WHERE domain IS NOT NULL AND term_id<>? "
                "ORDER BY 1", [term_id])]
            if replacement not in held:
                raise Refusal(f"{term_id}: --replacement {replacement!r} is not a domain another term "
                              f"carries. The domains held: {held}. Nothing was written.")
            if dbcore.domain_key(replacement) in dbcore.NON_QUANTITY_DOMAINS and conn.execute(
                    "SELECT 1 FROM base_parameters WHERE term_id=?", [term_id]).fetchone():
                raise Refusal(f"{term_id} is already a parameter, and {replacement!r} is a domain "
                              f"add-parameter refuses (lenses, methods, bodies of law): moving it there "
                              f"would leave a parameter that could not be promoted. Nothing was written.")
            definition = row["definition"]
            domain = replacement
            scope_note = dbcore.append_dated_note(
                old_note, _TERM_TRAILER, session,
                f"domain was: '{row['domain'] or ''}'. {reason}", stamp["updated_at"])
        elif field == "definition":
            if (row["definition"] or "").strip() == replacement:
                return {"term_id": term_id, "field": field, "changed": False}
            definition = replacement
            scope_note = dbcore.append_dated_note(
                old_note, _TERM_TRAILER, session,
                f"definition was: '{row['definition'] or ''}'. {reason}",
                stamp["updated_at"])
        else:
            body = old_note.split(marker, 1)[0]
            definition = row["definition"]
            scope_note = dbcore.append_dated_note(
                replacement + old_note[len(body):], _TERM_TRAILER, session,
                f"scope_note was: '{body.strip()}'. {reason}", stamp["updated_at"])
        conn.execute("UPDATE terms SET definition=?, scope_note=?, domain=?, updated_at=?, "
                     "updated_by_session=? WHERE term_id=?",
                     [definition, scope_note, domain, stamp["updated_at"],
                      stamp["updated_by_session"], term_id])
        return {"term_id": term_id, "field": field, "changed": True}


# Judgement fields on evidence_sources: prose an author must WRITE, which no payload
# can supply and no verifier can prove. Deliberately disjoint from _CORRECTABLE. The
# division is the whole design: a BIBLIOGRAPHIC fact comes from the payload and this
# writer refuses to touch it; a JUDGEMENT is written by a person and can only be
# corrected by a person, with the correction recorded.
# R9's remedy sentence, in ONE place. It was hand-copied into five refusals and
# a skill; when `link-source-slug` landed, three were updated and the rest went
# stale -- one of them (insert_extraction) telling operators outright that
# "there is no CLI verb that links an already-admitted source to a second slug",
# which the same commit had just made false. Interpolate this; never retype it.
R9_REMEDY = (
    "R9: cross-file the existing ref_id, never duplicate it -- "
    "`db.py link-source-slug --ref-id <held> --slug <slug> --rationale <why>`"
)

# THE CO-1 WARRANT SENTENCE (D-0178), in one place for the same reason as R9_REMEDY.
# add-source refuses a Co-1 admission without --co1-provenance, and amend-source
# refuses a move TO co1 without it; both interpolate this and add their own remedy, so
# the doctrine cannot drift between the two doors into the tier.
CO1_WARRANT_REQUIRED = (
    "D-0178: the Co-1 warrant must NAME the co-production — which disabled people or "
    "organisation produced this work — because that co-production IS the warrant. If it "
    "genuinely cannot be evidenced from the source, the row is not Co-1; "
)


_AMENDABLE = (
    "co1_provenance", "co1_source_type", "grey_reason", "verification_note",
    "notes", "bpc_note", "scope",
    # source_type, added 2026-09-20, and the case is the one B05 made against a row
    # this repository had just written. It is a CLASSIFICATION -- is this a report, a
    # journal article, a standard? -- which no payload settles: Crossref's `type` says
    # what the publisher deposited, not what this project counts the item as, and the
    # 1979 HUD study is a `report` here whatever an index calls it. GAP-038 gave
    # add-source the flag to WRITE it and left nothing able to CORRECT it, so the first
    # wrong value cost a compensating migration for a typo -- rule 3 spending its weight
    # on the wrong thing, which is the same argument verification_status was added on.
    # The value that provoked this: `journal-article`, copied straight from Crossref,
    # where the checked vocabulary is `journal_article`. add-source's own --help
    # advertised the hyphen; that is fixed in the same commit.
    "source_type",
    # verification_disposition belongs here and not with the bibliographic fields:
    # D-0157 states it as a JUDGEMENT -- "verification is finished or it did not
    # happen" -- which no payload can settle. Added 2026-09-02 to correct rows that
    # insert_source had written OPEN while VERIFIED, before its default was fixed.
    "verification_disposition",
    # jurisdiction, added 2026-09-18. It sits between the two classes and lands
    # here because the hard case is a JUDGEMENT no payload settles: a synthesis
    # searched across three databases with no single jurisdiction is INT, and
    # choosing INT over a country code is an adjudication, not a transcription.
    # The single-country case (a US survey of ADA-regulated transit) is closer to
    # bibliographic, but splitting one column across two writers by which value it
    # happens to take would be worse than either home. The vocabulary is gated in
    # amend_source by dbcore.check_jurisdiction, so this widens WHO may correct it,
    # not WHAT to. (Until 2026-10-01 this said the vocabulary "stays gated by
    # validate_jurisdiction". That was false: validate_jurisdiction globs files and
    # never reads a table, and this writer accepted any string.)
    "jurisdiction",
    # verification_status and doi_resolution_outcome, added 2026-09-18, and the case
    # for them is the case I4 and C04 make against a row this repository just wrote.
    # Both are JUDGEMENTS about what a retrieval ESTABLISHED, which is exactly what no
    # payload can settle: the payload says what came back, the operator says whether
    # that amounts to having verified the source. Batch 16 graded REF-01002 VERIFIED on
    # an authoritative third-party bibliographic record while its verification_method
    # read corroborated-not-retrieved -- I4 caught it, and NOTHING COULD CORRECT IT.
    # Its DOI outcome was NULL for a work that has no DOI at all, which C04 caught and
    # nothing could correct either. A field a session can get wrong at admission and
    # cannot fix afterwards forces a compensating migration for a typo, which is rule 3
    # spending its weight on the wrong thing.
    #
    # THE RISK IS NAMED RATHER THAN WAVED OFF: verification_status gates real checks, so
    # making it amendable lets a session flip UNVERIFIED to VERIFIED to clear one. Two
    # things hold against that and neither is this constant. I4 still refuses VERIFIED
    # whose method did not obtain the artefact, which is the dangerous direction; and
    # amend-source ledgers the replaced value with a mandatory reason into
    # metadata_integrity_detail, so the flip is legible rather than silent. This widens
    # WHO may correct these, not WHAT to -- the vocabularies stay gated where they were.
    "verification_status",
    "doi_resolution_outcome",
    # evidence_type, added 2026-10-01 (I1 of the batch-23 process-gap review). The type
    # is a CLASSIFICATION -- is this Co-1 work, a code, a grey report? -- which no
    # payload settles, and that review found a mis-tiered row (a Co-1/T6 contradiction)
    # with no correction after capture except hand SQL against a table the CLI reaches.
    # The tier moves WITH the type, derived by the ratified ladder in the same
    # statement, exactly as the scope path below moves it; _retype_source refuses any
    # move a live determination rests on. This grows a curated tuple rule 8 names as a
    # violator: GAP-013 item (1), deriving the amendable set from the live columns,
    # remains the fix.
    "evidence_type",
    # processing_blocked_reason, added 2026-11-06 (R2-3). It is a JUDGEMENT about the retrieval --
    # "the text could not be read, and why" -- which no payload settles, and no verb set it after
    # admission, so a source admitted before its obstacle was known (or whose obstacle changed) could
    # not be corrected. The vocabulary is gated by the generic check_declared below; the two values
    # that restate a typed fact are refused by pointer (_refuse_copied_block_reason). Nothing
    # clears it: it is the retrieval record, and v_scan_ledger (migration 124) decides whether a
    # later reading outranks it.
    "processing_blocked_reason",
    # code_currency_status and code_currency_notes, added 2026-11-15 (T-027). Whether the edition cited is the
    # one legally in force is a JUDGEMENT no payload settles (governance/tier-system.md). The status takes the
    # enum that sentence ratifies; its two stamp columns (code_currency_verified_at / _by_session) are never
    # typed: this verb writes them with the status, so the date and the session are the amendment's own.
    "code_currency_status", "code_currency_notes",
    # lang_detected, added 2026-12-15 (premise check F55). The language of a source is read from its bytes, and no verb
    # could correct it after admission: rows admitted before add-source folded it (T-015) hold 'fr' beside 'FR', and
    # some hold none. It is folded to lang_jur_map's own spelling by _check_language, the one home add-source uses.
    "lang_detected",
)


def _refuse_if_resting(conn, ref_id, what, then):
    """Refuse while a LIVE determination rests on source `ref_id`
    (`dbcore.determinations_resting_on`, three junctions). `what` is the change and why it matters;
    `then` is the verb that follows the retirement of the specification."""
    resting = dbcore.determinations_resting_on(conn, ref_id)
    if resting:
        named = ", ".join(f"specification {sid} (via {junction})" for junction, sid in resting)
        raise Refusal(
            f"{ref_id} carries a live determination: {named}. {what} Retire the specification "
            f"first (db.py retire-specification), then {then}, then re-determine. Never move an "
            f"adjudicated figure. Nothing was written.")


def _retype_source(conn, ref_id: str, new_type: str, scope, tier, co1_provenance,
                   co1_source_type=None):
    """The columns an `amend-source --field evidence_type` move writes beside the type,
    and the ledger text recording them; None when the row already says this.

    THE VOCABULARY IS THE LADDER. evidence_sources.evidence_type declares no CHECK
    (`dbcore.check_values(conn, 'evidence_sources', 'evidence_type')` is empty), so its
    one home is the keys of schemas.tier_derivation.VALID_SCOPES_BY_TYPE, which
    add-source already gates on. The scope is required unless the new type admits
    exactly one, and the tier is DERIVED from (type, scope): --tier is optional and
    refused when it disagrees, because a tier is never asserted on its own.

    THE CO-1 FIELDS MOVE WITH THE TYPE. A move to co1 needs the D-0178 warrant AND a
    co1_source_type: schemas/evidence_source.py co1_field_consistency requires both, and
    schemas.directness.grain_for grades a Co-1 source's grain FROM co1_source_type (a
    community-consensus type is population-grain; NULL falls back to individual-grain),
    so a retype that left it NULL would silently downgrade the source it re-tiers. The
    column declares no CHECK, so its vocabulary is schemas.enums.Co1SourceType, the
    mirror's one home. A move off co1 copies every co1_* column into the ledger and sets
    it NULL: those columns
    are only valid on a Co-1 row (schemas/evidence_source.py co1_field_consistency),
    and only co1 rows carry them (`select evidence_type, count(co1_provenance),
    count(co1_source_type) from evidence_sources group by 1`). The set is read from the
    live schema by its co1_ prefix, never listed. Left in place, a Co-1 warrant on a
    non-Co-1 row is a live claim about a tier the row no longer holds.

    NEVER MOVE AN ADJUDICATED FIGURE: `amend_source` refuses the move, with this one's
    result in hand, while a live determination rests on the source.
    """
    from schemas.tier_derivation import VALID_SCOPES_BY_TYPE, derive_tier  # noqa: E402
    valid = VALID_SCOPES_BY_TYPE.get(new_type)
    if valid is None:
        raise Refusal(
            f"{ref_id}: evidence_type {new_type!r} is not on the ratified ladder. Known "
            f"types: {sorted(VALID_SCOPES_BY_TYPE)}. Nothing was written.")
    if scope is None and len(valid) == 1:
        scope = next(iter(valid))                    # forced by the type; not a judgment
    if scope is None:
        raise Refusal(
            f"{ref_id}: --scope is REQUIRED to move evidence_type to {new_type!r}: it is "
            f"the discriminator the tier is derived from, and this type spans more than "
            f"one tier. Choose {sorted(valid)}. Nothing was written.")
    if scope not in valid:
        raise Refusal(
            f"{ref_id}: --scope {scope!r} is not admissible for evidence_type "
            f"{new_type!r}; valid: {sorted(valid)}. Nothing was written.")
    derived = derive_tier(new_type, scope)
    if tier is not None and int(tier) != derived:
        raise Refusal(
            f"{ref_id}: --tier {tier} contradicts the ratified ladder, which derives "
            f"{derived} from ({new_type}, {scope}). The tier is not a free field; drop "
            f"--tier or correct the type or scope. Nothing was written.")
    co1_cols = [c[1] for c in conn.execute("PRAGMA table_info(evidence_sources)")
                if c[1].startswith("co1_")]
    cur = conn.execute(
        "SELECT evidence_type, scope, tier, source_type%s FROM evidence_sources WHERE ref_id=?"
        % "".join(f", {c}" for c in co1_cols), [ref_id]).fetchone()
    _refuse_code_below_regulatory(ref_id, cur["source_type"], new_type, derived)
    old_type = cur["evidence_type"]
    if (old_type or "").strip().lower() == new_type:
        if cur["scope"] == scope and cur["tier"] == derived:
            return None
        raise Refusal(
            f"{ref_id}: evidence_type is already {new_type!r} (scope {cur['scope']!r}, "
            f"tier {cur['tier']}). This path moves a TYPE; a scope move on an unchanged "
            f"type is `amend-source --field scope`, which carries the tier with it. "
            f"Nothing was written.")
    provenance = (co1_provenance or "").strip()
    if new_type == "co1" and not provenance:
        raise Refusal(
            f"{ref_id}: --co1-provenance is REQUIRED to move evidence_type to co1. "
            + CO1_WARRANT_REQUIRED
            + "leave it at its actual tier. Nothing was written.")
    if new_type != "co1" and co1_provenance is not None:
        raise Refusal(
            f"{ref_id}: --co1-provenance is only admissible when the new evidence_type is "
            f"co1; {new_type!r} carries no Co-1 warrant. Nothing was written.")
    source_type = (co1_source_type or "").strip()
    if new_type != "co1" and co1_source_type is not None:
        raise Refusal(
            f"{ref_id}: --co1-source-type is only admissible when the new evidence_type "
            f"is co1; {new_type!r} carries no Co-1 source type. Nothing was written.")
    if new_type == "co1":
        from schemas.enums import Co1SourceType  # noqa: E402
        members = sorted(m.value for m in Co1SourceType)
        if not source_type:
            raise Refusal(
                f"{ref_id}: --co1-source-type is REQUIRED to move evidence_type to co1. "
                f"A Co-1 row needs it (co1_field_consistency), and grain_for grades the "
                f"source's grain from it: left NULL, a community-consensus source reads as "
                f"one person's account. Choose from schemas.enums.Co1SourceType: "
                f"{members}. Nothing was written.")
        if source_type not in members:
            raise Refusal(
                f"{ref_id}: --co1-source-type {source_type!r} is not a member of "
                f"schemas.enums.Co1SourceType: {members}. Nothing was written.")
        _refuse_co1_uncredited(conn, ref_id)
    sets = {"scope": scope, "tier": derived}
    moved_scope = (f"scope {cur['scope']!r} unchanged" if cur["scope"] == scope
                   else f"scope {cur['scope']!r} -> {scope!r}")
    text = (f". {moved_scope}; tier {cur['tier']} -> {derived}, derived from "
            f"(evidence_type, scope) by the ratified ladder in the same statement as the "
            f"type.")
    if new_type == "co1":
        sets["co1_provenance"] = provenance
        sets["co1_source_type"] = source_type
        text += (f" co1_provenance written as the D-0178 warrant; replaced text was: "
                 f"{cur['co1_provenance']!r}. co1_source_type written as "
                 f"{source_type!r}; replaced value was {cur['co1_source_type']!r}.")
    leaving = (old_type or "").strip().lower() == "co1"
    moved = {c: cur[c] for c in co1_cols if leaving and cur[c] is not None}
    if moved:
        sets.update({c: None for c in moved})
        text += (" Leaving co1, so the Co-1-only fields are set NULL and their text is "
                 "kept here: " + "; ".join(f"{c} was {v!r}" for c, v in moved.items())
                 + ".")
    out = {"type_was": old_type, "type_now": new_type, "scope_was": cur["scope"],
           "scope_now": scope, "tier_was": cur["tier"], "tier_now": derived,
           "nulled": sorted(moved)}
    return {"sets": sets, "ledger": text, "out": out}


def _refuse_unlogged_verified(ref_id, url, doi, verb):
    """VERIFIED needs a retrieval in the log: a usable manifest line naming the source's ref_id, url or DOI
    (`retrieval_log.manifest_lines_for`, the subject of the corpus-wide author_fidelity check). CLAUDE.md section
    5(c): verification leaves an artefact. Without one the source is UNVERIFIED, and a cell whose shown value it states is refused (OD-99)."""
    if not _retrieval_log().manifest_lines_for(ref_id, url, doi):
        raise Refusal(
            f"{verb}: VERIFIED needs a logged retrieval, and no usable retrieval-log manifest line names "
            f"{ref_id or 'this source'}'s ref_id, url ({url or 'none'}) or DOI ({doi or 'none'}). Retrieve it with "
            f"retrieval_log.fetch (R10: the publisher, then the Wayback `if_` form), or record it UNVERIFIED. "
            f"Nothing was written.")


def _refuse_code_below_regulatory(ref_id, source_type, evidence_type, tier, scope=None):
    """A statute or building code sits in the regulatory stratum (tier REGULATORY_FROM_TIER and below), walled off from
    full-strength anchoring (governance/tier-system.md sections 5, 8). Refuse a row whose source_type is `code` while its
    evidence_type derives a tier above that stratum: one call would show a statute at a research tier's marker.
    Only source_type 'code' is walled; a `standard` or `guideline` row is not (premise check F13).

    With no `tier` the tier is derived here from (evidence_type, scope), so no caller skips the check by leaving it out;
    where no single tier derives (no scope on a type that spans tiers), the check holds unless every tier the type can
    take is in the stratum."""
    if (source_type or "").strip() != "code":
        return
    from schemas.tier_derivation import TIER_MAP  # noqa: E402
    et = (evidence_type or "").strip().lower()
    tiers = ({int(tier)} if tier is not None
             else {TIER_MAP[(et, scope)]} if (et, scope) in TIER_MAP
             else {n for (t, _s), n in TIER_MAP.items() if t == et})
    if tiers and min(tiers) >= dbcore.REGULATORY_FROM_TIER:
        return
    tier = min(tiers) if tiers else "none (no ratified tier derives from it)"
    allowed = sorted(f"{t} ({s})" for (t, s), n in TIER_MAP.items() if n >= dbcore.REGULATORY_FROM_TIER)
    raise Refusal(
        f"{ref_id or 'this source'}: its source_type is 'code' (a statute or building code), and evidence_type "
        f"{evidence_type!r} derives tier {tier}. A code belongs to the regulatory stratum (tier "
        f"{dbcore.REGULATORY_FROM_TIER} and below; governance/tier-system.md sections 5 and 8), so it is never shown "
        f"at a research tier. File it under one of the regulatory types: {', '.join(allowed)}. If the document is not "
        f"a code, correct source_type first (amend-source --field source_type). Nothing was written.")


def _bytes_check(conn, ref_id):
    """(people, missing, credited, unread) for one source as `conn` holds it, against the bytes logged for it in any
    session (`retrieval_log.bytes_check`). `people` is every author and contributor row."""
    row = conn.execute("SELECT * FROM evidence_sources WHERE ref_id=?", [ref_id]).fetchone()
    people = conn.execute("SELECT position, is_corporate, last_name, corporate_name, corporate_name_en, role "
                          "FROM evidence_source_authors "
                          "WHERE ref_id=? ORDER BY role, position", [ref_id]).fetchall()
    return (people, *_retrieval_log().bytes_check(row, people))


def _verified_against_bytes(conn, ref_id, verb):
    """A VERIFIED source's record held against the bytes logged for it (CLAUDE.md, the first of the three things; section
    5(c)). A stored person's surname absent from the bytes is REFUSED. A title absent is a WARNING naming the words the
    bytes lack, never a refusal: a code's composite citation title ('National Construction Code 2022, Volume One, ...')
    is correct and still not one unbroken phrase on its page. Bytes that cannot be read are SAID, never passed in
    silence. Returns the lines to print; add-source and amend-source --field verification_status are the callers."""
    _people, missing, _credited, unread = _bytes_check(conn, ref_id)
    if missing is None:
        return [f"NOT CHECKED: {ref_id} is VERIFIED, and no readable text is logged for it"
                + (f" ({'; '.join(unread)})" if unread else "") + ", so its authors and title were not held against its "
                "bytes. Log a text extraction (retrieval_log.fetch) and run retrieval_log.py --verify-authors --all-sessions."]
    persons = [m for m in missing if not m.startswith("title ")]
    if persons:
        raise Refusal(
            f"{verb}: {ref_id}: VERIFIED, and its record is not in the bytes logged for it: {'; '.join(persons)}. A "
            f"bibliographic field is written from the retrieved bytes, never from memory (CLAUDE.md, the first of the "
            f"three things; section 5(c)). Use the names the bytes carry, or log the retrieval that carries them. "
            f"Nothing was written.")
    return [f"WARNING: {ref_id}: the stored {m} does not occur unbroken in the bytes logged for it. Check it against "
            f"the source; a composite citation title of a code can be right and still read so." for m in missing]


def _refuse_co1_uncredited(conn, ref_id):
    """Co-1 stands only while one author or contributor row names a person or organisation found in the source's
    logged bytes (delegated resolution 2026-12-14, OD-146 remainder: "Co-researchers as per academia" read with OD-51,
    "yes, on retrieved proof of authorship", and D-0178)."""
    people, _missing, credited, unread = _bytes_check(conn, ref_id)
    if not credited:
        named = "; ".join(f"{a['role']} {a['corporate_name'] or a['last_name']!r}" for a in people) or "none"
        raise Refusal(
            f"{ref_id}: Co-1 needs a credited co-producer on retrieved proof, and none of its author or contributor "
            f"rows ({named}) occurs in the text logged for it"
            + (f" (not read: {'; '.join(unread)})" if unread else "") + ". An organisation is sought by its full "
            f"corporate_name, by that name without a parenthetical gloss (the text before '（' or ' ('), and by its "
            f"corporate_name_en; a person by surname. Co-1's warrant is co-production, and its "
            f"co-researchers are credited as academia credits them, on the bytes (delegated resolution 2026-12-14, "
            f"OD-146 remainder; OD-51; D-0178). Log the retrieval that names them (retrieval_log.fetch, with a text "
            f"extraction for a PDF), credit a co-researcher the source names as a contributor with "
            f"`db.py correct-source --contributor`, or file the source at the tier its bytes support. Nothing was written.")


def amend_source(ref_id: str, field: str, replacement: str, reason: str,
                 session: str, dry_run: bool = False, tier=None, scope=None,
                 co1_provenance=None, co1_source_type=None):
    """Replace a JUDGEMENT field on an evidence row, recording what was replaced.

    Replaces rather than appends, and that is the opposite of what resolve-candidate
    and amend-search do, on purpose. Those fields hold a HYPOTHESIS, and R15 wants the
    guess left legible beside the correction. These fields hold a WARRANT -- the
    sentence a downstream reader takes as the reason a source stands where it does. A
    false citation inside co1_provenance is not a historical record of what someone
    believed; it is a live claim about why a Co-1 source counts as Co-1, and leaving
    it in place with a correction underneath means the next reader can still quote it.

    So the wrong text goes, and it goes into metadata_integrity_detail with the date
    and the reason, where it is preserved without being quotable as the warrant.

    Written 2026-09-02 for REF-00978, whose co1_provenance ended "Provenance verified
    from the retrieved report itself (p.2, p.28), not from a description of it." p.2 of
    that PDF is blank, p.28 is survey question 40, and the charity number the sentence
    carried appears nowhere in the 29 pages -- it came from a web description, which is
    the one thing the sentence denies. A verification assertion that is itself the
    thing that failed is the CLAUDE.md 2(c) shape, and it was in the field carrying a
    CRPD Art 4.3 warrant.
    """
    replacement, reason = (replacement or "").strip(), (reason or "").strip()
    if field in _CORRECTABLE or field == "authors":
        raise Refusal(
            f"{ref_id}: {field!r} is a bibliographic field. It is not amendable by hand "
            f"-- use `db.py correct-source`, which takes it from the logged payload.")
    if field not in _AMENDABLE:
        raise Refusal(
            f"{ref_id}: {field!r} is not an amendable judgement field. "
            f"Amendable: {', '.join(_AMENDABLE)}. Give one of them as --field; a "
            f"bibliographic field is corrected with `db.py correct-source`.")
    if not replacement:
        raise Refusal(f"{ref_id}: refusing to blank {field!r}. Give the corrected text.")
    if not reason:
        raise Refusal(
            f"{ref_id}: --reason is required. An unexplained overwrite of a warrant is "
            f"indistinguishable from the error it replaces.")
    if field == "evidence_type":
        # Stored lower-case, as add-source stores it: assess_cell.classify() compares
        # against lower-case literals, so 'CO1' would stop anchoring anything.
        replacement = replacement.lower()
    elif scope is not None or co1_provenance is not None or co1_source_type is not None:
        raise Refusal(
            f"{ref_id}: --scope, --co1-provenance and --co1-source-type are only "
            f"admissible beside --field evidence_type, where they travel with the type. A "
            f"scope on its own is `--field scope`; a Co-1 row's warrant or source type on "
            f"its own is `--field co1_provenance` / `--field co1_source_type`. Nothing was "
            f"written.")
    if field == "jurisdiction":
        # No CHECK on the column, so check_declared below is a no-op for it; the declared
        # vocabulary is the enum (I7).
        dbcore.check_jurisdiction(replacement,
                                  f"{ref_id}: amend-source --field jurisdiction")
    # ── THE TWO VERIFICATION FIELDS CARRY insert_source's REFUSALS WITH THEM ──
    #
    # Added 2026-09-18, hours after those fields were made amendable, because making
    # them amendable opened a hole this writer had no idea it was opening: it applies
    # NO vocabulary gate and NO invariant, so `--field verification_status` accepted
    # any string at all, and accepted VERIFIED on a row whose verification_method is
    # NULL -- the exact row `insert_source` refuses with "a standing without its
    # method is not a standing" (D-0157).
    #
    # AND THE COMMENT DEFENDING THE WIDENING WAS WRONG ABOUT WHY THAT WAS SAFE. It
    # said "I4 still refuses VERIFIED whose method did not obtain the artefact". I4's
    # subject is `verification_status='VERIFIED' AND verification_method IS NOT NULL`,
    # so a NULL-method row is not examined by I4 AT ALL -- it is invisible to I1, I2
    # and I4 alike, and test_db_integrity reports 74/74 over it. A guard that does not
    # see the row it is cited as guarding is not a guard.
    #
    # A typo was equally unstopped: at the time `verification_status` had no CHECK in
    # the schema and no enum-guard entry (migration 091 has since given it one, and
    # ENUM_GUARDS was deleted 2026-09-21), so 'verrified' stored cleanly -- and removed
    # the row from every I-check's subject set, since all of them filter on the
    # literal 'VERIFIED'. add-source gated the same column with argparse choices; this
    # writer gated nothing. The vocabularies did NOT "stay gated where they were".
    # The doi_resolution_outcome special case was DELETED 2026-09-21 with ENUM_GUARDS.
    # It existed because the column had no CHECK, so the generic path could not gate it and
    # `check_vocab` would have fallen back to the live values and refused REVERTED -- legal,
    # with no row yet carrying it. Migration 091 gave the column a real CHECK, so
    # `dbcore.check_declared` below now refuses a bad value from the schema itself and
    # accepts REVERTED. Verified before deleting: check_declared refuses 'BOGUS' and admits
    # 'REVERTED'. One home, and it is the schema's.
    if tier is not None and field not in ("scope", "evidence_type"):
        raise Refusal(
            f"{ref_id}: --tier is only admissible beside --field scope or --field "
            f"evidence_type. The tier is "
            f"DERIVED from (evidence_type, scope) by the ratified ladder; it is never "
            f"set on its own, because a tier with no derivation input is exactly the "
            f"state B5(b) found on all nine sources and could not check.")
    new_tier = old_tier = retype = None
    with connect(dry_run) as conn:
        row = conn.execute(f"SELECT ref_id, {field}, verification_method, "
                           f"verification_disposition, verification_closure_reason, "
                           f"verification_attempt_count, "
                           f"metadata_integrity_detail, metadata_integrity_status "
                           f"FROM evidence_sources WHERE ref_id=?", [ref_id]).fetchone()
        if row is None:
            raise Refusal(f"{ref_id}: no such evidence source.")
        # EVERY AMENDABLE FIELD WHOSE COLUMN DECLARES A CHECK IS GATED BY IT, derived
        # rather than listed (rule 8). Added 2026-09-20, and the case against the older
        # shape is that it was field-by-field: `verification_status` got the gate below
        # because someone thought of it, and every other _AMENDABLE field got nothing.
        # That went wrong within hours in this same batch. `source_type` was added to
        # _AMENDABLE precisely to repair a vocabulary typo ('journal-article' for
        # 'journal_article') -- and the verb added to fix the typo would have accepted
        # the identical typo, leaving a blocking check as the only catch, after the
        # fact, which is the shape of the defect it was added for.
        #
        # check_declared is a no-op for a column with no CHECK, so this neither
        # constrains the free-text warrants (co1_provenance, notes, verification_note)
        # nor duplicates the specific gate below; a migration that gives any amendable
        # column a vocabulary arms this in the same commit, with nothing to update here.
        dbcore.fk_declared(conn, "evidence_sources", field, replacement,
                           f"amend-source --field {field}")
        dbcore.check_declared(conn, "evidence_sources", field, replacement,
                              f"amend-source --field {field}")
        if field == "processing_blocked_reason":
            _refuse_copied_block_reason(conn, replacement,
                                        f"{ref_id}: amend-source --field {field}")
        if field == "lang_detected":
            replacement = _check_language(conn, replacement, "source", "amend-source --replacement")
            _held = (conn.execute("SELECT lang_detected FROM evidence_sources WHERE ref_id=?", [ref_id]).fetchone()[0]
                     or "").strip()
            if _held and _held.casefold() != replacement.casefold():
                # A typed language would switch off the translation rule (F10) and "never English into claimed_value"
                # (F11) for any source (PR-1 adversarial finding 1). Only the spelling of a recorded language, or a
                # language where none is recorded, is amended by hand.
                raise Refusal(
                    f"{ref_id}: lang_detected is recorded as {_held!r}, and amend-source changes only its spelling "
                    f"(a letter case) or fills it where none is recorded. A source's language is read from its bytes: "
                    f"use correct-source from the payload. correct-source does not yet carry lang_detected, so until a "
                    f"tooling PR adds it, file the error with `db.py add-gap`. Nothing was written.")
        if field == "source_type":
            _t = conn.execute("SELECT evidence_type, tier, scope FROM evidence_sources WHERE ref_id=?", [ref_id]).fetchone()
            _refuse_code_below_regulatory(ref_id, replacement, _t["evidence_type"], _t["tier"], _t["scope"])
        if field == "co1_source_type":
            # The column declares no CHECK, so the enum is its vocabulary (RULINGS R11) and the
            # generic path above gates nothing. add-source and the evidence_type move gate it.
            from schemas.enums import Co1SourceType  # noqa: E402
            if replacement not in {m.value for m in Co1SourceType}:
                raise Refusal(
                    f"{ref_id}: --replacement {replacement!r} is not a member of "
                    f"schemas.enums.Co1SourceType: {sorted(m.value for m in Co1SourceType)}. "
                    f"Nothing was written.")
        if field == "code_currency_status":
            _cv = dbcore.code_currency_vocabulary()
            if not _cv:
                raise Refusal(f"{ref_id}: the code_currency_status enum could not be read from "
                               f"governance/tier-system.md, so no value can be checked. Nothing was written.")
            if replacement not in _cv:
                raise Refusal(f"{ref_id}: code_currency_status {replacement!r} is not in the enum "
                              f"governance/tier-system.md ratifies: {_cv}. Pass one of them. Nothing was written.")
        if field in ("code_currency_status", "code_currency_notes"):
            # Currency is a T4-T6 fact (governance/tier-system.md section 4: the cited edition must be the one in force) and
            # a tombstone is never read again.
            _cur = conn.execute("SELECT tier, superseded_by_ref_id FROM evidence_sources WHERE ref_id=?", (ref_id,)).fetchone()
            if _cur["superseded_by_ref_id"]:
                raise Refusal(f"{ref_id}: is superseded by {_cur['superseded_by_ref_id']}; a tombstone carries no currency. "
                              f"State it on the replacement. Nothing was written.")
            if _cur["tier"] is None or int(_cur["tier"]) < dbcore.REGULATORY_FROM_TIER:
                raise Refusal(f"{ref_id}: is tier {_cur['tier']}; code currency is stated for T4-T6 sources (a code, a standard, "
                              f"a regulation: is the cited edition the one in force). Nothing was written.")
        if field == "verification_status":
            # The live vocabulary, read from the column rather than retyped beside it
            # (rule 8). This column carries no CHECK, so check_vocab falls back to the
            # live values -- which for THIS column are exactly {VERIFIED, UNVERIFIED},
            # so the fallback is the whole vocabulary and not a sample of it. That is
            # why it is safe here and not for doi_resolution_outcome above. Without any
            # gate, 'verrified' stored cleanly and silently dropped the row out of every
            # I-check, all of which filter on the literal 'VERIFIED'.
            dbcore.check_vocab(conn, "evidence_sources", "verification_status",
                               replacement, "--field verification_status")
        if field == "verification_status" and replacement == "VERIFIED" \
                and not row["verification_method"]:
            # D-0157, carried over from insert_source so amending cannot be the way
            # round it. It lives HERE, on the row this function already read, rather
            # than in the argv block above: the first cut opened a second connection
            # with `connect(True)` -- which is positional `dry_run=True`, NOT
            # `readonly=True` -- so it asked for the canonical blob READ-WRITE and
            # dbcore's rule-3 guard refused it. The invariant was unreachable on the
            # one database it most needed to hold for, and the operator got a
            # migrations-only lecture instead of the real reason.
            raise Refusal(
                f"{ref_id}: VERIFIED requires verification_method (D-0157: a standing "
                f"without its method is not a standing). `add-source` refuses this row; "
                f"amending must not be the way around it. Set the method first, then "
                f"the standing.")
        bytes_notes = []
        if field == "verification_status" and replacement == "VERIFIED":
            _src = conn.execute("SELECT url, doi FROM evidence_sources WHERE ref_id=?", (ref_id,)).fetchone()
            _refuse_unlogged_verified(ref_id, _src["url"], _src["doi"], "amend-source")
            # The same bytes check add-source runs, so amending is not the way round it (PR-1 adversarial finding 3).
            bytes_notes = _verified_against_bytes(conn, ref_id, "amend-source")
        if field == "verification_status" and replacement != "VERIFIED" \
                and (row["verification_disposition"] or "") == "CLOSED":
            # THE OTHER DIRECTION, UNGUARDED UNTIL 2026-09-18. The D-0157 refusal above
            # covers UNVERIFIED -> VERIFIED, which the comment on _AMENDABLE calls "the
            # dangerous direction" -- but a DEMOTION off a CLOSED row leaves
            # verification_disposition='CLOSED' standing over a non-VERIFIED status,
            # which I3 ("closure is earned and reasoned") and I3b ("closure rests on at
            # least two recorded attempts") both reject. Reproduced on a scratch copy:
            # amending REF-01004 to UNVERIFIED turned 74/74 into 72/74. The disposition
            # is a separate, amendable field; this refuses rather than silently
            # rewriting it, because which closure reason applies is the operator's to
            # state and not this writer's to invent.
            _why = (row["verification_closure_reason"] or "").strip()
            _n = row["verification_attempt_count"] or 0
            if not _why or _n < 2:
                raise Refusal(
                    f"{ref_id}: demoting verification_status to {replacement!r} would "
                    f"leave verification_disposition='CLOSED' over a non-VERIFIED row "
                    f"with "
                    f"{'no closure reason' if not _why else f'{_n} recorded attempt(s)'}"
                    f", which test_db_integrity I3/I3b reject. Amend "
                    f"verification_disposition, verification_closure_reason and "
                    f"verification_attempt_count to say WHY the closure stands, then "
                    f"demote the standing.")
        was = row[field]
        if field == "evidence_type":
            # The type's own no-op test lives in _retype_source: an unchanged type with a
            # different scope is a refusal there, not a silent no-op here.
            retype = _retype_source(conn, ref_id, replacement, scope, tier, co1_provenance,
                                    co1_source_type)
            if retype is None:
                return {"ref_id": ref_id, "field": field, "changed": False}
        elif (was or "").strip() == replacement:
            return {"ref_id": ref_id, "field": field, "changed": False}
        if field == "scope":
            # BYPASS CLOSED 2026-09-10. `scope` is amendable, and amending it changes
            # the ratified tier — this path performed no derivation, so it could write a
            # contradiction. Proven on a scratch copy: REF-00784 amended to
            # (clinical, lower_control) while tier stayed 1, and clinical+lower_control
            # derives 3. The row then satisfied every gate and asserted a tier the
            # ladder does not produce.
            from schemas.tier_derivation import (  # noqa: E402
                VALID_SCOPES_BY_TYPE, derive_tier)
            cur = conn.execute("SELECT evidence_type, tier FROM evidence_sources "
                               "WHERE ref_id=?", [ref_id]).fetchone()
            _et = (cur["evidence_type"] or "").lower()
            if not _et:
                raise Refusal(
                    f"{ref_id} has no evidence_type, so no scope is derivable for it. "
                    f"Set the type first; a scope without a type states nothing.")
            _valid = VALID_SCOPES_BY_TYPE.get(_et, frozenset())
            if replacement not in _valid:
                raise Refusal(
                    f"{ref_id}: scope {replacement!r} is not admissible for "
                    f"evidence_type {_et!r}; valid: {sorted(_valid)}")
            _derived = derive_tier(_et, replacement)
            # A scope move moves the tier, so a statute cannot reach a research tier this way either (F13).
            _refuse_code_below_regulatory(
                ref_id, conn.execute("SELECT source_type FROM evidence_sources WHERE ref_id=?", [ref_id]).fetchone()[0],
                _et, _derived)
            if tier is not None and int(tier) != _derived:
                raise Refusal(
                    f"{ref_id}: --tier {tier} contradicts the ladder, which derives "
                    f"{_derived} from ({_et}, {replacement}). The tier is not a free "
                    f"field; drop --tier or correct the scope.")
            if cur["tier"] != _derived:
                # Amending the scope is amending the tier: the two move together, in one
                # statement with the reason. There is no path here that writes a row the
                # ladder cannot produce.
                new_tier, old_tier = _derived, cur["tier"]
        if field in dbcore.ENGINE_SOURCE_COLUMNS:
            # The determination engine reads this column, and a determination's stored answer
            # (its marker, state, value) is a cache over what it read: changing it under a live
            # one leaves the answer standing on evidence it no longer reads that way.
            _refuse_if_resting(
                conn, ref_id,
                f"Amending its {field} changes what the engine reads of it, so that answer "
                f"would stand stale without being re-decided.", "amend")
        stamp = audit(session)
        # THE LEDGER IS THE RECORD, and it is prose on purpose. Migration 094 added an
        # `amendments` table here and 095 dropped it: nothing read it, seven other amending
        # paths never wrote it, and this writer put `reason` into BOTH the table and the
        # ledger below -- so the warrant had two homes and the unread one was the
        # structured copy. 095's header records what a reader would have to be for the
        # register to be worth re-creating. Until then the warrant lives here, in the
        # column `metadata_integrity_audit.py` actually reads.
        ledger = (row["metadata_integrity_detail"] or "").rstrip()
        # A currency statement is not a metadata correction (the status below stays as it was), so the ledger says RECORDED.
        _verb = "RECORDED" if field in ("code_currency_status", "code_currency_notes") else "CORRECTED"
        segment = (f"{stamp['created_at'][:10]} {field} {_verb} ({reason}). "
                   f"Replaced text was: {was!r}")
        if retype is not None:
            # ONE segment: the type, its scope and tier, and any Co-1 text it carries out
            # of the columns, so the move cannot be read in halves.
            segment += retype["ledger"]
            retype["out"]["ledger_segment"] = segment
        ledger += " || " + segment
        if new_tier is not None:
            ledger += (f" || {stamp['created_at'][:10]} tier CORRECTED {old_tier} -> "
                       f"{new_tier}, derived from (evidence_type, scope) by the "
                       f"ratified ladder in the same statement as the scope.")
        _sets, _vals = [f"{field}=?"], [replacement]
        if new_tier is not None:
            _sets.append("tier=?"); _vals.append(new_tier)
        for col, value in (retype or {}).get("sets", {}).items():
            _sets.append(f"{col}=?"); _vals.append(value)
        if field == "code_currency_status":
            _sets += ["code_currency_verified_at=?", "code_currency_verified_by_session=?"]
            _vals += [stamp["created_at"], stamp["created_by_session"]]
        conn.execute(
            f"UPDATE evidence_sources SET {', '.join(_sets)}, "
            f"metadata_integrity_status=?, metadata_integrity_detail=?, "
            f"updated_at=?, updated_by_session=? WHERE ref_id=?",
            _vals + [("CORRECTED" if field not in ("code_currency_status", "code_currency_notes")
                      else row["metadata_integrity_status"]),     # a currency statement is not a metadata correction
                     ledger.lstrip(" |"),
                     stamp["created_at"], stamp["created_by_session"], ref_id])
        out = {"ref_id": ref_id, "field": field, "changed": True,
               "was_chars": len(was or ""), "now_chars": len(replacement)}
        if bytes_notes:
            out["bytes_check"] = bytes_notes
        if new_tier is not None:
            out["tier_was"], out["tier_now"] = old_tier, new_tier
        if retype is not None:
            out.update(retype["out"])
        return out


def retire_specification(specification_id: int, session: str, reason: str = None,
                         superseded_by: int = None, dry_run: bool = False):
    """Retire a determination IN PLACE so its cell can be determined again.

    Owner ruling 2026-09-16, "retire in place, never hard-delete". Until then a
    determined cell could never be re-determined by any route: `idx_spec_row_identity`
    was UNIQUE over the whole table and `specifications.state` had no lifecycle value,
    so the only ways out were deleting the row or inventing a supersede design — the
    first destroys the record of what was concluded, and the second was an owner
    decision no component was entitled to make. Migration 083 made that index PARTIAL
    over live rows; this is the writer that moves a row out of the live set.

    THE ROW DOES NOT LEAVE. It keeps its state, its tier_basis, its derivation_sha and
    its governing_refs, and it stays linked to the extractions it was computed from.
    What changes is that it is no longer the cell's answer. That is the difference
    between a history the project can audit and a hole where a determination used to be.

    LINKING IS A SECOND CALL BY DESIGN, and since T-011 the engine makes it. The replacement does not
    exist at the moment of retirement — the engine refuses to run while a live row stands, so the real
    order is retire, re-determine, link; the engine's second step writes the link itself (the most
    recently retired row of the cell, if it has no pointer). Passing --superseded-by on a later call
    fills the pointer on an already-retired row the engine did not link; that is the one amendment this
    writer allows, and only while the pointer is still empty.
    """
    with connect(dry_run) as conn:
        row = conn.execute(
            "SELECT specification_id, parameter_id, state, retired_at, "
            "superseded_by_specification_id FROM specifications WHERE specification_id=?",
            [specification_id]).fetchone()
        if row is None:
            raise Refusal(f"specification {specification_id}: no such determination.")

        if row["retired_at"]:
            # Link-only follow-up on an already-retired row.
            if superseded_by is None:
                raise Refusal(
                    f"specification {specification_id} was already retired at "
                    f"{row['retired_at']}. Retiring it twice records nothing new. If you "
                    f"meant to record what replaced it, pass --superseded-by.")
            if row["superseded_by_specification_id"]:
                raise Refusal(
                    f"specification {specification_id} already points at "
                    f"{row['superseded_by_specification_id']} as its replacement. A "
                    f"determination is superseded once; a second replacement means the "
                    f"FIRST replacement is what needs retiring, not this row.")
            if not dbcore.exists(conn, "specifications", "specification_id", superseded_by):
                raise Refusal(f"--superseded-by {superseded_by}: no such determination.")
            if superseded_by == specification_id:
                raise Refusal("a determination cannot supersede itself.")
            conn.execute(dbcore.SUPERSEDE_SQL,
                         [superseded_by, dbcore.now(), session, specification_id])
            return {"specification_id": specification_id, "superseded_by": superseded_by,
                    "linked": True}

        if not (reason or "").strip():
            raise Refusal(
                f"specification {specification_id}: --reason is required to retire a "
                f"determination. Retiring one without recording why discards the "
                f"judgement it cost, and leaves the next reader unable to tell a "
                f"superseded answer from a mistaken one. (The table's own trigger "
                f"refuses this too, so there is no way round it.)")
        conn.execute(
            "UPDATE specifications SET retired_at=?, retired_by_session=?, "
            "retirement_reason=?, superseded_by_specification_id=COALESCE(?, "
            "superseded_by_specification_id), updated_at=?, updated_by_session=? "
            "WHERE specification_id=?",
            [dbcore.now(), session, reason.strip(), superseded_by, dbcore.now(), session,
             specification_id])
        return {"specification_id": specification_id, "parameter_id": row["parameter_id"],
                "was_state": row["state"], "retired": True,
                "superseded_by": superseded_by,
                "note": "the cell is determinable again; the row stays as history"}


def update_locator(ref_id: str, status: str, session: str, reason: str = None,
                   dry_run: bool = False):
    """Move a lead's status. insert_locator has told callers to "Use update-locator"
    for some time, and there was no such command -- an error message naming a remedy
    that does not exist, which CLAUDE.md 4 treats as an unswept caller.

    The transition this exists for is REFERENCE-ONLY -> PROMOTED, declared in the
    column's own CHECK and, measured 2026-09-02, used by NONE of the 881 rows. When a
    lead is cross-filed onto a real evidence row under R9, the clue store still says
    "reference only, not evidence" about a ref_id that now carries an evidence_sources
    row, a slug link and graded population matches. Only the status moves: the lead's
    identifiers are what make it that lead, and rule 5 keeps the bibliography in
    evidence_sources rather than copying it back down here.
    """
    with connect(dry_run) as conn:
        row = conn.execute("SELECT ref_id, status FROM source_locators WHERE ref_id=?",
                           [ref_id]).fetchone()
        if row is None:
            raise Refusal(f"{ref_id}: not in source_locators. A lead is written with `db.py add-locator`; "
                           f"a source already admitted is in evidence_sources (`db.py amend-source`).")
        dbcore.check_vocab(conn, "source_locators", "status", status, "--status")
        if status == "PROMOTED" and not dbcore.exists(conn, "evidence_sources",
                                                      "ref_id", ref_id):
            raise Refusal(
                f"{ref_id}: PROMOTED means this lead became evidence, and there is no "
                f"evidence_sources row for it. File the source first.")
        # SCREENED-OUT states WHY (migration 082). The column's CHECK enforces this too,
        # so the refusal cannot be bypassed by another writer -- this one exists to fail
        # with a sentence instead of a constraint violation, which is the difference
        # between an operator who knows what to do next and one reading a stack trace.
        if status == "SCREENED-OUT" and not (reason or "").strip():
            raise Refusal(
                f"{ref_id}: SCREENED-OUT requires --reason. Marking a lead off without "
                f"recording why discards the only thing the work produced, and leaves it "
                f"indistinguishable from a lead nobody examined.")
        if reason and status != "SCREENED-OUT":
            raise Refusal(
                f"{ref_id}: --reason is the screening judgement and belongs only to "
                f"SCREENED-OUT; {status!r} does not take one. Use --notes on add-locator "
                f"for anything else.")
        if row["status"] == status:
            return {"ref_id": ref_id, "status": status, "changed": False}
        # WHO WORKED THIS LEAD. update_locator has taken `session` since it was written
        # and stored it nowhere; `batch_capture_report.py` found source_locators
        # unattributable on its first run for exactly that reason (893 rows, no session
        # column, no FK path to one). Both terminal transitions record it: PROMOTED and
        # SCREENED-OUT are equally "this batch worked this lead".
        terminal = status in ("PROMOTED", "SCREENED-OUT")
        conn.execute(
            "UPDATE source_locators SET status=?, screened_reason=?, "
            "created_by_session=COALESCE(?, created_by_session), "
            "created_at=COALESCE(?, created_at) WHERE ref_id=?",
            [status, (reason or "").strip() or None,
             session if terminal else None,
             dbcore.now() if terminal else None, ref_id])
        return {"ref_id": ref_id, "was": row["status"], "now": status, "changed": True,
                "created_by_session": session if terminal else None,
                "screened_reason": (reason or "").strip() or None}


def observe_term(data: dict, session: str, dry_run: bool = False):
    """Record that a source USES a phrase. Makes no claim that it names our concept.

    D-0173, the owner ruling this implements: "Recording that a source uses a phrase is
    a fact about the document, not a claim that the phrase names one of our categories
    -- the same epistemic act as recording its DOI."

    So this writer accepts NO term_id, and there is no flag for one. Adjudication is a
    different stage with its own writer. A single call that could observe and classify
    at once would let the observation be born half-adjudicated, which is precisely the
    presupposition the ruling exists to prevent.

    ONE SIGHTING, NOT ONE PHRASE (migration 102, tooling T1, 2026-10-09). The key was
    (ref_id, surface_form, language), so a phrase a source uses for two quantities --
    the ADA's "clear width" at a door clause and at a route clause -- folded its second
    sighting into the first and the second sense was never judged (critique F3). The key
    is now the phrase AT A PLACE: a repeat of the same sighting still returns the earlier
    row with `created: False`; the same phrase at another locator is a new observation.

    A NEW OBSERVATION MUST BE VERIFIABLE (critique F7). The verbatim check had one call
    site, add-extraction; observations -- the material every term and parameter is minted
    from -- carried a quote nothing compared with the source. Many of the observations held
    when this was written verified only against another source's text, or against none
    (scripts/audit/observation_verbatim_audit.py derives the split). So a NEW observation
    now requires --locator (the sighting's key)
    and --context-quote; the phrase must occur inside its own quote; and the quote must be
    found in a file saved FOR THIS SOURCE (retrieval_log.locate_quote, scoped by ref_id).
    A hit only in another source's bytes is refused, not passed: it proves the words are
    in the corpus, not that this source says them. `--verbatim-exempt <reason>` is the
    recorded route for text no artefact of this source can carry (a page read from an
    image, say), mirroring add-extraction: ledgered on the row's notes, and refused when
    the quote DOES verify for this source. Rows written before migration 102 are not
    re-checked here; scripts/audit/observation_verbatim_audit.py reports them.
    """
    surface = (data.get("surface_form") or "").strip()
    if not surface:
        raise Refusal("--surface-form is required: the phrase AS THE SOURCE WRITES IT.")
    if "term_id" in data:
        raise Refusal(
            "observe-term does not accept a term_id. Observing that a source uses a "
            "phrase is a fact about the document; deciding whether it names one of our "
            "concepts is judgment, and belongs to `db.py adjudicate-term` (D-0173).")
    locator = (data.get("locator") or "").strip() or None
    quote = (data.get("context_quote") or "").strip() or None
    exempt = (data.get("verbatim_exempt") or "").strip() or None
    with connect(dry_run) as conn:
        ref = dbcore.fold_ref(data.get("ref_id"))
        if not dbcore.exists(conn, "evidence_sources", "ref_id", ref):
            raise Refusal(
                f"ref_id {data.get('ref_id')!r} is not an admitted source. A term is "
                f"observed IN a source; observe it after the source is filed.")
        _refuse_tombstone(conn, ref, "observe-term")
        language = _check_language(conn, data.get("language") or "EN", "observation")
        prior = conn.execute(
            "SELECT observation_id FROM observed_terms "
            "WHERE ref_id=? AND surface_form=? AND language=? "
            "AND COALESCE(locator, '') = COALESCE(?, '')",
            (ref, surface, language, locator)).fetchone()
        if prior:
            return {"observation_id": prior[0], "created": False,
                    "reason": "this sighting -- the phrase at this locator in this "
                              "source -- is already recorded"}
        if not locator:
            raise Refusal(
                "observe-term: --locator is required for a new observation. An observation "
                "is one SIGHTING, keyed on the phrase AND its place (migration 102); "
                "without a place a second sense of the same phrase cannot be told from "
                "the first. Give the clause, section or page as the source numbers it.")
        if not quote:
            raise Refusal(
                "observe-term: --context-quote is required for a new observation: the "
                "sentence the phrase sits in, verbatim, so judgment can adjudicate it and "
                "the quote can be checked against the source's saved text (CLAUDE.md "
                "5(c)).")
        if not _retrieval_log().phrase_in_quote(surface, quote):
            raise Refusal(
                f"observe-term: --surface-form {surface!r} does not occur inside its own "
                f"--context-quote. The quote is the sighting's evidence; a phrase that is "
                f"not in it was not seen there. Nothing was written.")
        marker = _require_scoped_verbatim(quote, ref, "--context-quote",
                                          f"observe-term {ref}", exempt)
        notes = (data.get("notes") or "").strip() or None
        if marker:
            notes = f"{notes} {marker}" if notes else marker
        row = {"ref_id": ref, "surface_form": surface, "language": language,
               "locator": locator, "context_quote": quote, "notes": notes}
        row.update(dbcore.stamp_for(conn, "observed_terms", session))
        cols = ",".join(row)
        cur = conn.execute(f"INSERT INTO observed_terms ({cols}) "
                           f"VALUES ({','.join('?'*len(row))})", list(row.values()))
        return {"observation_id": cur.lastrowid, "created": True,
                "verbatim": "exempt" if marker else "scoped"}


def _require_scoped_verbatim(text, ref_id, field, context, exempt_reason=None):
    """Refuse a quote not found in a file saved FOR `ref_id`; or return an exemption marker.

    The scoped sibling of `_require_verbatim`, for observe-term (tooling T1, 2026-10-09).
    `_require_verbatim` accepts an UNSCOPED hit -- words found in some other source's
    artefact -- because add-extraction has always accepted it, and tightening that here
    would change what an extraction may cite. An observation is the material vocabulary
    is minted from, and the plan measured 37 of 88 resting only on unscoped hits, so
    this one asks the stronger question and names the remedy for each answer.
    Returns None when the quote verifies for this source, the ledger marker when an
    exemption is accepted.
    """
    retrieval_log = _retrieval_log()
    kind, where = retrieval_log.locate_quote(text, ref_id=ref_id)
    if exempt_reason:
        if kind == "scoped":
            raise Refusal(
                f"{context}: --verbatim-exempt was given, but {field} DOES occur in a file "
                f"saved for {ref_id} ({where}). Drop the exemption -- it is for text no "
                f"artefact of this source can carry, not for text that verifies.")
        tail = f" (the words occur only UNSCOPED: {where.split(' -- ')[0]})" \
            if kind == "unscoped" else ""
        # The same refusal add-extraction applies: a held decodable body means the quote was
        # typed from memory or read off pages never persisted (R10), not undecodable (R2-6).
        tail += _refuse_exempt_with_body(ref_id, field, context)
        return retrieval_log.exempt_marker(exempt_reason, tail)
    if kind == "scoped":
        return None
    remedy = (f"Register this source's own text under its ref_id and quote from it -- "
              f"python3 scripts/research/full_text.py --ref-id {ref_id} --session <session> "
              f"-- or, if no artefact of this source can carry the text (a page read from "
              f"an image, a document never persisted), pass --verbatim-exempt with the "
              f"reason, which is ledgered on the row. Nothing was written.")
    if kind == "unscoped":
        raise Refusal(
            f"{context}: {field} is not in any file saved for {ref_id}. The only match -- "
            f"{where}. A quote found in another source's bytes proves the words are in the "
            f"corpus, not that {ref_id} says them. {remedy}")
    raise Refusal(
        f"{context}: {field} does not occur in any persisted retrieval artefact ({where}). "
        f"Either the payload was never retrieved and persisted (R10), or the text was "
        f"typed from memory rather than read off the bytes (CLAUDE.md 5(c)). {remedy}")


def adjudicate_term(observation_id: int, outcome: str, rationale: str, session: str,
                    term_id: str = None, dry_run: bool = False):
    """Decide, WITH THE SOURCE IN HAND, whether an observed phrase names our concept.

    The judgment half of D-0173. Divergent adjudications are DELIBERATELY permitted --
    no uniqueness on observation_id -- so an adversarial pass that disagrees lands a
    second row and the divergence reads as a contest. Same mechanic DR-2026-08-19 §7
    fixes for evidence_population_match, which CLAUDE.md §4 lists among the refusals
    that must stay absent.
    """
    rationale = (rationale or "").strip()
    if not rationale:
        raise Refusal(
            "--rationale is required. An adjudication that does not say why cannot be "
            "contested, and being contestable is the point of splitting judgment from "
            "observation.")
    with connect(dry_run) as conn:
        obs = conn.execute("SELECT observation_id, surface_form FROM observed_terms "
                           "WHERE observation_id=?", [observation_id]).fetchone()
        if obs is None:
            raise Refusal(f"observation {observation_id}: no such observed term.")
        dbcore.check_vocab(conn, "term_adjudications", "outcome", outcome, "--outcome")
        if outcome == "NAMES-NEW":
            # NAMES-NEW lands with its term, through add-term, or it names a term that
            # already exists -- which is NAMES-EXISTING by definition. Accepted here until
            # 2026-11-06, it wrote "new" against TERM-091.
            raise Refusal(
                "--outcome NAMES-NEW is written only by `db.py add-term --from-observation "
                f"{observation_id} --canonical-en ...`, which mints the term and this "
                "adjudication together. A phrase naming a term that already exists is "
                "NAMES-EXISTING. Nothing was written.")
        names = outcome in ("NAMES-EXISTING", "NAMES-NEW")
        if names and not term_id:
            raise Refusal(
                f"--outcome {outcome} names a term, so --term-id is required. If the "
                f"phrase is not one of our concepts the outcome is NOT-OURS; if it "
                f"cannot be settled on this source alone it is DEFERRED.")
        if not names and term_id:
            raise Refusal(
                f"--outcome {outcome} declines to name a term, so --term-id must be "
                f"absent. Say NAMES-EXISTING or NAMES-NEW if it does name one.")
        if term_id and not dbcore.exists(conn, "terms", "term_id", term_id):
            raise Refusal(
                f"term_id {term_id!r} is not in `terms`. For a concept new to the "
                f"vocabulary, create the term first, then adjudicate NAMES-NEW to it.")
        row = {"observation_id": observation_id, "outcome": outcome,
               "term_id": term_id, "rationale": rationale}
        row.update(dbcore.stamp_for(conn, "term_adjudications", session))
        prior = conn.execute("SELECT created_by_session FROM term_adjudications "
                             "WHERE observation_id=?", [observation_id]).fetchall()
        if prior:
            print(f"NOTE: observation {observation_id} ({obs['surface_form']!r}) already "
                  f"adjudicated by {[r[0] for r in prior]}. Writing a second row -- "
                  f"the latest one is the standing judgment (T-074): this row now governs what an "
                  f"alias or a rename may rest on.",
                  file=sys.stderr)
        cols = ",".join(row)
        cur = conn.execute(f"INSERT INTO term_adjudications ({cols}) "
                           f"VALUES ({','.join('?'*len(row))})", list(row.values()))
        return {"adjudication_id": cur.lastrowid, "outcome": outcome,
                "contested": bool(prior)}


# A canonical name may not state its own answer. This is the item-layer lesson as a
# refusal: `E-08 Corridor Clear Width (>=1200 mm Minimum)` biased every finding filed
# into it, because the container announced the determination before the evidence did.
# Measured 2026-09-09: no live terms.canonical_en contains any of these.
_VALUE_BEARING = dbcore.VALUE_BEARING          # one definition (T-016): the unit screen reads it too
# Comparator WORDS are screened in NAMES only. A definition or description is ordinary
# English ("rather than reflection"), so it keeps `_VALUE_BEARING` (digits, symbols, min/max)
# and gains nothing; every NAME field uses `_VALUE_BEARING_NAME`.
class _NameScreen:
    """`_VALUE_BEARING_NAME`: the screen a NAME passes (T-009). It reads the NFKC form of the name, so a
    full-width, circled or superscript digit and a full-width comparator are the ASCII ones, and any
    other decimal digit is caught by `\\d` (Unicode's Nd). The comparator signs outside ASCII are DERIVED
    from Unicode's own names (a math symbol named a less-than, a greater-than or an equals sign), once,
    on first use, so no list of signs is typed here. A numeral written as a word (一二〇〇, 千二百) is a
    word, not a digit, and is left to the owner's approval of each name, as the task says."""
    _rx = None

    def search(self, text):
        if _NameScreen._rx is None:
            signs = "".join(re.escape(c) for c in map(chr, range(0x10000))
                            if unicodedata.category(c) == "Sm"
                            and any(w in unicodedata.name(c, "")
                                    for w in ("LESS-THAN", "GREATER-THAN", "EQUALS SIGN")))
            _NameScreen._rx = re.compile(
                _VALUE_BEARING.pattern + r"|\bthan\b|\bat (least|most)\b|\bno (more|less|fewer|greater)\b"
                r"|\bnot exceeding\b|\bexceed(s|ing)?\b|\d|[" + signs + "]", re.I)
        return _NameScreen._rx.search(unicodedata.normalize("NFKC", text or ""))


_VALUE_BEARING_NAME = _NameScreen()


def _name_tokens(name: str) -> frozenset:
    """The content tokens of a name, case-folded, a trailing plural 's' dropped -- the
    one normalisation `_near_terms` compares on. 'Ramp runs' -> {ramp, run}.

    A token is a run of Unicode letters, digits and combining marks (T-009): the ASCII
    pattern this replaced gave 勾配 and 경사로 an EMPTY set, so a name in any other script
    was never compared with anything. No language is named; a script written without spaces
    is one token."""
    toks, cur = [], []
    for ch in unicodedata.normalize("NFKC", name or "").casefold():
        if ch.isalnum() or unicodedata.category(ch).startswith("M"):
            cur.append(ch)
        elif cur:
            toks.append("".join(cur))
            cur = []
    if cur:
        toks.append("".join(cur))
    return frozenset(t[:-1] if len(t) > 3 and t.endswith("s") else t for t in toks)


def _near_terms(conn, name: str, language: str) -> list:
    """Terms whose label or ATTESTED form shares a token set with `name`, a name in `language`, one way or
    the other (subset or superset): 'ramp runs' beside 'ramp run length', 'reverberations' beside
    'reverberation time'. The equivalence search the skill tells an operator to do before minting, done
    by the writer and refused unless each is named --distinct-from. Exact matches are _name_holder's;
    this is the near miss nothing checked (2026-11-06). The one home of the near rule (T-130 calls it).

    T-028. A form compares only when a source attests it (`instrument` or `other_source`), of any
    alias_type (a NARROWER or BROADER string is not a name of the concept, but a new name near one is
    still worth the refusal): a seed (model_seed, owner_supplied, unrecorded) is a search aid, never
    vocabulary (E4). It compares only forms in `language` (the owner's answer to OD-68, 2026-11-17: a
    name is screened only within its own language), and our labels only when `language` is EN (the
    eighth statement of 2026-11-06: English is not matched first, and a non-English name is never
    screened against English). A name with no tokens is compared with nothing; the writer says so."""
    want = _name_tokens(name)
    if not want:
        return []
    out, seen = [], set()
    attested = ",".join("?" * len(dbcore.ATTESTED_FORMS))
    for term_id, held in conn.execute(
            "SELECT term_id, canonical_en FROM terms WHERE upper(?) = 'EN' UNION ALL "
            f"SELECT term_id, alias FROM term_aliases WHERE attestation IN ({attested}) "
            "AND upper(language) = upper(?)", (language or "", *dbcore.ATTESTED_FORMS, language or "")):
        have = _name_tokens(held)
        # Near: the new name's tokens sit inside an existing name's ('ramp runs' in 'ramp run
        # length'), or an existing name of TWO OR MORE tokens sits inside the new one. A
        # one-token term ('ramp') inside every compound that mentions it is not a near match,
        # or no compound could ever be minted (measured on the replay, 2026-11-06).
        near = have and have != want and (want <= have or (have <= want and len(have) >= 2))
        if near and term_id not in seen:
            seen.add(term_id)
            out.append((term_id, held))
    return out


def insert_term(from_observation: int, canonical_en: str, rationale: str, session: str,
                definition: str = None, domain: str = None, scope_note: str = None,
                dry_run: bool = False, distinct_from: list = None, *, attestation: str = None,
                first_form: str = None, form_language: str = None, form_jurisdiction: str = None,
                source_url: str = None, source_page: str = None, source_line: int = None,
                source_clause: str = None, usage_type: str = None, judge: str = None):
    """Mint a term for a concept new to the vocabulary, with its first form. Exactly one route:

      --from-observation N  the observed phrase is the concept's first form; the term and its NAMES-NEW
                            adjudication land together (that adjudication is the warrant: no pick row);
      --first-form "<text>" the base route (the seventh statement of 2026-11-06: a base form carries its
                            own locator): --form-language --form-jurisdiction --source-url (--source-page |
                            --source-clause) [--source-line] --attestation instrument|other_source
                            [--usage-type] --judge; the --rationale is the reason of the one
                            term_label_picks row it writes (T-028; OD-38).

    The missing half of D-0173. `adjudicate-term --outcome NAMES-NEW` refuses unless the
    term already exists -- "create the term first, then adjudicate NAMES-NEW to it" --
    and nothing created one, so NAMES-NEW was an outcome the CLI documented and could
    not reach. A checker whose satisfying writer does not exist is a trap (CLAUDE.md §8).

    Term and warrant land together because they are one judgement: *this phrase names a concept we did
    not hold, and here is the term for it.* Splitting them would permit a term with no provenance, which
    is the contamination the owner objected to on 2026-09-09 -- prior-version containers that exist
    before the work does.

    T-028. `canonical_en` is OUR English descriptive label, never written as a form; the source's phrase
    is the first member row of term_aliases. The label must sit inside the phrase only when the phrase is
    English (the eighth statement allows an English label on a concept first met in another language).
    On the observation route the form is written through add-alias's own reading of an observation
    (_observed_source, _observed_quote), so one value meets one standard; where the quote is not in a
    file saved for the source and is not VERBATIM-EXEMPT, the term is still minted and its form is written
    `unrecorded` with its observation, and the output says that add-alias promotes it once verified.

    Screens: the label against other terms' labels and attested English forms; the form against other
    terms' attested forms in its own language (OD-68); both through _near_terms. A label clash is
    refused; a form clash and a near match are refused unless the other term is named --distinct-from.
    """
    canonical_en = (canonical_en or "").strip()
    rationale = (rationale or "").strip()
    if not canonical_en:
        raise Refusal("--canonical-en is required: a term is its name.")
    if not rationale:
        raise Refusal(
            "--rationale is required. Minting a term is an adjudication, and an "
            "adjudication that does not say why cannot be contested.")
    vb = _VALUE_BEARING_NAME.search(canonical_en)
    if vb:
        raise Refusal(
            f"--canonical-en {canonical_en!r} REFUSED: it carries a number, a comparator "
            f"or a min/max word ({vb.group(0)!r}), so it states a determination in its own name.\n"
            f"That is the defect the item layer was deleted for -- a container that "
            f"announces its answer predisposes every finding filed into it "
            f"(DR-2026-08-19 §1.1: 42 of 93 item names embedded a determination).\n"
            f"Name the PARAMETER, not the value: 'corridor width', not "
            f"'corridor width >=1200 mm'. The value belongs in the determination.")
    base = first_form is not None
    if (from_observation is None) != base:
        raise Refusal("add-term: give exactly one route -- --from-observation N (a phrase an admitted source "
                      "uses) or --first-form '<the form>' with its language, jurisdiction, locator, "
                      "--attestation and --judge (a form read where no observation exists). Nothing was written.")
    base_only = (("--form-language", form_language), ("--form-jurisdiction", form_jurisdiction),
                 ("--source-url", source_url), ("--source-page", source_page), ("--source-line", source_line),
                 ("--source-clause", source_clause), ("--usage-type", usage_type), ("--judge", judge))
    if not base:
        stray = [f for f, v in base_only if v is not None]
        if stray:
            raise Refusal(f"add-term: {', '.join(stray)} with --from-observation: the phrase, language, "
                          f"jurisdiction and warrant are read from the observation and its adjudication; "
                          f"these belong to --first-form. Nothing was written.")
    attestation = attestation or ("other_source" if not base else None)
    if attestation is not None and attestation not in dbcore.ATTESTED_FORMS:
        raise Refusal(f"add-term: --attestation {attestation!r}: a form read in a source is instrument (a "
                      f"code, standard or statute uses it) or other_source. Nothing was written.")
    if base:
        first_form = first_form.strip()
        judge = (judge or "").strip()
        if not first_form:
            raise Refusal("add-term: --first-form is empty. Nothing was written.")
        if not judge:
            raise Refusal("add-term: --first-form needs --judge, who judged that this form names a concept we "
                          "did not hold (OD-38: a label set by judgment names its judge). Nothing was written.")
        source_url, source_page, source_clause = _check_base_locator(
            "add-term", (("--form-language", form_language), ("--form-jurisdiction", form_jurisdiction),
                         ("--source-url", source_url), ("--attestation", attestation)),
            source_url, source_page, source_line, source_clause)
    with connect(dry_run) as conn:
        if usage_type is not None:
            dbcore.check_declared(conn, "term_aliases", "usage_type", usage_type, "add-term --usage-type")
        obs, note, problem = None, None, None
        if base:
            lang, jur = _lang_jur_pair(conn, form_language, form_jurisdiction, "add-term", "--form-language")
            text = first_form
            _refuse_declined_phrase(conn, text, form_language, "a new term", "add-term")
            if lang.upper() == "EN" and canonical_en.casefold() not in text.casefold():
                raise Refusal(
                    f"add-term: --canonical-en {canonical_en!r} is not inside the English first form "
                    f"{text!r}. A label for a concept first met in English is a phrase the source uses, or a "
                    f"contiguous part of it (owner OR-17; ruling 2026-11-06, E1). Nothing was written.")
        else:
            if conn.execute("SELECT 1 FROM observed_terms WHERE observation_id=?",
                            [from_observation]).fetchone() is None:
                raise Refusal(
                    f"observation {from_observation}: no such observed term. A term is minted "
                    f"FROM an observed phrase (db.py observe-term) or from a located form (--first-form), "
                    f"never from nothing -- that is what makes the vocabulary an output of the work rather "
                    f"than a presupposition.")
            obs = _observed_source(conn, from_observation, attestation, "add-term")
            text, jur = obs["surface_form"], obs["jurisdiction"]
            lang = _alias_language(conn, obs["language"] or "EN")
            if (obs["language"] or "EN").upper() == "EN" and canonical_en.casefold() not in text.casefold():
                raise Refusal(
                    f"--canonical-en {canonical_en!r} is not inside the observed phrase "
                    f"{obs['surface_form']!r}. A name is a phrase an admitted source uses, in its "
                    f"own language (owner OR-17: the model may not coin names; ruling 2026-11-06, "
                    f"E1). Use the phrase as written, or a contiguous part of it. A concept first "
                    f"met outside English keeps its phrase as its first form and takes an English "
                    f"descriptive label.")
            note, problem = _observed_quote(obs, "add-term")
        named = set(distinct_from or [])
        screens = (_name_holder(conn, canonical_en, "EN"), _name_holder(conn, text, lang))
        held = screens[0]["clashes"]
        label = [c for c in held if c["kind"] == "label"]
        if label:
            c = label[0]
            raise Refusal(
                f"{canonical_en!r} is already TERM {c['term_id']} ({c['detail']!r}). "
                f"That makes this NAMES-EXISTING, not NAMES-NEW:\n  db.py adjudicate-term --observation-id "
                f"{from_observation if from_observation is not None else '<the observation>'} "
                f"--outcome NAMES-EXISTING --term-id {c['term_id']} --rationale ...")
        forms = [c for c in held + screens[1]["clashes"]
                 if c["kind"] == "form" and c["term_id"] not in named]
        if forms:
            raise Refusal(
                f"add-term: {canonical_en!r} / {text!r} ({lang}) is a form another concept holds, attested: " +
                "; ".join(f"{c['term_id']} (form {c['form_id']}, {c['detail']})" for c in forms[:5]) +
                ". If it names that concept, adjudicate NAMES-EXISTING; if it names a distinct concept "
                "(a conflation of one written form), say so with --distinct-from " +
                " --distinct-from ".join(dict.fromkeys(c["term_id"] for c in forms[:5])) +
                " and the --rationale must say why. Nothing was written.")
        near = []
        for nm, nl in ((canonical_en, "EN"), (text, lang)):
            near += [(t, h) for t, h in _near_terms(conn, nm, nl) if t not in named]
        near = list(dict(near).items())
        if near:
            raise Refusal(
                f"{canonical_en!r} is a near match of " +
                "; ".join(f"{t} {h!r}" for t, h in near[:5]) +
                ". Equivalence before minting: if it names one of these, adjudicate "
                "NAMES-EXISTING (a narrower or broader phrase is an alias: add-alias "
                "--alias-type NARROWER/BROADER); if it is a distinct concept, say so with "
                "--distinct-from " + " --distinct-from ".join(t for t, _ in near[:5]) +
                " and the --rationale must say why. Nothing was written.")
        term_id = _mint_term_id(conn)
        row = {"term_id": term_id, "canonical_en": canonical_en,
               "definition": definition, "domain": domain, "scope_note": scope_note}
        row.update(dbcore.stamp_for(conn, "terms", session))
        conn.execute(f"INSERT INTO terms ({','.join(row)}) "
                     f"VALUES ({','.join('?'*len(row))})", list(row.values()))
        out = {"term_id": term_id, "canonical_en": canonical_en}
        form = {"term_id": term_id, "alias": text, "language": lang, "alias_type": "SYNONYM",
                "jurisdiction": jur, "usage_type": usage_type}
        if base:
            form.update(attestation=attestation, source_url=source_url, source_page=source_page,
                        source_line=source_line, source_clause=source_clause)
        else:
            _prior_adj = conn.execute("SELECT outcome, created_by_session FROM term_adjudications WHERE observation_id=? "
                                      "ORDER BY adjudication_id DESC LIMIT 1", (from_observation,)).fetchone()
            if _prior_adj is not None:
                print(f"NOTE: observation {from_observation} was last adjudicated {_prior_adj[0]} by {_prior_adj[1]}. "
                      f"This NAMES-NEW row is now the standing judgment (T-074) and overrides it.", file=sys.stderr)
            adj = {"observation_id": from_observation, "outcome": "NAMES-NEW",
                   "term_id": term_id, "rationale": rationale}
            adj.update(dbcore.stamp_for(conn, "term_adjudications", session))
            cur = conn.execute(f"INSERT INTO term_adjudications ({','.join(adj)}) "
                               f"VALUES ({','.join('?'*len(adj))})", list(adj.values()))
            out.update(adjudication_id=cur.lastrowid, from_surface_form=obs["surface_form"],
                       from_ref_id=obs["ref_id"])
            form.update(observation_id=from_observation, notes=note,
                        attestation="unrecorded" if problem else attestation)
        form.update(dbcore.stamp_for(conn, "term_aliases", session))
        form_id = conn.execute(f"INSERT INTO term_aliases ({','.join(form)}) "
                               f"VALUES ({','.join('?' * len(form))})", list(form.values())).lastrowid
        out.update(form_id=form_id, form=text, form_language=lang, form_attestation=form["attestation"])
        if problem:
            out["form_unrecorded"] = (f"{problem} The term is minted; its first form is written unrecorded "
                                      f"(a search aid, E4) with observation {from_observation}, and add-alias "
                                      f"--observation-id {from_observation} promotes it once the quote is verified.")
        if base:
            pick = {"term_id": term_id, "former_label": None, "form_id": form_id, "judge": judge,
                    "reason": rationale}
            pick.update(dbcore.stamp_for(conn, "term_label_picks", session))
            out["pick_id"] = conn.execute(f"INSERT INTO term_label_picks ({','.join(pick)}) "
                                          f"VALUES ({','.join('?' * len(pick))})", list(pick.values())).lastrowid
        out["seed_matches"] = _seed_matches(*screens)
        out["dry_run"] = dry_run
        return out


def _mint_term_id(conn) -> str:
    """The next TERM-NNN. Computed, never stored -- a counter table would be a second
    home for a fact the column already states (rule 5). Same discipline as
    dbcore.next_ref_id. One home since 2026-10-09: add-term and mint-term-from-catalogue
    both mint, and two copies of this arithmetic could disagree on the next id."""
    top = conn.execute("SELECT max(CAST(substr(term_id,6) AS INTEGER)) FROM terms "
                       "WHERE term_id LIKE 'TERM-___'").fetchone()[0] or 0
    return f"TERM-{top + 1:03d}"


def _non_member_types(conn):
    """The alias_type values that are related search strings, not names of the concept (design section 5),
    read from their one home: the `alias_type NOT IN (...)` of v_attested_term_forms, the set v_term_names reads
    (migration 146 held it inline; 154 moved it, unchanged), never retyped."""
    sql = conn.execute("SELECT sql FROM sqlite_master WHERE type='view' AND name='v_attested_term_forms'").fetchone()
    m = re.search(r"alias_type\s+NOT\s+IN\s*\(([^)]*)\)", sql[0] if sql else "", re.I)
    if not m:
        raise Refusal("v_attested_term_forms carries no `alias_type NOT IN (...)`: the member rule has no home to read. "
                      "Nothing was written.")
    return tuple(re.findall(r"'([^']*)'", m.group(1)))


def _refuse_declined_phrase(conn, text, language, term_id, verb):
    """The base routes (add-alias --alias, add-term --first-form) are for "a form read where NO observation
    exists". A form an observation already records is judged there, and the latest adjudication governs
    (T-074): where it names no term (NOT-OURS or DEFERRED; an unjudged one is not a rejection), writing the
    form here would carry a phrase the project declined into the vocabulary with a URL as its warrant."""
    for _o in conn.execute("SELECT observation_id FROM observed_terms WHERE lower(trim(surface_form)) = ? "
                           "AND upper(language) = upper(?) ORDER BY observation_id",
                           (text.strip().lower(), language or "")).fetchall():
        _latest = conn.execute("SELECT term_id FROM term_adjudications WHERE observation_id = ? "
                               "ORDER BY adjudication_id DESC LIMIT 1", (_o[0],)).fetchone()
        if _latest is not None and _latest[0] is None:
            raise Refusal(
                f"{_not_named_msg(conn, verb, _o[0], term_id)} The base route is for a form no "
                f"observation covers; observation {_o[0]} records this phrase and its standing judgment "
                f"names no term. Judge it first (db.py adjudicate-term), then alias from the "
                f"observation (--observation-id {_o[0]}). Nothing was written.")


def _seed_matches(*screens):
    """The seed_matches of one or more _name_holder results, for a writer's output: information that
    refuses nothing (E4: a seed is a search aid, never vocabulary). Each {term_id, form_id}, once."""
    return list({m["form_id"]: {"term_id": m["term_id"], "form_id": m["form_id"]}
                 for s in screens for m in s["seed_matches"]}.values())


def _name_holder(conn, name, language, *, exclude_term=None):
    """Every other term that already answers to `name`, a name in `language`, case-folded; none first.

    {"clashes": [...], "seed_matches": [...]}, each a dict {kind, term_id, detail, form_id}:
      kind 'label' -- another term's label (detail its canonical_en), compared only when `language` is
                      EN (the eighth statement of 2026-11-06: our label is not a form, and English is
                      not matched first);
      kind 'form'  -- another term's ATTESTED form (instrument or other_source) in `language`, of any
                      alias_type (detail its alias_type): the same written word in another language is
                      another name (the owner's answer to OD-68, 2026-11-17).
    A seed (model_seed, owner_supplied, unrecorded) never clashes (E4: a search aid, never vocabulary);
    one with the same text in `language` is listed in seed_matches, for information. `exclude_term`
    is a term that may keep a name it already holds (the one being renamed); the comparison is
    `IS NOT`, not `<>`: terms.term_id is a bare TEXT primary key, which SQLite lets be NULL, and
    `NULL <> 'x'` would hide such a row. Case is folded here (str.casefold), not by SQL lower(),
    which folds ASCII only.
    """
    want = (name or "").strip().casefold()
    out = {"clashes": [], "seed_matches": []}
    if (language or "").strip().upper() == "EN":
        for term_id, label in conn.execute("SELECT term_id, canonical_en FROM terms WHERE (? IS NULL OR "
                                           "term_id IS NOT ?) ORDER BY term_id", (exclude_term, exclude_term)):
            if (label or "").strip().casefold() == want:
                out["clashes"].append({"kind": "label", "term_id": term_id, "detail": label, "form_id": None})
    for form_id, term_id, alias, alias_type, attestation in conn.execute(
            "SELECT form_id, term_id, alias, alias_type, attestation FROM term_aliases "
            "WHERE upper(language) = upper(?) AND (? IS NULL OR term_id IS NOT ?) ORDER BY form_id",
            (language or "", exclude_term, exclude_term)):
        if (alias or "").strip().casefold() == want:
            hit = {"kind": "form", "term_id": term_id, "detail": alias_type, "form_id": form_id}
            out["clashes" if attestation in dbcore.ATTESTED_FORMS else "seed_matches"].append(hit)
    return out


def insert_parameter(term_id: str, session: str, notes: str = None,
                     quantity_kind: str = None, quantity_kind_source_url: str = None,
                     quantity_kind_source_page: str = None, quantity_kind_source_line: int = None,
                     quantity_kind_source_clause: str = None, quantity_kind_ref_id: str = None,
                     quantity_kind_quote: str = None, dry_run: bool = False):
    """Promote an adjudicated term into `base_parameters` — THE SUBJECT of a determination.

    Migration 071 put the parameter at base and re-keyed `specifications` onto it
    (owner 2026-08-26: "the judgment object is the canonical parameter"). The table
    shipped writable — `dbcore.WRITABLE_TABLES` names it — with nothing that could write
    a row, so no parameter_id could be minted and `specifications` stayed unwritable in
    practice. A capturable table with no writer is the mirror of the trap `insert_term`
    was built to close: there, a checker whose satisfying writer did not exist.

    WHAT IT REFUSES, and why each refusal is the point:

    * A term that does not exist. The FK would say `FOREIGN KEY constraint failed`,
      which names neither the term nor the fix.
    * A term filed under a domain in `dbcore.NON_QUANTITY_DOMAINS` (T-010: functional axes, populations,
      medical conditions, methods, bodies of law, economics). Checked BEFORE the declination test, read through
      `dbcore.domain_key` because the column is free text. The refusal names the way out for each case: a
      standing declination is already the disposal, a revoked one cannot be repeated (so the domain is
      corrected), a lens or a method is declined, and a quantity filed under the wrong domain is moved with
      `amend-term --field domain`. A term whose declination was revoked and whose domain is refused therefore
      needs the domain corrected before it can be promoted.
    * A DECLINED term (`parameter_declinations`, migration 101). Someone judged it not a
      design parameter and said why; promoting it would leave two answers to one
      question. Reversing a declination is a recorded decision, not a promotion, so the
      refusal names the standing declination and the verb that reverses it,
      `revoke-declination` (migration 104), which needs a decision reference. A REVOKED
      declination is history and does not block.
    DELIBERATELY NOT REFUSED: a term with no adjudication. The first cut of this writer
    demanded a NAMES-NEW/NAMES-EXISTING row, on the reasoning that a parameter is the
    output of judgment (D-0173). Exercised against a scratch copy, that refusal blocked
    every term then live, because `term_adjudications` held no row and the vocabulary was
    seeded by dedicated sessions in May and July — before observe/adjudicate existed.
    Two provenances are both legitimate: a term MINTED from an observation carries
    NAMES-NEW by construction, and a term that IS the base vocabulary has no observation
    to point at. Gating on the first would have made this a writer that can never write,
    which is the trap `insert_term` was built to close, wearing a new coat. The result
    reports which provenance a promotion had; that is information for the operator, not
    a gate.
    * A second parameter for the same term. The column is UNIQUE, so the database
      refuses it anyway; this says WHICH parameter already holds the term, because a
      dual home is rule 5's central prohibition and the fix is to use the existing one.
    * A value-bearing name. `add-term` already refuses one, but a term minted before
      that guard existed could still carry it, and promotion to parameter is the last
      gate before the name becomes a determination's subject.

    * (T-020, T-083) No quantity kind, or one not a row of `base_quantity_kinds`; no warrant, or a malformed one
      (`_kind_refusal`, shared with `set-parameter-kind`). Whether a term names an element or a quantity is a
      judgment no script can compute (CLAUDE.md rule 8), so the writer asks for it, constrained to the live kinds,
      and records the answer on the row with its warrant: where a source states a value of the quantity, held in
      the row's own cells (OD-71: the base grounds itself; `--quantity-kind-ref-id` is provenance only). Checked
      after every refusal above, so each keeps its own message. A determined operator can still point `grab bar`
      at a page stating a length; the promotion is then recorded with its warrant and contestable, not prevented.
      The warrant's words (`--quantity-kind-quote`, migration 156) must hold a digit: a passage stating no value
      cannot show what the quantity is measured in. The base keeps the words: the owner ratified on 2026-11-19 that
      the absorbed grounding holds the locator and the words a base refusal reads (OD-71).

    DELIBERATELY ABSENT, and must stay absent: no --status and no --merged-into. A
    parameter is created active. Merging one into another is a different act on an
    existing row — it needs its own verb, its own rationale, and a sweep of whatever
    points at the loser. Letting creation mint a row already marked `merged` would
    permit a parameter that was never alive, which the table's own CHECK cannot catch
    because the shape is legal.
    """
    term_id = (term_id or "").strip()
    if not term_id:
        raise Refusal("--term-id is required: a parameter is a pointer at a term.")
    with connect(dry_run) as conn:
        term = conn.execute("SELECT term_id, canonical_en, domain FROM terms WHERE term_id=?",
                            [term_id]).fetchone()
        if term is None:
            raise Refusal(
                f"{term_id!r}: no such term. A parameter points at a term, and the term "
                f"comes from an observed phrase:\n"
                f"  db.py observe-term ...   then   db.py add-term --from-observation N "
                f"--canonical-en '...' --rationale '...'")
        if dbcore.domain_key(term["domain"]) in dbcore.NON_QUANTITY_DOMAINS:
            live = [r[0] for r in conn.execute(
                "SELECT DISTINCT t.domain FROM base_parameters p JOIN terms t USING (term_id) "
                "WHERE t.domain IS NOT NULL ORDER BY 1")]
            prior = conn.execute("SELECT reason, created_by_session, revoked_at FROM parameter_declinations "
                                 "WHERE term_id=?", [term_id]).fetchone()
            if prior and prior["revoked_at"] is None:
                step = (f"It already carries a standing declination by {prior['created_by_session']} "
                        f"({prior['reason']!r}), so there is nothing to decline; that is the disposal. ")
            elif prior:
                step = ("Its declination was REVOKED, and a revoked row holds the key (one per term), so "
                        "decline-parameter cannot record a second one. ")
            else:
                step = (f"If it is a lens or a method, decline it, with the reason: db.py decline-parameter "
                        f"--term-id {term_id} --reason '<why it is not a design quantity>'. (A research "
                        f"batch declines only elements, lens terms and methods, never a quantity; OD-53. "
                        f"For anything else, file a GAP.) ")
            raise Refusal(
                f"{term_id} ({term['canonical_en']!r}) is filed under the domain {term['domain']!r}, one of "
                f"the domains where lenses, methods and bodies of law are kept "
                f"({sorted(dbcore.NON_QUANTITY_DOMAINS)}); a parameter is a quantity under determination. "
                f"The domains of the live parameters are {live}. Nothing was written.\n"
                f"{step}If it is a quantity filed under the wrong domain, correct the domain and promote it "
                f"again: db.py amend-term --term-id {term_id} --field domain --replacement <domain> "
                f"--reason '<why>'")
        declined = conn.execute(
            "SELECT reason, created_at, created_by_session FROM parameter_declinations "
            "WHERE term_id=? AND revoked_at IS NULL", [term_id]).fetchone()
        if declined:
            raise Refusal(
                f"{term_id} ({term['canonical_en']!r}) was DECLINED as a parameter by "
                f"{declined['created_by_session']} at {declined['created_at']}: "
                f"{declined['reason']!r}.\n"
                f"Reversing a declination is a recorded decision "
                f"(governance/decision-protocol.md), not a promotion: "
                f"db.py revoke-declination --term-id {term_id} --reason ... "
                f"--decision-ref ... first. Nothing was written.")
        vb = _VALUE_BEARING_NAME.search(term["canonical_en"])
        if vb:
            raise Refusal(
                f"{term_id} is named {term['canonical_en']!r}, which carries a number, a "
                f"comparator or a min/max word ({vb.group(0)!r}) — it states a determination in its own "
                f"name.\nA parameter is what is under determination, never the answer. "
                f"Correct the term's canonical_en first; promoting it would make the "
                f"answer the subject.")
        adj = conn.execute(
            "SELECT adjudication_id, outcome FROM term_adjudications "
            "WHERE term_id=? AND outcome IN ('NAMES-NEW','NAMES-EXISTING') "
            "ORDER BY adjudication_id LIMIT 1", [term_id]).fetchone()
        clash = conn.execute(
            "SELECT p.parameter_id, p.status FROM base_parameters p WHERE p.term_id=?",
            [term_id]).fetchone()
        if clash:
            raise Refusal(
                f"{term_id} is already parameter {clash['parameter_id']} "
                f"(status {clash['status']}). One parameter per term — a second row is "
                f"the dual home rule 5 forbids.\n"
                f"Key the determination on parameter_id {clash['parameter_id']}.")
        kind = _kind_refusal(conn, f"{term_id} ({term['canonical_en']!r})", "add-parameter", quantity_kind,
                             quantity_kind_source_url, quantity_kind_source_page, quantity_kind_source_line,
                             quantity_kind_source_clause, quantity_kind_ref_id, quantity_kind_quote)
        row = {"term_id": term_id, "status": "active", "notes": notes, **kind}
        row.update(dbcore.stamp_for(conn, "base_parameters", session))
        cur = conn.execute(f"INSERT INTO base_parameters ({','.join(row)}) "
                           f"VALUES ({','.join('?'*len(row))})", list(row.values()))
        return {"parameter_id": cur.lastrowid, "term_id": term_id,
                "canonical_en": term["canonical_en"], "status": "active",
                "provenance": ("adjudicated" if adj else "base-vocabulary"),
                "adjudicated_by": (adj["adjudication_id"] if adj else None),
                "outcome": (adj["outcome"] if adj else None),
                **kind,
                "dry_run": dry_run}


#: The warrant cells of a quantity kind (OD-71: held on the parameter's own row), one list for add-parameter's and
#: set-parameter-kind's flags and for the arguments the dispatch passes on: (dest, type, help). The flag is the dest
#: spelled with hyphens.
_KIND_WARRANT = (
    ("quantity_kind_quote", str, "the source's words where it states a value of this quantity, verbatim; they must "
                                 "hold a digit"),
    ("quantity_kind_source_url", str, "the http(s) URL of that source; with --quantity-kind-source-page or "
                                      "--quantity-kind-source-clause"),
    ("quantity_kind_source_page", str, "the page where the value is stated (this or --quantity-kind-source-clause)"),
    ("quantity_kind_source_line", int, "line, optional"),
    ("quantity_kind_source_clause", str, "the clause where the value is stated (or --quantity-kind-source-page)"),
    ("quantity_kind_ref_id", str, "the source's ref_id, as PROVENANCE ONLY: validated against nothing, read by no "
                                  "decision (OD-71)"),
)


def _kind_warrant_flags(p):
    """The warrant flags of add-parameter and set-parameter-kind, from `_KIND_WARRANT` (T-083)."""
    for dest, typ, hlp in _KIND_WARRANT:
        p.add_argument("--" + dest.replace("_", "-"), dest=dest, type=typ, help=hlp)


def _kind_warrant_args(args):
    return {dest: getattr(args, dest) for dest, _t, _h in _KIND_WARRANT}


@functools.lru_cache(maxsize=None)
def _kind_hidden_chars() -> frozenset:
    """dbcore.blank_chars() less the space separators (category Zs): what a page, a clause or a ref_id may not carry
    anywhere (a space inside "Annex A" is legitimate; a format or control character is not). Migration 161 spells it;
    test T083-12 pins the spelling."""
    return frozenset(c for c in dbcore.blank_chars() if unicodedata.category(c) != "Zs")


def _kind_refusal(conn, label, verb, quantity_kind, source_url, source_page, source_line, source_clause, ref_id,
                  quote=None):
    """The refusals on a parameter's quantity kind and its warrant, one home for add-parameter and set-parameter-kind
    (T-020, T-083): the kind is a row of `base_quantity_kinds` (the refusal names every kind and the verb that adds
    one); the warrant says where a source states a value of the quantity and quotes it, in the row's own cells (OD-71:
    a URL and a page or a clause, checked as add-alias checks a locator, and the words, which must hold a digit, as
    T-020 required of the observation it pointed at; the owner ratified keeping the words on 2026-11-19, OD-71). Blank
    is dbcore.blank_chars(), the one definition: the URL holds none of it, the page, clause and ref_id none but a space
    separator (`_kind_hidden_chars`), as migration 161's CHECKs hold. `ref_id` is provenance only: kept, its shape
    checked, never looked up. Returns the cells to write."""
    kinds = [r[0] for r in conn.execute("SELECT kind_id FROM base_quantity_kinds ORDER BY kind_id")]
    quantity_kind = str(quantity_kind or "").strip()
    if quantity_kind not in kinds:
        raise Refusal(
            f"{label}: --quantity-kind {quantity_kind or '(none)'!r} is not a "
            f"kind of base_quantity_kinds. A parameter is a quantity: say which kind. The kinds are "
            f"{kinds}; a kind that is missing is added by data: db.py add-quantity-kind --kind-id ... "
            f"--definition ... --approval-ref '<dated ledger heading>' --session ... Nothing was written.\n"
            f"Two cases are two parameters only when they cannot be placed on one scale or their "
            f"accessibility directions differ.")
    url_, page_, clause_, quote_ = (dbcore.is_blank(v) if isinstance(v, str) else v is None
                                    for v in (source_url, source_page, source_clause, quote))
    if url_ or (page_ and clause_) or quote_:
        raise Refusal(
            f"{label}: the kind {quantity_kind!r} is a judgment and needs its warrant, held on the parameter's own "
            f"row (OD-71): where a source states a value of this quantity, and its words. Give --quantity-kind-quote "
            f"(the words, verbatim), --quantity-kind-source-url and --quantity-kind-source-page or "
            f"--quantity-kind-source-clause (--quantity-kind-source-line is optional; --quantity-kind-ref-id, the "
            f"source's ref_id, is provenance only). Nothing was written.")
    for flag, v, bad in (("--quantity-kind-source-url", source_url, dbcore.blank_chars()),
                         ("--quantity-kind-source-page", source_page, _kind_hidden_chars()),
                         ("--quantity-kind-source-clause", source_clause, _kind_hidden_chars()),
                         ("--quantity-kind-ref-id", ref_id, _kind_hidden_chars())):
        if isinstance(v, str) and any(ch in bad for ch in v):
            raise Refusal(f"{verb}: {flag} {v!r} carries an invisible or control character (dbcore.blank_chars); "
                          f"retype it without one. Nothing was written.")
    url, page, clause = _check_base_locator(verb, [], source_url, source_page, source_line, source_clause,
                                            prefix="quantity-kind-")
    quote = quote.strip("".join(dbcore.blank_chars()))
    if not any(ch.isdigit() for ch in quote):
        raise Refusal(
            f"{label}: --quantity-kind-quote {quote!r} holds no digit; a passage stating no value cannot show what "
            f"the quantity is measured in. Quote the source's words where it states a value. Nothing was written.")
    ref_id = (ref_id.strip() or None) if isinstance(ref_id, str) else ref_id
    return {"quantity_kind": quantity_kind, "quantity_kind_source_url": url, "quantity_kind_source_page": page,
            "quantity_kind_source_line": source_line, "quantity_kind_source_clause": clause,
            "quantity_kind_ref_id": ref_id, "quantity_kind_quote": quote}


def set_parameter_kind(parameter_id: int, quantity_kind: str, session: str, quantity_kind_source_url: str = None,
                       quantity_kind_source_page: str = None, quantity_kind_source_line: int = None,
                       quantity_kind_source_clause: str = None, quantity_kind_ref_id: str = None,
                       quantity_kind_quote: str = None, dry_run: bool = False):
    """Set the quantity kind and its warrant on a parameter that already exists (T-083; T-109 is its reader).

    Refuses, in this order: an unknown parameter; one that is not active (a merge names its survivor); the shared
    refusals of `_kind_refusal`; a parameter whose kind is already set (WRITE-ONCE: a kind that changed under a
    parameter would change what every stored figure of it means; no overwrite path is built); a LIVE determination
    or an OPEN gate on it (`_refuse_live_work`: a determination computed before the parameter had a kind would
    silently gain one). Then one UPDATE of the kind and warrant cells with the updated_* stamp."""
    with connect(dry_run) as conn:
        row = _parameter_row(conn, parameter_id, "set-parameter-kind")
        label = f"{row['term_id']} ({row['canonical_en']!r})"
        if row["status"] != "active":
            target = (f" into {row['merged_into']}: set the kind on the survivor, parameter {row['merged_into']}"
                      if row["merged_into"] else ": a retired parameter takes no kind")
            raise Refusal(f"set-parameter-kind: parameter {parameter_id} {label} is {row['status']}{target}. "
                          f"Nothing was written.")
        kind = _kind_refusal(conn, label, "set-parameter-kind", quantity_kind, quantity_kind_source_url,
                             quantity_kind_source_page, quantity_kind_source_line, quantity_kind_source_clause,
                             quantity_kind_ref_id, quantity_kind_quote)
        held = conn.execute("SELECT quantity_kind, quantity_kind_source_url, quantity_kind_source_page, "
                            "quantity_kind_source_clause FROM base_parameters WHERE parameter_id = ?",
                            (parameter_id,)).fetchone()
        if held["quantity_kind"] is not None:
            raise Refusal(
                f"set-parameter-kind: parameter {parameter_id} {label} already has the kind "
                f"{held['quantity_kind']!r}, warranted by {held['quantity_kind_source_url']} "
                f"(page {held['quantity_kind_source_page']!r}, clause {held['quantity_kind_source_clause']!r}). A kind "
                f"is written once: a different kind is a new decision about what the parameter is; file a GAP "
                f"naming the parameter and the evidence. Nothing was written.")
        _refuse_live_work(conn, parameter_id, "set-parameter-kind",
                          gate_why="must be resolved before the parameter is given its kind, since the kind "
                                   "changes what the question is about")
        sets = dict(kind)
        sets.update(_updated(conn, "base_parameters", session, dbcore.now()))
        conn.execute("UPDATE base_parameters SET " + ", ".join(f"{k} = ?" for k in sets)
                     + " WHERE parameter_id = ?", list(sets.values()) + [parameter_id])
        return {"parameter_id": parameter_id, "term_id": row["term_id"], "canonical_en": row["canonical_en"],
                **kind, "dry_run": dry_run}


def insert_quantity_kind(kind_id: str, definition: str, approval_ref: str, session: str,
                         dry_run: bool = False):
    """Admit a quantity kind to `base_quantity_kinds` (T-020, OD-24): a kind is added by data, on a ledger pointer.

    Refuses a blank session, an id that is not lower-case letters and underscores with a letter first, a definition
    holding a digit (a kind is not a value), an `--approval-ref` that is not exactly one dated `## ` heading of the
    ledger (`dbcore.require_approval_heading`, the lookup `mint-term-from-catalogue` uses), and an existing kind.
    What stays unproved is that the entry approves THIS kind: the operator answers for the match.
    """
    kind_id, definition = (kind_id or "").strip(), (definition or "").strip()
    if not (session or "").strip():
        raise Refusal("add-quantity-kind: --session is required and may not be blank.")
    if not re.fullmatch(r"[a-z][a-z_]*", kind_id):
        raise Refusal(f"add-quantity-kind: --kind-id {kind_id!r} must be lower-case letters and underscores, "
                      f"a letter first (the shape of the seeded kinds).")
    if not definition or any(ch.isdigit() for ch in definition):
        raise Refusal(f"add-quantity-kind: --definition {definition!r} must be present and carry no digit: a kind "
                      f"names a quantity, never a value.")
    approval_ref = dbcore.require_approval_heading(approval_ref, "add-quantity-kind")
    with connect(dry_run) as conn:
        held = conn.execute("SELECT kind_id, approval_ref FROM base_quantity_kinds WHERE kind_id=?",
                            [kind_id]).fetchone()
        if held:
            raise Refusal(f"add-quantity-kind: {kind_id!r} is already a kind (admitted by "
                          f"{held['approval_ref']!r}). Nothing was written.")
        row = {"kind_id": kind_id, "definition": definition, "approval_ref": approval_ref}
        row.update(dbcore.stamp_for(conn, "base_quantity_kinds", session))
        conn.execute(f"INSERT INTO base_quantity_kinds ({','.join(row)}) "
                     f"VALUES ({','.join('?' * len(row))})", list(row.values()))
        return {"kind_id": kind_id, "approval_ref": approval_ref, "dry_run": dry_run}


def decline_parameter(term_id: str, reason: str, session: str, dry_run: bool = False):
    """Record that a term is NOT a design parameter, and why — `parameter_declinations`.

    GAP-061's prerequisite. A term judgment has named had one recordable fate: promotion
    (`add-parameter`). A term naming something other than a quantity under determination
    — a population lens term ('wheelchair user'), an element whose quantities are
    separate terms ('ramp'), a method — had none, so "not yet looked at" and "looked at
    and judged not a parameter" read the same. This records the second answer, with its
    warrant, so the judgement can be found and contested.

    A SEPARATE TABLE, NOT A `base_parameters.status` VALUE (migration 101): a declined
    term never holds a parameter_id that an extraction or a determination could point at.

    WHAT IT REFUSES, and why each refusal is the point:

    * A blank --term-id.
    * A term that does not exist. The FK would say `FOREIGN KEY constraint failed`,
      which names neither the term nor the route a term comes from.
    * A blank reason. A declination that cannot say why cannot be contested; the schema
      CHECK refuses it too, but would say so as an IntegrityError.
    * A term that is already a parameter, whatever its status. Declining it would leave
      that parameter_id standing beside a record saying the term is not a parameter —
      two answers to one question. Retiring a parameter is a different act on the
      parameter's own row.
    * A term already declined. One row per term (the PRIMARY KEY); the refusal names the
      standing reason and session, because the fix is to read that judgement, not to
      restate it.

    DELIBERATELY NOT REFUSED: a term with no adjudication, for the reason
    `insert_parameter` gives — the base vocabulary predates observe/adjudicate, and a gate
    on adjudication would make a writer that cannot write.

    REVERSING ONE is `revoke-declination` (migration 104, tooling T1): a recorded decision
    with a decision reference, kept on this row as revoked_* rather than deleting it. Its
    reader is the cohort's vocabulary review (catalogue-plan-v2 section 3.4).
    `insert_parameter` refuses a declined, unrevoked term and names this row.
    KNOWN LIMIT: one row per term (the PRIMARY KEY), so a term whose declination was
    revoked cannot be declined a second time; this refuses and says so.
    """
    term_id = (term_id or "").strip()
    if not term_id:
        raise Refusal("--term-id is required: a declination is a judgement about a term.")
    reason = dbcore.require_reason(
        reason, term_id, why="A declination that cannot say why cannot be contested.")
    with connect(dry_run) as conn:
        term = conn.execute("SELECT term_id, canonical_en FROM terms WHERE term_id=?",
                            [term_id]).fetchone()
        if term is None:
            raise Refusal(
                f"{term_id!r}: no such term. Only a term can be declined, and a term comes "
                f"from an observed phrase:\n"
                f"  db.py observe-term ...   then   db.py add-term --from-observation N "
                f"--canonical-en '...' --rationale '...'")
        param = conn.execute(
            "SELECT parameter_id, status FROM base_parameters WHERE term_id=?",
            [term_id]).fetchone()
        if param:
            raise Refusal(
                f"{term_id} ({term['canonical_en']!r}) is already parameter "
                f"{param['parameter_id']} (status {param['status']}). Declining it would "
                f"leave that parameter_id standing beside a record saying the term is not "
                f"a parameter.\n"
                f"Retiring a parameter is a different act on parameter "
                f"{param['parameter_id']}'s own row, not a declination: use `db.py retire-parameter` "
                f"if the parameter is wrong. Nothing was written.")
        prior = conn.execute(
            "SELECT reason, created_at, created_by_session, revoked_at, revoked_by_session "
            "FROM parameter_declinations WHERE term_id=?", [term_id]).fetchone()
        if prior and prior["revoked_at"]:
            raise Refusal(
                f"{term_id} ({term['canonical_en']!r}) was declined by "
                f"{prior['created_by_session']} and that declination was REVOKED by "
                f"{prior['revoked_by_session']} at {prior['revoked_at']}. The table holds one "
                f"row per term (its PRIMARY KEY), so a second declination cannot be "
                f"recorded beside the revoked one; that needs a schema change and a "
                f"decision, not this verb. Nothing was written.")
        if prior:
            raise Refusal(
                f"{term_id} ({term['canonical_en']!r}) is already declined, by "
                f"{prior['created_by_session']} at {prior['created_at']}: "
                f"{prior['reason']!r}.\n"
                f"One declination per term. If that reason is wrong, that is a decision "
                f"(governance/decision-protocol.md), not a second row. Nothing was written.")
        row = {"term_id": term_id, "reason": reason}
        row.update(dbcore.stamp_for(conn, "parameter_declinations", session))
        conn.execute(f"INSERT INTO parameter_declinations ({','.join(row)}) "
                     f"VALUES ({','.join('?'*len(row))})", list(row.values()))
        return {"term_id": term_id, "canonical_en": term["canonical_en"],
                "declined": True, "reason": reason,
                "created_by_session": row.get("created_by_session"),
                "dry_run": dry_run}


def _term_id_order(term_id: str):
    """The sort key of a term id: the number after its hyphen, then the text (`TERM-999` is below `TERM-1000`).
    The same rule as migration 148's CHECK on a `distinct` row; an id without the form `PREFIX-NNN` is refused."""
    head, hyphen, tail = term_id.partition("-")
    if not (hyphen and tail.isdigit()):
        raise Refusal(f"add-term-relation: term id {term_id!r} is not of the form PREFIX-NNN, so its order is "
                      f"not defined. Nothing was written.")
    return int(tail), term_id


def add_term_relation(from_term: str, kind: str, to_term: str, reason, session: str, *,
                      source_url: str = None, source_page: str = None, source_line: int = None,
                      source_clause: str = None, ref_id: str = None, dry_run: bool = False):
    """Write one `term_relations` row: '<from term> <kind> <to term>', grounded in the base's own cells (T-029; OD-71).

    The kinds are the column's own CHECK (`dbcore.check_declared`); the migration's DDL comment says what each means
    and which way it reads. There is no `equivalent` kind: two terms that name one concept are merged (T-129), never
    pointed at. The justification is the row's own: where a source says so (`--source-url` and a page or a clause,
    checked as add-alias checks them) for every kind but `distinct`, which rests on its `--reason`; `--ref-id` is
    provenance only and nothing reads it. Refuses, each sentence naming the next act: a kind the CHECK does not hold;
    a blank reason; no locator on a kind that needs one, or a partial or malformed one; no reason on `distinct`; an
    unknown term; the same term twice; an `element has parameter` row to a term whose parameter is merged or retired;
    and a second live row of the same kind for the same pair in either direction (retire the held one first, with its
    reason). A `distinct` row is stored with the lower term id first, as the CHECK requires."""
    if reason is not None and not reason.strip():
        raise Refusal("add-term-relation: --reason is blank. Give the reason in words or leave the flag out. "
                      "Nothing was written.")
    reason = reason.strip() if reason is not None else None
    located = any(v is not None for v in (source_url, source_page, source_line, source_clause))
    if kind == "distinct":
        if reason is None:
            raise Refusal("add-term-relation: a `distinct` row rests on the judge's reason: give --reason (why the "
                          "two terms are two concepts). Nothing was written.")
    elif not located:
        raise Refusal(f"add-term-relation: a `{kind}` row rests on where a source says so: give --source-url and "
                      f"--source-page or --source-clause (a --reason alone justifies only a `distinct` row). "
                      f"Nothing was written.")
    if located:
        source_url, source_page, source_clause = _check_base_locator(
            "add-term-relation", [("--source-url", source_url)], source_url, source_page, source_line, source_clause)
    with connect(dry_run) as conn:
        dbcore.check_declared(conn, "term_relations", "kind", kind, "add-term-relation")
        for flag, tid in (("--from-term", from_term), ("--to-term", to_term)):
            if conn.execute("SELECT 1 FROM terms WHERE term_id=?", (tid,)).fetchone() is None:
                raise Refusal(f"add-term-relation: {flag} {tid!r}: no such term. A relation joins two held terms; "
                              f"mint the missing one first (observe-term, then add-term --from-observation). "
                              f"Nothing was written.")
        if from_term == to_term:
            raise Refusal(f"add-term-relation: {from_term} is both ends. A term is not related to itself: name "
                          f"two different terms in --from-term and --to-term. Nothing was written.")
        if kind == "element has parameter":
            par = conn.execute("SELECT parameter_id, status, merged_into FROM base_parameters WHERE term_id=?",
                               (to_term,)).fetchone()
            seen = set()
            while par is not None and par["status"] == "merged" and par["parameter_id"] not in seen:
                seen.add(par["parameter_id"])
                nxt = conn.execute("SELECT parameter_id, status, merged_into, term_id FROM base_parameters "
                                   "WHERE parameter_id=?", (par["merged_into"],)).fetchone()
                if nxt is None:
                    break
                if nxt["status"] == "active":
                    raise Refusal(f"add-term-relation: {to_term}'s parameter {par['parameter_id']} was merged into "
                                  f"parameter {nxt['parameter_id']} (term {nxt['term_id']}). Name that term in "
                                  f"--to-term. Nothing was written.")
                par = nxt
            if par is not None and par["status"] != "active":
                raise Refusal(f"add-term-relation: {to_term}'s parameter {par['parameter_id']} is {par['status']}, "
                              f"so no element has it. Name a term whose parameter is active, or relate the "
                              f"element to nothing. Nothing was written.")
        lo, hi = sorted((from_term, to_term))
        held = conn.execute(
            "SELECT relation_id, from_term_id, to_term_id, created_by_session FROM term_relations "
            "WHERE kind=? AND min(from_term_id, to_term_id)=? AND max(from_term_id, to_term_id)=? "
            "AND retired_at IS NULL", (kind, lo, hi)).fetchone()
        if held is not None:
            raise Refusal(
                f"add-term-relation: relation {held['relation_id']} ({held['from_term_id']} {kind} "
                f"{held['to_term_id']}, session {held['created_by_session']}) already holds this kind for this "
                f"pair, in one direction or the other. Retire it first with retire-term-relation --relation-id "
                f"{held['relation_id']} --reason ... if it is wrong. Nothing was written.")
        if kind == "distinct":
            from_term, to_term = sorted((from_term, to_term), key=_term_id_order)
        row = {"from_term_id": from_term, "kind": kind, "to_term_id": to_term, "reason": reason,
               "source_url": source_url, "source_page": source_page, "source_line": source_line,
               "source_clause": source_clause, "ref_id": ref_id}
        row.update(dbcore.stamp_for(conn, "term_relations", session))
        cur = conn.execute(f"INSERT INTO term_relations ({','.join(row)}) VALUES ({','.join('?' * len(row))})",
                           list(row.values()))
        return {"relation_id": cur.lastrowid, "from_term_id": from_term, "kind": kind, "to_term_id": to_term,
                "grounded_at": {"source_url": source_url, "source_page": source_page, "source_line": source_line,
                                "source_clause": source_clause}, "created_by_session": row.get("created_by_session"),
                "dry_run": dry_run}


def retire_term_relation(relation_id: int, reason: str, session: str, dry_run: bool = False):
    """Retire one `term_relations` row in place (OD-29): the three retired_* columns, never an UPDATE of the rest.

    Refuses: no such relation; one already retired (it is never revived: write a new row); a blank reason."""
    reason = dbcore.require_reason(reason, "retire-term-relation",
                                   why="Say why the terms are no longer so related.")
    with connect(dry_run) as conn:
        row = conn.execute("SELECT relation_id, retired_at FROM term_relations WHERE relation_id=?",
                           (relation_id,)).fetchone()
        if row is None:
            raise Refusal(f"retire-term-relation: relation {relation_id}: no such relation. Read the ids with "
                          f"`select relation_id, from_term_id, kind, to_term_id from term_relations where "
                          f"retired_at is null`. Nothing was written.")
        if row["retired_at"] is not None:
            raise Refusal(f"retire-term-relation: relation {relation_id} was retired at {row['retired_at']}. A "
                          f"retired relation is not revived; write a new one with add-term-relation. Nothing "
                          f"was written.")
        conn.execute("UPDATE term_relations SET retired_at=?, retired_by_session=?, retirement_reason=? "
                     "WHERE relation_id=?",
                     [dbcore.now(), dbcore.session_stem(session), reason, relation_id])
        return {"relation_id": relation_id, "retired": True, "dry_run": dry_run}


def element_parameters(element: str):
    """Read-only (T-029; read by T-033 and render): an element term's parameters and its provisions.

    The live `element has parameter` and `element has provision` rows from the element, each with the term it
    points at, the reason, where it was found (the base's own locator cells) and the provenance `ref_id`. A parameter is looked up, never copied (`base_parameters.term_id`),
    and a merged parameter is followed through `merged_into` to the one that stands, as `v_deferred_acts` does:
    `parameter_id` and `parameter_term_id` are the standing parameter's, `merged_from_parameter_id` the one the row
    was written against. `parameter_id` is null for a term that is not (yet) a parameter, and `declined` says that
    the term carries a live declination (it is not to be a parameter). A provision is not a parameter (OD-56), so
    a provision whose term carries a parameter is printed as it is, not hidden."""
    with connect(readonly=True) as conn:
        el = conn.execute("SELECT term_id, canonical_en FROM terms WHERE term_id=?", (element,)).fetchone()
        if el is None:
            raise Refusal(f"element-parameters: --element {element!r}: no such term. Name a held term_id "
                          f"(select term_id, canonical_en from terms).")

        def standing(term_id):
            par = conn.execute("SELECT parameter_id, term_id, status, merged_into FROM base_parameters "
                               "WHERE term_id=?", (term_id,)).fetchone()
            first, seen = (par["parameter_id"] if par else None), set()
            while par is not None and par["status"] == "merged" and par["parameter_id"] not in seen:
                seen.add(par["parameter_id"])
                nxt = conn.execute("SELECT parameter_id, term_id, status, merged_into FROM base_parameters "
                                   "WHERE parameter_id=?", (par["merged_into"],)).fetchone()
                if nxt is None:
                    break
                par = nxt
            return first, par

        out = {"element": {"term_id": el["term_id"], "label": el["canonical_en"]}}
        for key, kind in (("parameters", "element has parameter"), ("provisions", "element has provision")):
            rows = []
            for r in conn.execute(
                    "SELECT r.relation_id, r.to_term_id AS term_id, t.canonical_en AS label, r.reason, "
                    "r.source_url, r.source_page, r.source_line, r.source_clause, r.ref_id, r.created_by_session, "
                    "r.created_at, "
                    "EXISTS (SELECT 1 FROM parameter_declinations d WHERE d.term_id = r.to_term_id "
                    "AND d.revoked_at IS NULL) AS declined "
                    "FROM term_relations r JOIN terms t ON t.term_id = r.to_term_id "
                    "WHERE r.from_term_id=? AND r.kind=? AND r.retired_at IS NULL ORDER BY r.relation_id",
                    (element, kind)):
                first, par = standing(r["term_id"])
                row = dict(r)
                row["declined"] = bool(row["declined"])
                row["parameter_id"] = par["parameter_id"] if par else None
                row["parameter_term_id"] = par["term_id"] if par else None
                row["parameter_status"] = par["status"] if par else None
                row["merged_from_parameter_id"] = first if par and first != par["parameter_id"] else None
                rows.append(row)
            out[key] = rows
        return out


def set_parameter_direction(*, parameter_id: int, direction: str, rationale: str,
                           session: str, ref_id: str = None, dry_run: bool = False):
    """Record which way is BETTER FOR A DISABLED PERSON on this parameter.

    THE JUDGMENT THE ENGINE CANNOT MAKE, and the one it has been blocked on since
    2026-07-21. The most-accommodating rule (evidence-architecture.md, owner directive,
    Option A) says a determination anchors on the best-for-the-user value "read per the
    parameter's accessibility direction -- the widest minimum corridor, but the LOWEST
    maximum threshold height and the GENTLEST maximum ramp slope". Which of those a
    parameter is cannot be derived from its name, its unit, or its values: it is a fact
    about what the parameter means for a person, and somebody has to state it.

    So this is CLAUDE.md rule 8's other half in one verb. The vocabulary comes from the
    schema (`dbcore.check_declared`), the answer is a judgment, and the WARRANT is required
    beside it -- a direction with no stated reason is an assertion about disabled people's
    needs with nothing behind it, and the schema refuses that pair too (migration 078).

    `contested` IS AN ANSWER, not a refusal to answer. DR-2026-07-21 section 5: where the
    direction is population-contested -- flush thresholds aid wheeled mobility but remove
    the tactile cues cane users rely on, brighter light aids low vision but harms
    photosensitive users -- most-accommodating selection is INAPPLICABLE and no single value
    is anchored. Recording `contested` is what stops the engine silently picking a winner
    between two populations; leaving the field NULL would let a later session mistake "not
    yet examined" for "nothing to see".

    RE-STATING A DIRECTION IS REFUSED. The direction conditions every determination already
    computed for the parameter, so changing it silently re-points those determinations at a
    rule they were not computed under. Retire the parameter or open a decision; do not
    overwrite.
    """
    if not (rationale or "").strip():
        raise Refusal(
            "--rationale is required: a direction is a claim about what serves disabled "
            "people on this parameter, and one with no stated reason cannot be reviewed, "
            "disputed or superseded. The schema refuses the pair too (migration 078).")
    # FROM AN ADMITTED SOURCE, NEVER HAND-SET (ledger 2026-10-30, ACTION 6). The source
    # the direction was read from is a column (base_parameters.direction_ref_id, migration
    # 122), and it must hold an extraction for this parameter: a direction is read out of
    # what a document says about the quantity, not recalled. A walk-through on 2026-11-06
    # recorded a direction whose rationale was "no admitted source read".
    ref_id = dbcore.fold_ref(ref_id) if ref_id else None
    if not ref_id:
        raise Refusal(
            "--ref-id is required: the direction is recorded FROM an admitted source "
            "(ledger 2026-10-30, ACTION 6), never hand-set. Name the evidence_sources.ref_id "
            "whose extraction for this parameter states which way is better.")
    with dbcore.connect(dry_run) as conn:
        row = conn.execute(
            "SELECT p.parameter_id, t.canonical_en, p.accessibility_direction, "
            "p.direction_rationale FROM base_parameters p JOIN terms t "
            "ON t.term_id = p.term_id WHERE p.parameter_id = ?", [parameter_id]).fetchone()
        if row is None:
            raise Refusal(
                f"parameter_id {parameter_id}: no such parameter. Mint one from a term "
                f"first: db.py add-parameter --term-id TERM-NNN --quantity-kind K --quantity-kind-quote Q --quantity-kind-source-url U --quantity-kind-source-page P --session ...")
        if not dbcore.exists(conn, "evidence_sources", "ref_id", ref_id):
            raise Refusal(f"--ref-id {ref_id} is not an admitted source. The direction is "
                          f"read from a document this project holds; admit it first.")
        if not conn.execute("SELECT 1 FROM source_value_extractions WHERE ref_id=? AND "
                            "parameter_id=? AND retired_at IS NULL", (ref_id, parameter_id)).fetchone():
            raise Refusal(
                f"--ref-id {ref_id} holds no extraction for parameter {parameter_id}, so "
                f"nothing it states about this quantity is on record. Extract the finding "
                f"that gives the direction (db.py add-extraction --figure-role finding ...) "
                f"first; then the direction points at it.")
        if row["accessibility_direction"]:
            raise Refusal(
                f"parameter {parameter_id} ({row['canonical_en']!r}) already carries "
                f"direction {row['accessibility_direction']!r}: "
                f"{row['direction_rationale']!r}.\nA direction conditions every "
                f"determination computed for the parameter, so overwriting it silently "
                f"re-points those at a rule they were not computed under. If it is wrong, "
                f"that is a decision (governance/decision-protocol.md), not an amendment.")
        dbcore.check_declared(conn, "base_parameters", "accessibility_direction",
                              direction, "set-parameter-direction")
        stamp = dbcore.stamp_for(conn, "base_parameters", session)
        sets = ["accessibility_direction = ?", "direction_rationale = ?", "direction_ref_id = ?"]
        vals = [direction, rationale.strip(), ref_id]
        for k, v in stamp.items():
            if k.startswith("updated"):
                sets.append(f"{k} = ?")
                vals.append(v)
        conn.execute("UPDATE base_parameters SET " + ", ".join(sets)
                     + " WHERE parameter_id = ?", vals + [parameter_id])
        return {"parameter_id": parameter_id, "canonical_en": row["canonical_en"],
                "accessibility_direction": direction, "direction_rationale": rationale.strip(),
                "direction_ref_id": ref_id, "dry_run": dry_run}


# --- Tooling T1: the vocabulary lifecycle, the reading record, follow-ups -------------
# Owner approval 2026-10-09, "D8 approve tooling", of catalogue-plan-v2 section 4.2
# (scratchpad/session_2026-10-09-research-batch-24-parameter-pilot/), and the owner's D1
# and D3 answers of the same evening. The catalogue grows from what sources say ("Ensure
# that we can add and expand parameter catalogue as required based on new information we
# come across"), and before this block it could only grow: no verb retired, merged,
# renamed or un-declined a parameter, `merged_into` had no writer, and no verb wrote
# `term_aliases` at all (critique F5). Every verb below refuses in words before it
# writes, writes in one transaction, and writes only tables whose INSERT or UPDATE the
# capture path derives (dbcore.writable_tables reads this module's INSERT literals).

#: Tables holding a parameter_id that merge-parameter deliberately does NOT re-point,
#: each with its reason. Every OTHER foreign key into base_parameters(parameter_id) is
#: found from the live schema (PRAGMA foreign_key_list) and re-pointed, so a table added
#: later is moved by default and can only stay behind by being argued in here -- the
#: burden-of-proof shape dbcore.NOT_CAPTURED uses for the capture set (CLAUDE.md rule 8).
_MERGE_KEEPS_HISTORY = {
    "specifications": (
        "a determination is computed ON its parameter, and its derivation_sha hashes the "
        "parameter_id. merge-parameter refuses while either parameter has a LIVE one, so "
        "what remains is retired history, which stays on the parameter it was computed for "
        "rather than claiming a subject it never had"),
    "determination_gates": (
        "a gate is raised against a parameter; merge-parameter refuses while either "
        "parameter has an OPEN gate, so what remains is resolved history and stays where "
        "it was raised"),
    "reading_deferrals": (
        "a deferral says a reading of THIS parameter was put off, and it is a record of when that was said. The "
        "table has no notes column to carry a MERGED line, and none is needed: v_deferred_acts reads a merged "
        "parameter's deferral as its merged_into parameter's (one hop), with the date it was first recorded, so the "
        "row stays where it was raised and the view re-points it"),
}

#: The prior-version item-code shape CLAUDE.md section 7 warns every grep meets
#: (`E-08 Corridor Clear Width ...`). The owner's D3 guard is "Screen, then you approve",
#: and the screen named it: no old item code in a minted name.
_ITEM_CODE = re.compile(r"\b[A-Z]-[0-9]{2}\b")



def _parameter_row(conn, parameter_id, verb: str):
    row = conn.execute(
        "SELECT p.parameter_id, p.term_id, p.status, p.merged_into, p.notes, "
        "t.canonical_en FROM base_parameters p JOIN terms t ON t.term_id = p.term_id "
        "WHERE p.parameter_id = ?", (parameter_id,)).fetchone()
    if row is None:
        raise Refusal(f"{verb}: parameter_id {parameter_id}: no such parameter.")
    return row


def _refuse_live_work(conn, parameter_id, verb: str,
                      gate_why: str = "nobody could answer once it is retired or merged"):
    """Refuse while a LIVE determination or an OPEN determination gate stands on it.

    A retirement or a merge changes what the parameter IS. A live determination was
    computed on it and would silently become a determination of a folded or abandoned
    subject; an open gate is a question about it that nobody could then answer. Retired
    determinations and resolved gates are history and do not block.
    """
    live = [r[0] for r in conn.execute(
        "SELECT specification_id FROM specifications WHERE parameter_id = ? "
        "AND retired_at IS NULL ORDER BY 1", (parameter_id,))]
    if live:
        raise Refusal(
            f"{verb}: parameter {parameter_id} has LIVE determination(s) {live}. A "
            f"determination was computed on this parameter, and changing what the "
            f"parameter is would re-point it at a subject it was not computed for. Retire "
            f"each first (db.py retire-specification --specification-id N --reason ...), "
            f"then re-run this. Nothing was written.")
    gates = [r[0] for r in conn.execute(
        "SELECT gate_id FROM determination_gates WHERE parameter_id = ? "
        "AND resolved_at IS NULL ORDER BY 1", (parameter_id,))]
    if gates:
        raise Refusal(
            f"{verb}: parameter {parameter_id} has OPEN determination gate(s) {gates}. "
            f"Resolve each with its rationale first (db.py resolve-determination-gate "
            f"--gate-id N --rationale ...): an open gate is a question about this "
            f"parameter that {gate_why}. Nothing was "
            f"written.")


def _updated(conn, table: str, session: str, stamp: str) -> dict:
    """The updated_* columns this table actually has, set to one stamp."""
    have = set(dbcore.columns(conn, table))
    return {k: v for k, v in (("updated_at", stamp), ("updated_by_session", session))
            if k in have}


def retire_parameter(parameter_id: int, reason: str, session: str, dry_run: bool = False):
    """Retire a parameter IN PLACE: status 'retired', the reason appended to its notes.

    Owner ruling 2026-09-16, "retire in place then": no row is deleted and the number is
    never reissued (base_parameters is AUTOINCREMENT, migration 076). The parameter's
    extractions, readings and history stay; every reader that lists or counts parameters
    filters on status (v_scan_ledger, v_value_independence since 104), and the writers
    already refuse an inactive parameter (add-extraction, raise-determination-gate,
    assess_cell's validate_parameter).

    REFUSES: a blank reason; a parameter that is not active (retired already, or merged
    -- its survivor is where work goes); a LIVE determination or an OPEN gate on it.
    """
    reason = dbcore.require_reason(
        reason, f"parameter {parameter_id}",
        why="A retirement that cannot say why cannot be reviewed or reversed by decision.")
    with connect(dry_run) as conn:
        row = _parameter_row(conn, parameter_id, "retire-parameter")
        if row["status"] != "active":
            target = f" into {row['merged_into']}" if row["merged_into"] else ""
            raise Refusal(
                f"retire-parameter: parameter {parameter_id} ({row['canonical_en']!r}) is "
                f"already {row['status']}{target}. Nothing was written.")
        _refuse_live_work(conn, parameter_id, "retire-parameter")
        stamp = dbcore.now()
        notes = dbcore.append_dated_note(row["notes"], "RETIRED", session, reason, stamp)
        sets = {"status": "retired", "notes": notes}
        sets.update(_updated(conn, "base_parameters", session, stamp))
        conn.execute("UPDATE base_parameters SET " + ", ".join(f"{k} = ?" for k in sets)
                     + " WHERE parameter_id = ?", list(sets.values()) + [parameter_id])
        kept = conn.execute("SELECT COUNT(*) FROM source_value_extractions "
                            "WHERE parameter_id = ?", (parameter_id,)).fetchone()[0]
        return {"parameter_id": parameter_id, "canonical_en": row["canonical_en"],
                "status": "retired", "extractions_kept_as_history": kept,
                "dry_run": dry_run}


def merge_parameter(from_id: int, into_id: int, reason: str, session: str,
                    dry_run: bool = False):
    """Fold parameter `from_id` into `into_id`: two names for one quantity become one.

    Sets the folded row to status 'merged' with merged_into = the survivor -- the shape
    base_parameters' own CHECK has carried since 071 with no writer -- and RE-POINTS
    every row that holds the folded parameter_id at the survivor, with a dated MERGED
    line appended to each moved row's notes, in one transaction. The set of tables is
    READ FROM THE LIVE SCHEMA (every foreign key into base_parameters.parameter_id,
    including base_parameters.merged_into, so a chain of merges flattens onto the
    survivor); `_MERGE_KEEPS_HISTORY` is the only exception list, each entry with its
    reason. A table that holds the id but has no notes column is refused rather than
    moved silently.

    REFUSES: the same id twice; a blank reason; either parameter not active; a LIVE
    determination or an OPEN gate on either. K02 then holds the survivor's next
    determination to every extraction it gained.
    """
    if from_id == into_id:
        raise Refusal("merge-parameter: --from and --into are the same parameter.")
    reason = dbcore.require_reason(
        reason, f"merge {from_id} -> {into_id}",
        why="A merge that cannot say why two names are one quantity cannot be reviewed.")
    with connect(dry_run) as conn:
        a = _parameter_row(conn, from_id, "merge-parameter --from")
        b = _parameter_row(conn, into_id, "merge-parameter --into")
        for r, side in ((a, "--from"), (b, "--into")):
            if r["status"] != "active":
                raise Refusal(
                    f"merge-parameter {side}: parameter {r['parameter_id']} "
                    f"({r['canonical_en']!r}) is {r['status']}, not active. Nothing was "
                    f"written.")
        _refuse_live_work(conn, from_id, "merge-parameter --from")
        _refuse_live_work(conn, into_id, "merge-parameter --into")
        stamp = dbcore.now()
        line = f"parameter_id {from_id} -> {into_id} (merge-parameter): {reason}"
        moved, kept = {}, {}
        tables = [t for (t,) in conn.execute(
            "SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY name")]
        for t in tables:
            for fk in conn.execute(f'PRAGMA foreign_key_list("{t}")').fetchall():
                if fk[2] != "base_parameters" or (fk[4] or "parameter_id") != "parameter_id":
                    continue
                col = fk[3]
                n = conn.execute(f'SELECT COUNT(*) FROM "{t}" WHERE "{col}" = ?',
                                 (from_id,)).fetchone()[0]
                if not n:
                    continue
                if t in _MERGE_KEEPS_HISTORY:
                    kept[f"{t}.{col}"] = n
                    continue
                cols = dbcore.columns(conn, t)
                if "notes" not in cols:
                    raise Refusal(
                        f"merge-parameter: {t}.{col} holds {n} row(s) for parameter "
                        f"{from_id} and the table has no notes column to record the move "
                        f"on. Moving them silently would leave no trace on the rows; add "
                        f"the table to _MERGE_KEEPS_HISTORY with its reason, or give it a "
                        f"notes column, in a tooling PR. Nothing was written.")
                info = conn.execute(f'PRAGMA table_info("{t}")').fetchall()
                pk = [r[1] for r in sorted((r for r in info if r[5]), key=lambda r: r[5])]
                key = pk or ["rowid"]
                rows = conn.execute(
                    f'SELECT {", ".join(chr(34) + k + chr(34) for k in key)}, notes '
                    f'FROM "{t}" WHERE "{col}" = ?', (from_id,)).fetchall()
                for r in rows:
                    sets = {col: into_id,
                            "notes": dbcore.append_dated_note(r["notes"], "MERGED",
                                                              session, line, stamp)}
                    sets.update(_updated(conn, t, session, stamp))
                    try:
                        conn.execute(
                            f'UPDATE "{t}" SET ' + ", ".join(f'"{k}" = ?' for k in sets)
                            + " WHERE " + " AND ".join(f'"{k}" = ?' for k in key),
                            list(sets.values()) + [r[k] for k in key])
                    except sqlite3.IntegrityError as exc:
                        raise Refusal(
                            f"merge-parameter: re-pointing {t}.{col} collided with a row "
                            f"the survivor already holds ({exc}). Resolve that row first. "
                            f"Nothing was written.") from exc
                moved[f"{t}.{col}"] = len(rows)
        notes = dbcore.append_dated_note(
            a["notes"], "MERGED", session,
            f"merged into parameter {into_id} ({b['canonical_en']!r}): {reason}", stamp)
        sets = {"status": "merged", "merged_into": into_id, "notes": notes}
        sets.update(_updated(conn, "base_parameters", session, stamp))
        conn.execute("UPDATE base_parameters SET " + ", ".join(f"{k} = ?" for k in sets)
                     + " WHERE parameter_id = ?", list(sets.values()) + [from_id])
        return {"from": from_id, "into": into_id, "from_name": a["canonical_en"],
                "into_name": b["canonical_en"], "re_pointed": moved,
                "kept_as_history": kept, "dry_run": dry_run}


def annotate_parameter(parameter_id: int, note: str, session: str, dry_run: bool = False):
    """Append a dated, attributed line to a parameter's notes. Never overwrites.

    The correction route a wrong note lacked (critique F18: parameter 12's note says "no
    source adjudication behind it" while TERM-091 carries a NAMES-NEW adjudication). Any
    status: correcting the record of a retired parameter is still a correction.
    """
    note = (note or "").strip()
    if not note:
        raise Refusal("annotate-parameter: --note is required and may not be blank.")
    if " || " in note:
        raise Refusal("annotate-parameter: --note contains ' || ', the separator every "
                      "dated line in notes begins with; it would make one annotation read "
                      "as two. Nothing was written.")
    with connect(dry_run) as conn:
        row = _parameter_row(conn, parameter_id, "annotate-parameter")
        stamp = dbcore.now()
        sets = {"notes": dbcore.append_dated_note(row["notes"], "ANNOTATED", session,
                                                  note, stamp)}
        sets.update(_updated(conn, "base_parameters", session, stamp))
        conn.execute("UPDATE base_parameters SET " + ", ".join(f"{k} = ?" for k in sets)
                     + " WHERE parameter_id = ?", list(sets.values()) + [parameter_id])
        return {"parameter_id": parameter_id, "annotated": True, "dry_run": dry_run}


def _alias_language(conn, language: str) -> str:
    """`language` in the letter case `term_aliases` itself uses, measured, not assumed.

    observed_terms stores 'EN' and term_aliases stores 'en' (catalogue-plan-v2 section
    1.2 item 4). A phrase observed in 'DE' and an alias in 'de' are the same language,
    and a primary key that compared them as different would admit the same alias twice.
    """
    lo, up = conn.execute(
        "SELECT SUM(language = lower(language)), SUM(language = upper(language)) "
        "FROM term_aliases").fetchone()
    return language.lower() if (lo or 0) >= (up or 0) else language.upper()


def _names_term(conn, observation_id: int, term_id: str) -> bool:
    """Does the LATEST adjudication of this observation name this term?

    Adjudications are appended, never edited (adjudicate_term: a disagreeing judgment is a second
    row), so the latest one is the observation's standing judgment; an earlier one that named the
    term and was later declined or re-pointed warrants nothing. Latest = highest adjudication_id
    (the order the writer assigns; created_at is minute-resolution and can tie)."""
    row = conn.execute(
        "SELECT term_id FROM term_adjudications WHERE observation_id = ? "
        "ORDER BY adjudication_id DESC LIMIT 1", (observation_id,)).fetchone()
    return row is not None and row[0] == term_id


def _not_named_msg(conn, verb: str, observation_id: int, term_id: str) -> str:
    """The refusal's opening, shared by the callers of _names_term: it says WHICH case holds."""
    row = conn.execute(
        "SELECT adjudication_id, outcome, term_id, created_by_session FROM term_adjudications "
        "WHERE observation_id = ? ORDER BY adjudication_id DESC LIMIT 1", (observation_id,)).fetchone()
    if row is None:
        what = "there is none"
    elif row["term_id"]:
        what = f"adjudication {row['adjudication_id']} ({row['created_by_session']}) names {row['term_id']}"
    else:
        what = f"adjudication {row['adjudication_id']} ({row['created_by_session']}) is {row['outcome']}"
    return (f"{verb}: the latest adjudication of observation {observation_id} does not name {term_id}: {what}.")


def rename_term(term_id: str, canonical_en: str, reason: str, session: str,
                from_observation: int = None, ruling_quote: str = None,
                dry_run: bool = False, *, from_form: int = None, judge: str = None):
    """Correct a term's label, recording who picked it, why, and what it replaced.

    `amend-term` refused canonical_en since 2026-09-25 ("a vocabulary decision with
    callers, not a wording fix"), and no other verb could change it, so an answer-shaped
    or mis-chosen name was permanent (critique F5; plan section 1.2 item 6: the held ADA
    text says "turning space" and not "turning circle"). This is that vocabulary
    decision, with its warrant required, exactly one of:

      --from-form F         an ATTESTED member form of THIS term (instrument or other_source,
                            not NARROWER or BROADER) whose text is the new label: the stored
                            pick of the name shown when several English instruments name the
                            concept differently (T-028; OD-38, owner 2026-11-12: "First recorded,
                            until a named judge picks; the pick is recorded with its reason");
      --from-observation N  the new name comes from a phrase a source USES, in the
                            source's own language (owner E1, 2026-11-06: a concept first
                            met outside English is named by that phrase), whose latest adjudication names
                            THIS term, whose surface form
                            contains the new name (the 2026-09-09 rule, kept by the owner
                            on 2026-10-09: names come from observed phrases);
      --ruling-quote "..."  or from the owner's own words, quoted verbatim and found
                            exactly once in references/project-standards.md, containing
                            the new name.
    Every route names its --judge (who picked) beside the --reason (OD-38).

    Nothing else moves: parameters, adjudications and extractions point at term_id, so the
    name is reached, never copied (rule 5). The label is not a form (OD-03), so the former
    label is NOT written into term_aliases and no AMENDED trailer is appended to scope_note
    (the owner's schema-shape statement of 2026-11-06: a correction appended to a note is a fact
    in the wrong cell): one term_label_picks row holds the former label, the route's one warrant (the
    form, or the ruling quote; --from-observation's warrant is this term's form holding the observed
    phrase, and the observation's source is kept as ref_id, provenance only, OD-71),
    the judge and the reason. No other term may hold the new name, as a label or as an attested
    English form (_name_holder); a seed never refuses (E4).

    REFUSES: no judge; neither or several warrants; a value-bearing name (_VALUE_BEARING, as
    add-term); a quote not exactly once in the ledger or not containing the name; an observation
    whose latest adjudication does not name this term, or that does not contain the name; a form
    that is not an attested member form of this term or whose text is not the name; a name another
    term holds.
    """
    new = (canonical_en or "").strip()
    if not new:
        raise Refusal("rename-term: --canonical-en is required: a term is its name.")
    reason = dbcore.require_reason(reason, term_id)
    judge = (judge or "").strip()
    if not judge:
        raise Refusal("rename-term: --judge is required: who picked this label (OD-38, owner 2026-11-12: "
                      "the pick is recorded with its reason, and a pick names its judge). Nothing was written.")
    if (from_observation is not None) + bool((ruling_quote or "").strip()) + (from_form is not None) != 1:
        raise Refusal(
            "rename-term: give exactly one warrant for the new name -- --from-form F (an attested "
            "form of this term), --from-observation N (a phrase an admitted source uses) or "
            "--ruling-quote '<the owner's words>' (found once in references/project-standards.md). "
            "A name with no warrant is a name typed by hand, which the 2026-09-09 rule forbids.")
    vb = _VALUE_BEARING_NAME.search(new)
    if vb:
        raise Refusal(
            f"rename-term: {new!r} carries a number, a comparator or a min/max word "
            f"({vb.group(0)!r}), so it "
            f"states a determination in its own name -- the item-layer defect "
            f"(DR-2026-08-19 section 1.1). Name the quantity, never its value.")
    if ruling_quote:
        dbcore.require_ledger_quote_once(ruling_quote, "rename-term: the --ruling-quote",
                                         "That ties this rename to one ruling.")
        if new.lower() not in dbcore.normalise_quote_text(ruling_quote).lower():
            raise Refusal(f"rename-term: the quoted ruling does not contain {new!r}; the "
                          f"words that authorise a name must say it.")
    with connect(dry_run) as conn:
        term = conn.execute("SELECT term_id, canonical_en FROM terms "
                            "WHERE term_id = ?", (term_id,)).fetchone()
        if term is None:
            raise Refusal(f"rename-term: {term_id!r}: no such term.")
        old = term["canonical_en"]
        if old == new:
            return {"term_id": term_id, "changed": False, "dry_run": dry_run}
        screen = _name_holder(conn, new, "EN", exclude_term=term_id)
        for clash in screen["clashes"]:
            if clash["kind"] == "label":
                raise Refusal(f"rename-term: {new!r} is already the name of {clash['term_id']}. "
                              f"Two terms with one name are one concept twice; that is a merge "
                              f"(db.py merge-parameter), not a rename. Nothing was written.")
            raise Refusal(f"rename-term: {new!r} is an alias ({clash['detail']}, form {clash['form_id']}) of "
                          f"{clash['term_id']}, attested. A name another term answers to would make "
                          f"one phrase point at two concepts. Nothing was written.")
        if from_form is not None:
            form = conn.execute("SELECT form_id, alias, alias_type, attestation, language FROM term_aliases "
                                "WHERE form_id = ? AND term_id = ?", (from_form, term_id)).fetchone()
            if (form is None or form["attestation"] not in dbcore.ATTESTED_FORMS
                    or form["alias_type"] in _non_member_types(conn)):
                raise Refusal(f"rename-term: form {from_form} is not an attested member form of {term_id} "
                              f"(instrument or other_source, not NARROWER or BROADER): a label is picked from "
                              f"the forms a source uses for this concept. Nothing was written.")
            if form["language"].upper() != "EN":
                raise Refusal(f"rename-term: form {from_form} is a {form['language']!r} form; canonical_en is "
                              f"the concept's English label, so a label is picked only from an English form "
                              f"(a form of another language is shown by v_term_names under E1, never copied into "
                              f"the label cell). Attest the English form an instrument uses (db.py add-alias) and "
                              f"pick that, or keep the label. Nothing was written.")
            if form["alias"] != new:
                raise Refusal(f"rename-term: form {from_form} reads {form['alias']!r}, not {new!r}: a label "
                              f"picked from a form is that form's text. Nothing was written.")
        elif from_observation is not None:
            obs = conn.execute("SELECT observation_id, ref_id, surface_form, language "
                               "FROM observed_terms WHERE observation_id = ?",
                               (from_observation,)).fetchone()
            if obs is None:
                raise Refusal(f"rename-term: observation {from_observation}: no such "
                              f"observed term.")
            if not _names_term(conn, from_observation, term_id):
                raise Refusal(
                    f"{_not_named_msg(conn, 'rename-term', from_observation, term_id)} "
                    f"If the source's phrase does name THIS concept, judge it: db.py adjudicate-term "
                    f"--observation-id {from_observation} --outcome NAMES-EXISTING --term-id {term_id} "
                    f"--rationale ... --session ... (a later adjudication is the standing one), then rename "
                    f"from it. Nothing was written.")
            if not _retrieval_log().phrase_in_quote(new, obs["surface_form"]):
                raise Refusal(
                    f"rename-term: {new!r} is not in the observed phrase "
                    f"{obs['surface_form']!r}. A name taken from a source is the source's "
                    f"words. Nothing was written.")
            # OD-71 (owner 2026-11-18): the pick's warrant is the base's own -- the form this term holds
            # with the observed phrase in its language; the observation's source is kept as ref_id,
            # provenance only, which no check reads.
            held = conn.execute("SELECT form_id, alias_type FROM term_aliases WHERE term_id = ? AND alias = ? "
                                "AND upper(language) = upper(?) ORDER BY form_id",
                                (term_id, obs["surface_form"], obs["language"] or "EN")).fetchall()
            held = [h["form_id"] for h in held if h["alias_type"] not in _non_member_types(conn)]
            if not held:
                raise Refusal(
                    f"rename-term: {term_id} holds no form {obs['surface_form']!r} "
                    f"({obs['language'] or 'EN'}). A label pick rests on a form the base holds (OD-71, "
                    f"2026-11-18: the base grounds itself): record the phrase first (db.py add-alias "
                    f"--observation-id {from_observation}), then rename from it. Nothing was written.")
            from_form = held[0]
        stamp = dbcore.now()
        pick = {"term_id": term_id, "former_label": old, "form_id": from_form,
                "ruling_quote": ruling_quote.strip() if ruling_quote else None,
                "ref_id": obs["ref_id"] if from_observation is not None else None,
                "judge": judge, "reason": reason}
        pick.update(dbcore.stamp_for(conn, "term_label_picks", session))
        pick_id = conn.execute(f"INSERT INTO term_label_picks ({','.join(pick)}) "
                               f"VALUES ({','.join('?' * len(pick))})", list(pick.values())).lastrowid
        sets = {"canonical_en": new}
        sets.update(_updated(conn, "terms", session, stamp))
        conn.execute("UPDATE terms SET " + ", ".join(f"{k} = ?" for k in sets)
                     + " WHERE term_id = ?", list(sets.values()) + [term_id])
        return {"term_id": term_id, "was": old, "now": new, "pick_id": pick_id, "judge": judge,
                "changed": True, "seed_matches": _seed_matches(screen), "dry_run": dry_run}


#: The one seed value the writer WITHHOLDS (OR-17: "the model may not generate its own phrases,
#: names or aliases"). The column, the fill and the audit keep the value for the rows that carry
#: it; only the writer refuses it, until the owner rules whether a model-made search aid may be
#: written at all. To reverse: set this to None.
_SEED_WITHHELD = "model_seed"

#: The regulatory stratum's bound is dbcore.REGULATORY_FROM_TIER (governance/tier-system.md, T4 to T6).


def _regulatory_pairs():
    """The (evidence_type, scope) pairs the tier ladder derives to the regulatory stratum --
    read from schemas.tier_derivation.TIER_MAP, never listed here."""
    from schemas.tier_derivation import TIER_MAP  # noqa: E402
    return {k for k, tier in TIER_MAP.items() if tier >= dbcore.REGULATORY_FROM_TIER}


def _check_base_locator(verb, required, source_url, source_page, source_line, source_clause,
                        prefix=""):
    """The base route's refusals before the database is read, one home for add-alias and add-term
    --first-form (T-028) and the quantity-kind warrant (T-083, its flags spelled with `prefix`): the named
    flags present, a page or a clause, no blank locator part, an http(s) URL with a host and no whitespace,
    a line of 1 or more. Returns the trimmed URL, page and clause (a blank locator part is no locator:
    trimmed, then refused by name)."""
    source_url, source_page, source_clause = ((v.strip() if isinstance(v, str) else v)
                                              for v in (source_url, source_page, source_clause))
    missing = [f for f, v in required if not (v.strip() if isinstance(v, str) else v)]
    if missing:
        raise Refusal(f"{verb}: the base route needs {', '.join(missing)}. Nothing was written.")
    if not (source_page or source_clause):
        raise Refusal(f"{verb}: the base route needs --source-page or --source-clause: the "
                      "locator is the warrant, and a URL alone does not say where the form "
                      "is used. Nothing was written.")
    for flag, v in ((f"--{prefix}source-page", source_page), (f"--{prefix}source-clause", source_clause)):
        if v is not None and not v:
            raise Refusal(f"{verb}: {flag} is blank. Give the page or clause, or omit it.")
    if source_url is not None and not re.fullmatch(r"https?://[^/\s]\S*", source_url):
        raise Refusal(f"{verb}: --{prefix}source-url {source_url!r} is not an http(s) URL with a host "
                      f"and no whitespace.")
    if source_line is not None and source_line < 1:
        raise Refusal(f"{verb}: --{prefix}source-line is a line number, 1 or more.")
    return source_url, source_page, source_clause


def _lang_jur_pair(conn, language, jurisdiction, verb, flag="--language"):
    """(language in term_aliases' own letter case, the map's jurisdiction or None) for a base or seed
    form, or a Refusal: lang_jur_map is the vocabulary of research languages and their pairs, compared
    case-insensitively. One home for add-alias and add-term --first-form (T-028)."""
    _check_language(conn, language, "alias", flag)
    want_j = jurisdiction.strip().upper() if jurisdiction else None
    pairs = conn.execute("SELECT jurisdiction FROM lang_jur_map WHERE upper(language) = ? "
                         "AND (? IS NULL OR upper(jurisdiction) = ?)",
                         ((language or "").strip().upper(), want_j, want_j)).fetchall()
    if not pairs:
        raise Refusal(
            f"{verb}: lang_jur_map holds no pair for language {language!r}"
            + (f" and jurisdiction {jurisdiction!r}" if jurisdiction else "")
            + ". The map is the vocabulary of research languages and the "
              "jurisdictions each is owed in; a pair is added there, not at the form. "
              "Nothing was written.")
    return _alias_language(conn, language.strip()), (pairs[0][0] if jurisdiction else None)


def _observed_source(conn, observation_id, attestation, verb):
    """The observation route's reading of a form, one home for add-alias and add-term
    --from-observation (T-028): the observation joined to its source, and the refusal of
    `instrument` for a source outside the regulatory stratum (derived from the tier ladder)."""
    obs = conn.execute(
        "SELECT o.observation_id, o.ref_id, o.surface_form, o.language, o.locator, "
        "o.context_quote, o.notes, e.jurisdiction, e.tier, e.evidence_type, e.scope "
        "FROM observed_terms o "
        "JOIN evidence_sources e ON e.ref_id = o.ref_id WHERE o.observation_id = ?",
        (observation_id,)).fetchone()
    if obs is None:
        raise Refusal(f"{verb}: observation {observation_id}: no such observed term.")
    if attestation == "instrument" and (obs["evidence_type"], obs["scope"]) not in _regulatory_pairs():
        raise Refusal(
            f"{verb}: --attestation instrument needs a source in the regulatory "
            f"stratum (a code, national framework or international standard); "
            f"{obs['ref_id']} is tier {obs['tier']}, evidence_type "
            f"{obs['evidence_type']!r}. Use other_source (the default), or the base "
            f"route with the instrument's own URL and clause. Nothing was written.")
    return obs


def _observed_quote(obs, verb):
    """(note, None) when the observation's quote contains its phrase and is in a file saved for its
    source (or carries VERBATIM-EXEMPT), else (None, the refusal's text). One standard for an attested
    form read from an observation: add-alias refuses on the text; add-term --from-observation writes
    the form `unrecorded` and says so (T-028)."""
    oid = obs["observation_id"]
    quote = obs["context_quote"] or ""
    kind, where, inside = _retrieval_log().classify_observation(
        obs["surface_form"], quote, obs["notes"], obs["ref_id"])
    if not quote.strip() or not inside:
        return None, (
            f"{verb}: observation {oid} carries no context quote that "
            f"contains its phrase, so nothing attests the phrase was seen. Observe the "
            f"sighting again with --locator and --context-quote (db.py observe-term), "
            f"adjudicate it, and alias from that observation.")
    if kind not in ("scoped", "exempt"):
        return None, (
            f"{verb}: observation {oid}'s quote is not in a file saved for "
            f"{obs['ref_id']} ({where}), so 'source-attested' would be untrue. Register "
            f"the source's text (scripts/research/full_text.py) and observe the sighting "
            f"from it, or record why no artefact can carry it (observe-term "
            f"--verbatim-exempt). Nothing was written.")
    return (f"source-attested: observation {oid}, {obs['ref_id']} at "
            f"{obs['locator']!r}; " + (f"quote verified in {where.split(',')[0]}"
                                      if kind == "scoped" else
                                      "the observation's quote is VERBATIM-EXEMPT")), None


def add_alias(term_id: str, observation_id: int, alias_type: str, session: str,
              dry_run: bool = False, *, alias: str = None, language: str = None,
              jurisdiction: str = None, source_url: str = None, source_page: str = None,
              source_line: int = None, source_clause: str = None,
              attestation: str = None, seed: str = None, approval_ref: str = None,
              usage_type: str = None):
    """Record an OCCURRENCE of a form of a term and HOW IT IS ATTESTED. Exactly one route per call:

      observation   --observation-id N [--attestation instrument|other_source]
                    the phrase an admitted source uses (default other_source: that a
                    source used it is read; `instrument` needs the source to belong to the
                    regulatory stratum, derived from the tier ladder);
      base          --alias T --language XX --jurisdiction YY --source-url U
                    (--source-page P | --source-clause C) [--source-line N]
                    --attestation instrument|other_source
                    a form read where no observation exists; the locator is the warrant
                    and created_by_session the judge (no rationale column, T-026);
      seed          --alias T --language XX [--jurisdiction YY] --seed owner_supplied
                    --approval-ref "<a dated ledger heading naming the alias>"
                    a search aid with no locator, never vocabulary (E4). `--seed model_seed`
                    is REFUSED (OR-17, see _SEED_WITHHELD).
    `--usage-type` (the column's CHECK) types the form's usage on any route.

    `term_aliases` had no writer at all (critique F5), so a new language alias had no
    sanctioned path. Aliases are a reading aid, never evidence (catalogue-plan-v2 section
    3.9). NOTHING IS TYPED THAT THE MACHINE CAN READ (CLAUDE.md rule 8): on the observation
    route the alias IS the observation's surface form, its language the observation's (in
    term_aliases' own letter case, measured by _alias_language) and its jurisdiction the
    source's; the operator chooses only the alias type, from the column's CHECK. The base
    route has no observation to read, so it names them, and the pair must be one
    lang_jur_map holds.

    OCCURRENCES, PROMOTION AND NO DOWNGRADE (T-028: one row per occurrence, keyed by form_id).
    The FIRST attested occurrence of a text this term holds as a seed (model_seed,
    owner_supplied or unrecorded, with no observation or this one) PROMOTES that row in place
    (attestation and pointer or locator set, type and history kept, updated_by_session set to
    this session); no second row. It is REFUSED when its type is TRANSLATION or DEPRECATED
    (the routes refuse those for a new row; the legacy type must be typed first, T-107) or
    when its jurisdiction is not NULL and not the attesting source's or the supplied one (a
    seed's unrecorded jurisdiction is not laundered into an attested row). A further
    occurrence (another observation, jurisdiction or locator) is a NEW row; no attested row is
    ever re-attested, and the same occurrence twice is refused. The seed route refuses any
    held row.

    REFUSES: neither or several routes; an alias type outside the CHECK, DEPRECATED
    (rename-term's record, now retired: a former label lives in term_label_picks), TRANSLATION (a
    source's own phrase is not a rendering of the English one, R11) or DOMAIN (a usage, typed with
    --usage-type); a usage type outside the CHECK; an unknown term or observation; an observation
    whose latest adjudication does not name this term, whose phrase is not inside its quote, or
    whose quote is not in a file saved for its source (unless VERBATIM-EXEMPT); `instrument` for a
    source outside the regulatory stratum; a base route with no locator, a blank locator part, a URL
    that is not http(s)://host with no whitespace, a pair lang_jur_map lacks, or an attestation
    outside instrument|other_source; a seed route with a locator or an attestation, a seed
    that is an attestation, `model_seed`, or `owner_supplied` with no ledger heading naming
    the alias (a Delegated resolution is refused). The observation route also writes a
    `source-attested` note, a human-readable record; the audit reads the typed column first.
    """
    base = alias is not None and seed is None
    routes = (observation_id is not None) + base + (seed is not None)
    if routes != 1 or (seed is not None and alias is None):
        raise Refusal(
            "add-alias: give exactly one route -- --observation-id N (a phrase an admitted "
            "source uses); --alias T --language XX --jurisdiction YY --source-url U "
            "(--source-page P | --source-clause C) --attestation instrument|other_source "
            "(a form read where no observation exists); or --alias T --language XX "
            "--seed owner_supplied --approval-ref '<ledger heading>' (a search aid, no "
            "locator). Nothing was written.")
    route = "observation" if observation_id is not None else "base" if base else "seed"
    # a blank locator part is no locator: trimmed here, refused by name below
    source_url, source_page, source_clause = ((v.strip() if isinstance(v, str) else v)
                                              for v in (source_url, source_page, source_clause))
    locator = {"source_url": source_url, "source_page": source_page,
               "source_line": source_line, "source_clause": source_clause}
    given = [f"--{k.replace('_', '-')}" for k, v in locator.items() if v is not None]
    if route == "observation":
        stray = given + [f for f, v in (("--language", language),
                                        ("--jurisdiction", jurisdiction)) if v is not None]
        if stray:
            raise Refusal(f"add-alias: {', '.join(stray)} with --observation-id: the phrase, "
                          f"language, jurisdiction and locator are read from the observation, "
                          f"not typed. Nothing was written.")
        attestation = attestation or "other_source"
    elif route == "seed":
        if given or attestation is not None:
            raise Refusal(f"add-alias: {', '.join(given + (['--attestation'] if attestation else []))} "
                          f"with --seed: a seed carries no locator and no attestation. A form "
                          f"read in an instrument or another source takes the base route.")
        if seed in (*dbcore.ATTESTED_FORMS, "unrecorded"):
            raise Refusal(f"add-alias: --seed {seed}: an attestation needs a locator (the base "
                          f"route); a seed is a search aid with none. Nothing was written.")
        if seed == _SEED_WITHHELD:
            raise Refusal(
                f"add-alias: --seed {seed} is withheld (OR-17: the model may not generate its "
                f"own phrases, names or aliases). Whether a model-made search aid may be "
                f"written at all is an open owner question; the column and the existing rows "
                f"keep the value. An owner-supplied seed takes --seed owner_supplied "
                f"--approval-ref. Nothing was written.")
        if approval_ref is None or not approval_ref.strip():
            raise Refusal("add-alias: --seed owner_supplied needs --approval-ref, the dated `## ` "
                          "heading of the ledger entry that records the owner supplying this "
                          "alias; an owner-supplied seed with no recorded owner statement is "
                          "a model's. Nothing was written.")
        approval_ref = approval_ref.strip()
        if not re.search(r"\d{4}-\d{2}-\d{2}", approval_ref):
            raise Refusal(f"add-alias: --approval-ref {approval_ref!r} carries no date. Give the "
                          f"dated `## ` heading of the approving ledger entry.")
        n = dbcore.ledger_heading_count(approval_ref)
        if n != 1:
            raise Refusal(f"add-alias: --approval-ref {approval_ref!r} is the heading of {n} "
                          f"ledger entries; it must be exactly one. Nothing was written.")
        if approval_ref.startswith(dbcore.LEDGER_DELEGATED_PREFIX):
            raise Refusal(f"add-alias: --approval-ref {approval_ref!r} is a delegated resolution "
                          f"(a model's), not the owner's words. Nothing was written.")
        if not dbcore.ledger_entry_names(approval_ref, alias.strip()):
            raise Refusal(f"add-alias: the ledger entry {approval_ref!r} does not name "
                          f"{alias.strip()!r}. Record the owner supplying this alias in a dated "
                          f"entry that names it, then give that entry's heading.")
    elif approval_ref is not None:
        raise Refusal("add-alias: --approval-ref belongs to --seed owner_supplied. Nothing was written.")
    if attestation is not None and route != "seed" and attestation not in dbcore.ATTESTED_FORMS:
        raise Refusal(f"add-alias: --attestation {attestation!r}: a form read in a source is "
                      f"instrument (a code, standard or statute uses it) or other_source. A seed "
                      f"takes --seed. Nothing was written.")
    if route == "base":
        source_url, source_page, source_clause = _check_base_locator(
            "add-alias", (("--language", language), ("--jurisdiction", jurisdiction),
                          ("--source-url", source_url), ("--attestation", attestation)),
            source_url, source_page, source_line, source_clause)
        locator = {"source_url": source_url, "source_page": source_page,
                   "source_line": source_line, "source_clause": source_clause}
    with connect(dry_run) as conn:
        dbcore.check_declared(conn, "term_aliases", "alias_type", alias_type,
                              "add-alias --alias-type")
        if alias_type == "DEPRECATED":
            raise Refusal("add-alias: DEPRECATED marks a former canonical name, which no writer records "
                          "as a form any more: rename-term keeps the former label in term_label_picks. "
                          "A phrase a source uses is a live alias.")
        if alias_type == "TRANSLATION":
            raise Refusal("add-alias: TRANSLATION frames a phrase as a rendering of the "
                          "English one. A phrase a source uses is its own jurisdiction's term "
                          "(R11, no back-translation): record it as SYNONYM, NARROWER or "
                          "BROADER.")
        if alias_type == "DOMAIN":
            raise Refusal("add-alias: DOMAIN joins a relation with a usage. Record the relation as "
                          "SYNONYM, NARROWER or BROADER and the usage in its own cell with --usage-type "
                          "(the column's CHECK). Nothing was written.")
        if usage_type is not None:
            dbcore.check_declared(conn, "term_aliases", "usage_type", usage_type, "add-alias --usage-type")
        dbcore.check_declared(conn, "term_aliases", "attestation", attestation or seed,
                              "add-alias --attestation/--seed")
        if not dbcore.exists(conn, "terms", "term_id", term_id):
            raise Refusal(f"add-alias: {term_id!r}: no such term.")
        obs, note = None, None
        if route == "base":
            _refuse_declined_phrase(conn, alias, language, term_id, "add-alias")
        if route == "observation":
            obs = _observed_source(conn, observation_id, attestation, "add-alias")
            if not _names_term(conn, observation_id, term_id):
                raise Refusal(
                    f"{_not_named_msg(conn, 'add-alias', observation_id, term_id)} "
                    f"An alias says the source's phrase names THIS concept, which is "
                    f"a judgement: db.py adjudicate-term --observation-id {observation_id} "
                    f"--outcome NAMES-EXISTING --term-id {term_id} --rationale ... first.")
            note, problem = _observed_quote(obs, "add-alias")
            if problem:
                raise Refusal(problem)
            text, lang, jur = obs["surface_form"], _alias_language(conn, obs["language"] or "EN"), obs["jurisdiction"]
        else:
            text = alias.strip()
            if not text:
                raise Refusal("add-alias: --alias is empty. Nothing was written.")
            # lang_jur_map is the vocabulary of research languages and their pairs; compared
            # case-insensitively, the same refusal add-term --first-form gives (T-028).
            lang, jur = _lang_jur_pair(conn, language, jurisdiction, "add-alias")
        rows = conn.execute("SELECT form_id, alias_type, observation_id, attestation, jurisdiction, "
                            "source_url, source_page, source_line, source_clause, notes FROM term_aliases "
                            "WHERE term_id = ? AND alias = ? AND language = ? ORDER BY form_id",
                            (term_id, text, lang)).fetchall()
        this = {"jurisdiction": jur, "observation_id": observation_id if route == "observation" else None,
                **(locator if route == "base" else {k: None for k in locator})}

        def how(h):
            return (f"attested by observation {h['observation_id']}"
                    if h["observation_id"] is not None and h["attestation"] in dbcore.ATTESTED_FORMS else
                    f"attested as {h['attestation']}" + (f" at {h['source_url']}" if h["source_url"] else "")
                    if h["attestation"] in dbcore.ATTESTED_FORMS else
                    f"held as {h['attestation']}")
        if route == "seed" and rows:
            raise Refusal(f"add-alias: {term_id} already holds {text!r} ({lang}) as {rows[0]['alias_type']}, "
                          f"{how(rows[0])}. A seed is never written beside a form the term holds. "
                          f"Nothing was written.")
        same = [h for h in rows if h["attestation"] in dbcore.ATTESTED_FORMS
                and all(h[k] == v for k, v in this.items())]
        if same:
            raise Refusal(f"add-alias: {term_id} already holds {text!r} ({lang}) as {same[0]['alias_type']}, "
                          f"{how(same[0])}: that occurrence is recorded (form {same[0]['form_id']}). The same "
                          f"occurrence is not written twice, and a held row is never re-attested; another "
                          f"source, jurisdiction or locator is a new occurrence. Nothing was written.")
        held = next((h for h in rows if h["attestation"] not in dbcore.ATTESTED_FORMS
                     and h["observation_id"] in (None, this["observation_id"])), None)
        if held and held["alias_type"] in ("TRANSLATION", "DEPRECATED"):
            raise Refusal(f"add-alias: {term_id} holds {text!r} ({lang}) with the legacy type "
                          f"{held['alias_type']}, which no route writes for a new row. Promoting "
                          f"it would attest a back-translation or a former name as a source's "
                          f"own phrase; the legacy type is typed first (T-107). Nothing "
                          f"was written.")
        if held and held["jurisdiction"] is not None and held["jurisdiction"] != jur:
            raise Refusal(f"add-alias: {term_id} holds {text!r} ({lang}) for jurisdiction "
                          f"{held['jurisdiction']!r}; the attesting source's is {jur!r}. A held "
                          f"jurisdiction is neither overwritten nor kept under a source of "
                          f"another or no jurisdiction. Nothing was written.")
        others = [r[0] for r in conn.execute(
            "SELECT DISTINCT term_id FROM term_aliases WHERE alias = ? AND language = ? "
            "AND term_id <> ?", (text, lang, term_id))]
        seeds = _seed_matches(_name_holder(conn, text, lang, exclude_term=term_id))
        # what this route sets on the row besides the type and the stamp
        sets = {"attestation": attestation or seed,
                **({"observation_id": observation_id} if route == "observation" else {}),
                **(locator if route == "base" else {}),
                **({"usage_type": usage_type} if usage_type is not None else {})}
        if held:
            # A seeded or unrecorded form whose text a source uses is PROMOTED in place: the pointer
            # or locator is attached and the held row's type and history stay. updated_* name the
            # promoting session (created_* stay the seed's).
            upd = dict(sets, jurisdiction=jur, updated_at=dbcore.now(), updated_by_session=session)
            if note:
                upd["notes"] = (held["notes"] + "; " if held["notes"] else "") + note
            conn.execute("UPDATE term_aliases SET " + ", ".join(f"{k} = ?" for k in upd)
                         + " WHERE form_id = ?", [*upd.values(), held["form_id"]])
            return {"term_id": term_id, "alias": text, "language": lang, "route": route,
                    "form_id": held["form_id"], "promoted": True, "alias_type_kept": held["alias_type"],
                    "attestation": sets["attestation"], "also_an_alias_of": others,
                    "seed_matches": seeds, "dry_run": dry_run}
        row = {"term_id": term_id, "alias": text, "language": lang, "alias_type": alias_type,
               "jurisdiction": jur, **sets, "notes": note}
        row.update(dbcore.stamp_for(conn, "term_aliases", session))
        cur = conn.execute(f"INSERT INTO term_aliases ({','.join(row)}) "
                           f"VALUES ({','.join('?' * len(row))})", list(row.values()))
        out = {"term_id": term_id, "alias": text, "language": lang, "route": route,
               "form_id": cur.lastrowid, "alias_type": alias_type, "jurisdiction": jur,
               "attestation": sets["attestation"], "also_an_alias_of": others,
               "seed_matches": seeds, "dry_run": dry_run}
        if route == "seed":
            out["approval_ref"] = approval_ref        # printed, not stored: the table has no column for it
        return out


def _decision_reference(ref: str) -> str:
    """A decision reference that resolves, or a Refusal naming the two accepted forms.

    Either a decision record under decisions/ that exists, or an owner ruling quoted
    exactly once in the ledger, written `references/project-standards.md :: "<quote>"`
    (the form dispose-adversarial-finding's OWNER-RULED disposition reads).
    """
    ref = (ref or "").strip()
    m = dbcore.LEDGER_REF_RE.match(ref)
    if m:
        dbcore.require_ledger_quote_once(m.group(1), "--decision-ref: the quote")
        return ref
    path = dbcore.resolve_under(dbcore.REPO_ROOT / "decisions", ref) if ref else None
    if path is not None and path.is_file():
        return ref
    raise Refusal(
        "--decision-ref must name the decision that reverses the declination: a decision "
        "record that exists under decisions/ (decisions/DR-....md), or an owner ruling as "
        "'references/project-standards.md :: \"<verbatim quote>\"', found once. Reversing "
        "a declination is a recorded decision (governance/decision-protocol.md), not an "
        f"edit. Got {ref!r}.")


def revoke_declination(term_id: str, reason: str, decision_ref: str, session: str,
                       dry_run: bool = False):
    """Revoke a declination: the term may be promoted after all, unless its domain is one add-parameter
    refuses (dbcore.NON_QUANTITY_DOMAINS), in which case the domain is corrected first (T-010). The row stays.

    Migration 101 shipped no un-decline verb, "nothing reads an un-decline yet". The
    reader now exists: the cohort's vocabulary review (catalogue-plan-v2 section 3.4),
    which may find a declined term is a quantity after all. Retire in place (owner
    2026-09-16): revoked_at / revoked_by_session / revocation_reason are set (migration
    104) and every reader treats a revoked declination as absent -- add-parameter's
    declined-term refusal (its domain refusal, T-010, still applies), research_batch_dod R16's 'disposed', the adversarial skill's
    declination query.

    REFUSES: a blank reason; a decision reference that does not resolve
    (_decision_reference); a term with no declination; one already revoked.
    KNOWN LIMIT, stated: one declination row per term (the PRIMARY KEY), so a revoked
    declination cannot be followed by a second one; decline-parameter says so.
    """
    reason = dbcore.require_reason(
        reason, term_id, why="A revocation that cannot say why cannot be contested.")
    ref = _decision_reference(decision_ref)
    with connect(dry_run) as conn:
        row = conn.execute("SELECT reason, created_by_session, revoked_at, "
                           "revoked_by_session FROM parameter_declinations "
                           "WHERE term_id = ?", (term_id,)).fetchone()
        if row is None:
            raise Refusal(f"revoke-declination: {term_id} is not declined. Nothing was "
                          f"written.")
        if row["revoked_at"]:
            raise Refusal(f"revoke-declination: {term_id}'s declination was already "
                          f"revoked by {row['revoked_by_session']} at {row['revoked_at']}. "
                          f"Nothing was written.")
        stamp = dbcore.now()
        conn.execute("UPDATE parameter_declinations SET revoked_at = ?, "
                     "revoked_by_session = ?, revocation_reason = ? WHERE term_id = ?",
                     (stamp, session, f"{reason} (decision: {ref})", term_id))
        return {"term_id": term_id, "revoked": True, "declination_was": row["reason"],
                "decision": ref, "dry_run": dry_run}


_ITEM_ASIDE = re.compile(r"\s*[(\[].*?(?:[)\]]|$)")   # an unclosed aside is stripped to the end


def _item_subject(db_path, rowid: int):
    """An old item's name with its parenthetical and bracketed text removed (its values and
    its merge notes), or None. Owner 2026-11-06: the 93 item subjects are admitted
    "with stripped values" and with their codes removed; the pointer is the row number."""
    con = sqlite3.connect(f"file:{db_path}?mode=ro&immutable=1", uri=True)
    try:
        row = con.execute("SELECT name FROM items WHERE rowid = ?", (rowid,)).fetchone()
    finally:
        con.close()
    return _ITEM_ASIDE.sub("", row[0]).strip() if row else None


def _resolve_catalogue_entry(catalogue: str, entry_ref: str) -> str:
    """Prove `entry_ref` names an entry in the catalogue file; return how it resolved.

    The catalogue value IS the file path (terms.catalogue's CHECK), so this reads
    the file the CHECK names, dispatching on its format. A format with no resolver here
    is refused: adding a catalogue is a schema change and an owner ruling, and its
    resolver arrives with it.
    """
    path = dbcore.REPO_ROOT / catalogue
    if not path.is_file():
        raise Refusal(f"--catalogue {catalogue!r}: the file is not in this checkout.")
    if path.suffix == ".md":
        if entry_ref.startswith("["):
            raise Refusal(f"--entry-ref {entry_ref!r}: a bracketed value is the registry's "
                          f"template placeholder, not an entry.")
        needle = f'standard_cited: "{entry_ref}"'
        if needle not in path.read_text(encoding="utf-8"):
            raise Refusal(f"--entry-ref {entry_ref!r}: no registry entry in {catalogue} "
                          f"reads {needle}. Give the entry's standard_cited value exactly.")
        return f"{catalogue} {needle}"
    if path.suffix == ".json":
        entries = json.loads(path.read_text(encoding="utf-8"))
        if not any(isinstance(e, dict) and e.get("ref_id") == entry_ref for e in entries):
            raise Refusal(f"--entry-ref {entry_ref!r}: no entry in {catalogue} has that "
                          f"ref_id. Give the entry's ref_id exactly.")
        return f"{catalogue} ref_id {entry_ref}"
    if path.suffix == ".db":
        m = re.fullmatch(r"terms:(TERM-\d+)", entry_ref)
        mi = re.fullmatch(r"items:(\d+)", entry_ref)
        if not (m or mi):
            raise Refusal(
                f"--entry-ref {entry_ref!r}: the pre-reset corpus is a permitted catalogue "
                f"for its TERMS (terms:<TERM-ID>) and, since the owner's 2026-11-06 ruling, "
                f"its item subjects by row number (items:<rowid>). An item CODE is not an "
                f"entry reference: no old item code may reach a live row, and the item layer "
                f"stays deleted (2026-09-01). The old Part 4 item names were not selected "
                f"on 2026-10-09 and are admitted only as that ruling states.")
        if mi:
            subject = _item_subject(path, int(mi.group(1)))
            if subject is None:
                raise Refusal(f"--entry-ref {entry_ref!r}: no such item subject.")
            return f"{catalogue} {entry_ref} ({subject!r})"
        con = sqlite3.connect(f"file:{path}?mode=ro&immutable=1", uri=True)
        try:
            hit = con.execute("SELECT canonical_en FROM terms WHERE term_id = ?",
                              (m.group(1),)).fetchone()
        finally:
            con.close()
        if hit is None:
            raise Refusal(f"--entry-ref {entry_ref!r}: no such term in {catalogue}.")
        return f"{catalogue} {entry_ref} ({hit[0]!r})"
    raise Refusal(f"--catalogue {catalogue!r}: no resolver for a {path.suffix} catalogue. "
                  f"Adding a catalogue is a schema change and an owner ruling, and its "
                  f"resolver comes with it.")


def mint_term_from_catalogue(catalogue: str, entry_ref: str, canonical_en: str,
                             definition: str, approval_ref: str,
                             session: str, domain: str = None, scope_note: str = None,
                             dry_run: bool = False):
    """Mint a term from a PERMITTED catalogue on the owner's recorded approval.

    THE OWNER'S D3 ANSWER, 2026-10-09. "D3 keep the rule" (names that come out of
    research come from observed phrases, add-term --from-observation), then "D3 for
    parameter terms? it can be pulled from previous catalogues of entries for
    prepopulating", and, from listed options, the catalogues "Code and standards
    registries" and "Old corpus terms" (NOT the old Part 4 item names) and the guard
    "Screen, then you approve". insert_term refuses to mint without an observation, so
    this is the second route, and it is narrow by construction:

      SCREEN: canonical_en with no digit, comparator or min/max word (_VALUE_BEARING, the
      add-term guard) and no [A-Z]-NN item code; a definition with no value either; not a
      label or attested English form any term already holds (_name_holder; a seed never
      refuses, E4); and an entry_ref that resolves inside the catalogue file
      (_resolve_catalogue_entry).
      APPROVE: a pointer to the ledger entry that records the owner's approval, its dated
      `## ` heading, occurring EXACTLY ONCE in references/project-standards.md. That proves
      the entry exists and is unambiguous. It does NOT prove the entry approves this name,
      or that the name appears in the entry_ref: neither is compared, and the owner's
      "Screen, then you approve" step (ledger 2026-10-09) is a process step no code checks.

    The catalogue, the entry and the approval pointer are written on the term row itself
    (terms.catalogue, catalogue_entry_ref, catalogue_approval_ref; RULINGS R25). No
    adjudication row is written: there is no observation to adjudicate, and the three
    columns are this term's provenance instead. validate_parameters P2 re-checks the
    approval pointer.
    """
    canonical_en = (canonical_en or "").strip()
    definition = (definition or "").strip()
    entry_ref = (entry_ref or "").strip()
    approval_ref = re.sub(r"^##\s+", "", (approval_ref or "").strip())
    for flag, val in (("--canonical-en", canonical_en), ("--definition", definition),
                      ("--entry-ref", entry_ref), ("--approval-ref", approval_ref)):
        if not val:
            raise Refusal(f"mint-term-from-catalogue: {flag} is required and may not be "
                          f"blank.")
    if _ITEM_CODE.search(canonical_en) or _ITEM_CODE.search(entry_ref):
        raise Refusal(
            f"mint-term-from-catalogue: {canonical_en!r} / {entry_ref!r} carries an old "
            f"item code ([A-Z]-NN). The old Part 4 item names are not a permitted catalogue "
            f"(owner 2026-10-09), and the item layer was deleted because a container named "
            f"for its answer biases every finding filed into it (2026-09-01).")
    for flag, val, rx in (("--canonical-en", canonical_en, _VALUE_BEARING_NAME),
                          ("--definition", definition, _VALUE_BEARING)):
        vb = rx.search(val)
        if vb:
            raise Refusal(
                f"mint-term-from-catalogue: {flag} {val!r} carries a number, a comparator "
                f"or a min/max word ({vb.group(0)!r}). The owner asked for 'cleaned parameters without "
                f"values': name and define the quantity, never its value.")
    approval_ref = dbcore.require_approval_heading(approval_ref, "mint-term-from-catalogue")
    with connect(dry_run) as conn:
        dbcore.check_declared(conn, "terms", "catalogue", catalogue,
                              "mint-term-from-catalogue --catalogue")
        resolved = _resolve_catalogue_entry(catalogue, entry_ref)
        if entry_ref.startswith("items:"):
            subject = _item_subject(dbcore.REPO_ROOT / catalogue, int(entry_ref[6:]))
            if canonical_en.casefold() not in subject.casefold():
                raise Refusal(f"mint-term-from-catalogue: {canonical_en!r} is not inside the "
                              f"item subject {subject!r}. A name taken from a catalogue is "
                              f"the catalogue's own words, never a model's rewording (OR-17).")
        # The same screen as rename-term (T-028): labels, and other terms' attested English forms; a
        # seed never refuses (E4), and a form in another language is another name (OD-68).
        screen = _name_holder(conn, canonical_en, "EN")
        for clash in screen["clashes"]:
            if clash["kind"] == "label":
                raise Refusal(f"mint-term-from-catalogue: {canonical_en!r} is already "
                              f"{clash['term_id']}. Nothing was written.")
            raise Refusal(f"mint-term-from-catalogue: {canonical_en!r} is an alias "
                          f"({clash['detail']}, form {clash['form_id']}) of {clash['term_id']}, attested: the "
                          f"concept is held. Nothing was written.")
        term_id = _mint_term_id(conn)
        row = {"term_id": term_id, "canonical_en": canonical_en, "definition": definition,
               "domain": (domain or "").strip() or None,
               "scope_note": (scope_note or "").strip() or None,
               "catalogue": catalogue, "catalogue_entry_ref": entry_ref,
               "catalogue_approval_ref": approval_ref}
        row.update(dbcore.stamp_for(conn, "terms", session))
        conn.execute(f"INSERT INTO terms ({','.join(row)}) "
                     f"VALUES ({','.join('?' * len(row))})", list(row.values()))
        return {"term_id": term_id, "canonical_en": canonical_en, "catalogue": catalogue,
                "entry": resolved, "seed_matches": _seed_matches(screen), "dry_run": dry_run}


def add_jurisdiction(code: str, kind: str, parent: str, approval_ref: str,
                     session: str, dry_run: bool = False, name: str = ""):
    """Admit a jurisdiction code to `base_jurisdictions`, the vocabulary every writer of a
    `jurisdiction` column reads (dbcore.check_jurisdiction), on a recorded approval.

    Admitting a code converts a candidate jurisdiction into a declared one, which is a
    decision on research scope and the owner's. The pointer is the dated `## ` heading of
    the ledger entry that records it, found exactly once in references/project-standards.md,
    and THAT ENTRY MUST NAME THE CODE as a whole token (dbcore.ledger_entry_names): a dated
    entry about something else, or about another code, does not admit this one. The heading
    must be an owner entry (`_owner_approval`): a delegated resolution, a session heading or a
    correction admits nothing. What stays unproved is that the
    entry APPROVES the code rather than mentions it; the operator answers for that.
    `scripts/audit/jurisdiction_db_vocabulary.py` re-checks every pointer at rest.

    A sub-national code names a held `country` as its parent and is exactly
    `<parent>-<subdivision>`; coverage counts a search under it toward that country (OD-04).
    A country or meta code has no dash. The kinds are read from the column's own CHECK, and
    the table's CHECKs hold the same shapes for a row written any other way.
    """
    code = (code or "").strip()
    name = (name or "").strip()
    if not (session or "").strip():
        raise Refusal("add-jurisdiction: --session is required and may not be blank.")
    if not name:
        raise Refusal("add-jurisdiction: --name is required and may not be blank; the owner reads "
                      "English, and a code alone says nothing about which jurisdiction it is.")
    if code.startswith("GB"):
        raise Refusal(f"add-jurisdiction: --code {code!r} starts 'GB'; the project writes UK for "
                      f"the United Kingdom (governance/jurisdiction-philosophy.md section 3.3).")
    if not re.fullmatch(r"[A-Z][A-Z0-9]*(-[A-Z0-9]+)?", code):
        raise Refusal(f"add-jurisdiction: --code {code!r} must be upper-case letters and digits, "
                      f"a letter first, with at most one dash that is followed by a "
                      f"subdivision.")
    approval_ref = _owner_approval(approval_ref, "add-jurisdiction")
    if not dbcore.ledger_entry_names(approval_ref, code):
        raise Refusal(
            f"add-jurisdiction: the ledger entry {approval_ref!r} does not name {code!r}. "
            f"Record the owner's words admitting this code in a dated entry that names it, "
            f"then give that entry's heading.")
    with connect(dry_run) as conn:
        if dbcore.exists(conn, "base_jurisdictions", "jurisdiction_code", code):
            raise Refusal(f"add-jurisdiction: {code!r} is already held. Nothing was written.")
        dbcore.check_declared(conn, "base_jurisdictions", "kind", kind,
                              "add-jurisdiction --kind")
        if kind == "sub-national":
            if not parent:
                raise Refusal("add-jurisdiction: a sub-national code needs --parent, the "
                              "held country it counts toward.")
            held = conn.execute("SELECT kind FROM base_jurisdictions WHERE jurisdiction_code=?",
                                (parent,)).fetchone()
            if held is None or held[0] != "country":
                raise Refusal(f"add-jurisdiction: --parent {parent!r} is not a held row of "
                              f"kind 'country' ({'not held' if held is None else held[0]}).")
            if not code.startswith(parent + "-") or code == parent + "-":
                raise Refusal(f"add-jurisdiction: a sub-national code is '{parent}-' and a "
                              f"subdivision (ISO 3166-2 beside its parent); {code!r} is not.")
        else:
            if parent:
                raise Refusal(f"add-jurisdiction: --parent is for kind 'sub-national' only; "
                              f"{kind!r} has none.")
            if "-" in code:
                raise Refusal(f"add-jurisdiction: a dash belongs to a sub-national code only; "
                              f"{code!r} is kind {kind!r}.")
        row = {"jurisdiction_code": code, "kind": kind, "parent_code": parent or None,
               "name_en": name, "admission_ref": approval_ref}
        row.update(dbcore.stamp_for(conn, "base_jurisdictions", session))
        conn.execute(f"INSERT INTO base_jurisdictions ({','.join(row)}) "
                     f"VALUES ({','.join('?' * len(row))})", list(row.values()))
        return {"jurisdiction_code": code, "kind": kind, "parent_code": parent or None,
                "name_en": name, "admission_ref": approval_ref, "dry_run": dry_run}


def name_jurisdiction(code: str, name: str, session: str, dry_run: bool = False):
    """Give a held `base_jurisdictions` row that has no name its English name (migration 169).

    Fill-only: a row that already has a name is refused, because a name once recorded is a fact other
    stages may have read; a correction needs its own verb (file a GAP), never hand SQL. The name is the owner's to read,
    not a vocabulary, so there is nothing to derive it from; the operator answers for it."""
    code, name = (code or "").strip(), (name or "").strip()
    if not (session or "").strip():
        raise Refusal("name-jurisdiction: --session is required and may not be blank.")
    if not name:
        raise Refusal("name-jurisdiction: --name may not be blank. Nothing was written.")
    with connect(dry_run) as conn:
        row = conn.execute("SELECT name_en FROM base_jurisdictions WHERE jurisdiction_code=?",
                           (code,)).fetchone()
        if row is None:
            raise Refusal(f"name-jurisdiction: {code!r} is not held. List the codes with SELECT "
                          f"jurisdiction_code FROM base_jurisdictions. Nothing was written.")
        if row[0] is not None:
            raise Refusal(f"name-jurisdiction: {code!r} is already named {row[0]!r}. This verb only fills; "
                          f"a correction needs a verb that does not exist yet (file a GAP; CLAUDE.md section 4 "
                          f"forbids hand SQL against a table the CLI reaches). Nothing was written.")
        conn.execute("UPDATE base_jurisdictions SET name_en=? WHERE jurisdiction_code=?", (name, code))
    return {"jurisdiction_code": code, "name_en": name, "dry_run": dry_run}


def _clauses_file(path: str):
    """The list `record-scan --clauses` names: a JSON file holding a list of clause objects."""
    try:
        clauses = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise Refusal(f"record-scan: --clauses {path!r} is not a readable JSON file ({exc}). Nothing was written.")
    return clauses


def _clause_rows(conn, clauses, body: str, artefact: str) -> list:
    """Each clause `record-scan --clauses` was given, checked, as a source_clauses row (T-031, OD-23).

    The keys a clause may carry are the table's own columns less the ones the writer fills (rule 8: read from the
    schema). A blank cell is an absence. A clause names where it stands (at least one level of the hierarchy, the
    levels read as R3 reads them), names a place no other clause of the call names, gives every cell as one string,
    and its letters and digits, in order, must be those of a passage of the file the reading names, by the one
    matching rule (retrieval_log.normalise_quote: case, markup, whitespace and punctuation are not compared). The
    text is STORED AS GIVEN, not as a byte copy of the file: the inventory is backed by retained text, never typed
    from memory."""
    rl = _retrieval_log()
    filled = {"clause_id", "scan_id", "created_at", "created_by_session"}
    allowed = [c for c in dbcore.columns(conn, "source_clauses") if c not in filled]
    levels = [c for c in allowed if c.startswith("loc_") and not c.endswith("_end") and c != "loc_note"]
    if not isinstance(clauses, list) or not clauses or not all(isinstance(c, dict) for c in clauses):
        raise Refusal("record-scan: --clauses must hold a non-empty list of objects, one per clause. "
                      "Nothing was written.")
    rows, seen = [], {}
    for i, given in enumerate(clauses, start=1):
        unknown = sorted(set(given) - set(allowed))
        if unknown:
            raise Refusal(f"record-scan: clause {i} carries {unknown}, which are not columns a clause takes "
                          f"({', '.join(allowed)}). Nothing was written.")
        bad = sorted(k for k, v in given.items() if not isinstance(v, str))
        if bad:
            raise Refusal(f"record-scan: clause {i} gives {bad} as something other than text; each cell holds one "
                          f"string (a list or an object is cells joined in one). Nothing was written.")
        row = {k: v.strip() for k, v in given.items() if v.strip()}
        if "clause_text" not in row:
            raise Refusal(f"record-scan: clause {i} has no clause_text. Nothing was written.")
        if not any(c in row for c in levels):
            raise Refusal(f"record-scan: clause {i} names no place: give one of {', '.join(levels)}. "
                          f"Nothing was written.")
        quote = rl.normalise_quote(row["clause_text"])
        if not quote or quote not in body:
            raise Refusal(f"record-scan: clause {i}'s clause_text does not occur in {artefact}, the file this "
                          f"reading names. The inventory is backed by the retained text; copy the clause from "
                          f"it. Nothing was written.")
        place = tuple(row.get(c) for c in allowed if c not in ("clause_text", "loc_note"))
        if place in seen:
            raise Refusal(f"record-scan: clause {i} names the same place as clause {seen[place]}; one row per clause "
                          f"per reading. Nothing was written.")
        seen[place] = i
        rows.append(row)
    return rows


def record_scan(data: dict, session: str, dry_run: bool = False):
    """Record one READING of one source against the parameter list (migration 103).

    The scan contract (catalogue-plan-v2 section 3; owner 2026-10-09: "Slugs guide our
    searches, but they do not guide what we derive and mine from sources!"): every
    admitted source is read against the whole catalogue, and each reading leaves this
    record, from which v_scan_ledger derives, for every (source, active parameter), in this
    precedence (migration 124): EXTRACTED, STATED-ABSENT, READ-NOTHING-FOUND, BLOCKED,
    READ-PARTIAL, NOT-READ.

    THIS VERB WRITES source_scans (AND, WITH --clauses, ITS source_clauses) AND NOTHING ELSE. Nothing clears
    `evidence_sources.processing_blocked_reason`: it is the retrieval record (why the full
    text could not be had), written at admission or by `amend-source`, and a reading is a
    different fact about a different thing. The ledger decides which still holds: a FULL
    reading proves the obstacle gone and outranks the block; a partial, fragment or abstract
    reading does not, so the pair reads BLOCKED with this reading's scan beside it ("abstract
    read, full text paywalled"). A judgment-stage verb never updates an evidence-stage row.

    COMPUTED, NEVER TYPED (CLAUDE.md rule 8): `catalogue_version` is the highest
    parameter_id at call time (ids are never reissued, so it says exactly which parameters
    the reading could have covered), and pages read / pages total come from the file's
    own page markers (retrieval_log.page_coverage) and, for a text derived from a PDF,
    the PDF's page count.

    REFUSES: a typed catalogue version; an unknown or superseded source (a tombstone is
    never read again); a mode, scope or method outside the column's CHECK; a targeted
    reading with no target, or a target that is not active; a catalogue reading when no
    parameter exists; a --file-sha256 that is not a file the retrieval-log manifests hold
    for this source, or whose bytes on disk no longer hash to it; `full` over a fetched file
    (what was read of a PDF or a landing page is not knowable from the bytes: derive its text
    with scripts/research/full_text.py and read that) and `full` over a text with fewer pages
    than the document it was derived from. A `full` over a text with no page markers lands as
    the operator's claim and the result says `uncounted`: nothing here counted it.

    THE CLAUSE INVENTORY (T-031, OD-23: "Clause inventory backed by retained text"). The open pass
    of a full reading writes the source's clauses (`clauses`, `--clauses <json>`) into
    source_clauses, keyed by this reading's scan_id, in the same transaction. REFUSES clauses
    without the open pass, on a reading that is not `full`, `catalogue` and `full-read`, and each
    refusal of `_clause_rows` (an unknown key, a value that is not one string, no text, no place,
    two clauses at one place, a text whose letters and digits are not a passage of the file read;
    the text is stored as given). Read once: a later
    parameter is matched against these rows, then the retained text, and only where neither
    reaches is the source read again (scan_debt.py --reread).
    """
    if data.get("catalogue_version") is not None:
        raise Refusal(
            "record-scan: the catalogue version is COMPUTED, never typed -- it is the "
            "highest parameter_id when the reading is recorded (CLAUDE.md rule 8). A typed "
            "one could claim a reading covered parameters it never saw. Drop "
            "--catalogue-version. Nothing was written.")
    sha = (data.get("file_sha256") or "").strip().lower()
    if not re.fullmatch(r"[0-9a-f]{64}", sha):
        raise Refusal("record-scan: --file-sha256 must be the full sha256 (64 hex "
                      "characters) of the saved file read, as the manifest records it.")
    mode = data.get("mode")
    target = data.get("target_parameter_id")
    retrieval_log = _retrieval_log()
    with connect(dry_run) as conn:
        ref = dbcore.fold_ref(data.get("ref_id"))
        src = conn.execute("SELECT ref_id, url FROM evidence_sources WHERE ref_id = ?",
                           (ref,)).fetchone()
        if src is None:
            raise Refusal(f"record-scan: {data.get('ref_id')!r} is not an admitted source.")
        _refuse_tombstone(conn, ref, "record-scan")
        for col, flag in (("mode", "--mode"), ("text_scope", "--text-scope"),
                          ("method", "--method")):
            dbcore.check_declared(conn, "source_scans", col, data.get(col),
                                  f"record-scan {flag}")
        top = conn.execute("SELECT MAX(parameter_id) FROM base_parameters").fetchone()[0]
        if top is None:
            raise Refusal("record-scan: base_parameters holds no rows, so there is no "
                          "catalogue to read a source against.")
        if mode == "targeted":
            if target is None:
                raise Refusal("record-scan: --mode targeted needs --target-parameter-id, "
                              "the one parameter this reading looked for.")
            prow = conn.execute("SELECT status FROM base_parameters WHERE parameter_id = ?",
                                (target,)).fetchone()
            if prow is None or prow["status"] != "active":
                raise Refusal(f"record-scan: --target-parameter-id {target} is "
                              f"{'not a parameter' if prow is None else prow['status']}; a "
                              f"reading is for an active parameter.")
        elif target is not None:
            raise Refusal("record-scan: --target-parameter-id is for --mode targeted; a "
                          "catalogue reading covers every active parameter up to the "
                          "catalogue version.")
        held = retrieval_log.artefacts_for_source(ref, src["url"])
        match = [h for h in held if (h["sha256"] or "").lower() == sha]
        if not match:
            listed = "; ".join(f"{h['artefact']} {h['sha256'] or '?'} ({h['via']})"
                               for h in held) or "nothing"
            raise Refusal(
                f"record-scan: no file saved for {ref} has sha256 {sha[:16]}... The reading "
                f"must name bytes the retrieval-log holds FOR this source. Saved for it: "
                f"{listed}. Give the --file-sha256 of one of them. Nothing was written.")
        h = next((m for m in match if m["exists"]), match[0])
        if not h["exists"]:
            raise Refusal(f"record-scan: {h['session']}/{h['artefact']} is in the manifest "
                          f"but not on disk. Nothing was written.")
        import hashlib                                            # noqa: E402
        raw = h["path"].read_bytes()
        if hashlib.sha256(raw).hexdigest() != sha:
            raise Refusal(f"record-scan: {h['session']}/{h['artefact']} no longer hashes "
                          f"to its manifest sha256. Nothing was written.")
        pages_read, pages_total = retrieval_log.page_coverage(h["path"])
        if h["derived"] and h["derived_from"] and pages_read is not None:
            sd, srec = retrieval_log.find_fetched_artefact(
                h["derived_from"], prefer_dir=retrieval_log.LOG_ROOT / h["session"])
            if srec is not None and srec["artefact"].lower().endswith(".pdf"):
                held_pages = retrieval_log.pdf_page_count(sd / srec["artefact"])
                if held_pages:
                    pages_total = max(pages_total or 0, held_pages)
        scope = data.get("text_scope")
        if scope == "full":
            if not h["derived"]:
                # NOT ONLY A PDF. A fetched HTML page is a publisher's landing page as
                # often as it is the document (a repository record was recorded `full`
                # on 2026-11-06); what the whole document holds is knowable only from
                # the text full_text.py derives from it, whatever the fetched bytes were.
                raise Refusal(
                    f"record-scan: --text-scope full over a fetched file ({h['artefact']}"
                    f"{', %s pages' % pages_total if pages_total else ''}): what the whole "
                    f"document holds is not knowable from fetched bytes. Derive its text "
                    f"first -- python3 scripts/research/full_text.py --ref-id {ref} "
                    f"--session {session} -- and record the reading of that. Nothing was "
                    f"written.")
            if pages_read is not None and pages_total and pages_read < pages_total:
                raise Refusal(
                    f"record-scan: --text-scope full, but {h['artefact']} carries "
                    f"{pages_read} of {pages_total} pages. Record it as partial, or derive "
                    f"every page (scripts/research/full_text.py) and read that. Nothing "
                    f"was written.")
        clauses = None
        if data.get("clauses") is not None:
            if (not data.get("open_pass_done") or scope != "full" or mode != "catalogue"
                    or data.get("method") != "full-read"):
                raise Refusal(
                    "record-scan: a clause inventory is written by the open pass of a full reading of the whole "
                    "catalogue: give --clauses with --open-pass-done, --text-scope full, --mode catalogue and "
                    "--method full-read (a pre-screen is not a reading). Nothing was written.")
            text, why = retrieval_log.decode_artefact(raw, h.get("content_type"))
            if text is None:
                raise Refusal(f"record-scan: {h['artefact']} cannot be decoded ({why}), so no clause can be "
                              f"checked against it. Nothing was written.")
            clauses = _clause_rows(conn, data["clauses"], retrieval_log.normalise_quote(text),
                                   f"{h['session']}/{h['artefact']}")
        row = {"ref_id": ref, "mode": mode, "catalogue_version": top,
               "target_parameter_id": target, "text_scope": scope,
               "pages_read": pages_read, "pages_total": pages_total,
               "file_sha256": sha, "open_pass_done": 1 if data.get("open_pass_done") else 0,
               "method": data.get("method"),
               "notes": (data.get("notes") or "").strip() or None}
        row.update(dbcore.stamp_for(conn, "source_scans", session))
        cur = conn.execute(f"INSERT INTO source_scans ({','.join(row)}) "
                           f"VALUES ({','.join('?' * len(row))})", list(row.values()))
        out = {"scan_id": cur.lastrowid, "ref_id": ref, "catalogue_version": top,
               "file": f"{h['session']}/{h['artefact']}", "pages_read": pages_read,
               "pages_total": pages_total, "text_scope": scope, "dry_run": dry_run}
        if clauses:
            stamp = dbcore.stamp_for(conn, "source_clauses", session)
            out["clause_ids"] = [conn.execute(
                f"INSERT INTO source_clauses ({','.join(['scan_id', *c, *stamp])}) "
                f"VALUES ({','.join('?' * (1 + len(c) + len(stamp)))})",
                [out["scan_id"], *c.values(), *stamp.values()]).lastrowid for c in clauses]
        if scope == "full" and pages_read is None:
            out["uncounted"] = True
        return out


#: The longest reason `defer-reading` takes: a deferral's reason is a sentence about why a reading waits, one line
#: (the longest reason any deferral, search or mining, holds today is under this).
_DEFER_REASON_MAX = 1000


def defer_reading(ref_id: str, parameter_id, reason: str, session: str, dry_run: bool = False):
    """Record that a READING of a source is owed and deliberately not done yet (migrations 141 and 142, T-079, AT-17).

    "Deferred is okay so long as it runs eventually" (owner, 2026-09-18): a deferral is legitimate when it is on the
    record with its date, so it can be listed and aged (`v_deferred_acts`). A pair no one has read is NOT-READ in
    `v_scan_ledger` whether or not anyone decided to wait; this row says someone did, and why. THIS VERB WRITES
    reading_deferrals AND NOTHING ELSE: the pair stays owed in the ledger, and the deferral ends by DERIVATION when
    nothing is owed any longer. `parameter_id` None defers the whole-source catalogue reading.

    WHAT IS OWED has one home, `v_reading_owed` (a ledger pair no full reading covers and the ledger does not read
    BLOCKED), and `v_deferred_acts` reads it for the same question, so the verb accepts exactly what the view will list.

    REFUSES (each names its ground, a next action, and that nothing was written): a missing session; a reason that is
    blank, has no letter or digit, spans lines or exceeds `_DEFER_REASON_MAX`; an unknown or superseded source (the
    replacement is what is owed: `_refuse_tombstone`); a parameter that does not exist or is not active (a merged one
    names the survivor); a pair, or a whole source with no owed parameter, that a full reading already covers; a
    source the ledger reads BLOCKED (the text cannot be had: not reading debt); a pair that already has a standing
    deferral (asked of `v_deferred_acts`). A partial, fragment or abstract reading covers nothing here, as in the ledger."""
    session = (session or "").strip()
    if not session:
        raise Refusal("defer-reading: --session is required and may not be blank (the session that records the "
                      "deferral, e.g. session_YYYY-MM-DD-slug). Nothing was written.")
    reason = dbcore.require_reason(reason, "defer-reading",
                                   "A deferral that cannot say why is neglect, and the reason is what its age is read "
                                   "against. Pass --reason with one line saying why the reading waits. Nothing was written.")
    if "\n" in reason or "\r" in reason:
        raise Refusal("defer-reading: --reason must be one line (no line break): say why the reading waits in a "
                      "sentence and keep detail in the session record. Nothing was written.")
    if not any(ch.isalnum() for ch in reason):
        raise Refusal("defer-reading: --reason needs at least one letter or digit; a reason made of spaces, "
                      "punctuation or invisible characters says nothing. Pass --reason with a sentence. "
                      "Nothing was written.")
    if len(reason) > _DEFER_REASON_MAX:
        raise Refusal(f"defer-reading: --reason is {len(reason)} characters; the limit is {_DEFER_REASON_MAX}. Shorten "
                      f"it to why the reading waits. Nothing was written.")
    with connect(dry_run) as conn:
        ref = dbcore.fold_ref(ref_id)
        if conn.execute("SELECT 1 FROM evidence_sources WHERE ref_id = ?", (ref,)).fetchone() is None:
            raise Refusal(f"defer-reading: {ref_id!r} is not an admitted source. Find the id with "
                          f"`SELECT ref_id, title FROM evidence_sources WHERE title LIKE '%...%'`; a source not yet "
                          f"admitted is admitted with db.py add-source first. Nothing was written.")
        try:
            _refuse_tombstone(conn, ref, "defer-reading")
        except Refusal as exc:
            succ = conn.execute("SELECT superseded_by_ref_id FROM evidence_sources WHERE ref_id = ?", (ref,)).fetchone()[0]
            raise Refusal(f"{str(exc).removesuffix(' Nothing was written.')} Its replacement owes the reading: "
                          f"`db.py defer-reading --ref-id {succ} ...`. Nothing was written.") from None
        if parameter_id is not None:
            try:
                prow = _parameter_row(conn, parameter_id, "defer-reading")
            except Refusal as exc:
                raise Refusal(f"{exc} List them with `SELECT parameter_id, status FROM base_parameters`. "
                              f"Nothing was written.") from None
            if prow["status"] != "active":
                survivor = (f" It was merged into parameter {prow['merged_into']}: pass `--parameter "
                            f"{prow['merged_into']}`, which carries any deferral recorded on it."
                            if prow["status"] == "merged" and prow["merged_into"] is not None else "")
                raise Refusal(f"defer-reading: parameter {parameter_id} is {prow['status']}; a reading is owed only "
                              f"for an active parameter.{survivor} List the active ones with `SELECT parameter_id "
                              f"FROM base_parameters WHERE status = 'active'`. Nothing was written.")
        where = f"{ref} for parameter {parameter_id}" if parameter_id is not None else f"{ref} for any active parameter"
        # Owed = v_reading_owed, the one definition (the view of standing deferrals reads it too).
        if conn.execute("SELECT 1 FROM v_reading_owed WHERE ref_id = ? AND parameter_id IS COALESCE(?, parameter_id) "
                        "LIMIT 1", (ref, parameter_id)).fetchone() is None:
            blocked = conn.execute("SELECT s.processing_blocked_reason FROM v_scan_ledger l "
                                   "JOIN evidence_sources s ON s.ref_id = l.ref_id WHERE l.ref_id = ? "
                                   "AND l.parameter_id IS COALESCE(?, l.parameter_id) AND l.status = 'BLOCKED' "
                                   "LIMIT 1", (ref, parameter_id)).fetchone()
            if blocked is not None:
                raise Refusal(f"defer-reading: {where} reads BLOCKED in the ledger (processing_blocked_reason "
                              f"{blocked[0]!r}): the full text cannot be had, so no reading is owed. If the text can be "
                              f"had after all, obtain it and run db.py record-scan; if the block is wrong, correct it "
                              f"with db.py amend-source. See `SELECT * FROM v_scan_ledger WHERE ref_id = '{ref}'`. "
                              f"Nothing was written.")
            raise Refusal(f"defer-reading: a full reading already covers {where}, so no reading is owed. See "
                          f"`SELECT * FROM v_scan_ledger WHERE ref_id = '{ref}'`. Nothing was written.")
        held = conn.execute("SELECT deferred_at, created_by_session FROM v_deferred_acts WHERE kind = 'reading' "
                            "AND ref_id = ? AND parameter_id IS ?", (ref, parameter_id)).fetchone()
        if held is not None:
            raise Refusal(f"defer-reading: {ref} {'parameter ' + str(parameter_id) if parameter_id is not None else 'whole source'} "
                          f"already has a standing deferral ({held['deferred_at']}, {held['created_by_session']}); a "
                          f"second would list twice. It ends when a full reading covers the pair (db.py record-scan "
                          f"--text-scope full). See `SELECT * FROM v_deferred_acts WHERE kind = 'reading'`. "
                          f"Nothing was written.")
        row = {"ref_id": ref, "parameter_id": parameter_id, "reason": reason}
        row.update(dbcore.stamp_for(conn, "reading_deferrals", session))
        cur = conn.execute(f"INSERT INTO reading_deferrals ({','.join(row)}) VALUES ({','.join('?' * len(row))})",
                           list(row.values()))
        return {"deferral_id": cur.lastrowid, "ref_id": ref, "parameter_id": parameter_id,
                "deferred_at": row["created_at"], "dry_run": dry_run}


def _owner_approval(approval_ref: str, subject: str) -> str:
    """The approval heading for a base-vocabulary admission: one dated ledger entry whose heading begins "Owner"
    (the owner's own words). A delegated resolution is a model's, and any other entry (a session, a referral, a
    correction, a supersession record) is not an approval, so each admits nothing."""
    heading = dbcore.require_approval_heading(approval_ref, subject)
    if heading.startswith(dbcore.LEDGER_DELEGATED_PREFIX):
        raise Refusal(f"{subject}: --approval-ref {heading!r} is a delegated resolution (a model's, under the "
                      f"owner's delegation), not the owner's words. This is a decision on research scope or "
                      f"the population taxonomy, and the owner's. Nothing was written.")
    if not heading.startswith(dbcore.LEDGER_OWNER_PREFIX):
        raise Refusal(f"{subject}: --approval-ref {heading!r} is not an entry that records the owner's own words "
                      f"(the ledger's owner entries begin {dbcore.LEDGER_OWNER_PREFIX!r}: Owner answers, Owner "
                      f"statements, Owner rulings). A session heading, a referral to the owner, a correction or "
                      f"a supersession record approves nothing. List them with grep -n '^## Owner' "
                      f"references/project-standards.md. Nothing was written.")
    return heading


def add_lang_jur_pair(language: str, jurisdiction: str, role: str, notes: str, approval_ref: str,
                      session: str, dry_run: bool = False):
    """Admit one language-and-jurisdiction pair to `lang_jur_map`, pointing at the ledger entry that records
    the owner's approval. `scope_status` stays NULL (owed): scoping a pair in or out is `set-pair-scope`."""
    language, jurisdiction = (language or "").strip(), (jurisdiction or "").strip()
    if not language or language != language.upper():
        raise Refusal(f"add-lang-jur-pair: --language {language!r} must be non-blank and upper case (the letter "
                      f"case lang_jur_map holds). Nothing was written.")
    heading = _owner_approval(approval_ref, "add-lang-jur-pair")
    with connect(dry_run) as conn:
        dbcore.check_jurisdiction(jurisdiction, "add-lang-jur-pair --jurisdiction")
        dbcore.check_declared(conn, "lang_jur_map", "role", role, "add-lang-jur-pair --role")
        _kind = conn.execute("SELECT kind, parent_code FROM base_jurisdictions WHERE jurisdiction_code=?",
                             (jurisdiction,)).fetchone()
        if _kind and _kind["kind"] == "sub-national":
            raise Refusal(f"add-lang-jur-pair: {jurisdiction!r} is a sub-national code. A pair is keyed on the "
                          f"country: coverage counts a search under a sub-national code toward its parent, so a "
                          f"pair on {jurisdiction!r} could never be satisfied. Use --jurisdiction "
                          f"{_kind['parent_code']!r}. Nothing was written.")
        if conn.execute("SELECT 1 FROM lang_jur_map WHERE language=? AND jurisdiction=?",
                        (language, jurisdiction)).fetchone():
            raise Refusal(f"add-lang-jur-pair: the pair {language}/{jurisdiction} is already held. A held pair's "
                          f"role is not rewritten here. Nothing was written.")
        new_language = not conn.execute("SELECT 1 FROM lang_jur_map WHERE language=?", (language,)).fetchone()
        row = {"language": language, "jurisdiction": jurisdiction, "role": role, "notes": notes or None}
        row.update(dbcore.stamp_for(conn, "lang_jur_map", session))
        conn.execute(f"INSERT INTO lang_jur_map ({','.join(row)}) VALUES ({','.join('?' * len(row))})",
                     list(row.values()))
    return {"language": language, "jurisdiction": jurisdiction, "role": role, "new_language": new_language,
            "approval_ref": heading, "dry_run": dry_run}


def set_pair_scope(language: str, jurisdiction: str, scope_status: str, approval_ref: str, session: str,
                   dry_run: bool = False):
    """Set `scope_status` of one held pair and store, in `scope_approval_ref`, the heading of the ledger entry that
    records the owner's answer (migration 173; pairs scoped before it hold NULL there)."""
    heading = _owner_approval(approval_ref, "set-pair-scope")
    with connect(dry_run) as conn:
        row = conn.execute("SELECT scope_status FROM lang_jur_map WHERE language=? AND jurisdiction=?",
                           (language, jurisdiction)).fetchone()
        if row is None:
            raise Refusal(f"set-pair-scope: the pair {language}/{jurisdiction} is not held. List the pairs with "
                          f"SELECT language, jurisdiction FROM lang_jur_map; `db.py add-lang-jur-pair` admits "
                          f"one. Nothing was written.")
        dbcore.check_declared(conn, "lang_jur_map", "scope_status", scope_status, "set-pair-scope --scope-status")
        if row["scope_status"] == scope_status:
            raise Refusal(f"set-pair-scope: {language}/{jurisdiction} is already {scope_status!r}. Nothing was "
                          f"written.")
        # the warrant is kept in the row it changed (premise check F35; OD-155, "Record the reason")
        conn.execute("UPDATE lang_jur_map SET scope_status=?, scope_approval_ref=? WHERE language=? AND jurisdiction=?",
                     (scope_status, heading, language, jurisdiction))
    return {"language": language, "jurisdiction": jurisdiction, "scope_status": scope_status,
            "scope_status_was": row["scope_status"], "approval_ref": heading, "dry_run": dry_run}


def add_identity(code: str, display_name: str, category: str, description: str, parent: str,
                 approval_ref: str, session: str, dry_run: bool = False):
    """Mint one `base_taxonomy_identity` code, pointing at the ledger entry that records the owner's approval.
    The identity registry is the population taxonomy: a decision the owner holds."""
    code = (code or "").strip()
    if not code or code != code.upper() or re.search(r"\s", code):
        raise Refusal(f"add-identity: --code {code!r} must be non-blank, upper case and contain no space. "
                      f"Nothing was written.")
    if not (display_name or "").strip() or not (description or "").strip():
        raise Refusal("add-identity: --display-name and --description may not be blank. Nothing was written.")
    heading = _owner_approval(approval_ref, "add-identity")
    with connect(dry_run) as conn:
        if dbcore.exists(conn, "base_taxonomy_identity", "identity_code", code):
            raise Refusal(f"add-identity: {code!r} is already held (whatever its status); `db.py amend-identity` "
                          f"changes its name, description or category. Nothing was written.")
        dbcore.check_declared(conn, "base_taxonomy_identity", "category", category, "add-identity --category")
        if parent:
            held = conn.execute("SELECT status FROM base_taxonomy_identity WHERE identity_code=?",
                                (parent,)).fetchone()
            if held is None or held["status"] != "active":
                raise Refusal(f"add-identity: --parent {parent!r} is not a held active code "
                              f"({'not held' if held is None else held['status']}). The codes: SELECT "
                              f"identity_code FROM base_taxonomy_identity WHERE status = 'active'. Nothing was "
                              f"written.")
        row = {"identity_code": code, "display_name": display_name.strip(), "category": category,
               "description": description.strip(), "parent_code": parent or None}
        row.update(dbcore.stamp_for(conn, "base_taxonomy_identity", session))
        conn.execute(f"INSERT INTO base_taxonomy_identity ({','.join(row)}) VALUES ({','.join('?' * len(row))})",
                     list(row.values()))
    return {"identity_code": code, "parent_code": parent or None, "approval_ref": heading, "dry_run": dry_run}


def amend_identity(code: str, display_name: str, description: str, category: str, approval_ref: str,
                   reason: str, session: str, dry_run: bool = False):
    """Correct the display name, description or category of a held identity code, printing what it replaces.
    Never the code, the parent or the status (retiring a code is its own act)."""
    given = {k: v for k, v in (("display_name", display_name), ("description", description),
                               ("category", category)) if v is not None}
    if not given:
        raise Refusal("amend-identity: give at least one of --display-name, --description, --category. Nothing "
                      "was written.")
    if any(not v.strip() for v in given.values()):
        raise Refusal("amend-identity: a given value may not be blank. Nothing was written.")
    reason = dbcore.require_reason(reason, "amend-identity")
    heading = _owner_approval(approval_ref, "amend-identity")
    with connect(dry_run) as conn:
        held = conn.execute("SELECT display_name, description, category FROM base_taxonomy_identity "
                            "WHERE identity_code=?", (code,)).fetchone()
        if held is None:
            raise Refusal(f"amend-identity: {code!r} is not held. List the codes with SELECT identity_code FROM "
                          f"base_taxonomy_identity; `db.py add-identity` mints one. Nothing was written.")
        if "category" in given:
            dbcore.check_declared(conn, "base_taxonomy_identity", "category", given["category"],
                                  "amend-identity --category")
        changed = {k: v.strip() for k, v in given.items() if v.strip() != held[k]}
        replaced = {k: held[k] for k in changed}
        if changed:
            sets = {**changed, **{k: v for k, v in dbcore.upd(session).items()
                                  if k in dbcore.columns(conn, "base_taxonomy_identity")}}
            conn.execute("UPDATE base_taxonomy_identity SET " + ", ".join(f"{c}=?" for c in sets)
                         + " WHERE identity_code=?", [*sets.values(), code])
    return {"identity_code": code, "changed": bool(changed), "replaced": replaced, "now": changed,
            "reason": reason, "approval_ref": heading, "dry_run": dry_run}


#: Tables whose identity codes are RECORDS of what was logged or graded, not live subjects a retirement must move.
_IDENTITY_RECORD_COLS = {"search_executions": "identity_code", "evidence_population_match": "target_population"}


def _identity_records(conn, code):
    """How many records name `code` and stay as history across a retirement: (table.column, n)."""
    out = []
    for t, col in _IDENTITY_RECORD_COLS.items():
        if col in set(dbcore.columns(conn, t)):
            n = conn.execute(f'SELECT COUNT(*) FROM "{t}" WHERE "{col}" = ?', (code,)).fetchone()[0]
            if n:
                out.append((f"{t}.{col}", n))
    return out


def _identity_carriers(conn, code):
    """Every live row that still carries identity `code`: (table.column, n). DERIVED from the foreign keys into
    base_taxonomy_identity (never listed). `evidence_population_match.target_population` (free text, no foreign key) is NOT a
    carrier: it is a record, counted apart by `_identity_records`. A row is live unless its table carries a retirement mark
    and it is set; a code's own successor pointers and a retired child's parent_code are not carriers."""
    out = []
    tables = [r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")]
    # RECORDS are not carriers: a logged search and a graded population match say what happened and were true when
    # written, and no verb re-tags either, so counting them would make a retirement impossible (the 2026-11-15
    # critic showed SCI could not be retired). They are counted apart by `_identity_records`.
    pairs = [(t, f[3]) for t in tables for f in conn.execute(f'PRAGMA foreign_key_list("{t}")')
             if f[2] == "base_taxonomy_identity" and t not in _IDENTITY_RECORD_COLS]
    for t, col in pairs:
        cols = set(dbcore.columns(conn, t))
        if col not in cols:
            continue
        where = f'"{col}" = ?'
        if "retired_at" in cols:
            where += " AND retired_at IS NULL"
        if "resolved_at" in cols:                      # a resolved gate is history
            where += " AND resolved_at IS NULL"
        if t == "gaps":                                # a closed gap is history
            where += " AND status LIKE 'OPEN%'"
        if t == "base_taxonomy_identity" and col == "parent_code":
            where += " AND status = 'active'"
        if t == "base_taxonomy_identity" and col == "superseded_by_identity":
            where += " AND status = 'deprecated'"      # a code another deprecated code names as its successor
        n = conn.execute(f'SELECT COUNT(*) FROM "{t}" WHERE {where}', (code,)).fetchone()[0]
        if n:
            out.append((f"{t}.{col}", n))
    return out


def retire_identity(code: str, need: str, to_identity: str, approval_ref: str, reason: str, session: str,
                    dry_run: bool = False):
    """Retire an identity code in place to the access need or the identity code that carries it (OD-37).

    Sets status 'deprecated' and ONE successor column; deletes nothing and renames nothing (the 2026-09-16 ruling).
    Refused while any live row still carries the code, naming each carrier and the count: those rows are re-tagged
    first (T-114). A logged search and a graded population match (`evidence_population_match.target_population`, free
    text with no foreign key, never fanned out to a successor) are RECORDS, kept as history and listed in the result,
    never blocking; nothing re-tags them. A code another deprecated code names as its successor cannot be retired."""
    if bool(need) == bool(to_identity):
        raise Refusal("retire-identity: give exactly one of --need (an access-need code) and --to-identity (an "
                      "identity code). Nothing was written.")
    reason = dbcore.require_reason(reason, "retire-identity")
    heading = _owner_approval(approval_ref, "retire-identity")
    with connect(dry_run) as conn:
        held = conn.execute("SELECT status FROM base_taxonomy_identity WHERE identity_code=?", (code,)).fetchone()
        if held is None:
            raise Refusal(f"retire-identity: {code!r} is not held. List the codes with SELECT identity_code FROM "
                          f"base_taxonomy_identity. Nothing was written.")
        if held["status"] == "deprecated":
            raise Refusal(f"retire-identity: {code!r} is already deprecated. Nothing was written.")
        if need and not dbcore.exists(conn, "access_needs", "need_code", need):
            raise Refusal(f"retire-identity: --need {need!r} is not in access_needs. List the codes with SELECT "
                          f"need_code FROM access_needs. Nothing was written.")
        if to_identity:
            tgt = conn.execute("SELECT status FROM base_taxonomy_identity WHERE identity_code=?", (to_identity,)).fetchone()
            if to_identity == code:
                raise Refusal(f"retire-identity: {code!r} cannot be retired to itself. Nothing was written.")
            if tgt is None or tgt["status"] != "active":
                raise Refusal(f"retire-identity: --to-identity {to_identity!r} is "
                              f"{'not held' if tgt is None else tgt['status']}; a code retires only to a live one. "
                              f"Nothing was written.")
        if not dbcore.ledger_entry_names(heading, code):
            raise Refusal(f"retire-identity: the ledger entry {heading!r} does not name {code!r}. Record the owner's "
                          f"words retiring this code in a dated entry that names it, then give that entry's heading. "
                          f"Nothing was written.")
        carriers = _identity_carriers(conn, code)
        if carriers:
            raise Refusal(
                f"retire-identity: {code!r} is still carried by live rows: "
                + ", ".join(f"{c} ({n})" for c, n in carriers)
                + ". Re-tag them first (T-114's re-tag moves a figure's lens; a crossing row moves with "
                  "`db.py add-population-icf-link` then `db.py retire-population-icf-link`; a code that is "
                  "another deprecated code's successor stays live). Logged searches and population matches "
                  "that name the code are history and do not block. Nothing was written.")
        sets = {"status": "deprecated", "superseded_by_need": need or None, "superseded_by_identity": to_identity or None,
                "updated_at": dbcore.now()}
        conn.execute("UPDATE base_taxonomy_identity SET " + ", ".join(f"{c}=?" for c in sets) + " WHERE identity_code=?",
                     [*sets.values(), code])
        records = _identity_records(conn, code)
    return {"identity_code": code, "status": "deprecated", "superseded_by_need": need or None,
            "superseded_by_identity": to_identity or None, "approval_ref": heading, "reason": reason,
            "records_kept_as_history": [{"where": w, "rows": n} for w, n in records], "dry_run": dry_run}


def retire_population_icf_link(link_id: int, reason: str, session: str, dry_run: bool = False):
    """Retire one crossing row of identity_icf_map in place (never deleted, never un-retired). A crossing moves to a
    successor as a NEW row (`add-population-icf-link`, provenance naming this link_id), then this retires the old."""
    reason = dbcore.require_reason(reason, "retire-population-icf-link")
    with connect(dry_run) as conn:
        row = conn.execute("SELECT link_id, retired_at FROM identity_icf_map WHERE link_id=?", (link_id,)).fetchone()
        if row is None:
            raise Refusal(f"retire-population-icf-link: link {link_id} is not in identity_icf_map. List the rows "
                          f"with SELECT link_id, identity_code, icf_code FROM identity_icf_map. Nothing was written.")
        if row["retired_at"]:
            raise Refusal(f"retire-population-icf-link: link {link_id} is already retired ({row['retired_at']}); a "
                          f"retired crossing is never un-retired. Nothing was written.")
        stamp = dbcore.upd(session)
        conn.execute("UPDATE identity_icf_map SET retired_at=?, retired_by_session=?, retired_reason=? WHERE link_id=?",
                     (stamp["updated_at"], stamp["updated_by_session"], reason, link_id))
    return {"link_id": link_id, "retired": True, "reason": reason, "dry_run": dry_run}


def raise_follow_up(extraction_id: int, reason: str, warrant: str, session: str,
                    dry_run: bool = False):
    """Tag an extraction for a reviewer to re-check (migration 105).

    The owner's D1 answer, 2026-10-09: a figure from a source filed under another slug may
    set a published value, "but we still tag it for follow up later". Nothing can derive
    that a figure was read outside the purpose its source was admitted for (no
    slug-to-parameter map exists, and building one would be curation), so it is a
    judgement with a required warrant. The plan's caution stands: under the scan contract
    most whole-code figures are "from another slug", so tag only what a reviewer should
    re-check against the parameter's own literature, and say why.

    The second reason, `absence-needs-tested-value` (migration 128, owner OR-22), is for an
    absence finding (`claim_type = 'absent'`): it reports no change, and the value it tested
    is still to be found by backward citation mining of the study and by contextual clues.
    The follow-up row is the carrier of that debt; OR-22 says to mine, not that a row is
    required.

    REFUSES: a reason outside the column's CHECK; a blank warrant; an unknown extraction;
    `absence-needs-tested-value` on an extraction whose claim_type is not 'absent', or on a provision row (no value
    to test); a second
    OPEN follow-up for the same (extraction, reason), naming the open one.
    """
    warrant = (warrant or "").strip()
    if not warrant:
        raise Refusal("raise-follow-up: --warrant is required: what a reviewer should "
                      "re-check, and why. A tag with no reason cannot be acted on.")
    with connect(dry_run) as conn:
        dbcore.check_declared(conn, "extraction_follow_ups", "reason", reason,
                              "raise-follow-up --reason")
        found = conn.execute("SELECT claim_type, provision_term_id FROM source_value_extractions "
                             "WHERE extraction_id = ?", (extraction_id,)).fetchone()
        if found is None:
            raise Refusal(f"raise-follow-up: extraction {extraction_id}: no such "
                          f"extraction.")
        _refuse_retired_figure(conn, extraction_id, "raise-follow-up")
        if reason == dbcore.ABSENCE_FOLLOW_UP_REASON and found[1] is not None:
            raise Refusal(f"raise-follow-up: --reason {reason} owes a tested value, and extraction {extraction_id} "
                          f"is a statement about provision {found[1]}, which has no value to test (a figure is "
                          f"filed under its parameter; owner 2026-12-07, sixth). Nothing was written.")
        if reason == dbcore.ABSENCE_FOLLOW_UP_REASON and found[0] != "absent":
            raise Refusal(f"raise-follow-up: --reason {reason} is for an absence finding "
                          f"(claim_type 'absent'); extraction {extraction_id} has claim_type "
                          f"{found[0]!r}. Nothing was written.")
        prior = conn.execute(
            "SELECT follow_up_id, raised_by_session FROM extraction_follow_ups "
            "WHERE extraction_id = ? AND reason = ? AND resolved_at IS NULL",
            (extraction_id, reason)).fetchone()
        if prior:
            raise Refusal(f"raise-follow-up: extraction {extraction_id} already has open "
                          f"follow-up {prior[0]} ({reason}, raised by {prior[1]}). "
                          f"Nothing was written.")
        stamp = dbcore.now()
        cur = conn.execute(
            "INSERT INTO extraction_follow_ups (extraction_id, reason, warrant, raised_at, "
            "raised_by_session) VALUES (?, ?, ?, ?, ?)",
            (extraction_id, reason, warrant, stamp, session))
        return {"follow_up_id": cur.lastrowid, "extraction_id": extraction_id,
                "reason": reason, "dry_run": dry_run}


def resolve_follow_up(follow_up_id: int, resolution: str, session: str,
                      dry_run: bool = False):
    """Close an open follow-up with what the re-check found. The row stays as history.

    REFUSES: a blank resolution; an unknown follow-up; one already resolved.
    """
    resolution = (resolution or "").strip()
    if not resolution:
        raise Refusal("resolve-follow-up: --resolution is required: what the re-check "
                      "found. A follow-up closed with no reason was closed by nobody.")
    with connect(dry_run) as conn:
        row = conn.execute("SELECT resolved_at, resolved_by_session FROM "
                           "extraction_follow_ups WHERE follow_up_id = ?",
                           (follow_up_id,)).fetchone()
        if row is None:
            raise Refusal(f"resolve-follow-up: follow-up {follow_up_id}: no such row. Open ones: SELECT "
                          f"follow_up_id FROM extraction_follow_ups WHERE resolved_at IS NULL; "
                          f"`db.py raise-follow-up` writes a new one.")
        if row["resolved_at"]:
            raise Refusal(f"resolve-follow-up: follow-up {follow_up_id} was resolved by "
                          f"{row['resolved_by_session']} at {row['resolved_at']}. Nothing "
                          f"was written.")
        stamp = dbcore.now()
        conn.execute("UPDATE extraction_follow_ups SET resolved_at = ?, "
                     "resolved_by_session = ?, resolution = ? WHERE follow_up_id = ?",
                     (stamp, session, resolution, follow_up_id))
        return {"follow_up_id": follow_up_id, "resolved": True, "dry_run": dry_run}


# --- H3/H4: the two tables migration 080 created ---------------------------------
# Both shipped with no writer, which is the defect `insert_parameter`
# was written to close on its own table: a capturable table
# with nothing that can write it is unreachable through the sanctioned path, and the
# next session reaches for hand SQL (CLAUDE.md section 4 -- "if you find one it cannot,
# that is a coverage bug to fix, not a licence to bypass").

#: The shape an ICF code takes, kept ONLY to tell a new mint from a typo in
#: `add-icf-code`. It is no longer the membership test anywhere: migration 081 created
#: `base_icf` and re-pointed all six `icf_code` columns at it, so membership is the FK's
#: job now -- which is exactly what the block this replaced promised would happen ("when
#: an ICF registry lands, this becomes an FK and the guard goes").
#:
#: Owner rulings 2026-09-13, both: "'AX-' for ICF should never ever exist anywhere", and
#: then, on the fork that opened, "keep the ICF lens, give it real ICF codes".
_ICF_CODE_RE = re.compile(r"^[bdes]\d{3}[0-9]*(?:\s*[-\u2013\u2014]\s*[bdes]\d{3}[0-9]*)?$")


def insert_population_icf_link(*, population: str, icf_code: str, mechanism: str,
                               mapping_confidence: str, provenance: str,
                               notes: str = None, session: str, dry_run: bool = False):
    """Record that a population has a functional deficit in an ICF activity (H3).

    THE TABLE IS SIMULTANEOUSLY THE FORWARD MAP AND THE SUBSTRATE FOR REVERSE-MAPPING,
    which is doctrine's argument for it: reverse-mapping "is what would have flagged
    DEAF's absence from the corridor item's population links MECHANICALLY rather than
    by eye". A forward map with no writer can only ever hold what one migration put
    there, so the reverse direction would go stale the first time the taxonomy moved.

    WHAT IT REFUSES:

    * A population that is not live. The FK says `FOREIGN KEY constraint failed`, which
      names neither the code nor the fix -- and the codes that fail here are usually
      RETIRED ones (the pre-DR-2026-07-23 set the functional-deficit-auditor taught for
      fourteen months), so the refusal points at the crosswalk rather than at the FK.
    * An `icf_code` that is not in `base_icf`. REWRITTEN 2026-09-13: this was a shape
      guard, because at the time there was no ICF registry to point at and free text is
      where a code from another lens gets pasted by accident. Migration 081 created the
      registry and gave this column its FK, so membership is now a real check rather than
      a plausibility one -- and the refusal names the mint verb, because a bare
      `FOREIGN KEY constraint failed` names neither the code nor the fix.
    * An empty `provenance`. The column is NOT NULL, so the database catches a missing
      one -- but not `''`, and a mapping with no provenance is the skill prose again,
      in a table. That is the exact state migration 080 moved the mapping OUT of.
    * A duplicate (population, code, mechanism). UNIQUE catches it; this says which row
      already holds it, because the fix is to read that row rather than add another.

    DELIBERATELY NOT REFUSED, and it must stay that way: a population that already has
    links, and a (population, icf_code) pair that already exists under a DIFFERENT
    mechanism. SCI reaches its codes "biomechanically + autonomically" and both are
    real; the UNIQUE is on the triple for exactly that reason, and collapsing them
    would lose the distinction the mechanism column exists for.
    """
    population = (population or "").strip()
    icf_code = (icf_code or "").strip()
    mechanism = (mechanism or "").strip()
    provenance = (provenance or "").strip()
    if not provenance:
        raise Refusal(
            "--provenance is required and may not be blank. A mapping with no "
            "provenance is skill prose in a table, which is the state migration 080 "
            "moved this mapping out of. Name the source: a ref_id for a row derived "
            "from a study, or the promotion that produced it.")
    with connect(dry_run) as conn:
        if not dbcore.exists(conn, "base_icf", "icf_code", icf_code):
            raise Refusal(
                f"{icf_code!r} is not in `base_icf`, the ICF registry this column has FK'd "
                f"into since migration 081 -- so the bare FK error would say only "
                f"'FOREIGN KEY constraint failed', which names neither the code nor the "
                f"fix.\n"
                f"If it is a real ICF code the registry does not hold yet, mint it first:\n"
                f"  db.py add-icf-code --icf-code {icf_code} --session ...\n"
                f"If it is an AX- demand code, it is not an ICF code and never was (owner "
                f"ruling 2026-09-13).")
        dbcore.check_identity_live(conn, population, "add-population-icf-link")
        if not dbcore.exists(conn, "base_taxonomy_identity", "identity_code", population):
            live = sorted(r[0] for r in
                          conn.execute("SELECT identity_code FROM base_taxonomy_identity"))
            raise Refusal(
                f"{population!r} is not a live population code. The taxonomy was "
                f"replaced by DR-2026-07-23; a retired code (UPL, VIS, OFS, ABI, ASD, "
                f"PCS, NEU, DBL, ...) must be crosswalked before it can be written.\n"
                f"Live codes: {', '.join(live)}")
        dbcore.check_declared(conn, "identity_icf_map", "mapping_confidence",
                              mapping_confidence, "add-population-icf-link")
        clash = conn.execute(
            "SELECT link_id, provenance FROM identity_icf_map "
            "WHERE identity_code=? AND icf_code=? AND mechanism=?",
            [population, icf_code, mechanism]).fetchone()
        if clash:
            _ret = conn.execute("SELECT retired_at, retired_reason FROM identity_icf_map WHERE link_id=?",
                                [clash["link_id"]]).fetchone()
            raise Refusal(
                (f"link {clash['link_id']} was RETIRED {_ret['retired_at']} ({_ret['retired_reason']!r}) and is never "
                 f"un-retired; " if _ret and _ret["retired_at"] else "")
                + f"link {clash['link_id']} already maps {population} -> {icf_code} by "
                f"this mechanism (provenance {clash['provenance']!r}). One row per "
                f"(population, code, mechanism) -- a second is the dual home rule 5 "
                f"forbids. A DIFFERENT mechanism is a different row and is allowed.")
        row = {"identity_code": population, "icf_code": icf_code,
               "mechanism": mechanism, "mapping_confidence": mapping_confidence,
               "provenance": provenance, "notes": notes}
        row.update(dbcore.stamp_for(conn, "identity_icf_map", session))
        cur = conn.execute(f"INSERT INTO identity_icf_map ({','.join(row)}) "
                           f"VALUES ({','.join('?'*len(row))})", list(row.values()))
        return {"link_id": cur.lastrowid, "identity_code": population,
                "icf_code": icf_code, "mechanism": mechanism,
                "mapping_confidence": mapping_confidence, "dry_run": dry_run}


def propose_identity_need_icf(identity: str, need: str, icf_code: str, warrant, session: str, *,
                              not_applicable: bool = False, dry_run: bool = False):
    """Write one `identity_need_icf` row in state `pending` (or `not_applicable`): a judged triple (T-145; owner,
    2026-11-20: all three keys, and the owner reviews each batch before a triple counts as stated).

    A session proposes; nothing here sets `stated` (that is `review-identity-need-icf`, run on the owner's review).
    Refuses, each sentence naming the next act: a blank warrant; an identity that is not held, or is deprecated; a
    need or an ICF code that is not held (the ICF registry grows with `add-icf-code`); and a second live row for the
    same three (a different judgment is written by retiring the held row, with the reason, through a review)."""
    warrant = (warrant or "").strip()
    if not warrant:
        raise Refusal("propose-identity-need-icf: --warrant is required. Say why this identity, this need and this "
                      "ICF code belong together (or, with --not-applicable, why they do not): a quiet link or a "
                      "quiet non-link is what the cell states exist to prevent. Nothing was written.")
    with connect(dry_run) as conn:
        for table, col, flag, val, fix in (
                ("base_taxonomy_identity", "identity_code", "--identity", identity,
                 "select identity_code from base_taxonomy_identity where status='active'"),
                ("access_needs", "need_code", "--need", need, "select need_code from access_needs"),
                ("base_icf", "icf_code", "--icf-code", icf_code,
                 "mint it with add-icf-code, or read: select icf_code from base_icf")):
            if not dbcore.exists(conn, table, col, val):
                raise Refusal(f"propose-identity-need-icf: {flag} {val!r} is not in {table}. Read the codes with "
                              f"`{fix}`. Nothing was written.")
        dbcore.check_identity_live(conn, identity, "propose-identity-need-icf")
        held = conn.execute("SELECT triple_id, state, created_by_session FROM identity_need_icf WHERE "
                            "identity_code=? AND need_code=? AND icf_code=? AND retired_at IS NULL",
                            (identity, need, icf_code)).fetchone()
        if held is not None:
            raise Refusal(f"propose-identity-need-icf: triple {held['triple_id']} ({held['state']}, session "
                          f"{held['created_by_session']}) already holds this identity, need and ICF code. A second "
                          f"live row is a dual home; to change the judgment, reject it with "
                          f"review-identity-need-icf --decision reject --reason ... and propose the new one. "
                          f"Nothing was written.")
        row = {"identity_code": identity, "need_code": need, "icf_code": icf_code,
               "state": "not_applicable" if not_applicable else "pending", "warrant": warrant}
        row.update(dbcore.stamp_for(conn, "identity_need_icf", session))
        cur = conn.execute(f"INSERT INTO identity_need_icf ({','.join(row)}) VALUES ({','.join('?' * len(row))})",
                           list(row.values()))
        return {"triple_id": cur.lastrowid, "identity_code": identity, "need_code": need, "icf_code": icf_code,
                "state": row["state"], "dry_run": dry_run}


def review_identity_need_icf(triple_ids: str, decision: str, approval_ref: str, reason, session: str,
                             dry_run: bool = False):
    """Record the owner's review of a batch of `identity_need_icf` rows, all or none (T-145).

    The review is BOUND to the owner's words: `--approval-ref` is the heading of a dated ledger entry that begins
    "Owner" (`_owner_approval`: a delegated resolution or a session heading approves nothing) and names every triple
    of the batch as the token TRIPLE-<id>. `stated` and `provisional` record that heading, the time and the running
    session; a `pending` row takes the decision as its state, a `not_applicable` row keeps its state and is stamped
    reviewed. `provisional` is for a pending row only (a caveat on a judged non-link has no cell). `reject` retires the
    row in place with the reason and the heading. Refuses: no ids, or an id that is not held, is retired, or (for an
    accept) was already reviewed; a heading that is not an owner entry or does not name a triple of the batch; a
    missing reason where one is required. Nothing is written when any row is refused."""
    try:
        ids = [int(x) for x in triple_ids.replace(" ", "").split(",") if x]
    except ValueError:
        ids = []
    if not ids:
        raise Refusal("review-identity-need-icf: --triple-ids names no rows. Give the comma-separated triple_id "
                      "values of the batch (select triple_id from v_lens_crosswalk where reviewed_at is null). "
                      "Nothing was written.")
    if decision in ("provisional", "reject"):
        reason = dbcore.require_reason(reason, "review-identity-need-icf",
                                       why="Say what the caveat is, or why the triple is rejected.")
    heading = _owner_approval(approval_ref, "review-identity-need-icf")
    for i in ids:
        if not dbcore.ledger_entry_names(heading, f"TRIPLE-{i}"):
            raise Refusal(f"review-identity-need-icf: the ledger entry {heading!r} does not name TRIPLE-{i}. Record "
                          f"the owner's review in a dated 'Owner ...' entry that names each triple of the batch as "
                          f"TRIPLE-<id>, then give that entry's heading. Nothing was written.")
    with connect(dry_run) as conn:
        rows = {r["triple_id"]: r for r in conn.execute(
            f"SELECT triple_id, state, reviewed_at, retired_at FROM identity_need_icf "
            f"WHERE triple_id IN ({','.join('?' * len(ids))})", ids)}
        for i in ids:
            r = rows.get(i)
            why = ("is not a held triple" if r is None else "is retired" if r["retired_at"] is not None
                   else "was already reviewed; only a reject may follow" if r["reviewed_at"] is not None
                   and decision != "reject" else
                   "is a judged non-link, which takes no caveat: use stated or reject"
                   if decision == "provisional" and r["state"] == "not_applicable" else None)
            if why:
                raise Refusal(f"review-identity-need-icf: triple {i} {why}. Read the batch with `select triple_id "
                              f"from v_lens_crosswalk where reviewed_at is null`. Nothing was written.")
        stamp, ran = dbcore.now(), dbcore.session_stem(session)
        for i in ids:
            if decision == "reject":
                conn.execute("UPDATE identity_need_icf SET retired_at=?, retired_by_session=?, retirement_reason=?, "
                             "retirement_ref=? WHERE triple_id=?", [stamp, ran, reason, heading, i])
            else:
                state = rows[i]["state"] if rows[i]["state"] == "not_applicable" else decision
                conn.execute("UPDATE identity_need_icf SET state=?, review_ref=?, reviewed_at=?, reviewed_session=?, "
                             "review_note=? WHERE triple_id=?",
                             [state, heading, stamp, ran, reason if state == "provisional" else None, i])
        return {"triple_ids": ids, "decision": decision, "approval_ref": heading, "dry_run": dry_run}


def lens_crosswalk(identity: str = None, need: str = None, icf_code: str = None, uncovered: bool = False,
                   retired: bool = False):
    """Read-only (T-145): the live rows of `v_lens_crosswalk` for an identity, a need and/or an ICF code, each with its
    state (`stated` counts; `provisional` counts with its caveat; `pending` awaits the owner; `not_applicable` was
    judged and does not apply) and the owner entry that reviewed it. `--uncovered` lists the identities and access
    needs that no REVIEWED live triple (stated or provisional) names: the gaps to close, so an unreviewed proposal
    does not hide one. `--retired` lists the rejected triples with the reason and the owner entry."""
    with connect(readonly=True) as conn:
        if uncovered:
            ok = "state IN ('stated', 'provisional') AND retired_at IS NULL"
            return {"identities_without_a_reviewed_triple": [r[0] for r in conn.execute(
                        f"SELECT identity_code FROM base_taxonomy_identity WHERE status='active' AND identity_code "
                        f"NOT IN (SELECT identity_code FROM identity_need_icf WHERE {ok}) ORDER BY 1")],
                    "needs_without_a_reviewed_triple": [r[0] for r in conn.execute(
                        f"SELECT need_code FROM access_needs WHERE need_code NOT IN (SELECT need_code FROM "
                        f"identity_need_icf WHERE {ok}) ORDER BY 1")]}
        if retired:
            rows = [dict(r) for r in conn.execute(
                "SELECT triple_id, identity_code, need_code, icf_code, state, warrant, retired_at, retired_by_session, "
                "retirement_reason, retirement_ref FROM identity_need_icf WHERE retired_at IS NOT NULL ORDER BY triple_id")]
            return {"rows": rows, "count": len(rows)}
        if identity is None and need is None and icf_code is None:
            raise Refusal("lens-crosswalk: name --identity, --need or --icf-code (any one or more), or --uncovered "
                          "or --retired.")
        # A code no registry holds is refused: an empty answer would read as "nothing mapped" (premise check F36)
        for flag, v, tbl, key in (("--identity", identity, "base_taxonomy_identity", "identity_code"),
                                  ("--need", need, "access_needs", "need_code"),
                                  ("--icf-code", icf_code, "base_icf", "icf_code")):
            if v is not None and not dbcore.exists(conn, tbl, key, v):
                raise Refusal(f"lens-crosswalk: {flag} {v!r} is not in {tbl}, so no answer for it would mean "
                              f"anything. List the codes with SELECT {key} FROM {tbl}. Nothing was read.")
        where = [f"{col} = ?" for col, v in (("identity_code", identity), ("need_code", need),
                                             ("icf_code", icf_code)) if v is not None]
        args = [v for v in (identity, need, icf_code) if v is not None]
        rows = [dict(r) for r in conn.execute(
            f"SELECT * FROM v_lens_crosswalk WHERE {' AND '.join(where)} ORDER BY identity_code, need_code, icf_code",
            args)]
        return {"rows": rows, "count": len(rows)}


def insert_icf_code(*, icf_code: str, title: str = None,
                    title_payload: str = None, notes: str = None, session: str,
                    dry_run: bool = False):
    """Mint one ICF code into `base_icf` — the registry the ICF lens points at.

    OWNER RULING 2026-09-13: "keep the ICF lens, give it real ICF codes", answering the
    fork opened by the same day's "'AX-' for ICF should never ever exist anywhere".
    Migration 081 built the registry and re-pointed all six `icf_code` columns at it; this
    is how it grows afterwards.

    WHAT IS DERIVED RATHER THAN ASKED FOR (CLAUDE.md rule 8). `component` is the code's
    first letter and `is_range` is whether it spans two codes. Both are computable from
    the code itself, so asking for them would be inviting a row whose component disagrees
    with its own identifier.

    THE TITLE IS THE PART THAT CANNOT BE TYPED FROM MEMORY, and this is CLAUDE.md 5(c)
    before the fact rather than after. On 2026-08-19 five sources were stored with invented
    co-authors and six gates passed them, because each asked whether a field was POPULATED
    and never whether it was TRUE. An ICF title recalled rather than read is the same act
    in a smaller field. So `title` may only arrive with a persisted payload whose BYTES contain
    it (CLAUDE.md, the first of the three things). A title that only named its document was
    accepted until 2026-12-14 as "weaker"; that branch is deleted (premise check F32): no live
    title rests on it (`SELECT title_source FROM base_icf`).

    ONCE A WHO TREE IS IMPORTED (`import-icf-tree`), A CODE IT DOES NOT HOLD IS REFUSED: the
    classification is in hand, so a code absent from it is a code from memory.

    A CODE WITH NO TITLE IS FINE and is the honest default: 43 of the 72 seeded codes are
    in that state because nothing in this repository names them (GAP-ICF-TITLES). CLAUDE.md
    section 6 wants codes AND names, so an untitled code is a gap — but a gap is not a lie,
    and `set-icf-title` is how it closes.
    """
    icf_code = dbcore.icf_key(icf_code)                      # one key for a span: the unspaced en dash the stored ranges use
    if not _ICF_CODE_RE.match(icf_code):
        raise Refusal(
            f"{icf_code!r} is not shaped like an ICF code. Expected b/d/e/s followed by "
            f"digits, optionally a range (e.g. 'd450', 'b1342', 'd310\u2013d329').\n"
            f"If this is an AX- demand code: it is not an ICF code and never was (owner "
            f"ruling 2026-09-13), and `base_icf`'s own CHECK refuses the shape too.")
    if title and not title_payload:
        raise Refusal(
            "--title requires --title-payload, a file under retrieval-log/ whose bytes contain it. "
            "A title not read from bytes is a title from memory, the 2026-08-19 fabrication in a "
            "smaller field (CLAUDE.md, the first of the three things). Mint the code without a title, "
            "or retrieve the classification and name it from the payload. Nothing was written.")
    title_source = None
    with connect(dry_run) as conn:
        clash = conn.execute("SELECT icf_code, title FROM base_icf WHERE icf_code=?",
                             [icf_code]).fetchone()
        if clash:
            raise Refusal(
                f"{icf_code} is already in base_icf (title {clash['title']!r}). One row per "
                f"code — a second is the dual home rule 5 forbids. To add or correct a "
                f"title, use `db.py set-icf-title`.")
        if title and title_payload:
            bodies = _payload_bodies(title_payload, "--title-payload",
                                     "a title is verified from BYTES or it records a "
                                     "document instead")
            if not any(title in b for b in bodies):
                raise Refusal(
                    f"--title {title!r} does not appear in {title_payload}. The payload is "
                    f"what makes this a verified title rather than a remembered one; if the "
                    f"wording differs, use the payload's wording.")
            title_source = f"payload:{title_payload}"
        tree_src = conn.execute("SELECT title_source FROM base_icf WHERE is_range = 1 AND title_source LIKE 'payload:%' "
                                "ORDER BY icf_code LIMIT 1").fetchone()
        try:
            tree = _who_tree(tree_src[0][len("payload:"):]) if tree_src else None
        except Refusal:
            tree = None                   # that payload is not a WHO tabulation: nothing to check the code against
        if tree is not None and icf_code not in {n["code"] for n in tree}:
            raise Refusal(
                f"{icf_code} is not in the WHO ICF tree imported from {tree_src[0][len('payload:'):]}. The "
                f"classification is in hand, so a code it does not hold is a code from memory (CLAUDE.md, the "
                f"first of the three things). Use the code as WHO writes it (a block span with its en dash, "
                f"e.g. b750\u2013b789). Nothing was written.")
        row = {"icf_code": icf_code, "component": icf_code[0],
               "is_range": 1 if re.search(r"[-\u2013\u2014]", icf_code) else 0,
               "title": title, "title_source": title_source, "notes": notes}
        row.update(dbcore.stamp_for(conn, "base_icf", session))
        conn.execute(f"INSERT INTO base_icf ({','.join(row)}) "
                     f"VALUES ({','.join('?'*len(row))})", list(row.values()))
        # A parent is derived (OD-74): once the tree has been imported, a code minted later takes the payload's parent and the
        # children WHO places beneath it, so no umbrella's cell goes missing a figure until someone runs the import again.
        if tree is not None:
            _apply_icf_tree(conn, tree, tree_src[0], session, titles=False)
        return {"icf_code": icf_code, "component": icf_code[0],
                "is_range": row["is_range"], "title": title,
                "title_source": title_source,
                "title_verified": bool(title and title_payload), "dry_run": dry_run}


def set_icf_title(*, icf_code: str, title: str,
                  title_payload: str = None, session: str, dry_run: bool = False):
    """Give a seeded ICF code the name CLAUDE.md section 6 requires it to be used with.

    GAP-ICF-TITLES is the subject: 43 of the 72 codes migration 081 seeded carry no title,
    because nothing in this repository states one and supplying it from memory is the act
    CLAUDE.md 5(c) forbids. This is the named path for closing that — retrieve the titles,
    persist the payload under `retrieval-log/`, and write them from the bytes.

    OVERWRITING A TITLE IS REFUSED. A title is a fact about an external classification, not
    a field to keep tidy; replacing one silently would erase whoever established it and the
    payload they established it from. A correction is a different act and owes its own
    reason.
    """
    icf_code = dbcore.icf_key(icf_code)
    title = (title or "").strip()
    if not title:
        raise Refusal("--title is required and may not be blank.")
    if not title_payload:
        raise Refusal(
            "--title-payload is required: a file under retrieval-log/ whose bytes contain the title. "
            "A title not read from bytes is a title from memory (CLAUDE.md, the first of the three "
            "things); a title that only named its document is no longer accepted (premise check F32). "
            "Nothing was written.")
    with connect(dry_run) as conn:
        row = conn.execute(
            "SELECT icf_code, title, title_source FROM base_icf WHERE icf_code=?",
            [icf_code]).fetchone()
        if row is None:
            raise Refusal(
                f"{icf_code!r} is not in base_icf. Mint it first:\n"
                f"  db.py add-icf-code --icf-code {icf_code} --session ...")
        if row["title"]:
            raise Refusal(
                f"{icf_code} is already titled {row['title']!r} (source "
                f"{row['title_source']!r}). Overwriting would erase whoever established it "
                f"and the payload they established it from. A correction is a different "
                f"act and owes its own reason.")
        if title_payload:
            bodies = _payload_bodies(title_payload, "--title-payload",
                                     "a title is verified from BYTES or it records a "
                                     "document instead")
            if not any(title in b for b in bodies):
                raise Refusal(
                    f"--title {title!r} does not appear in {title_payload}. If the "
                    f"classification words it differently, use its wording.")
            title_source = f"payload:{title_payload}"
        conn.execute("UPDATE base_icf SET title=?, title_source=? WHERE icf_code=?",
                     [title, title_source, icf_code])
        return {"icf_code": icf_code, "title": title, "title_source": title_source,
                "title_verified": bool(title_payload), "dry_run": dry_run}


def _who_tree(pay):
    """The ICF tree in a persisted WHO simple-tabulation zip, parents before children, as `{code, title, parent, block}`.
    A block's code is the span of the 3-digit categories beneath it (`b750–b789`), because the tabulation holds no range
    string; only its level-2 and level-3 blocks are kept, level 1 being `component`. A category's parent is its nearest
    block or category. The second chapter (the qualifiers) is not a category tree and is left."""
    text = next((b for b in _payload_bodies(pay, "--payload", "the tree is read from the persisted bytes")
                 if "\tClassKind\t" in b.split("\n", 1)[0]), None)
    if text is None:
        raise Refusal(f"--payload {str(pay)!r} REFUSED: no member of it is a WHO simple tabulation (its first row should "
                      f"be a header row that names 'ClassKind').")
    rows = list(csv.reader(io.StringIO(text), delimiter="\t"))
    ik, ic, ib, it = (rows[0].index(h) for h in ("ClassKind", "Code", "BlockId", "Title"))
    nodes, stack = [], []
    for r in rows[1:]:
        title, depth = r[it].strip('"'), 0
        if r[ik] == "chapter" and nodes:
            break
        while title.startswith("- "):
            title, depth = title[2:], depth + 1
        n = {"kind": r[ik], "code": r[ic], "block": r[ib], "title": title.strip(), "kids": [], "anc": stack[:depth]}
        del stack[depth:]
        if stack:
            stack[-1]["kids"].append(n)
        stack.append(n)
        nodes.append(n)
    cat = lambda n: n["kind"] == "category"                                              # noqa: E731
    umbrella = lambda n: n["kind"] == "block" and n["block"].startswith(("BlockL2", "BlockL3"))    # noqa: E731

    def under(n):
        return [x for k in n["kids"] for x in ([k["code"]] if cat(k) and re.fullmatch(r"[bdes]\d{3}", k["code"]) else []) + under(k)]
    for n in nodes:
        if umbrella(n):
            cs = sorted(under(n))
            n["code"] = f"{cs[0]}\u2013{cs[-1]}" if cs else None
    spans = [n["code"] for n in nodes if umbrella(n) and n["code"]]
    if len(spans) != len(set(spans)):
        raise Refusal("two WHO blocks span the same codes, so a span cannot name a block; nothing was written.")
    out = []
    for n in nodes:
        if (umbrella(n) or cat(n)) and n["code"]:
            above = next((a for a in reversed(n["anc"]) if a["code"] and (cat(a) or umbrella(a))), None)
            out.append({"code": n["code"], "title": n["title"], "parent": above["code"] if above else None,
                        "block": umbrella(n)})
    return out


def _apply_icf_tree(conn, tree, src, session, titles=True):
    """Write the tree's blocks, the parent of every held code and (with `titles`) the WHO titles; return what changed."""
    held = {r["icf_code"]: dict(r) for r in conn.execute("SELECT icf_code, title, title_source, parent_code FROM base_icf")}
    present = set(held) | {n["code"] for n in tree if n["block"]}
    out = {"inserted": [], "parented": [], "reparented": [], "titled": [], "replaced": [], "confirmed": [], "refused": [], "unmatched": []}
    by_code = {n["code"]: n for n in tree}
    for n in tree:
        code, row = n["code"], held.get(n["code"])
        if row is None and not n["block"]:
            continue
        parent = n["parent"]
        while parent is not None and parent not in present:        # a parent the project does not hold: the next one up
            parent = by_code[parent]["parent"]
        if row is None:
            cols = {"icf_code": code, "component": code[0], "is_range": 1, "title": n["title"], "title_source": src,
                    "parent_code": parent, **dbcore.stamp_for(conn, "base_icf", session)}
            conn.execute(f"INSERT INTO base_icf ({','.join(cols)}) VALUES ({','.join('?' * len(cols))})", list(cols.values()))
            out["inserted"].append(code)
            held[code] = {"title": n["title"], "title_source": src, "parent_code": parent}
            continue
        if row["parent_code"] != parent:       # derived data: the payload's nearest present ancestor, whatever was stored
            conn.execute("UPDATE base_icf SET parent_code=? WHERE icf_code=?", [parent, code])
            (out["reparented"] if row["parent_code"] else out["parented"]).append(
                [code, row["parent_code"], parent] if row["parent_code"] else code)
        if not titles:
            continue
        old, same = row["title"], (row["title"] or "").strip().casefold() == n["title"].casefold()
        if old and not same and (row["title_source"] or "").startswith("payload:"):
            out["refused"].append(f"{code}: title {old!r} is payload-sourced and differs from {n['title']!r}")
        elif not same:
            conn.execute("UPDATE base_icf SET title=?, title_source=? WHERE icf_code=?", [n["title"], src, code])
            (out["replaced"] if old else out["titled"]).append([code, old, row["title_source"], n["title"]] if old else code)
        elif not (row["title_source"] or "").startswith("payload:"):   # the payload confirms the stored title: say so
            conn.execute("UPDATE base_icf SET title=?, title_source=? WHERE icf_code=?", [n["title"], src, code])
            out["confirmed"].append([code, old, row["title_source"]])
    out["unmatched"] = sorted(c for c in held if c not in by_code)
    return out


def import_icf_tree(*, payload: str, session: str, dry_run: bool = False):
    """Set `base_icf.parent_code` and the WHO title from a persisted WHO tabulation (OD-74): every level-2 and level-3
    block becomes a row (inserted if absent), and each code the project already holds takes its parent and, where it has
    none, its title. Nothing else is minted: the rest of the classification arrives only if the owner says so.

    DERIVED, NOT TYPED (rule 8): spans, parents and titles come from the payload; nothing is asked of the operator. A title
    is compared with THAT code's own row, not searched for in the bytes. A parent that differs from the payload's is reset (it
    is derived data), so the verb is safe to run again. A stored title the payload confirms takes the payload as its source
    (the old title and source are returned). A stored title that differs from WHO's is replaced when its source is not a
    payload (the old value and its source are returned, to be written in the data migration's header) and refused when its
    source is one. A stored code or range the payload does not name (for example `d910\u2013d920`, which is not a WHO block) is
    left as it is and listed. `add-icf-code` parents a code it mints by the same rule, so a new code is never orphaned."""
    src = f"payload:{payload}"
    with connect(dry_run) as conn:
        out = _apply_icf_tree(conn, _who_tree(payload), src, session)
        out.update(payload=str(payload), dry_run=dry_run)
        return out


def icf_glossary(umbrella: str = None):
    """Read-only (OD-75): each ICF umbrella, a code that has others under it through `parent_code`, with every code beneath
    it, WHO's title, and how many live rows of `access_need_icf`, `identity_icf_map` (frozen by OD-77, so labelled) and `identity_need_icf` (reviewed, and
    pending) name the code. `--umbrella` names one umbrella (any code with children, not only a root)."""
    umbrella = dbcore.icf_key(umbrella) if umbrella else None
    with connect(readonly=True) as conn:
        roots = [r[0] for r in conn.execute(
            "SELECT icf_code FROM base_icf WHERE icf_code IN (SELECT parent_code FROM base_icf) "
            + ("AND icf_code = ?" if umbrella else "AND parent_code IS NULL") + " ORDER BY icf_code", [umbrella] if umbrella else [])]
        if umbrella and not roots:
            raise Refusal(f"{umbrella!r} is not an ICF code with codes beneath it. Umbrellas: db.py icf-glossary.")
        out = []
        for root in roots:
            rows = [dict(r) for r in conn.execute(
                "WITH RECURSIVE t(code, depth, path) AS (SELECT ?, 0, '/' || ? || '/' UNION ALL SELECT c.icf_code, t.depth + 1, t.path || "
                "c.icf_code || '/' FROM base_icf c JOIN t ON c.parent_code = t.code "
                "WHERE instr(t.path, '/' || c.icf_code || '/') = 0) "
                "SELECT t.code, t.depth, b.title, (SELECT COUNT(*) FROM access_need_icf WHERE icf_code = t.code) AS access_need_icf_rows, "
                "(SELECT COUNT(*) FROM identity_icf_map WHERE icf_code = t.code AND retired_at IS NULL) AS \"identity_icf_map_rows (frozen, OD-77)\", "
                "(SELECT COUNT(*) FROM identity_need_icf WHERE icf_code = t.code AND retired_at IS NULL AND state IN ('stated','provisional')) "
                "AS identity_need_icf_reviewed, "
                "(SELECT COUNT(*) FROM identity_need_icf WHERE icf_code = t.code AND retired_at IS NULL AND state = 'pending') "
                "AS identity_need_icf_pending "
                "FROM t JOIN base_icf b ON b.icf_code = t.code ORDER BY t.path", [root, root])]
            out.append({"umbrella": root, "title": rows[0]["title"], "codes": rows[1:]})
        return {"umbrellas": out, "count": len(out)}


def raise_determination_gate(*, parameter_id: int, verdict: str, detail: str,
                             identity: str = None, icf: str = None, needs: str = None,
                             trigger_ref_id: str = None,
                             trigger_tier: int = None, trigger_evidence_type: str = None,
                             session: str, dry_run: bool = False):
    """Raise an H4 gate: a finding that caps a cell at `provisional` until resolved.

    THE GATE IS A ROW, NOT A FLAG, and that is the first of doctrine's three
    disciplines: "the gate binds ONLY WHERE A CHECK HAS ACTUALLY RUN -- no silent
    pretence of coverage." Zero rows means zero cells gated, which is the correct
    reading of "no check has run" rather than a gap.

    THE STRENGTH OF THE TRIGGER IS DERIVED WHEREVER IT CAN BE (CLAUDE.md rule 8), and
    this is the second discipline: "gate rows carry the tier and type of the triggering
    source, so a grey-tier CONTRADICTS cannot pin a T1-anchored cell indefinitely and
    thereby INVERT THE LADDER." A tier that an operator typed is a tier that can be
    typed wrong, and typing it wrong is precisely how the ladder gets inverted. So:

    * with --trigger-ref-id, tier and evidence_type are READ from that source and
      --trigger-tier / --trigger-evidence-type are REFUSED. The pointer supplies them;
      passing them too would be a second home for a fact the source already states
      (rule 5), and the same refusal `insert_economics_entry` makes for --year/--journal
      on an entry that carries a ref_id.
    * without one, both are REQUIRED. An audit-raised gate (an FDA UNLINKED on a
      structural absence) has no source to read, so the operator is stating the strength
      of their own finding -- explicitly, where a reader can see it was asserted rather
      than derived.

    RESOLUTION IS A SEPARATE VERB, deliberately. `resolve-determination-gate` exists
    because resolution "is a NAMED PATH -- evidence-auditor adjudication recorded on the
    cell together with its rationale -- so no cell sits at `provisional` with no owner of
    resolution". Letting this verb create an already-resolved row would permit a gate
    that never bound anything, which the table's own CHECK cannot catch because the shape
    is legal -- the same reason `add-parameter` takes no --status.
    """
    detail = (detail or "").strip()
    if not detail:
        raise Refusal(
            "--detail is required and may not be blank. A gate that cannot say what it "
            "found is a cell pinned at provisional for no stated reason, which is the "
            "deadlock the resolution discipline exists to prevent.")
    if verdict == "QUESTION":
        # A question states no strength: no source raised it, so no tier is invented for it (OD-21). The
        # engine reports it beside the cell and never lets it cap the cell.
        if trigger_ref_id or trigger_tier is not None or trigger_evidence_type:
            raise Refusal(
                "a QUESTION carries no --trigger-ref-id, --trigger-tier or --trigger-evidence-type: it is an "
                "objection to a published value, not a finding with a strength, and a tier typed onto it "
                "would let it pin a cell, or fail to, on a strength nobody established. Put the objection "
                "in --detail. To raise a finding that a source supports, use a verdict other than QUESTION.")
    elif trigger_ref_id and (trigger_tier is not None or trigger_evidence_type):
        raise Refusal(
            "--trigger-tier / --trigger-evidence-type are refused alongside "
            "--trigger-ref-id. The source states both, and this row POINTS at the "
            "source (rule 5); they are read from it. A typed tier is a tier that can be "
            "typed wrong, and a wrong one inverts the ladder the gate exists to protect.")
    if verdict != "QUESTION" and not trigger_ref_id and (trigger_tier is None or not trigger_evidence_type):
        raise Refusal(
            "a gate with no --trigger-ref-id must state --trigger-tier and "
            "--trigger-evidence-type. Doctrine requires every gate to carry the strength "
            "of what raised it, so a grey-tier finding cannot pin a T1-anchored cell. A "
            "gate that cannot say how strong its trigger was inverts the ladder by "
            "omission.")
    with connect(dry_run) as conn:
        param = conn.execute(
            "SELECT parameter_id, status, merged_into FROM base_parameters "
            "WHERE parameter_id=?", [parameter_id]).fetchone()
        if param is None:
            raise Refusal(
                f"parameter_id {parameter_id}: no such parameter. Mint one from a term:\n"
                f"  db.py add-parameter --term-id TERM-NNN --quantity-kind K --quantity-kind-quote Q --quantity-kind-source-url U --quantity-kind-source-page P --session ...")
        if param["status"] != "active":
            raise Refusal(
                f"parameter {parameter_id} is {param['status']}"
                + (f" (merged into {param['merged_into']})" if param["merged_into"] else "")
                + ". Gating a parameter that no longer stands on its own pins cells "
                  "nobody will look at.")
        if identity:
            dbcore.check_identity_live(conn, identity, "raise-determination-gate --identity")
        if identity and not dbcore.exists(conn, "base_taxonomy_identity", "identity_code", identity):
            raise Refusal(
                f"{identity!r} is not a live population code. Omit --identity to raise "
                f"the gate against EVERY lens on this parameter, which is what an audit "
                f"that does not yet know which cells exist should do.")
        for _flag, _val, _tbl, _col in (("--icf", icf, "base_icf", "icf_code"),
                                        ("--needs", needs, "access_needs", "need_code")):
            if _val and not dbcore.exists(conn, _tbl, _col, _val):
                raise Refusal(
                    f"{_flag} {_val!r} is not in {_tbl}. List the codes with SELECT {_col} FROM {_tbl}; "
                    f"omit {_flag} to gate every lens of that kind on this parameter.")
        dbcore.check_declared(conn, "determination_gates", "verdict", verdict,
                              "raise-determination-gate")
        if trigger_ref_id:
            src = conn.execute(
                "SELECT ref_id, tier, evidence_type FROM evidence_sources WHERE ref_id=?",
                [trigger_ref_id]).fetchone()
            if src is None:
                raise Refusal(f"{trigger_ref_id!r}: no such source.")
            if src["tier"] is None or not src["evidence_type"]:
                raise Refusal(
                    f"{trigger_ref_id} carries tier={src['tier']!r} "
                    f"evidence_type={src['evidence_type']!r}. A gate reads its strength "
                    f"from the source, and this source does not state it -- so the gate "
                    f"cannot be raised on it without asserting a strength nobody "
                    f"established. Fix the source, or raise the gate without a ref_id and "
                    f"state the strength as your own finding.")
            trigger_tier, trigger_evidence_type = src["tier"], src["evidence_type"]
        row = {"parameter_id": parameter_id, "identity_code": identity, "icf_code": icf,
               "needs_code": needs,
               "verdict": verdict, "trigger_ref_id": trigger_ref_id,
               "trigger_tier": trigger_tier,
               "trigger_evidence_type": trigger_evidence_type, "detail": detail,
               "raised_at": dbcore.now(), "raised_by_session": session}
        cur = conn.execute(f"INSERT INTO determination_gates ({','.join(row)}) "
                           f"VALUES ({','.join('?'*len(row))})", list(row.values()))
        return {"gate_id": cur.lastrowid, "parameter_id": parameter_id,
                "identity_code": identity, "icf_code": icf, "needs_code": needs, "verdict": verdict,
                "trigger_tier": trigger_tier,
                "trigger_evidence_type": trigger_evidence_type,
                "trigger_strength_source": ("none: a question states no strength" if verdict == "QUESTION"
                                            else "read from " + trigger_ref_id if trigger_ref_id
                                            else "asserted by operator"),
                "dry_run": dry_run}


def resolve_determination_gate(*, gate_id: int, rationale: str, session: str,
                               dry_run: bool = False):
    """Close an H4 gate by the named path, so the cell it pins has an owner.

    The third discipline, and the one that stops a gate becoming a deadlock: "resolution
    is a NAMED PATH -- evidence-auditor adjudication recorded on the cell together with
    its rationale -- so no cell sits at `provisional` with no owner of resolution." The
    schema already refuses a partial resolution (resolved_at, resolved_by_session and
    resolution_rationale arrive together or not at all); this verb is what makes the
    complete one reachable without hand SQL.

    RE-RESOLVING IS REFUSED. A resolved gate that is resolved again would overwrite the
    rationale of whoever actually adjudicated it, and the history of a cell's release is
    the only evidence that the release was considered. Reopening is a different act and
    owes its own verb and its own reason.
    """
    rationale = (rationale or "").strip()
    if not rationale:
        raise Refusal(
            "--rationale is required and may not be blank. Resolution is a NAMED PATH; a "
            "gate released with no stated reason is a cell let through by nobody.")
    with connect(dry_run) as conn:
        g = conn.execute(
            "SELECT gate_id, parameter_id, verdict, resolved_at, resolved_by_session "
            "FROM determination_gates WHERE gate_id=?", [gate_id]).fetchone()
        if g is None:
            raise Refusal(f"gate_id {gate_id}: no such gate.")
        if g["resolved_at"]:
            raise Refusal(
                f"gate {gate_id} was already resolved at {g['resolved_at']} by "
                f"{g['resolved_by_session']}. Re-resolving would overwrite the rationale "
                f"of whoever adjudicated it, and that record is the only evidence the "
                f"release was considered. Reopening is a different act.")
        conn.execute(
            "UPDATE determination_gates SET resolved_at=?, resolved_by_session=?, "
            "resolution_rationale=? WHERE gate_id=?",
            [dbcore.now(), session, rationale, gate_id])
        return {"gate_id": gate_id, "parameter_id": g["parameter_id"],
                "verdict": g["verdict"], "resolved_by_session": session,
                "dry_run": dry_run}


# The three lenses: each lens column, the base registry its real FK points into, and that registry's key. ONE home, `dbcore.LENS_COLUMNS`
# (the re-pointing of the ICF lens at `base_icf`, owner 2026-09-13, migration 081, is recorded there); the extraction and the determination
# it feeds name the lens the same way because they read the same dict.
_LENS_COLUMNS = dbcore.LENS_COLUMNS

# Columns on source_value_extractions whose CHECK declares a closed vocabulary. The
# MEMBERS are never listed here — dbcore.check_values() reads each column's own CHECK.
# What this list says is only WHICH columns to ask about. Verified 2026-09-10 against
# the live schema: all six yield a non-empty set, which matters because
# dbcore.check_declared() does `if allowed and value not in allowed` — an unparsed
# CHECK returns the empty set and turns the refusal silently OFF (the defect recorded
# in check_values' own docstring, where 16 of 108 vocabularies were unguarded).
_SVE_VOCAB_COLUMNS = (
    "claim_type", "extraction_method", "extraction_status",
    "root_type", "measurement_paradigm", "device_class",
    # ADDED 2026-09-13 with migration 075's writer. Read the same way as the six
    # above -- from the column's own CHECK, never a list restated in code.
    "figure_role", "comparator",
)

# The two relations that require a ROW referent, never a label -- the table's own
# CHECK (`relation NOT IN ('condition_on','derived_from') OR to_extraction_id IS NOT
# NULL`), mirrored here so the CLI can name the reason instead of letting SQLite say
# "CHECK constraint failed".
def _row_only_relations(conn):
    """The relations whose referent must be a row, read from extraction_relations' own CHECK
    (`relation NOT IN (...) OR to_extraction_id IS NOT NULL`): the edges by which a figure LEANS on another (it holds
    only given it, or is computed from it). Was a typed tuple beside that CHECK (rule 8). A parse failure refuses,
    never permits."""
    sql = conn.execute("SELECT sql FROM sqlite_master WHERE type='table' AND name='extraction_relations'").fetchone()
    m = re.search(r"relation\s+NOT\s+IN\s*\(([^)]*)\)\s*OR\s+to_extraction_id\s+IS\s+NOT\s+NULL", sql[0] if sql else "")
    if not m:
        raise Refusal("extraction_relations' CHECK naming the relations that need a row referent cannot be read; "
                      "nothing was written.")
    return tuple(re.findall(r"'([^']+)'", m.group(1)))


def _covering_scan(conn, ref_id: str, parameter_id):
    """The strongest source_scans row that COVERS (ref_id, parameter_id), or None.

    One rule, the one v_scan_ledger (migration 103) states: a catalogue reading covers every
    parameter up to its catalogue_version; a targeted reading covers its target. Read here
    so add-extraction and amend-extraction refuse what the ledger would show as unread.
    A provision row (parameter_id None, migration 170) has no ledger pair, and `record-scan` has no
    provision mode: until it has one, a provision row is covered by a catalogue reading of its source
    (the whole source read, run-pipeline section 3), never by one targeted at a parameter.
    """
    return conn.execute(
        "SELECT scan_id, text_scope, method FROM source_scans WHERE ref_id=? AND "
        "((mode='catalogue' AND (? IS NULL OR catalogue_version>=?)) OR (mode='targeted' AND "
        "target_parameter_id=?)) ORDER BY (text_scope='full') DESC, (method='full-read') "
        "DESC, scan_id DESC LIMIT 1", (ref_id, parameter_id, parameter_id, parameter_id)).fetchone()


def _refuse_figure_on_provision(cells: dict, context: str):
    """A provision row states no number (2026-12-07, sixth): a unit is a figure's scale and a comparator its direction,
    so a provision row carrying either is a figure, and a figure is filed under its parameter. Read by add-extraction
    and amend-extraction. The schema does not hold this: migration 170's CHECK reads claim_type only."""
    given = [c for c in ("claimed_unit", "comparator") if cells.get(c) is not None]
    if given:
        raise Refusal(f"{context}: a statement about a provision carries no {' or '.join(given)}: a unit or a "
                      f"comparator makes it a figure, and a figure is filed under its parameter (owner 2026-12-07, "
                      f"sixth): write it with --parameter-id. Nothing was written.")


def _require_full_scan_for_verified(conn, ref_id: str, parameter_id, context: str):
    """OR-11a (owner 2026-10-29): `verified` requires a recorded FULL-scope reading that covers
    the row's parameter. Before this, `verified` was a self-declared word nothing read.
    A provision row (parameter_id None) is refused outright: no reading can yet be recorded as covering
    a provision, so no reading can warrant `verified` for one."""
    if parameter_id is None:
        raise Refusal(
            f"{context}: extraction_status='verified' requires a full-scope reading that covers the row's "
            f"subject (OR-11a), and a provision row's subject is a provision: `record-scan` records a reading "
            f"against parameters only, so no reading can yet be recorded as covering a provision. Leave the "
            f"row preliminary or reviewed until a reading's coverage of a provision can be recorded. Nothing "
            f"was written.")
    scan = _covering_scan(conn, ref_id, parameter_id)
    if scan is None or scan["text_scope"] != "full":
        have = "no reading covers it" if scan is None else (
            f"the strongest covering reading is scan {scan['scan_id']} at "
            f"text_scope={scan['text_scope']!r}")
        raise Refusal(
            f"{context}: extraction_status='verified' requires a full-scope reading of "
            f"{ref_id} that covers parameter {parameter_id} (OR-11a, owner 2026-10-29); "
            f"{have}. Derive the whole text (scripts/research/full_text.py), record it "
            f"(db.py record-scan --text-scope full), then mark the row verified. Nothing "
            f"was written.")


def _refuse_exempt_with_body(ref_id: str, field: str, context: str) -> str:
    """`--verbatim-exempt` is for a quote read off a PERSISTED PAGE IMAGE, or for a source with
    nothing decodable held. Returns the marker tail to append: the page renders it rests on
    (`" (page renders held: a; b)"`), or "" when the source holds no decodable body.

    A decodable body is a fetched text page, a derived text, or a PDF with a text layer
    (`retrieval_log.decodable_body_artefacts`, the test `full_text.py` reports by). With one
    held and no page render (`retrieval_log.page_render_artefacts`: manifest derivation_kind
    PAGE_RENDER_KIND, written by scripts/research/page_image.py), a quote that is not in it
    was typed from memory or read from pages never persisted (R10, CLAUDE.md 5(c)); the
    exemption is refused. A PDF this container cannot open is refused too: a gate that cannot
    examine does not pass. One home of the rule; observe-term, add-extraction and
    relate-extraction --quote all call it."""
    rl = _retrieval_log()
    renders = rl.page_render_artefacts(ref_id)
    if renders:
        return f" (page renders held: {'; '.join(renders[:3])})"
    bodies = rl.decodable_body_artefacts(ref_id)
    if not bodies:
        return ""
    unexamined = any(b.endswith(rl.UNEXAMINABLE_PDF) for b in bodies)
    why = ("this container cannot examine the PDF's text layer: run "
           ".claude/hooks/ensure-deps.sh" if unexamined else
           f"{field} must be read off those bytes")
    raise Refusal(
        f"{context}: --verbatim-exempt refused (R10) -- {len(bodies)} decodable body "
        f"artefact(s) are held for {ref_id} ({'; '.join(bodies[:3])}) and no page render, so "
        f"{why}, or the pages it comes from persisted as images first: python3 "
        f"scripts/research/page_image.py --artefact <sha16>.pdf --pages <n> --session "
        f"<session> --ref-id {ref_id} (manifest derivation_kind {rl.PAGE_RENDER_KIND!r}; "
        f"an older render recorded under another kind does not count and is re-rendered "
        f"with that verb). The exemption is for a quote no held text can carry. Nothing "
        f"was written.")


def _fmt_num(x: float) -> str:
    """Render a float back to a plain value string, without a forced decimal tail."""
    return str(int(x)) if x == int(x) else repr(x)


def _payload_bodies(pay, flag: str, why: str):
    """Every readable text body inside a persisted payload, for a bytes-not-memory check.

    FACTORED OUT 2026-09-13 so `set-icf-title` reads the bytes of a persisted payload. Two copies of a
    bytes-verification would be two places for the archive-member bug below to come back.

    READS ARCHIVE MEMBERS, NOT JUST RAW BYTES, and that is the whole reason this is more
    than `read_bytes()`. The first version of the ICD-11 check substring-matched the raw
    file, and the only artefact it will ever be pointed at is WHO's release file -- a
    DEFLATE-COMPRESSED ZIP in which no code occurs literally. Measured: b"MB56" in the raw
    zip -> False; in the decompressed member -> True. So the check refused the very payload
    that proved the anchor, and the ruling it enforced was unexecutable.
    """
    pay = Path(pay)
    if "retrieval-log" not in pay.parts:
        raise Refusal(f"{flag} {str(pay)!r} REFUSED: must live under retrieval-log/, which "
                      f"is the only store a later audit can diff against.")
    if not pay.exists():
        raise Refusal(f"{flag} {str(pay)!r} REFUSED: file does not exist. {why}.")
    bodies = [pay.read_bytes().decode("utf-8", errors="replace")]
    if zipfile.is_zipfile(pay):
        with zipfile.ZipFile(pay) as zf:
            for member in zf.namelist():
                # Bounded: a release file's members are text tabulations. A member larger
                # than 64 MiB is not what this check is for, and decompressing it blindly
                # is how a zip becomes a denial of service.
                if zf.getinfo(member).file_size <= 64 * 1024 * 1024:
                    bodies.append(zf.read(member).decode("utf-8", errors="replace"))
    return bodies


def _verbatim(text: str, ref_id: str = None):
    """Does `text` occur in a persisted retrieval artefact? (found, detail).

    A THIN WRAPPER, AND THAT IS THE POINT. The implementation lived here and walked the
    manifest itself, which put the byte-matching rule in the write path -- a writer that
    verifies itself verifies nothing, which is the reason `retrieval_log.py` is
    deliberately outside that path in the first place (its own module docstring says so).
    It now lives beside the bytes as `retrieval_log.quote_in_artefacts`, where
    `--verify-authors` already lives, and where the normalisation it needs can be reused.

    THE OLD IMPLEMENTATION WAS A RAW BYTE SUBSTRING and was anti-correlated with
    evidential quality: measured across the ten committed extractions, it rejected two
    genuine quotes -- one because the payload is JATS XML and inline markup splits every
    sentence citing a figure, one because the publisher wrote a space before a full stop
    -- while accepting a bibliographic TITLE lifted from an esummary record. The shared
    function normalises to letters and digits, so a quote must still be a quote but no
    longer has to survive the publisher's typography.
    """
    return _retrieval_log().quote_in_artefacts(text, ref_id=ref_id)


def _require_stated_numbers(text, claimed_value, claim_type, value_as_written, field, context):
    """Every number in `claimed_value` is one `text` states -- compared as a number, not as digits.

    The old guard asked whether the digit RUNS of the claim were substrings of the quote with its
    punctuation removed, so `12` passed under "no higher than 1.2 m", `0.6` under "6.0 s" and `1:1`
    under "1:12": a figure with a shifted decimal point governed a published value. The reader is
    `retrieval_log.number_tokens`, which reads before punctuation goes. The rules, in order:

    (a) an AMBIGUOUS claimed token (`1.200`, `1,200`) is refused: enter `1200` or `1.2`.
    (b) a claimed RATIO is stated when the quote states it as a symbol ratio, or when each of its
        operands equals, once, a number the quote states as a WHOLE token (`1 in 12`, `1 zu 12`,
        `12分の1` once `_cjk_to_arabic` has run). An operand of another symbol ratio does not
        count, so `AS 1428.1:2021` cannot hide `1 in 12` and `1:12` is not stated by "1:20 ... 12 m".
    (c) any other claimed number equals a number the quote states (operands and pieces count).
    (d) a number matched only by an AMBIGUOUS quote token, or by nothing, is not stated as a
        numeral. The row is then accepted only with `value_as_written`: the source's own wording of
        the figure ("vijf procent", "viisi prosenttia", "1,200"), which must be a literal span of
        the quote (`wording in text`: punctuation, case and spacing as they stand, because a
        normalisation that deletes separators lets `1,200` pass under `120.0` or `12,00`) and
        must not state a different figure (every number in it, CJK numerals converted as the quote's
        are, must be ambiguous and have a claimed number among its readings). When every claimed
        number is stated, `value_as_written` is refused: the column is not for copying numerals.

    A claim of a QUANTITY type (`dbcore.QUANTITY_CLAIM_TYPES`; none given counts as one) that holds
    no number at all is refused, and the message says where the numeral and the wording go.

    KNOWN AND ACCEPTED, because no table of number words is kept to check them (CLAUDE.md rule 8):
    a plain `12` is stated by "1:12"; a ratio written in words is matched by its operands only; and
    A WORDING THAT CONTAINS NO NUMERAL IS NOT CHECKED FOR MEANING. It must be a literal span of the
    quote, nothing more, so ANY WORD OR LETTER OF THE QUOTE DEFEATS THE GUARD: `12` under "no higher
    than 1.2 m" is accepted with the wording "higher", or "m", or "e". The tests show one such case
    per headline refusal (T008-RES). That the wording means the claimed number is the extractor's
    judgment, recorded by the column and the row's session; the adversarial pass and a reviewer
    check it. No length or word rule is added: a one-character wording (五) can be legitimate.
    Not read, so no route (stop and report, per the task file): signs, units, fractions, mixed
    numbers, powers of ten, an Arabic decimal separator, a leading comma decimal, a worded ratio's
    meaning. Inherent ambiguity is resolved by letting a token match either reading
    (`retrieval_log.number_tokens`). `amend-extraction` cannot clear a wording (a blank --value is
    refused), and an exempt row's wording is stored unchecked on insert but checked on amend.
    """
    rl = _retrieval_log()
    claimed = str(claimed_value).strip() if claimed_value is not None else ""
    wording = str(value_as_written).strip() if value_as_written is not None else ""
    if not claimed:
        if wording:
            raise Refusal(f"{context}: --value-as-written was given but there is no claimed value "
                          f"to translate. Nothing was written.")
        return
    claim = rl.number_tokens(claimed)
    if not claim:
        if claim_type is None or claim_type in dbcore.QUANTITY_CLAIM_TYPES:
            raise Refusal(
                f"{context}: claimed_value {claimed!r} states no number, and a claim of type "
                f"{claim_type or 'numerical'!r} states a quantity. Enter the numeral in "
                f"--claimed-value and the unit in --claimed-unit, and give the source's own "
                f"wording of the figure in --value-as-written (it must occur in the quote). "
                f"Nothing was written.")
        if wording:
            raise Refusal(f"{context}: --value-as-written was given but claimed_value "
                          f"{claimed!r} contains no number to translate. Nothing was written.")
        return
    for _, readings, _ in claim:
        if len(readings) > 1:
            raise Refusal(
                f"{context}: claimed_value {claimed!r} is ambiguous ({sorted(map(str, readings))}): "
                f"a lone group of three digits after a point or comma may be a decimal or a "
                f"thousands group. Enter the unambiguous form (1200 or 1.2), and if the source "
                f"writes it the ambiguous way give that in --value-as-written. Nothing was written.")
    quote = [t for t in rl.number_tokens(_cjk_to_arabic(text), quote_side=True) if len(t[1]) == 1]

    def stated(kind, reading):
        if kind == "num":
            return any(k == "num" and reading in r for k, r, _ in quote)
        if any(k == "ratio" and reading in r for k, r, _ in quote):
            return True
        whole = [r for k, r, w in quote if k == "num" and w]
        for operand in reading:                      # each operand consumes one whole token
            hit = next((i for i, r in enumerate(whole) if operand in r), None)
            if hit is None:
                return False
            del whole[hit]
        return True

    unstated = [next(iter(r)) for k, r, _ in claim if not stated(k, next(iter(r)))]
    if not unstated:
        if wording:
            raise Refusal(
                f"{context}: --value-as-written was given, but the quote states every claimed "
                f"number as a numeral. The column holds the source's wording of a figure it "
                f"does not write as a numeral; it is not for copying one. Drop it. Nothing was "
                f"written.")
        return
    shown = ", ".join(":".join(map(str, u)) if isinstance(u, tuple) else str(u) for u in unstated)
    if not wording:
        raise Refusal(
            f"{context}: claimed_value {claimed!r}: {shown} is not stated as a numeral in the "
            f"verified {field} (compared as numbers: 12 is not 1.2, and 1:1 is not 1:12). A number "
            f"attached to a quote rather than read from one is the 2026-08-19 fabrication shape "
            f"with a figure in place of an author. If the source writes the figure in words or "
            f"with an ambiguous mark, enter the numeral in --claimed-value and the source's own "
            f"wording in --value-as-written; otherwise quote the sentence that states it. "
            f"Nothing was written.")
    if wording not in text:
        raise Refusal(
            f"{context}: --value-as-written {wording!r} is not a literal span of {field} "
            f"(punctuation, case and spacing as they stand). It is the span of the verified "
            f"quote that the numeral translates. Nothing was written.")
    pool = set()
    for k, r, _ in claim:
        reading = next(iter(r))
        pool.add(reading)
        if k == "ratio":
            pool.update(reading)
    for _, readings, _ in rl.number_tokens(_cjk_to_arabic(wording)):
        if len(readings) == 1 or not readings & pool:
            raise Refusal(
                f"{context}: --value-as-written {wording!r} states a figure of its own "
                f"({sorted(map(str, readings))}) that is not a reading of the claimed value "
                f"{claimed!r}. It may hold numerals only where they are ambiguous (1,200) and "
                f"one reading is the claimed number; a clear numeral belongs in --claimed-value. "
                f"Nothing was written.")


def _require_verbatim(text: str, ref_id: str, field: str, context: str,
                      exempt_reason: str = None, claimed_value: str = None,
                      claim_type: str = None, value_as_written: str = None):
    """Refuse a quoted field that is not in the bytes -- ONE RULE, EVERY QUOTED COLUMN.

    The verifier had exactly one call site before 2026-09-13: `extraction_relations.quote`,
    on comparator edges. Meanwhile `insert_extraction` wrote `claim_text` -- the sentence a
    determination actually rests on -- behind nothing but a not-blank test. So the strongest
    guarantee in the writer was attached to the weakest column, and `add-extraction` would
    accept `--claim-text "the study found corridors of 1200mm"` typed from memory while
    refusing a `--quote` beside it. Demonstrated during the audit: claimed_value 9999 with
    an invented claim_text landed and governed a determination.

    IT ALSO MAKES `derive-extraction` HONEST. That verb reasons from the premise that "the
    base and delta rows' own claim_text values already passed that check when those rows
    were written". They had not -- nothing verified claim_text -- so the verb succeeded only
    when a base row's text HAPPENED to be in a payload. Now the premise is true.

    THE NUMBER MUST BE IN THE QUOTE. A numerical claim whose own numbers are not stated by the
    verified sentence is a number attached to a quote rather than read from one, which is
    exactly how `1525` and `9999` reached the table during the audit -- both with quotes
    that verified, because the quote was a TITLE and the title was genuinely in the payload.
    `_require_stated_numbers` does that comparison, as numbers and not as digit runs.

    EXEMPTION IS EXPLICIT AND LEDGERED, never silent. A clause read from a standards PDF
    that was never persisted as an artefact is a real case; "I could not be bothered to
    retrieve it" is not, and the two are indistinguishable unless the operator writes the
    reason down. An exemption is refused when the text WOULD have verified, so it cannot
    become the lazy default.
    """
    if exempt_reason:
        found, where = _verbatim(text, ref_id)
        if found:
            raise Refusal(
                f"{context}: --verbatim-exempt was given, but {field} DOES occur in a "
                f"persisted artefact ({where}). Drop the exemption -- it is for text no "
                f"retrieval artefact can carry, not for text that verifies.")
        return _retrieval_log().exempt_marker(
            exempt_reason, _refuse_exempt_with_body(ref_id, field, context))

    found, where = _verbatim(text, ref_id)
    if not found:
        raise Refusal(
            f"{context}: {field} does not occur in any persisted retrieval artefact "
            f"({where}). Either the payload behind it was never retrieved and persisted "
            f"(R10 -- retrieve it first, retrieval_log.fetch()), or it was typed from "
            f"memory rather than read off the bytes (CLAUDE.md 5(c)). If no artefact can "
            f"carry this text -- a clause from a standards PDF, say -- pass "
            f"--verbatim-exempt with the reason, which is ledgered on the row. "
            f"Nothing was written.")

    _require_stated_numbers(text, claimed_value, claim_type, value_as_written, field, context)
    return None


def _refuse_gloss_as_value(conn, ref_id, claim_type, claimed_value, claim_text, context):
    """Refuse a non-quantity `claimed_value` that is not the passage's own words, unless the source is recorded English.

    CLAUDE.md, three things (2): "never English into `claimed_value`". The premise check of 2026-12-14 (F11) found
    qualitative values on Japanese, Dutch, French, Spanish and Swedish sources written as English the passage does
    not contain. A figure (`dbcore.QUANTITY_CLAIM_TYPES`) is held by `_require_stated_numbers` instead. A source with
    no `lang_detected` is not taken as English: the engine excludes its figures for the same reason ("language not
    recorded"), so the operator records the language first. "Occurs" is `retrieval_log.normalise_quote`, the one
    matching rule the quote itself passed."""
    if claim_type in dbcore.QUANTITY_CLAIM_TYPES or claimed_value is None or claim_text is None:
        return
    lang = conn.execute("SELECT lang_detected FROM evidence_sources WHERE ref_id=?", (ref_id,)).fetchone()
    lang = (lang[0] or "").strip() if lang else ""
    if lang.lower() == "en":
        return
    norm = _retrieval_log().normalise_quote
    value = norm(str(claimed_value))
    if value and value in norm(str(claim_text)):
        return
    raise Refusal(
        f"{context}: --claimed-value {claimed_value!r} does not occur in --claim-text, and {ref_id} is "
        + (f"recorded as {lang!r}, not English" if lang else "not recorded in any language (lang_detected is empty)")
        + ". A qualitative value is the passage's own words: never English into claimed_value (CLAUDE.md, the three "
          "things, (2)). Write the words of the passage that state it, and ask for the English rendering of the "
          "claim_text with db.py request-translation."
        + ("" if lang else " The source records no language: record the one its logged bytes carry first, with db.py "
                           "amend-source --field lang_detected and a --reason saying where in the bytes it is read.")
        + " Nothing was written.")


_CJK_DIGITS = {"〇": 0, "零": 0, "一": 1, "二": 2, "三": 3, "四": 4,
               "五": 5, "六": 6, "七": 7, "八": 8, "九": 9}
_CJK_UNITS = {"十": 10, "百": 100, "千": 1000}


def _cjk_num(run):
    """Parse one contiguous CJK numeral (十二, 百二十, 七十五) into an int, or None."""
    total = cur = 0
    for ch in run:
        if ch in _CJK_DIGITS:
            cur = _CJK_DIGITS[ch]
        elif ch in _CJK_UNITS:
            total += (cur or 1) * _CJK_UNITS[ch]
            cur = 0
        else:
            return None
    return total + cur


def _cjk_to_arabic(text):
    """`text` with each run of CJK numerals rewritten as its Arabic value.

    Used ONLY to widen the number-in-the-quote check for CJK sources: `_require_stated_numbers`
    applies it to the quote before the number reader runs. 分の is not in
    the character class, so 十二分の一 splits into the runs 十二 and 一 and renders
    "12分の1" -- which is how the figure is read aloud and how every secondary source
    in this corpus writes it.
    """
    return re.sub(r"[〇零一二三四五六七八九十百千]+",
                  lambda m: str(_cjk_num(m.group(0)))
                  if _cjk_num(m.group(0)) is not None else m.group(0),
                  text)


def _refuse_live_confirmation(conn, context, to_extraction):
    """A `confirms` edge aimed at a row a LIVE PROXY determination is governed by would change the
    marker the engine writes for it (only a proxy determination reads the edges), and nothing
    recomputes a stored marker: `derivation_sha` does not hash them. Refused the way `amend-source`
    refuses to re-tier a source such a determination rests on: retire it, add the edge,
    re-determine."""
    live = dbcore.live_determinations_linked(conn, to_extraction, governing_only=True,
                                             proxy_only=True)
    if live:
        raise Refusal(
            f"{context}: extraction {to_extraction} governs live proxy determination(s) "
            f"{', '.join(map(str, live))}. A confirms edge to it would change the marker "
            f"that determination should carry, and the stored marker is not recomputed. "
            f"Retire the specification first (db.py retire-specification), add the edge, "
            f"then re-determine. Nothing was written.")


def _refuse_bad_derived_input(conn, context: str, inp):
    """A figure a derived row is computed FROM must be one a source states and the engine could publish: a `claim` or
    a `finding` (not a `condition`, not itself derived), not skimmed (`dbcore.NOT_PUBLISHABLE_METHODS`, the owner's
    2026-10-09 rule) and not contradicted, with a quote of its own and a locator, as strict as R3 is for the same
    source (a regulatory-stratum source, tier 4 to 6, needs a structured pinpoint, not only a prose section). The
    ONE home of those rules for every writer of a `derived_from` edge (derive-extraction, add-extraction,
    relate-extraction): a derived row stores neither quote nor locator (OD-40), so what it rests on is checked here."""
    xid = inp["extraction_id"]
    _refuse_retired_figure(conn, xid, context)
    if inp["figure_role"] not in ("claim", "finding"):
        raise Refusal(f"{context}: input {xid} is a {inp['figure_role']!r} row. A derived figure is computed from "
                      f"figures a source states (a claim or a finding); a condition qualifies a figure and a derived "
                      f"row has no words of its own. Nothing was written.")
    if inp["extraction_method"] in dbcore.NOT_PUBLISHABLE_METHODS:
        raise Refusal(f"{context}: input {xid} was read by {inp['extraction_method']!r}, which is not publishable "
                      f"(owner 2026-10-09). A figure computed from it would carry the standing of a full reading it "
                      f"does not have. Read the source in full first. Nothing was written.")
    if (inp["extraction_status"] or "") == "contradicted":
        raise Refusal(f"{context}: input {xid} is contradicted. Nothing computed from it stands. "
                      f"Nothing was written.")
    if not (inp["claim_text"] or "").strip():
        raise Refusal(f"{context}: input {xid} has no quote of its own, and a derived figure's words are its inputs' "
                      f"(an input that is itself derived has none). Derive from rows a source states. "
                      f"Nothing was written.")
    levels = [c for c in dbcore.columns(conn, "source_value_extractions") if c.startswith("loc_") and c != "loc_note"]
    esc = "[UNVERIFIED-QUANT]" in (inp["notes"] or "")
    pin = any(str(inp[c] or "").strip() for c in levels) or (inp["clause_id"] is not None and bool(conn.execute(
        f"SELECT {dbcore.clause_pinpoint_sql(conn)} FROM (SELECT ? AS clause_id, ? AS ref_id) x",
        (inp["clause_id"], inp["ref_id"])).fetchone()[0]))
    tier = conn.execute("SELECT tier FROM evidence_sources WHERE ref_id=?", (inp["ref_id"],)).fetchone()
    regulatory = bool(tier and tier[0] is not None and int(tier[0]) >= dbcore.REGULATORY_FROM_TIER)
    if not esc and not pin and (regulatory or not str(inp["source_section"] or "").strip()):
        raise Refusal(f"R3: derived figure's input {xid} has no locator" +
                      (" a code, standard or statute numbers its clauses, so the pinpoint hierarchy is owed, not only a "
                       "prose section" if regulatory and str(inp["source_section"] or "").strip() else "") +
                      f", so the derived figure cannot be found again. Nothing written.")


def _refuse_derived_mismatch(conn, extraction_id: int, context: str):
    """Refuse a derived figure that disagrees with its own base + delta: the ONE home of that arithmetic, run
    by every writer that can complete a derived row (add-extraction, relate-extraction, amend-extraction to
    `derived`; derive-extraction reaches it through add-extraction). It reads EVERY `v_derived_figure_check`
    row of the extraction (one per base x delta pair) and refuses when any disagrees, which is
    `extraction_relations_integrity`'s own rule, so that blocking check never fails a row a writer accepted.
    The raise happens inside the caller's transaction, so it rolls back the row and its edges. Tolerance: that
    check's EPSILON, so the writer accepts the 0.1 + 0.2 = 0.3 it also accepts.

    WHAT IS NOT CHECKED: the view joins on equal units and plain numerals, so a row converted between units
    (a derived figure in mm over a base in m) or whose base is a range is not compared; integrity reports it
    UNCHECKED. `derive-extraction` refuses two inputs in two units (T-063), so such a row can only arrive by
    `add-extraction` / `relate-extraction` / `amend-extraction`, and it carries no record of its conversion."""
    checked = conn.execute("SELECT stored, recomputed FROM v_derived_figure_check WHERE derived_id = ?",
                           (extraction_id,)).fetchall()
    for bad in checked:
        if abs(bad["recomputed"] - bad["stored"]) > 1e-9:
            raise Refusal(f"{context}: derived figure {bad['stored']} disagrees with its own base + delta "
                          f"({bad['recomputed']}). A derived figure that contradicts its inputs is the "
                          f"defect this check exists to stop. Nothing was written.")
    roles = {r[0] for r in conn.execute("SELECT input_role FROM extraction_relations WHERE from_extraction_id = ? "
                                        "AND relation = 'derived_from'", (extraction_id,))}
    if not checked and {"base", "delta"} <= roles:
        raise Refusal(f"{context}: derived figure {extraction_id} has a base and a delta but nothing can recompute "
                      f"it: the check joins plain numerals in ONE unit, and a ratio, a range, a missing unit or two "
                      f"units cannot be summed by it. A figure no check can recompute is a number trusted on faith. "
                      f"Nothing was written.")


def _write_relation_edge(conn, *, from_id: int, from_ref_id: str,
                         from_figure_role, from_comparator,
                         relation: str, session: str, context: str,
                         to_extraction: int = None, to_label: str = None,
                         to_kind: str = None, stated: str = None, quote: str = None,
                         input_role: str = None, notes: str = None,
                         cross_source_reason: str = None,
                         verbatim_exempt: str = None) -> int:
    """Validate and INSERT one `extraction_relations` row. The one place every
    refusal in this junction's CHECK constraints is restated as a sentence — shared
    by `add-extraction`, `relate-extraction` and `derive-extraction` so there is one
    copy of this logic, not three (CLAUDE.md rule 5 applies to a validation rule as
    much as to a stored fact).

    `from_figure_role` / `from_comparator` are passed in rather than re-queried:
    `insert_extraction` calls this AFTER inserting the row it qualifies but before
    that row is necessarily visible to a fresh SELECT in every SQLite build, and the
    values are already in hand either way.
    """
    if not relation:
        raise Refusal(f"{context}: --relation is required.")
    for end in (from_id, to_extraction):          # every route that writes an edge (T-078)
        if end is not None:
            _refuse_retired_figure(conn, end, context)
    dbcore.check_declared(conn, "extraction_relations", "relation", relation, context)

    has_row = to_extraction is not None
    has_label = to_label is not None
    if has_row and has_label:
        raise Refusal(
            f"{context}: pass --to-extraction OR --to-label, never both -- the "
            f"referent is a row this project holds, or a label describing one it "
            f"does not, never both at once.")
    if not has_row and not has_label:
        raise Refusal(
            f"{context}: pass --to-extraction or --to-label -- an edge naming no "
            f"referent describes nothing.")

    if not (quote or "").strip():
        raise Refusal(
            f"{context}: --quote is required. Mirrors the verbatim floor "
            f"--claim-text already puts on the row itself: a comparator asserted "
            f"with nothing of the source's own phrasing behind it is not a "
            f"comparator this project has actually read.")

    if has_row:
        if to_extraction == from_id:
            raise Refusal(
                f"{context}: --to-extraction {to_extraction} is the same row this "
                f"edge is FROM. A figure cannot be its own comparator.")
        target = conn.execute(
            "SELECT * FROM source_value_extractions WHERE extraction_id=?",
            (to_extraction,)).fetchone()
        if target is None:
            raise Refusal(
                f"{context}: --to-extraction {to_extraction}: no such extraction. "
                f"condition_on/derived_from name a figure this project actually "
                f"holds as a row -- extract it first, or use --to-label for a "
                f"referent that is not yet its own row.")
        if relation == "derived_from":
            _refuse_bad_derived_input(conn, context, target)
        if relation in _row_only_relations(conn) and target["ref_id"] != from_ref_id \
                and not (cross_source_reason or "").strip():
            raise Refusal(
                f"{context}: --to-extraction {to_extraction} was extracted from "
                f"{target['ref_id']}, not {from_ref_id} -- a {relation} edge across "
                f"sources is a SYNTHESIS act (drawing a condition or a derivation "
                f"from a different document than the one asserting the figure), "
                f"not a plain pointer. Pass --cross-source with a reason to make "
                f"that explicit, or point at a same-source row.")
        if relation == "confirms":
            _refuse_live_confirmation(conn, context, to_extraction)
        if relation == "condition_on":
            # The edge points FROM the claim that holds only under the condition TO the condition
            # (assess_cell.compose_value). Both refusals are about what that direction does to a
            # headline: an edge ARRIVING at a claim conditions nothing, so a pair filed both ways
            # would take both claims out of it.
            if conn.execute(
                    "SELECT 1 FROM extraction_relations WHERE relation = 'condition_on' "
                    "AND from_extraction_id = ? AND to_extraction_id = ?",
                    (to_extraction, from_id)).fetchone():
                raise Refusal(
                    f"{context}: extraction {to_extraction} already has a condition_on edge TO "
                    f"{from_id}; this one, FROM {from_id} TO {to_extraction}, would make each the "
                    f"condition of the other and take both claims out of any headline. --from is "
                    f"the claim that holds only under the condition, --to is the condition. "
                    f"Nothing was written.")
            if dbcore.live_determinations_linked(conn, from_id, governing_only=True) \
                    and not conn.execute(
                        "SELECT 1 FROM extraction_relations WHERE relation = 'condition_on' "
                        "AND from_extraction_id = ?", (from_id,)).fetchone():
                raise Refusal(
                    f"{context}: extraction {from_id} governs a live determination; a condition_on "
                    f"edge from it would move it out of that headline without re-deciding it. "
                    f"Retire the specification first (db.py retire-specification), add the edge, "
                    f"re-determine. Nothing was written.")
        if to_kind is not None:
            raise Refusal(
                f"{context}: --to-kind is meaningless with --to-extraction -- a row "
                f"referent already carries its own kind in its own data. Omit "
                f"--to-kind, or use --to-label if the referent is not a row.")
    else:
        if relation in _row_only_relations(conn):
            raise Refusal(
                f"{context}: relation={relation!r} requires --to-extraction (a row "
                f"this project actually holds), not --to-label -- you cannot be "
                f"conditioned by, or computed from, a figure that does not exist as "
                f"a row.")
        if not to_kind:
            raise Refusal(
                f"{context}: --to-label requires --to-kind -- what sort of thing "
                f"the label names, one of {_vocab_help('to_kind')}.")
        dbcore.check_declared(conn, "extraction_relations", "to_kind", to_kind, context)
        if stated == "named" and to_label not in quote:
            raise Refusal(
                f"{context}: --stated named asserts the source NAMES this referent "
                f"by the label given ({to_label!r}), but --quote does not contain "
                f"that label as a substring. Either quote the passage that actually "
                f"names it, or this referent is --stated unnamed/inferred instead.")

    if not stated:
        raise Refusal(f"{context}: --stated is required, one of {_vocab_help('stated')}.")
    dbcore.check_declared(conn, "extraction_relations", "stated", stated, context)
    if stated == "unnamed" and has_row:
        raise Refusal(
            f"{context}: stated=unnamed cannot carry a row referent -- an unnamed "
            f"referent has, by definition, nothing this project could have resolved "
            f"to a row.")
    if to_kind == "unnamed" and stated != "unnamed":
        raise Refusal(
            f"{context}: to_kind=unnamed requires stated=unnamed -- the two "
            f"describe the same fact from two columns and must not disagree.")

    is_derivation = relation == "derived_from"
    if is_derivation and not input_role:
        raise Refusal(
            f"{context}: relation=derived_from requires --input-role, one of "
            f"{_vocab_help('input_role')}.")
    if not is_derivation and input_role:
        raise Refusal(
            f"{context}: --input-role is meaningful only with relation=derived_from "
            f"(this edge is {relation!r}). Omit it.")
    if input_role:
        dbcore.check_declared(conn, "extraction_relations", "input_role",
                              input_role, context)

    if relation in ("insufficient", "audited_against") and from_figure_role == "claim":
        raise Refusal(
            f"{context}: figure_role='claim' cannot carry a {relation!r} edge -- a "
            f"row finding the baseline inadequate, or auditing subjects against it "
            f"rather than measuring independently, asserts no absolute value of its "
            f"own; grade it figure_role='finding'. If the source ALSO states an "
            f"absolute value, that is a SECOND row, not this one relabelled.")

    if relation == "delta_over" and not from_comparator:
        raise Refusal(
            f"{context}: relation=delta_over requires --comparator on the row "
            f"(source_value_extractions.comparator) -- 'more than thirty "
            f"centimetres' is comparator='>' against 30, and storing a bare 30 "
            f"turns a floor into a point. Set --comparator when writing the row.")

    verified, where = _verbatim(quote, from_ref_id)
    if not verified:
        # GAP-007, closed 2026-09-18 (batch 18). `add-extraction` has carried
        # --verbatim-exempt since it was built; this edge writer never received it, so
        # the refusal below TOLD THE READER TO USE A FLAG THAT COULD NOT REACH IT. That
        # is worse than a missing flag: the message is a correct instruction to an
        # impossible action, and the only ways past it were to abandon a true extraction
        # or to weaken the check for everyone.
        #
        # It bites exactly where the evidence is oldest. `quote_in_artefacts` cannot
        # decode a scanned PDF's text layer, so NO quote from a microfiche-era report can
        # ever match byte-for-byte -- and the pre-1990 layer (GAP-028) is entirely that
        # shape. REF-01005 (ED184280, a 1979 microfiche) is the row that exposed it.
        #
        # The exemption does not weaken the check: it is REFUSED unless a reason is given,
        # the reason is stored on the row, and the artefact is still required to exist and
        # to be bound to the ref_id. What it stops requiring is byte-equality against
        # bytes that cannot be decoded at all.
        if not (verbatim_exempt or "").strip():
            raise Refusal(
                f"{context}: --quote does not occur byte-for-byte in any persisted "
                f"retrieval artefact ({where}). Either the payload behind this quote "
                f"was never retrieved and persisted (R10 -- retrieve it first, "
                f"retrieval_log.fetch()), or the quote was typed from memory rather "
                f"than read off the bytes (CLAUDE.md 5(c)). If the artefact exists but "
                f"its bytes cannot be decoded -- a scanned PDF's text layer, say -- pass "
                f"--verbatim-exempt with the reason, which is ledgered on the row. "
                f"Nothing was written.")
        _tail = _refuse_exempt_with_body(from_ref_id, "--quote", context)
        notes = ((notes + " || ") if notes else "") + (
            "VERBATIM-EXEMPT: " + verbatim_exempt.strip() + _tail)

    dup = conn.execute(
        "SELECT relation_id FROM extraction_relations WHERE from_extraction_id=? "
        "AND relation=? AND COALESCE(to_extraction_id,-1)=? "
        "AND COALESCE(to_label,'')=?",
        (from_id, relation, to_extraction if has_row else -1,
         to_label if has_label else "")).fetchone()
    if dup:
        raise Refusal(
            f"{context}: this exact edge already exists (relation_id {dup[0]}). "
            f"One edge is one fact; writing it twice is a duplicate, not a second "
            f"fact.")

    edge = {"from_extraction_id": from_id, "relation": relation,
            "to_extraction_id": to_extraction, "to_label": to_label,
            "to_kind": to_kind, "stated": stated, "input_role": input_role,
            "quote": quote, "notes": notes}
    edge = {k: v for k, v in edge.items() if v is not None}
    edge.update(dbcore.stamp_for(conn, "extraction_relations", session))
    cur = conn.execute(
        f"INSERT INTO extraction_relations ({','.join(edge)}) "
        f"VALUES ({','.join('?' * len(edge))})", list(edge.values()))
    return cur.lastrowid


def _build_relation_groups(relations, to_extractions, to_labels, to_kinds, stateds,
                           quotes, input_roles, cross_sources):
    """Zip `add-extraction`'s repeatable --relation flag with its per-edge
    companions, aligned by position, into a list of edge dicts for
    `insert_extraction(..., relations=...)`.

    'none' -- alone, exactly once, with no other relation flag -- means the source
    states its figure absolutely and no edge is written at all.

    Each companion flag must be given exactly zero times or exactly as many times as
    --relation; the literal placeholder '-' marks "not set for THIS edge" so a mixed
    batch (one edge pointing at a row, the next at a label) still aligns positionally
    without forcing every edge to carry every flag.
    """
    n = len(relations)
    if n == 1 and relations[0] == "none":
        extra = to_extractions or to_labels or to_kinds or stateds or quotes \
            or input_roles or cross_sources
        if extra:
            raise Refusal(
                "--relation none states that the source's figure is absolute and "
                "takes NO other relation flag (--to-extraction/--to-label/"
                "--to-kind/--stated/--quote/--input-role/--cross-source). Nothing "
                "was written.")
        return []
    if "none" in relations:
        raise Refusal(
            "--relation none may only be given alone, exactly once: it says the "
            "source states its figure absolutely, which cannot also be true of a "
            "row that carries a real comparator edge.")

    def _spread(name, values):
        if not values:
            return [None] * n
        if len(values) != n:
            raise Refusal(
                f"{name} was given {len(values)} time(s) but --relation was given "
                f"{n} time(s) -- the repeatable relation flags must align "
                f"positionally, one entry per edge. Pass '-' for an edge that does "
                f"not use {name}.")
        return [None if v == "-" else v for v in values]

    to_ext = _spread("--to-extraction", to_extractions)
    to_lab = _spread("--to-label", to_labels)
    to_knd = _spread("--to-kind", to_kinds)
    stat = _spread("--stated", stateds)
    quo = _spread("--quote", quotes)
    inp = _spread("--input-role", input_roles)
    crs = _spread("--cross-source", cross_sources)
    out = []
    for i in range(n):
        if to_ext[i] is not None:
            try:
                to_ext[i] = int(to_ext[i])
            except ValueError:
                raise Refusal(f"--to-extraction {to_ext[i]!r} is not an integer.")
        out.append({
            "relation": relations[i], "to_extraction": to_ext[i],
            "to_label": to_lab[i], "to_kind": to_knd[i], "stated": stat[i],
            "quote": quo[i], "input_role": inp[i],
            "cross_source_reason": crs[i],
        })
    return out


# A FIGURE'S LENS LIVES IN extraction_lens_links (OR-1c, migration 131): one row per (figure, code), the
# three typed columns of which a row states exactly one, and a warrant. The figure's own three columns are held
# NULL by the table's CHECK. The helpers below are the one home of what a link write checks; insert_extraction
# (every code of a new figure), add-lens-link and retire-lens-link all call them.

def _require_lens_code(conn, col: str, code: str):
    """`code` is a live key in the registry the lens column points at (a registry with no rows is named, not
    left to `FOREIGN KEY constraint failed`, CLAUDE.md section 4), and a retired identity is not newly used."""
    table, key = _LENS_COLUMNS[col]
    if not dbcore.exists(conn, table, key, code):
        n = conn.execute(f'SELECT COUNT(*) FROM "{table}"').fetchone()[0]
        if n == 0:
            raise Refusal(
                f"{col} {code!r}: the registry `{table}` holds no rows, so no code "
                f"is valid in this lens yet and the INSERT would fail with "
                f"`FOREIGN KEY constraint failed`. Seed the registry in a "
                f"migration, or state the value in a lens that has one.")
        raise Refusal(
            f"{col} {code!r} is not a live {key} in `{table}`. The registry is the "
            f"vocabulary (CLAUDE.md §4); it is not extended from the CLI.")
    if col == "identity_code":
        dbcore.check_identity_live(conn, code, f"{col} (a figure is not newly stated in a retired group)")


def _lens_basis_choices():
    """The warrants a writer may state: the column's own CHECK, minus `carried`, which only migration 131 writes."""
    return [v for v in (dbcore.schema_choices("extraction_lens_links", "basis") or []) if v != "carried"] or None


def _as_whole_words(text: str, field) -> bool:
    """`text` occurs in `field` on word boundaries, ignoring case (`e` is not in `the`)."""
    return bool(field) and re.search(r"(?<!\w)" + re.escape(text.lower()) + r"(?!\w)", field.lower()) is not None


def _saved_text_has(text: str, ref_id: str) -> bool:
    """`text` is in a file saved FOR `ref_id` (a scoped hit; a hit in another source's file proves nothing)."""
    return _retrieval_log().locate_quote(text, ref_id=ref_id)[0] == "scoped"


def _require_lens_warrant(conn, basis, basis_text, ref_id, claim_text, source_section, context,
                          basis_reason=None):
    """A link's warrant: a basis from the column's own CHECK (not `carried`) and the exact words that warrant it,
    which must be found on word boundaries, in the place the basis names:

      named_in_text       the figure's claim_text, or a file saved for its source (D-2: its own words name the users);
      heading             the figure's source_section, its own heading (OD-31);
      study_participants  the study_population of an evidence_population_match row for the source (2026-08-25);
      context             the figure's claim_text, its source_section, or a file saved for its source (the scope,
                          application or purpose clause): the words that state the clause's context, with
                          `basis_reason`, the recording session's judgment (OD-65; the sixteenth set of 2026-11-14,
                          as corrected 2026-11-15), on a figure of any tier: the owner removed the code-values-only
                          limit on 2026-12-14 ("Remove this tier limit"; "All evidence recorded needs to be understood
                          in context of all people who may be impacted ... across all lenses").

    `basis_reason` is given with `context` and with no other basis (a reason beside a stated warrant is a cell with no
    meaning). Returns (the stripped text, the stripped reason or None). WHAT THIS DOES NOT CHECK: that the words name
    the lens code itself. The registries
    do not hold a name for every code (about half the ICF d-codes have no title, access_needs has no name column), so a name test cannot be derived for them; whether the words name the group
    is the judge's (D-2) and the recorded warrant is what a later reader audits."""
    allowed = set(_lens_basis_choices() or ())
    if basis not in allowed:
        raise Refusal(
            f"{context}: a lens link needs --lens-basis / --basis, one of {sorted(allowed)} (the warrant for "
            f"stating the figure in this group). Nothing was written.")
    reason = None if basis_reason is None else str(basis_reason).strip()
    if basis != "context" and reason is not None:
        raise Refusal(
            f"{context}: a reason (--lens-basis-reason / --basis-reason) is the recording session's judgment and "
            f"belongs to basis `context` only; basis {basis} rests on the source's own words, so a reason beside it "
            f"would be a cell with no meaning. Nothing was written.")
    if basis == "context":
        if not reason or not re.search(r"[^\W\d_]", reason):
            raise Refusal(
                f"{context}: basis `context` needs --lens-basis-reason / --basis-reason: your judgment, in words, "
                f"of why the clause's context warrants the link (for a mounting height: 'typically concerns "
                f"wheelchair users'). Nothing was written.")
    text = (basis_text or "").strip()
    if not text:
        raise Refusal(
            f"{context}: the warrant's words are blank. Give --lens-basis-text / --basis-text: the exact words "
            f"of the figure, its heading or its study's participants that name the group. Nothing was written.")
    if not re.search(r"\w", text):
        raise Refusal(f"{context}: the warrant {text!r} holds no letter or digit, so it names no one. "
                      f"Nothing was written.")
    if basis == "named_in_text":
        where = f"the figure's claim_text, or a file saved for {ref_id}"
        found = _as_whole_words(text, claim_text) or _saved_text_has(text, ref_id)
    elif basis == "context":
        where = f"the figure's claim_text, its source_section, or a file saved for {ref_id}"
        found = (_as_whole_words(text, claim_text) or _as_whole_words(text, source_section)
                 or _saved_text_has(text, ref_id))
    elif basis == "heading":
        where = "the figure's source_section (its heading)"
        found = _as_whole_words(text, source_section)
    else:
        where = f"the study_population of an evidence_population_match row for {ref_id}"
        found = any(_as_whole_words(text, r[0]) for r in conn.execute(
            "SELECT study_population FROM evidence_population_match WHERE source_ref=?", (ref_id,)))
    if not found:
        raise Refusal(
            f"{context}: the warrant {text!r} (basis {basis}) is not, on word boundaries, in {where}. A link "
            f"rests on words the source holds, never on memory (CLAUDE.md 5(c)); a basis names where to look: "
            f"named_in_text the claim text or the source's saved file, heading the source_section, "
            f"study_participants the graded study_population, context the claim text, the source_section or the "
            f"source's saved file (its scope, application or purpose clause). Nothing was written.")
    return text, reason


def _require_connection_ref(conn, basis, connection_ref, context):
    """The source that establishes a contextual link's connection, or None (owner 2026-12-14, OD-140; migration 171).

    Optional, and for basis `context` only: a link on the source's own words or its study's participants needs no
    connection, so one beside it would be a cell with no meaning. A ref_id evidence_sources does not hold is refused
    here, before the foreign key could. None leaves the link THIN: nothing recorded in the repository establishes the
    connection, which is a call for targeted research and connection mining, and a value shown only through thin
    links takes the warning marker (scripts/assess/assess_cell.py, `thin_extractions`)."""
    ref = None if connection_ref is None else str(connection_ref).strip() or None
    if ref is None:
        return None
    if basis != "context":
        raise Refusal(
            f"{context}: a connection source (--lens-connection-ref / --connection-ref) belongs to basis `context` "
            f"only; basis {basis} rests on the source's own words or its study's participants, which need no "
            f"connection. Nothing was written.")
    if conn.execute("SELECT 1 FROM evidence_sources WHERE ref_id=?", (ref,)).fetchone() is None:
        raise Refusal(
            f"{context}: connection source {ref} is not a recorded source (evidence_sources); record it first, or "
            f"leave the link thin. Nothing was written.")
    return ref


def _refuse_all_by_context(basis, identity_codes, context):
    """`ALL` is not an identity (OD-31: "ALL leaves the identity lens"), so a judged context link never names it."""
    if basis == "context" and dbcore.SCOPE_MARKER_IDENTITY in (identity_codes or ()):
        raise Refusal(
            f"{context}: --identity {dbcore.SCOPE_MARKER_IDENTITY} by basis context: it is a scope marker, not a group (OD-31: grep -n -F "
            f"\"OD-31: a provision that names no one\" references/project-standards.md). Write the groups the clause "
            f"serves, or no identity. Nothing was written.")


def _write_lens_link(conn, extraction_id: int, col: str, code: str, basis: str, basis_text, session: str,
                     basis_reason=None, connection_ref_id=None) -> int:
    """INSERT one live link and return its link_id. The caller has checked the code, the warrant and the connection."""
    row = {"extraction_id": extraction_id, col: code, "basis": basis, "basis_text": basis_text,
           "basis_reason": basis_reason, "connection_ref_id": connection_ref_id,
           **dbcore.stamp_for(conn, "extraction_lens_links", session)}
    return conn.execute(
        f"INSERT INTO extraction_lens_links ({','.join(row)}) VALUES ({','.join('?' * len(row))})",
        list(row.values())).lastrowid


# THE MAPS PROPOSE; THE RECORDING SESSION JUDGES (the correction of 2026-11-15: grep -n -F "Correction and registration
# 2026-11-15" references/project-standards.md). The identities `identity_icf_map` ties to a figure's ICF codes, and to
# the b/d codes `access_need_icf` gives its needs, are shown to the session before it writes, each with the map row's
# mechanism, confidence and provenance. Nothing is written because it was proposed, and nothing is refused because it
# was not: the proposals are reading for a judgment, never a lookup that decides (rule 8). One query, read by
# add-extraction, add-lens-link and scripts/audit/code_value_identity_audit.py.

def identity_proposals(conn, icf_codes, need_codes):
    """[dict] one per live map row proposing an identity for these ICF codes or needs: identity_code, icf_code,
    mechanism, mapping_confidence, provenance, via_needs (the given needs whose b/d row names that ICF code, or None),
    map_created_at and need_row_created_at (the newest such access_need_icf row, or None). A retired map row proposes
    nothing, and neither does a row naming the scope marker (dbcore.SCOPE_MARKER_IDENTITY: not a group, OD-31)."""
    icf, needs = sorted(set(icf_codes or ())), sorted(set(need_codes or ()))
    if not icf and not needs:
        return []
    nm, im = ",".join("?" * len(needs)), ",".join("?" * len(icf))
    rows = conn.execute(
        f"SELECT m.identity_code, m.icf_code, m.mechanism, m.mapping_confidence, m.provenance, "
        f"  (SELECT group_concat(a.need_code) FROM access_need_icf a WHERE a.icf_code = m.icf_code "
        f"     AND a.icf_type <> 'e' AND a.need_code IN ({nm})), m.created_at, "
        f"  (SELECT MAX(a.created_at) FROM access_need_icf a WHERE a.icf_code = m.icf_code "
        f"     AND a.icf_type <> 'e' AND a.need_code IN ({nm})) "
        f"FROM identity_icf_map m "
        f"WHERE m.retired_at IS NULL AND m.identity_code <> ? "
        f"  AND (m.icf_code IN ({im}) OR m.icf_code IN (SELECT icf_code FROM access_need_icf "
        f"       WHERE need_code IN ({nm}) AND icf_type <> 'e')) "
        f"ORDER BY m.identity_code, m.icf_code, m.link_id",
        [*needs, *needs, dbcore.SCOPE_MARKER_IDENTITY, *icf, *needs]).fetchall()
    keys = ("identity_code", "icf_code", "mechanism", "mapping_confidence", "provenance", "via_needs",
            "map_created_at", "need_row_created_at")
    return [dict(zip(keys, r)) for r in rows]


def triple_proposals(conn, icf_codes, need_codes):
    """[dict] one per live identity_need_icf triple naming one of these ICF codes or needs: identity_code, need_code,
    icf_code, state, warrant. Reviewed or not: the owner ruled that the crosswalk proposes links and that the owner
    corrects it later (2026-12-14, OD-140 (c): "Use identity-need-ICF to propose links. I will correct it if need be
    later"), so a `pending` triple proposes too, and its state is shown beside it. Reading for the judge, like
    `identity_proposals`; nothing is written because it was proposed."""
    icf, needs = sorted(set(icf_codes or ())), sorted(set(need_codes or ()))
    if not icf and not needs:
        return []
    rows = conn.execute(
        f"SELECT identity_code, need_code, icf_code, state, warrant FROM identity_need_icf "
        f"WHERE retired_at IS NULL AND (icf_code IN ({','.join('?' * len(icf))}) "
        f"OR need_code IN ({','.join('?' * len(needs))})) ORDER BY identity_code, need_code, icf_code",
        [*icf, *needs]).fetchall()
    return [dict(zip(("identity_code", "need_code", "icf_code", "state", "warrant"), r)) for r in rows]


def _print_identity_proposals(conn, icf_codes, need_codes, context):
    """Print the proposals for these codes to stderr, before the verb writes, and return the proposed codes. Beside
    each ICF code its parent in the classification where the registry holds one (an ICF code's parent is the code
    less its last digit: d4452 under d445; `base_icf` holds no hierarchy, so a d4452 figure never reaches a d445
    cell), and beside each need its own registry text, printed as reading for the judge and never parsed."""
    props = identity_proposals(conn, icf_codes, need_codes)
    icf, needs = sorted(set(icf_codes or ())), sorted(set(need_codes or ()))
    out = [f"PROPOSALS ({context}): the groups identity_icf_map ties to ICF {icf or '[]'} and needs "
           f"{needs or '[]'}. Aids for your judgment, never a list: write a group the clause serves, leave out one it "
           f"does not, add one no map proposes; a proposal is never written because it was proposed."]
    titles = dict(conn.execute("SELECT icf_code, title FROM base_icf"))
    for p in props:
        code = p["icf_code"]
        parent = code[:-1] if len(code) > 4 and code[:-1] in titles else None
        out.append(f"  {p['identity_code']}: via ICF {code}" + (f" ({titles[code]})" if titles.get(code) else "")
                   + (f", parent {parent}" + (f" ({titles[parent]})" if titles.get(parent) else "") if parent else "")
                   + (f", through need {p['via_needs']}" if p["via_needs"] else "")
                   + f"; mechanism {p['mechanism']}; confidence {p['mapping_confidence']}; "
                     f"provenance {p['provenance']}")
    if not props:
        out.append("  (none: no live map row ties a group to these codes; judge the groups the clause serves)")
    triples = triple_proposals(conn, icf_codes, need_codes)
    for t in triples:
        out.append(f"  {t['identity_code']}: identity_need_icf triple ({t['identity_code']}, {t['need_code']}, "
                   f"{t['icf_code']}), state {t['state']}; warrant: {t['warrant']}")
    for n, obligation, absorbs in conn.execute(
            f"SELECT need_code, design_obligation, absorbs FROM access_needs WHERE need_code IN "
            f"({','.join('?' * len(needs))}) ORDER BY need_code", needs):
        out.append(f"  need {n}: design_obligation: {obligation}; absorbs: {absorbs}")
    print("\n".join(out), file=sys.stderr)
    return sorted({p["identity_code"] for p in props} | {t["identity_code"] for t in triples})


def _live_lens_codes(conn, extraction_id):
    """{column: [codes]} of a figure's live links."""
    got = {c: [] for c in _LENS_COLUMNS}
    for row in conn.execute("SELECT identity_code, icf_code, needs_code FROM v_live_lens_links "
                            "WHERE extraction_id=? ORDER BY link_id", (extraction_id,)):
        for col, code in zip(("identity_code", "icf_code", "needs_code"), row):
            if code is not None:
                got[col].append(code)
    return got


def _warn_identity_omitted(conn, extraction_id, ref_id):
    """FLAG, NOT REFUSE: a figure of a tier-4-or-above source left with live ICF or need links, no live identity link
    and at least one proposal is printed a WARNING; the session may judge that no proposed group is served (OD-47, still
    the owner's). scripts/audit/code_value_identity_audit.py lists the same figures for later readers."""
    tier = conn.execute("SELECT tier FROM evidence_sources WHERE ref_id=?", (ref_id,)).fetchone()
    live = _live_lens_codes(conn, extraction_id)
    groups = [c for c in live["identity_code"] if c != dbcore.SCOPE_MARKER_IDENTITY]     # the scope marker is no group
    if not (tier and tier[0] is not None and int(tier[0]) >= dbcore.REGULATORY_FROM_TIER) or groups \
            or not (live["icf_code"] or live["needs_code"]):
        return
    props = identity_proposals(conn, live["icf_code"], live["needs_code"])
    if props:
        print("WARNING: maps propose " + ", ".join(
            f"{p['identity_code']} ({p['mapping_confidence']}, {p['provenance']})" for p in props)
            + f"; no identity written on extraction {extraction_id}", file=sys.stderr)


def insert_extraction(data: dict, session: str, dry_run: bool = False,
                      relations: list = None, verbatim_exempt: str = None):
    """Record ONE judgment item: what one source asserts for one parameter, or about one provision (migration 170).

    THE WRITER THIS TABLE SHIPPED WITHOUT. `source_value_extractions` has existed
    since migration 018 and `scripts/db.py` contained ZERO references to it —
    measured 2026-09-10, `grep -c source_value_extractions scripts/db.py` -> 0. With
    no extraction writer there was no parameter->evidence edge at all, so the
    determination engine had nothing to gather evidence by except the slug, and
    `param 1 x MOB -> stated` meant "everything linked to
    accessible-circulation-geometry" — 10 sources, 8 of which the engine's own report
    flagged `tier_inconsistent`. This function is what makes that join exist.

    WHAT IT REFUSES, and why each refusal is the point:

    * An unknown `ref_id`. The FK would say `FOREIGN KEY constraint failed`, which
      names neither the source nor the fix. An extraction is a reading OF a source;
      one that names no admitted source is a claim about nothing.

    * A `root_id` the registry does not hold (`external_root_registry`; migration 114).

    * A MISSING OR BLANK `claim_text`. Migration 073 retired `parameter`, the last
      NOT NULL column carrying the source's own words; `claim_text`,
      `source_section` and all 16 `loc_*` columns are nullable, so without this the
      happy path writes a row with ZERO verbatim from the source it read. The
      guarantee is the CLI's, not the schema's — say so rather than implying the
      table enforces it.

    * EXCEPT for `figure_role='derived'` (T-063, OD-40): a derived row stores NO claim_text (one given is refused;
      a figure a source states in words is a claim row) and, with no locator of its own, is checked for one on each
      `derived_from` input instead of R3's two refusals. Its words and its place are its inputs'.

    * NEITHER OR BOTH of `parameter_id` and `provision_term_id` (migration 170). A provision row also refuses a
      term `terms` lacks, no claim_type or a quantity claim_type, a unit or a comparator (a figure is filed under its
      parameter), a source with no catalogue reading, and `verified` (`_covering_scan`,
      `_require_full_scan_for_verified`).

    * A `parameter_id` whose row is not `status='active'`. A
      determination keyed on a parameter folded into another is a determination about
      a subject that no longer stands on its own, and the FK cannot see the
      difference because the row is still there. `assess_cell.validate_parameter()`
      refuses the same thing at the other end; both ends refuse or neither does.

    * FK-INTO-EMPTY-PARENT, refused EARLY and by name. While `base_parameters` is empty
      a bare INSERT dies with `FOREIGN KEY constraint failed` at INSERT and
      never at migration time — the exact failure CLAUDE.md §4 says "makes a broken
      table look healthy": the schema parses, a rebuild reproduces it exactly, and
      every gate stays green over a table that cannot accept a row. The refusal here
      names `db.py add-parameter` as the remedy. The same treatment is given to each
      lens registry.

    * A lens code that is not live in its own registry — and a BLANK is not an
      absence. `--identity ""` is normalised to None before anything reads it:
      assess_cell records the live incident where a blank skipped validation (falsy),
      satisfied the at-least-one test at the NEXT lens (truthy), was INSERTed as '',
      and produced a `PRAGMA foreign_key_check` violation against `base_taxonomy_identity`.

    * NO LENS AT ALL. D-0182: absence in a lens is fine, absence in all three is not (the medical lens was deleted, migration 138).
      A value attached to no lens is a value about nobody. Since migration 131 (OR-1c) the lens
      is a set of LINKS, not the figure's three columns (held NULL): each lens key of `data`
      takes one code or a list, `lens_basis` / `lens_basis_text` (not columns) are the warrant of
      every link the call writes, and the figure and its links land in one transaction.

    * The claim/value contradiction, IN WORDS. The table's own CHECK already refuses
      `claim_type='absent'` with a value and any other claim_type without one; this
      refuses it first so the operator gets a sentence instead of
      "CHECK constraint failed", which names neither column.

    * Any value outside a column's own declared CHECK vocabulary, for all six
      vocabulary columns, read from the schema and never from a list in code.

    DELIBERATELY ABSENT REFUSALS — each must STAY absent, and this is where the next
    reader is told so rather than discovering it by removing one:

    * NO UNIQUENESS ON (ref_id, parameter_id). This is the ruled 1:N fan-out. D-0168
      (owner, 2026-08-27): "one evidence source may provide many rows of judgment (eg
      a code document like Canada's NBC 3.8)" — many clauses, many rows, one source,
      one parameter. It is ALSO the DR-2026-08-19 §7 dissent contest: a divergent
      adversarial grade lands as a SECOND row and divergent readings are meant to be
      readable as a contest, not silently overwritten. A uniqueness refusal here
      would be the CLI quietly overruling doctrine, and
      `scripts/audit/judgment_handoff_shape.py` (BLOCKING) fails if the same
      collapse is attempted in the schema. A duplicate is NOTED on stderr, never
      refused: if it is unintended the author sees it in the same session; if it is
      intended it is the whole point.

    * NO VALUE-DIRECTNESS GRADE. There is no value-directness grading rule in this
      repository (workplan 2026-09-10, stop condition 4: "Any step needing a
      value-directness grading rule. None exists. Do not invent one."). The engine
      records the dimension NOT_ASSESSED under G2 — applies but unassessed, never
      silently EXACT. Accepting a grade here would be inventing the rule at the
      point of capture, where it is least visible.

    * NO `--promoted-to-rdc-id`. Promotion to the synthesis layer is a later act on
      an existing row with its own verdict behind it (rule #10 re-read). Letting
      capture assert it would mint an extraction that claims to have been verified
      before it was read twice.

    ADDED 2026-09-13 BY MIGRATION 075's WRITER, and refused the same way as
    everything above: `--figure-role` (REQUIRED -- a value with no role reads as a
    claim), `--comparator`, and `relations` -- a list of edge dicts written into
    `extraction_relations` in this SAME transaction (the `add-term` precedent: a
    term and its adjudication land together, and here a figure and what it is
    stated relative to do too). `--relation` is REQUIRED at the CLI; the literal
    'none' (which arrives here as `relations == []`) says the source states its
    figure absolutely. See `_write_relation_edge` for the edge-level refusals and
    `_build_relation_groups` for how the CLI's repeatable flags become this list.
    """
    _COLS = frozenset({
        "ref_id", "parameter_id", "provision_term_id",
        "jurisdiction", "setting",
        "claim_type", "claimed_value", "claimed_unit", "claim_text", "source_section",
        "root_id", "root_type", "root_ref_id", "echo_of", "measurement_paradigm",
        "device_class", "root_population_note", "root_classification_basis",
        "contested", "file_anchor",
        "locator_scheme", "loc_division", "loc_part", "loc_section", "loc_subsection",
        "loc_paragraph", "loc_clause", "loc_subclause",
        "loc_division_end", "loc_part_end", "loc_section_end", "loc_subsection_end",
        "loc_paragraph_end", "loc_clause_end", "loc_subclause_end", "loc_note", "clause_id",
        "extraction_method", "extraction_status", "notes",
        "figure_role", "comparator", "harm_finding", "value_as_written",
    })
    # THE LENS KEYS AND THE WARRANT ARE NOT COLUMNS OF THE FIGURE (migration 131): they become its links.
    # A key takes one code or a list; a BLANK IS NOT AN ABSENCE, so a blank code is dropped before
    # anything reads it.
    data = dict(data)
    lens_basis, lens_basis_text = data.pop("lens_basis", None), data.pop("lens_basis_text", None)
    lens_basis_reason = data.pop("lens_basis_reason", None)
    lens_connection_ref = data.pop("lens_connection_ref", None)
    lens = {}
    for col in _LENS_COLUMNS:
        given = data.pop(col, None)
        given = [given] if isinstance(given, str) else given
        if given is not None and (not isinstance(given, (list, tuple)) or not all(
                c is None or isinstance(c, str) for c in given)):
            raise Refusal(f"{col}: a code is text, or a list of text codes; got {given!r}. Nothing was written.")
        lens[col] = [c.strip() for c in (given or ()) if c is not None and c.strip()]
    dbcore.validate_cols(data.keys(), _COLS, "insert_extraction")
    dbcore.check_jurisdiction(data.get("jurisdiction"), "add-extraction --jurisdiction")
    row = {k: v for k, v in data.items() if v is not None}

    # A BLANK IS NOT AN ABSENCE — normalise before anything reads these.
    for col in ("value_as_written",):
        if col in row and not str(row[col]).strip():
            del row[col]
    if "value_as_written" in row:
        row["value_as_written"] = str(row["value_as_written"]).strip()

    with dbcore.connect(dry_run) as conn:
        ref = dbcore.fold_ref(row.get("ref_id"))
        if not dbcore.exists(conn, "evidence_sources", "ref_id", ref):
            raise Refusal(
                f"ref_id {data.get('ref_id')!r} is not an admitted source. An extraction "
                f"is a reading OF a source; extract AFTER admission.\n"
                f"  db.py add-source ...")
        _refuse_tombstone(conn, ref, "add-extraction")
        row["ref_id"] = ref
        # AN EXTRACTION IS A READING. A source whose existence is not established
        # (verification_status UNVERIFIED or NULL, D-0157) was never obtained, and the
        # skill says never to describe it as read; a value attributed to it is a claim
        # about a document nobody held. Live rows already sit on such sources (derive:
        # SELECT COUNT(*) FROM source_value_extractions x JOIN evidence_sources e USING
        # (ref_id) WHERE COALESCE(e.verification_status,'') <> 'VERIFIED'); they are
        # history, and this refusal stops the next one.
        _vs = conn.execute("SELECT verification_status FROM evidence_sources WHERE ref_id=?",
                           (ref,)).fetchone()[0]
        if _vs != "VERIFIED":
            raise Refusal(
                f"add-extraction: {ref} is {_vs or 'NULL'}, not VERIFIED. An extraction is a "
                f"reading of a document this project obtained; a source whose standing is "
                f"not established cannot have been read. Retrieve and verify it first "
                f"(R10; db.py amend-source), or admit it UNVERIFIED and leave it unread. "
                f"Nothing was written.")

        # A slug guides what is searched, not what is read (scan contract, LED-195): no slug is
        # asked for here, and `source_slug_links` stays the admission record. A root_id names a
        # row of the registry (migration 114); an in-corpus root is root_ref_id.
        if row.get("root_id") is not None and not dbcore.exists(
                conn, "external_root_registry", "root_id", row["root_id"]):
            raise Refusal(
                f"root_id {row['root_id']!r} is not in external_root_registry. A root_id names an "
                f"external root; a root held in this corpus is --root-ref-id. Register the root "
                f"first with `db.py register-root`, then give its id here.")

        # --- the subject -----------------------------------------------------
        # A figure names its parameter; a statement about a provision names the provision's term and no parameter
        # (owner 2026-12-09; migration 170's CHECKs hold both rules, refused here in words first).
        pid, tid = row.get("parameter_id"), row.get("provision_term_id")
        if (pid is None) == (tid is None):
            raise Refusal(
                "add-extraction: give exactly one of --parameter-id (a figure: a parameter is quantitative) and "
                "--provision-term-id (what a source says about a provision: how to place or install it, that it be "
                "present; owner 2026-12-07 and 2026-12-09). An extraction whose subject is unknown reaches nothing; "
                "one with both is filed twice. Nothing was written.")
        if tid is not None:
            if not dbcore.exists(conn, "terms", "term_id", tid):
                raise Refusal(f"add-extraction: --provision-term-id {tid!r}: `terms` holds no such term. Mint it "
                              f"from an observed phrase (db.py add-term) first. Nothing was written.")
            if row.get("claim_type") is None:
                raise Refusal("add-extraction: --claim-type is required: a provision's statement is qualitative, "
                              "framework or absent. Nothing was written.")
            if row.get("claim_type") in dbcore.QUANTITY_CLAIM_TYPES:
                raise Refusal(f"add-extraction: claim_type {row['claim_type']!r} states a quantity, and a figure has a "
                              f"parameter (owner 2026-12-07, sixth): write it with --parameter-id. A provision's "
                              f"statement is qualitative, framework or absent. Nothing was written.")
            _refuse_figure_on_provision(row, "add-extraction")
        n_params = conn.execute("SELECT COUNT(*) FROM base_parameters").fetchone()[0]
        if pid is not None and n_params == 0:
            raise Refusal(
                "`base_parameters` holds no rows, so NO parameter_id can be valid and a "
                "bare INSERT would fail with `FOREIGN KEY constraint failed` — a refusal "
                "that names neither the cause nor the fix (CLAUDE.md §4).\n"
                "Mint the subject first, from an adjudicated term:\n"
                "  db.py add-parameter --term-id TERM-NNN --quantity-kind K --quantity-kind-quote Q --quantity-kind-source-url U --quantity-kind-source-page P --session ...")
        prow = conn.execute("SELECT status, merged_into FROM base_parameters "
                            "WHERE parameter_id=?", (pid,)).fetchone()
        if pid is not None and prow is None:
            raise Refusal(
                f"parameter_id {pid}: no such parameter. Mint one from a term:\n"
                f"  db.py add-parameter --term-id TERM-NNN --quantity-kind K --quantity-kind-quote Q --quantity-kind-source-url U --quantity-kind-source-page P --session ...")
        if prow is not None and prow["status"] != "active":
            target = f" (merged into {prow['merged_into']})" if prow["merged_into"] else ""
            raise Refusal(
                f"parameter_id {pid} is {prow['status']}{target}, not active. Key the "
                f"extraction on the surviving parameter — a value filed under a folded "
                f"parameter is unreachable from the determination that replaced it.")

        # --- the reading record (R16, OR-11a) --------------------------------
        # The reading comes first and leaves a source_scans row; what it found is this
        # row. An extraction with no covering reading is consumed before it was read
        # (adversarial lens S4-sequence). `verified` additionally needs the reading to
        # be full-scope (OR-11a, owner 2026-10-29). Both were stated by the skill and
        # held by nothing; the live rows that lack a covering reading are history (derive
        # the verified ones: python3 scripts/audit/verified_scan_integrity.py).
        subject = f"parameter {pid}" if pid is not None else f"provision {tid}"
        if _covering_scan(conn, ref, pid) is None:
            raise Refusal(
                f"add-extraction: no source_scans row covers {ref} for {subject}. "
                f"Record the reading first -- db.py record-scan --ref-id {ref} --mode "
                f"catalogue{f' (or --mode targeted --target-parameter-id {pid})' if pid is not None else ' (a provision row needs a catalogue reading: a targeted one reads for a parameter)'} -- then "
                f"write what it found. Nothing was written.")
        if row.get("extraction_status") == "verified":
            _require_full_scan_for_verified(conn, ref, pid, "add-extraction")

        # --- the lenses ------------------------------------------------------
        if not any(lens.values()):
            raise Refusal(
                "an extraction must be stated in at least one lens (D-0182): pass one or "
                "more of --identity / --icf / --needs. A value attached to no "
                "lens is a value about nobody.")
        for col, codes in lens.items():
            dup = sorted({c for c in codes if codes.count(c) > 1})
            if dup:
                raise Refusal(f"{col}: {dup} given more than once in this call. A figure holds one live "
                              f"link per code. Nothing was written.")
            for code in codes:
                _require_lens_code(conn, col, code)

        # --- the claim -------------------------------------------------------
        claim_type = row.get("claim_type")
        value = row.get("claimed_value")
        figure_role = row.get("figure_role")
        # A DERIVED FIGURE HAS NO QUOTE OR LOCATOR OF ITS OWN (OD-40, delegated 2026-11-13): its words and its
        # place are its inputs', reached through its `derived_from` edges, each of which carries its input's
        # verified quote. A figure a source states in words is a claim row, never a derived one.
        if figure_role == "derived":
            if "claim_text" in row:
                raise Refusal(
                    "add-extraction: a derived figure carries no claim_text of its own: its words are its inputs', "
                    "reached through its derived_from edges (OD-40). A figure the source states in words is a claim "
                    "row (--figure-role claim); a computed one is written with db.py derive-extraction. "
                    "Nothing was written.")
        # THE VERBATIM FLOOR. `--claim-text` is required at the parser, so this fires
        # on the PYTHON API path and on `--claim-text ""` — a blank is not a quote,
        # and normalising it to None here would restore exactly the zero-verbatim row
        # the requirement exists to forbid.
        elif not str(row.get("claim_text") or "").strip():
            raise Refusal(
                "--claim-text is required and must not be blank. Migration 073 retired "
                "`parameter`, the last NOT NULL column that carried the source's own "
                "words; every remaining verbatim column on this table is nullable, so "
                "without --claim-text this row would assert a value with nothing of the "
                "source's own phrasing behind it. Quote the clause you read.")

        # THE QUOTE MUST BE IN THE BYTES (CLAUDE.md 5(c), added 2026-09-13). Blank was
        # the ONLY thing refused above; the sentence a determination rests on could be
        # composed from memory and nothing looked. Demonstrated during the audit:
        # claimed_value 9999 with an invented claim_text landed and governed a cell.
        # `--verbatim-exempt` is the ledgered escape for text no artefact can carry, and
        # is itself refused when the text would have verified.
        if figure_role != "derived":
            _exempt_note = _require_verbatim(
                str(row["claim_text"]), row.get("ref_id"), "--claim-text",
                "add-extraction", exempt_reason=verbatim_exempt, claimed_value=value,
                claim_type=claim_type, value_as_written=row.get("value_as_written"))
            if _exempt_note:
                row["notes"] = ((row.get("notes") or "") + " " + _exempt_note).strip()
            _refuse_gloss_as_value(conn, ref, claim_type, value, row["claim_text"], "add-extraction")

        # THE LENS WARRANT: the words that name the group are the figure's own (or its source's).
        lens_basis_text, lens_basis_reason = _require_lens_warrant(
            conn, lens_basis, lens_basis_text, ref, row.get("claim_text"), row.get("source_section"),
            "add-extraction", basis_reason=lens_basis_reason)
        lens_connection_ref = _require_connection_ref(conn, lens_basis, lens_connection_ref, "add-extraction")
        _refuse_all_by_context(lens_basis, lens["identity_code"], "add-extraction")

        # THE CLAUSE (T-031, OD-23). A figure read from an inventoried clause points at its source_clauses row, and
        # its locator is reached through that pointer (rule 5): any locator field beside it (_sve_locator_fields) is
        # a second home, refused; so is a clause another source's reading recorded, and a quote that is not inside
        # the clause's text (the one matching rule, retrieval_log.normalise_quote). R3 below reads the pointer through
        # dbcore.clause_pinpoint_sql.
        if row.get("clause_id") is not None:
            _cl = conn.execute("SELECT s.ref_id, c.clause_text FROM source_clauses c JOIN source_scans s "
                               "ON s.scan_id = c.scan_id WHERE c.clause_id = ?", (row["clause_id"],)).fetchone()
            if _cl is None:
                raise Refusal(f"add-extraction: --clause-id {row['clause_id']} is not a clause of the inventory "
                              f"(source_clauses). Nothing was written.")
            if _cl[0] != ref:
                raise Refusal(f"add-extraction: clause {row['clause_id']} is a clause of {_cl[0]}, not of {ref}. "
                              f"Nothing was written.")
            _typed = sorted(c for c in row if c in _sve_locator_fields())
            if _typed:
                raise Refusal(f"add-extraction: --clause-id reaches the locator through the clause row, so "
                              f"{', '.join('--' + c.replace('_', '-') for c in _typed)} would write it a second "
                              f"time (CLAUDE.md rule 5). Drop them. Nothing was written.")
            _nq = _retrieval_log().normalise_quote(str(row.get("claim_text") or ""))
            if not _nq or _nq not in _retrieval_log().normalise_quote(_cl[1]):
                raise Refusal(f"add-extraction: the --claim-text is not inside clause {row['clause_id']}'s text, so the "
                              f"figure was not read from that clause. Point at the clause that holds the quote. "
                              f"Nothing was written.")

        # THE STRUCTURED LOCATOR, for the regulatory stratum only (added 2026-09-20).
        # R3 says a quantified value needs a locator, and `source_section` free text
        # already satisfied every gate that asked -- so migration 053's seventeen
        # `loc_*` columns went unused by exactly the documents they were built for.
        # Measured 2026-09-20: of 48 extractions, 41 carried no structured locator, and
        # the 17 from the regulatory stratum carried ZERO between them. Their pinpoints
        # were sitting in prose -- `第十九条第二項第四号ロ`, `Advisory 405.2`,
        # `Artikel 19 §1, 4°` -- where nothing can check that a clause resolves, nothing
        # can range over a span, and no pinpoint citation can be rendered.
        #
        # Scoped by TIER, not by a list of evidence types: CLAUDE.md §6 states T4-T6 as
        # the regulatory stratum, so the band is read from the source rather than
        # re-listed here (rule 8 -- a curated list beside the thing it describes is what
        # drifts). A journal article keeps prose: `source_section` of "Abstract, Results"
        # is the honest locator for a paper and there is no clause to give.
        #
        # The hierarchy columns are read from the live table, never typed out, so a
        # migration that adds a level is covered without editing this refusal.
        if value is not None and claim_type != "absent":
            _tier = conn.execute(
                "SELECT tier FROM evidence_sources WHERE ref_id=?", (ref,)).fetchone()
            _levels = [c[1] for c in conn.execute(
                'PRAGMA table_info("source_value_extractions")')
                if c[1].startswith("loc_") and not c[1].endswith("_end")
                and c[1] != "loc_note"]
            _esc = "[UNVERIFIED-QUANT]" in (row.get("notes") or "")
            _pinpoint = any(str(row.get(c) or "").strip() for c in _levels) or (
                row.get("clause_id") is not None and bool(conn.execute(
                    f"SELECT {dbcore.clause_pinpoint_sql(conn)} FROM (SELECT ? AS clause_id, ? AS ref_id) x",
                    (row["clause_id"], ref)).fetchone()[0]))
            # A DERIVED FIGURE WITH NO LOCATOR OF ITS OWN is found again through its inputs (OD-40): each
            # `derived_from` edge must point at a row that has one, checked where the edge is written
            # (`_refuse_bad_derived_input`), so every writer of such an edge applies the same rule.
            _via_inputs = (figure_role == "derived" and not _esc and not _pinpoint
                           and not str(row.get("source_section") or "").strip())
            # EVERY TIER NEEDS A LOCATOR (R3). Below the regulatory stratum the prose
            # `--source-section` is the honest locator for a paper; above it the pinpoint
            # hierarchy is demanded below. A quantified row with neither, and no
            # [UNVERIFIED-QUANT], is a number nobody can find again (2026-11-06).
            if not _via_inputs and not _esc and not _pinpoint and not str(row.get("source_section") or "").strip():
                raise Refusal(
                    f"R3: this row states a value with no locator -- no --source-section, "
                    f"none of {', '.join('--' + c.replace('_', '-') for c in _levels)}. A "
                    f"quantified claim names where it was read, or carries "
                    f"[UNVERIFIED-QUANT] in --notes to say it cannot. Nothing written.")
            if _tier and _tier[0] is not None and int(_tier[0]) >= dbcore.REGULATORY_FROM_TIER and not _via_inputs:
                if not _esc and not _pinpoint:
                    raise Refusal(
                        f"R3: {ref} is tier {int(_tier[0])} -- the regulatory stratum -- and this row "
                        f"states a value with no structured locator. A code, standard or statute "
                        f"numbers its own clauses, so give the pinpoint in the hierarchy rather than "
                        f"in prose: one of {', '.join('--' + c.replace('_', '-') for c in _levels)} "
                        f"(with --locator-scheme naming the family, e.g. ADA section vs ISO clause). "
                        f"`--source-section` is still wanted, and stays sufficient on its own for a "
                        f"journal article, but it cannot be checked, sorted or cited to a pinpoint. "
                        f"If this instrument genuinely carries no clause numbering, say so with "
                        f"[UNVERIFIED-QUANT] in --notes. Nothing written.")

        if claim_type == "absent" and value is not None:
            raise Refusal(
                f"claim_type='absent' records that the source asserts NO value for this "
                f"{subject.split()[0]}, so --claimed-value must be omitted. If the source does state "
                f"a value, the claim_type is one of the others.")
        if claim_type is not None and claim_type != "absent" and value is None:
            raise Refusal(
                f"claim_type={claim_type!r} requires --claimed-value. If the source "
                f"asserts nothing for this {subject.split()[0]}, that is claim_type='absent' — a "
                f"recorded absence, which is evidence, not a missing field.")

        # --- figure_role (migration 075) -------------------------------------
        if not figure_role:
            raise Refusal(
                "--figure-role is required. A value with no role reads as a claim, "
                "and a tested slope read as a claim is how '1:20, 1:16, 1:12, 1:8' "
                "became a range no source ever asserted (extraction_id 1, the "
                "worked example migration 075 itself cites).")
        if row.get("harm_finding") and figure_role != "finding":
            raise Refusal(
                f"--harm-finding with figure_role={figure_role!r} is refused: harm, failure and "
                f"inadequacy (R7) are what a source FOUND, so only a `finding` row carries the flag "
                f"(the column's own CHECK says the same). Use --figure-role finding.")
        if row.get("harm_finding") and not any(
                (e.get("relation") == "insufficient") for e in (relations or [])):
            # R7 as the skill states it: a harm finding about a parameter's VALUE says what
            # value was not enough -- a code figure, a tested range -- and that is an
            # `insufficient` edge (owner 2026-09-13: an insufficient finding supplies
            # direction). A harm flag pointing at nothing reaches no cell.
            raise Refusal(
                "--harm-finding needs an `insufficient` edge in the same call: --relation "
                "insufficient with --to-extraction (the figure found inadequate) or --to-label "
                "+ --to-kind, --stated and --quote. A harm not tied to a figure is a "
                "research-stage harm_finding (log-search / add-candidate) plus a GAP, not a "
                "judgment row. Nothing was written.")
        if claim_type == "absent" and figure_role != "finding":
            raise Refusal(
                f"claim_type='absent' with figure_role={figure_role!r} is refused: "
                f"absence IS a finding -- the source was read for this {subject.split()[0]} "
                f"and stated nothing, which is itself the result, not a claim, a "
                f"condition or a derivation. Use --figure-role finding.")

        # --- the declared vocabularies, read from the schema ------------------
        for col in _SVE_VOCAB_COLUMNS:
            if row.get(col) is not None:
                dbcore.check_declared(conn, "source_value_extractions", col,
                                      row[col], "insert_extraction")

        # --- the figure must be readable (T-016) ----------------------------------
        # A unit that is a sentence and a value the engine cannot place on a scale are both left OUT of a
        # determination's value without anyone being told; refuse them here, with the fix.
        # (The prefix names add-extraction also when derive-extraction reaches this writer: the writer is
        # shared and its refusals carry one prefix; see derive_extraction's comment.)
        for _why in (dbcore.unit_refusal(row.get("claimed_unit")),
                     dbcore.figure_refusal(conn, value, row.get("claimed_unit"), row.get("comparator"), claim_type),
                     dbcore.comparator_refusal(figure_role, claim_type, row.get("comparator"))):
            if _why:
                raise Refusal(f"add-extraction: {_why}. Nothing was written.")
        if _why := _unit_not_registered(conn, row.get("claimed_unit")):
            raise Refusal(f"add-extraction: {_why}. Nothing was written.")

        # --- the relation edges (migration 075's extraction_relations) --------
        # REQUIRED, and checked here rather than only at the parser so the PYTHON
        # API path refuses too -- the same discipline --claim-text already gets.
        if relations is None:
            raise Refusal(
                "--relation is required: pass the literal 'none' (source states "
                "its figure absolutely) or one or more real relation edges. Five "
                "of five corridor-width sources in the live corpus state theirs "
                "against a reference they name or invoke -- silence is not "
                "'absolute', it is unchecked.")
        if figure_role == "derived":
            _have = {e.get("input_role") for e in relations if e.get("relation") == "derived_from"}
            if not {"base", "delta"} <= _have:
                raise Refusal(
                    "figure_role='derived' requires a derived_from edge carrying --input-role base AND one "
                    "carrying --input-role delta (db.py derive-extraction writes both). A derived row with nothing "
                    "pointing at what it was computed FROM, or with one input, is a number trusted on faith, "
                    "which is exactly what v_derived_figure_check (migration 075) exists to stop trusting "
                    "silently. Nothing was written.")
            if claim_type != "numerical":
                raise Refusal("figure_role='derived' is a computed number: --claim-type must be 'numerical'. "
                              "A sentence a source states is a claim row. Nothing was written.")

        # A BYTE-IDENTICAL ROW IS A COPY, NOT A CONTEST. D-0168 protects a DIVERGENT second
        # reading; a row equal in every column the source supplied adds nothing a reader
        # could weigh and would count twice in anything that counts rows. Refused by the
        # same measure _write_relation_edge uses for an edge. Session and status columns are
        # not compared: the same reading by a second session is still the same reading.
        _same_cols = [c for c in row
                      if c not in ("notes", "extraction_status", "extraction_method", "contested")]
        _keyed = ("claimed_value", "claimed_unit", "source_section", "loc_section", "loc_clause")
        _preds = [f'"{c}" IS ?' for c in _same_cols] + [f'"{c}" IS NULL' for c in _keyed
                                                        if c not in row]
        # THE LENS IS NOT PART OF THE ROW'S IDENTITY (migration 131): a figure is written once and stated in
        # each group by a link, so the same reading in another group is `add-lens-link`, never a second figure
        # (a second copy would count the one reading twice).
        _dups = conn.execute(
            "SELECT extraction_id FROM source_value_extractions WHERE retired_at IS NULL AND " + " AND ".join(_preds),
            [row[c] for c in _same_cols]).fetchall()
        if figure_role == "derived":
            # A derived row has no words of its own to tell two derivations apart, so what makes it a copy is the
            # same inputs in the same roles: 5.5 + 9.25 and 10 + 4.75 are two derivations of one result.
            _mine = {(e.get("to_extraction"), e.get("input_role")) for e in relations if e.get("relation") == "derived_from"}
            _dups = [d for d in _dups if {(r[0], r[1]) for r in conn.execute(
                "SELECT to_extraction_id, input_role FROM extraction_relations WHERE from_extraction_id=? "
                "AND relation='derived_from'", (d[0],))} == _mine]
        _dup = _dups[0] if _dups else None
        if _dup:
            raise Refusal(
                f"add-extraction: extraction {_dup[0]} already carries this exact row "
                f"({ref}, {subject}, claim, value, text and locator; the lens is not part of a "
                f"figure's identity). A byte-identical copy is not a second reading; a divergent one is "
                f"(D-0168). To state the same figure in another lens code use: db.py add-lens-link "
                f"--extraction-id {_dup[0]} ... Nothing was written.")

        # DELIBERATELY NOT REFUSED — see the docstring. Noted so the fan-out is
        # visible in the session log rather than silent.
        prior = conn.execute(
            "SELECT extraction_id, created_by_session FROM source_value_extractions "
            "WHERE ref_id=? AND (parameter_id=? OR provision_term_id=?) AND retired_at IS NULL",
            (ref, pid, tid)).fetchall()
        if prior:
            print(f"NOTE: {ref} already carries {len(prior)} extraction(s) for "
                  f"{subject} ({[r[0] for r in prior]}). Writing another — evidence to "
                  f"judgment is 1:N (D-0168), and a divergent reading is a contest "
                  f"(DR-2026-08-19 §7), not an error.", file=sys.stderr)

        # THE PROPOSALS, shown before the write (T-126): the groups the maps tie to the codes being written.
        proposed = _print_identity_proposals(conn, lens["icf_code"], lens["needs_code"], "add-extraction")
        row.update(dbcore.stamp_for(conn, "source_value_extractions", session))
        cur = conn.execute(
            f"INSERT INTO source_value_extractions ({','.join(row)}) "
            f"VALUES ({','.join('?' * len(row))})", list(row.values()))
        extraction_id = cur.lastrowid
        links = [{"link_id": _write_lens_link(conn, extraction_id, col, code, lens_basis, lens_basis_text,
                                              session, basis_reason=lens_basis_reason,
                                              connection_ref_id=lens_connection_ref), "lens": col, "code": code}
                 for col, codes in lens.items() for code in codes]

        # THE EDGES, IN THIS SAME TRANSACTION -- the `add-term` precedent (a term
        # and its adjudication land together). `relations` is `[]` for the literal
        # 'none' (source states its figure absolutely) and a list of edge dicts
        # otherwise; every refusal for an individual edge lives in
        # _write_relation_edge so there is one copy of that logic, not one per
        # caller (add-extraction / relate-extraction / derive-extraction).
        relation_ids = []
        for edge in relations:
            relation_ids.append(_write_relation_edge(
                conn, verbatim_exempt=verbatim_exempt,
                from_id=extraction_id, from_ref_id=ref,
                from_figure_role=figure_role, from_comparator=row.get("comparator"),
                relation=edge.get("relation"), to_extraction=edge.get("to_extraction"),
                to_label=edge.get("to_label"), to_kind=edge.get("to_kind"),
                stated=edge.get("stated"), quote=edge.get("quote"),
                input_role=edge.get("input_role"), notes=edge.get("notes"),
                cross_source_reason=edge.get("cross_source_reason"),
                session=session, context="add-extraction"))
        if figure_role == "derived":
            _refuse_derived_mismatch(conn, extraction_id, "add-extraction")
        _warn_identity_omitted(conn, extraction_id, ref)

        return {"extraction_id": extraction_id, "ref_id": ref, "parameter_id": pid,
                "provision_term_id": tid, "lens": links,
                "identities_proposed": proposed,
                "identities_written": _live_lens_codes(conn, extraction_id)["identity_code"],
                "claim_type": claim_type, "claimed_value": value,
                "figure_role": figure_role, "comparator": row.get("comparator"),
                "relation_ids": relation_ids,
                "siblings_for_this_subject": len(prior),
                "dry_run": dry_run}


def add_lens_link(extraction_id: int, session: str, *, identity: str = None, icf: str = None,
                  needs: str = None, basis: str = None, basis_text: str = None,
                  basis_reason: str = None, connection_ref: str = None, dry_run: bool = False):
    """State an existing figure in ONE more lens code (OR-1c), with the words that warrant it.

    Refuses: a figure that does not exist; none or more than one code; a code the registry lacks or a
    retired identity (`_require_lens_code`); a missing basis, a blank or unfound warrant
    (`_require_lens_warrant`); a live link already holding the code, EXCEPT a `carried` one, or a `context` one
    replaced on another basis, which is retired in this same transaction ("superseded by judged link <id>") because
    a stated or judged warrant replaces a carried or a contextual one in one act (the judgment stage's confirm-or-
    replace walk, T-126: a figure whose only link is the context link could otherwise never take its replacement,
    since retire-lens-link refuses its last live link). The retirement is written first and its reason completed
    once the new link has an id: the partial unique index admits one live link per (figure, code)."""
    given = {col: code for col, code in (("identity_code", identity), ("icf_code", icf),
                                         ("needs_code", needs))
             if code is not None}
    if len(given) != 1:
        raise Refusal(f"add-lens-link: name exactly one code, with one of --identity / --icf / --needs "
                      f"(got {len(given)}). Repeat the verb for each code. Nothing was written.")
    ((col, code),) = given.items()
    if not isinstance(code, str):
        raise Refusal(f"add-lens-link: {col} must be one code as text, got {code!r}. Nothing was written.")
    with dbcore.connect(dry_run) as conn:
        fig = conn.execute(
            "SELECT ref_id, claim_text, source_section "
            "FROM source_value_extractions WHERE extraction_id=?", (extraction_id,)).fetchone()
        if fig is None:
            raise Refusal(f"add-lens-link: extraction {extraction_id}: no such figure. Nothing was written.")
        _refuse_retired_figure(conn, extraction_id, "add-lens-link")
        _require_lens_code(conn, col, code)
        text, reason = _require_lens_warrant(conn, basis, basis_text, fig["ref_id"], fig["claim_text"],
                                             fig["source_section"], "add-lens-link", basis_reason=basis_reason)
        connection_ref = _require_connection_ref(conn, basis, connection_ref, "add-lens-link")
        _refuse_all_by_context(basis, [code] if col == "identity_code" else [], "add-lens-link")
        held = conn.execute(
            f"SELECT link_id, basis FROM extraction_lens_links WHERE extraction_id=? AND {col}=? "
            f"AND retired_at IS NULL", (extraction_id, code)).fetchone()
        if held is not None and not (held["basis"] == "carried" or (held["basis"] == "context" and basis != "context")):
            raise Refusal(
                f"add-lens-link: extraction {extraction_id} already holds a live {held['basis']} link "
                f"({held['link_id']}) for {col} {code!r}. A figure holds one live link per code; retire it "
                f"first (retire-lens-link) if its warrant is wrong (a carried link, or a context link replaced on "
                f"another basis, is replaced by this verb in one act). Nothing was written.")
        # THE PROPOSALS (T-126), shown before the write: for the ICF codes and needs live on the figure and the one
        # being written.
        live = _live_lens_codes(conn, extraction_id)
        proposed = _print_identity_proposals(
            conn, live["icf_code"] + ([code] if col == "icf_code" else []),
            live["needs_code"] + ([code] if col == "needs_code" else []), "add-lens-link")
        if held is not None:
            conn.execute(
                "UPDATE extraction_lens_links SET retired_at=?, retired_by_session=?, retirement_reason=?, "
                "updated_at=?, updated_by_session=? WHERE link_id=?",
                [dbcore.now(), dbcore.session_stem(session), "superseded by judged link", dbcore.now(),
                 dbcore.session_stem(session), held["link_id"]])
        link_id = _write_lens_link(conn, extraction_id, col, code, basis, text, session, basis_reason=reason,
                                   connection_ref_id=connection_ref)
        if held is not None:
            conn.execute("UPDATE extraction_lens_links SET retirement_reason=? WHERE link_id=?",
                         (f"superseded by judged link {link_id}", held["link_id"]))
        _warn_identity_omitted(conn, extraction_id, fig["ref_id"])
        return {"link_id": link_id, "extraction_id": extraction_id, "lens": col, "code": code,
                "basis": basis, "connection_ref_id": connection_ref, "thin": basis == "context" and not connection_ref,
                "retired_carried_link_id": held["link_id"] if held and held["basis"] == "carried" else None,
                "retired_context_link_id": held["link_id"] if held and held["basis"] == "context" else None,
                "identities_proposed": proposed,
                "identities_written": _live_lens_codes(conn, extraction_id)["identity_code"],
                "dry_run": dry_run}


def retire_lens_link(link_id: int, reason: str, session: str, dry_run: bool = False):
    """Retire one lens link in place (OD-29): the three retired_* columns and the updated_* pair.

    Refuses: no such link; already retired; a blank reason; and the figure's LAST live link, because a
    figure with no lens is a value about nobody (D-0182) and the schema no longer holds that rule."""
    with dbcore.connect(dry_run) as conn:
        link = conn.execute("SELECT extraction_id, retired_at FROM extraction_lens_links WHERE link_id=?",
                            (link_id,)).fetchone()
        if link is None:
            raise Refusal(f"retire-lens-link: link {link_id}: no such link. Nothing was written.")
        if link["retired_at"] is not None:
            raise Refusal(f"retire-lens-link: link {link_id} was retired at {link['retired_at']}. "
                          f"Nothing was written.")
        if not (reason or "").strip():
            raise Refusal("retire-lens-link: --reason is blank. Say why the figure is no longer stated "
                          "in this group. Nothing was written.")
        # The link table's own live links, not v_live_lens_links: the view lists no link of a retired figure (T-078).
        if conn.execute("SELECT COUNT(*) FROM extraction_lens_links WHERE extraction_id=? AND retired_at IS NULL",
                        (link["extraction_id"],)).fetchone()[0] == 1:
            raise Refusal(
                f"retire-lens-link: link {link_id} is extraction {link['extraction_id']}'s last live link. "
                f"Add the replacing link first with add-lens-link; a figure with no lens is a value about "
                f"nobody (D-0182). Nothing was written.")
        conn.execute(
            "UPDATE extraction_lens_links SET retired_at=?, retired_by_session=?, retirement_reason=?, "
            "updated_at=?, updated_by_session=? WHERE link_id=?",
            [dbcore.now(), dbcore.session_stem(session), reason.strip(), dbcore.now(),
             dbcore.session_stem(session), link_id])
        return {"link_id": link_id, "extraction_id": link["extraction_id"], "retired": True,
                "dry_run": dry_run}


def retire_extraction(extraction_id: int, reason: str, session: str, dry_run: bool = False):
    """Retire a figure IN PLACE (T-078, AT-18; owner ruling 2026-09-16, "retire in place then").

    The row stays, with `retired_at`, `retired_by_session` and `retirement_reason` set in one UPDATE (migration 158,
    the shape and reason refusal of T-050's delete-connection, through dbcore.require_reason). Nothing else is
    written: its lens links and relations stay as history, and every reader drops the figure by pointer
    (v_live_lens_links, v_scan_ledger and the other views migration 158 rebuilt; the engine's gathers). A figure is
    never un-retired (a trigger refuses it): a wrong retirement is answered by a new figure.

    REFUSES: a blank reason; an unknown id; a figure already retired (its first reason stands); and a figure a LIVE
    determination links (dbcore.live_determinations_linked), naming each, because the determination would then cite
    a withdrawn figure until someone re-ran it: retire-specification first, then re-run this."""
    why = "A figure withdrawn without saying why erases a claim without a trace."
    reason = dbcore.require_reason(reason, f"retire-extraction {extraction_id}", why)
    if dbcore.is_blank(reason):
        # Blank as migration 160's triggers read it (dbcore.blank_chars(), pinned by T078-40). Not in require_reason:
        # there it would change defer-reading's refusal ground for the same input (T079-30).
        raise Refusal(f"retire-extraction {extraction_id}: --reason is required. {why}")
    with dbcore.connect(dry_run) as conn:
        row = conn.execute("SELECT retired_at, retirement_reason FROM source_value_extractions WHERE extraction_id=?",
                           (extraction_id,)).fetchone()
        if row is None:
            raise Refusal(f"retire-extraction: extraction {extraction_id}: no such figure. Nothing was written.")
        if row["retired_at"] is not None:
            raise Refusal(f"retire-extraction: extraction {extraction_id} is already retired (since {row['retired_at']}: "
                          f"{row['retirement_reason']}); its first reason stands. Nothing was written.")
        live = dbcore.live_determinations_linked(conn, extraction_id)
        if live:
            raise Refusal(
                f"retire-extraction: extraction {extraction_id} is in the provenance of live determination(s) "
                f"{', '.join(map(str, live))}. Retire each first (db.py retire-specification --specification-id N "
                f"--reason ...), then re-run this, and re-determine the cell. Nothing was written.")
        # EVERY ROW EDGE, OF ANY KIND: extraction_relations' CHECKs let every relation name a row referent (none
        # forbids to_extraction_id), so a live figure holding an edge to this one leans on it whatever the kind,
        # corroboration (confirms, exceeds, insufficient) included: its edge would name a withdrawn row.
        leans = conn.execute(
            "SELECT r.relation_id, r.relation, r.from_extraction_id FROM extraction_relations r "
            "JOIN source_value_extractions f ON f.extraction_id = r.from_extraction_id "
            "WHERE r.to_extraction_id = ? AND f.retired_at IS NULL ORDER BY 1", (extraction_id,)).fetchall()
        if leans:
            raise Refusal(
                f"retire-extraction: live figure(s) hold edges to extraction {extraction_id}: "
                + "; ".join(f"edge {e[0]} {e[1]} from {e[2]}" for e in leans)
                + ". Retire each of those figures first (db.py retire-extraction; a row edge is not repointed), then "
                  "re-run this. Nothing was written.")
        stamp, stem = dbcore.now(), dbcore.session_stem(session)
        if not dbcore.is_session_stem(stem):
            raise Refusal(f"retire-extraction: --session {session!r} is not a session stem (session_<name>, "
                          f"dbcore.is_session_stem). Nothing was written.")
        conn.execute("UPDATE source_value_extractions SET retired_at=?, retired_by_session=?, retirement_reason=?, "
                     "updated_at=?, updated_by_session=? WHERE extraction_id=?",
                     [stamp, stem, reason, stamp, stem, extraction_id])
        return {"extraction_id": extraction_id, "retired": True, "retired_at": stamp, "dry_run": dry_run}


def _refuse_retired_cell(conn, table, row_key, verb):
    """A translation pointer at a retired figure is refused as the figure itself is (`_refuse_retired_figure`)."""
    if table == "source_value_extractions":
        _refuse_retired_figure(conn, row_key, verb)


def _refuse_retired_figure(conn, extraction_id, verb):
    """Refuse when `extraction_id` is a retired figure (retire-extraction): the ONE refusal of every writer that takes a
    figure id. Called by amend-extraction, add-lens-link, raise-follow-up, the shared edge writer `_write_relation_edge`
    (add-extraction, relate-extraction, derive-extraction), `_refuse_bad_derived_input` (derive-extraction's inputs),
    relate-extraction --repoint, add-connection --extraction, and the translation writers through
    `_refuse_retired_cell` (request-, record- and review-translation)."""
    got = conn.execute("SELECT retired_at, retirement_reason FROM source_value_extractions WHERE extraction_id=?",
                       (extraction_id,)).fetchone()
    if got is not None and got[0] is not None:
        raise Refusal(f"{verb}: extraction {extraction_id} was retired at {got[0]} ({got[1]}; retire-extraction). A "
                      f"retired figure is history and is not changed; write the correct figure with add-extraction. "
                      f"Nothing was written.")


def relate_extraction(from_extraction: int, relation: str, session: str,
                      dry_run: bool = False, to_extraction: int = None,
                      to_label: str = None, to_kind: str = None, stated: str = None,
                      quote: str = None, input_role: str = None, notes: str = None,
                      cross_source_reason: str = None):
    """Add ONE comparator edge to an EXISTING extraction row (migration 075).

    The companion to `insert_extraction`'s own `relations=` for a figure that was
    written before this table existed, or before its comparator was known -- 8 rows
    were already live when migration 075 landed and every refusal below is the one
    `_write_relation_edge` also runs for an edge written at `add-extraction` time,
    so a row's edge set cannot depend on which verb happened to write it first.
    """
    with dbcore.connect(dry_run) as conn:
        row = conn.execute(
            "SELECT extraction_id, ref_id, figure_role, comparator "
            "FROM source_value_extractions WHERE extraction_id=?",
            (from_extraction,)).fetchone()
        if row is None:
            raise Refusal(
                f"relate-extraction: --from {from_extraction}: no such extraction.")
        rid = _write_relation_edge(
            conn, from_id=from_extraction, from_ref_id=row["ref_id"],
            from_figure_role=row["figure_role"], from_comparator=row["comparator"],
            relation=relation, to_extraction=to_extraction, to_label=to_label,
            to_kind=to_kind, stated=stated, quote=quote, input_role=input_role,
            notes=notes, cross_source_reason=cross_source_reason,
            session=session, context="relate-extraction")
        if row["figure_role"] == "derived" and relation == "derived_from":
            _refuse_derived_mismatch(conn, from_extraction, "relate-extraction")
    return {"relation_id": rid, "from_extraction_id": from_extraction,
            "relation": relation, "dry_run": dry_run}


def repoint_extraction_relation(from_extraction: int, relation: str,
                                to_extraction: int, session: str,
                                dry_run: bool = False, old_label: str = None):
    """Turn an existing LABEL edge into a real ROW pointer.

    How an 'ADAAG' `to_label` edge becomes a real `to_extraction_id` pointer once
    ADA §405 is itself admitted and extracted: NULL the label and kind, point the
    edge at the new row, and ledger the old label into `notes` rather than losing
    it -- the append discipline `amend-search`/`amend-source` already use, applied
    to a column instead of a whole row.
    """
    with dbcore.connect(dry_run) as conn:
        if to_extraction == from_extraction:
            raise Refusal(
                f"--repoint: --to-extraction {to_extraction} is the same row this "
                f"edge is FROM. A figure cannot be its own comparator.")
        if not dbcore.exists(conn, "source_value_extractions",
                             "extraction_id", to_extraction):
            raise Refusal(
                f"--repoint: --to-extraction {to_extraction}: no such extraction. "
                f"Admit and extract the standard before repointing onto it.")
        for end in (from_extraction, to_extraction):
            _refuse_retired_figure(conn, end, "relate-extraction --repoint")
        if relation == "confirms":
            _refuse_live_confirmation(conn, "--repoint", to_extraction)
        q = ("SELECT relation_id, to_label FROM extraction_relations "
             "WHERE from_extraction_id=? AND relation=? AND to_extraction_id IS NULL")
        params = [from_extraction, relation]
        if old_label:
            q += " AND to_label=?"
            params.append(old_label)
        candidates = conn.execute(q, params).fetchall()
        if not candidates:
            raise Refusal(
                f"--repoint: no LABEL edge found for extraction {from_extraction}, "
                f"relation {relation!r}"
                + (f", label {old_label!r}" if old_label else "") +
                ". Nothing to repoint -- write the edge first with relate-extraction, "
                "or check --from/--relation/--old-label.")
        if len(candidates) > 1:
            raise Refusal(
                f"--repoint: {len(candidates)} label edges match extraction "
                f"{from_extraction}, relation {relation!r} -- "
                f"{[c['to_label'] for c in candidates]}. Disambiguate with "
                f"--old-label.")
        rel_id, old_label_val = candidates[0]["relation_id"], candidates[0]["to_label"]
        dup = conn.execute(
            "SELECT relation_id FROM extraction_relations WHERE from_extraction_id=? "
            "AND relation=? AND to_extraction_id=?",
            (from_extraction, relation, to_extraction)).fetchone()
        if dup:
            raise Refusal(
                f"--repoint: extraction {from_extraction} already carries a "
                f"{relation!r} edge to extraction {to_extraction} (relation_id "
                f"{dup[0]}). Repointing would collide with it -- nothing written.")
        existing_notes = conn.execute(
            "SELECT notes FROM extraction_relations WHERE relation_id=?",
            (rel_id,)).fetchone()["notes"]
        stamp = dbcore.now()
        marker = (f" || {stamp[:10]} repointed: to_label {old_label_val!r} -> "
                  f"to_extraction_id {to_extraction}")
        merged = ((existing_notes or "").rstrip() + marker).strip()
        conn.execute(
            "UPDATE extraction_relations SET to_extraction_id=?, to_label=NULL, "
            "to_kind=NULL, notes=? WHERE relation_id=?",
            (to_extraction, merged, rel_id))
    return {"relation_id": rel_id, "repointed_from_label": old_label_val,
            "to_extraction_id": to_extraction, "dry_run": dry_run}


# Only these. Every other column on this table is a SECOND ROW and a
# contest (D-0168) when it turns out wrong, not an overwrite -- the same rule
# `add-population-match` states for itself by deliberately permitting a dissenting
# second row. figure_role/comparator are GRADING columns migration 075 added NULL
# onto 8 pre-existing rows ("not yet graded"); filling that in later is not a
# contest over what the source said.
# extraction_method and extraction_status added 2026-09-18. They are PROVENANCE,
# not the claim: they record HOW a row was made and how far it has been checked.
# The refusal below is right that a changed claimed_value or claim_text is a
# second row and a contest (D-0168) -- but a row filed `skim`/`preliminary` off an
# abstract, and later CONFIRMED against the full text with the value unchanged, is
# not a contest and filing a duplicate row asserting the same value would
# manufacture one. R15 requires re-describing a staged item from the source on
# resolution; until now there was no way to record that the re-description
# happened. Verified against REF-01001, whose two rows were filed from a
# Crossref-deposited abstract while MDPI was Akamai-blocked.
# root_type ADDED 2026-09-20. It is the same class as figure_role -- a JUDGEMENT about
# what KIND of thing a figure is, which no payload settles -- and it had no repair path,
# so a wrong grade at write time was permanent. Batch 19 wrote root_type
# 'measurement_primary' with root_ref_id NULL on a value REF-01005 did not measure and
# whose actual source this corpus does not hold. The prose field beside it said so
# honestly; the typed columns said "a primary measurement whose root is nothing", and
# nothing could see the contradiction: v_unregistered_roots, which exists for exactly
# this, filters on root_id IS NOT NULL, so a row that leaves root_id null is not examined
# at all. The vocabulary already carried the right value, 'untraced'. Gated below by the
# column's own CHECK, so this widens WHO may correct it, not WHAT to.
# jurisdiction ADDED 2026-11-13 (T-024): a row filed under a country is re-filed under a
# sub-national code (T-113), and amend-source already corrects the source's own
# jurisdiction. Gated by dbcore.check_jurisdiction, so it widens WHO, not WHAT to. Like
# add-extraction it holds no relation to the source's jurisdiction, and a value cannot be
# cleared here (a blank is refused).
# claimed_value, claimed_unit and setting ADDED by T-061 (prior workplan T-1b step 8). Owner, OR-3 (2026-10-29):
# "Yes, reformat in place" -- a figure's value, unit or EMPTY setting is reformatted in place, with the same
# numbers and quote, narrowing D-0168 for reformatting only. `_refuse_unless_reformat` is the whole of what
# "reformat" means; a different figure is still a second row. The old text is not given a new home here:
# the committed data migration that INSERTed the row holds it. `amend_extraction`'s generic trail
# (" || date field SET old -> new (reason)" on notes) still runs for these fields as for every amendable one: it
# was not added to and not removed. Whether that shape may stand under the owner's 2026-11-06 ruling ("a correction
# appended to a note" is data in the wrong cell) is the owner's question, not settled here.
def register_root(root_id: str, description: str, root_type: str, provenance: str, population_note: str,
                  notes: str, session: str, dry_run: bool = False):
    """Register an EXTERNAL root: a source of a figure that is not an admitted source of this corpus.

    Convergence counts independent roots, never documents or jurisdictions, and a figure's `root_id` is a
    foreign key into this registry, so a root that was never registered could never be named. Writes only the
    columns the table has; the root type is read from the table's own CHECK; `--provenance` is the warrant
    (where the root comes from and how that is known) and may not be blank."""
    root_id = (root_id or "").strip()
    if not root_id or re.search(r"\s", root_id):
        raise Refusal("register-root: --root-id must be non-blank and contain no space. Nothing was written.")
    if not (description or "").strip():
        raise Refusal("register-root: --description may not be blank: a root that cannot be described cannot be "
                      "told from another. Nothing was written.")
    if not (provenance or "").strip():
        raise Refusal("register-root: --provenance is required and may not be blank. It is the warrant: where "
                      "this root comes from and how that is known. Nothing was written.")
    with connect(dry_run) as conn:
        dbcore.check_declared(conn, "external_root_registry", "root_type", root_type, "register-root --root-type")
        if dbcore.exists(conn, "evidence_sources", "ref_id", root_id):
            raise Refusal(f"register-root: {root_id!r} is an admitted source of this corpus; a root held here is "
                          f"--root-ref-id, never an external root. Nothing was written.")
        _same = conn.execute("SELECT root_id FROM external_root_registry WHERE LOWER(root_id) = LOWER(?) "
                             "OR LOWER(TRIM(description)) = LOWER(TRIM(?))", (root_id, description)).fetchone()
        if _same and _same[0] != root_id:
            raise Refusal(f"register-root: {root_id!r} (or its description) is the registered root {_same[0]!r} under "
                          f"another spelling; one root is one row, and counting it twice raises the independent-root "
                          f"count. Point figures at {_same[0]!r}. Nothing was written.")
        if dbcore.exists(conn, "external_root_registry", "root_id", root_id):
            raise Refusal(f"register-root: {root_id!r} is already registered. Point a figure at it with "
                          f"`db.py add-extraction --root-id` or `db.py amend-extraction --field root_id`. "
                          f"Nothing was written.")
        row = {"root_id": root_id, "description": description.strip(), "root_type": root_type,
               "provenance": provenance.strip(), "root_population_note": population_note or None,
               "notes": notes or None}
        row.update(dbcore.stamp_for(conn, "external_root_registry", session))
        conn.execute(f"INSERT INTO external_root_registry ({','.join(row)}) VALUES ({','.join('?' * len(row))})",
                     list(row.values()))
    return {"root_id": root_id, "root_type": root_type, "dry_run": dry_run}


# THE AMENDABLE COLUMNS ARE DERIVED, NOT LISTED (GAP-013, CLAUDE.md rule 8): every live column of
# source_value_extractions except these, each with the reason it is not amended in place. The list that stood here
# grew by one column each time a row had already been written wrong (figure_role, comparator, extraction_method,
# extraction_status, root_type, root_ref_id, value_as_written, jurisdiction, device_class, root_id, and then
# claimed_value, claimed_unit, setting); inverted, a new column is amendable until someone names why it must not
# be, and the burden of proof sits on the exclusions. Safety does not live in membership: it lives in the
# per-field refusals of `amend_extraction` (dbcore.check_declared, dbcore.fk_declared, the figure_role,
# extraction_status, value_as_written and reformat rules, the live-determination refusal over
# dbcore.ENGINE_EXTRACTION_COLUMNS) and in --reason, all of which stay. This is source_value_extractions only:
# evidence_sources' _AMENDABLE/_CORRECTABLE and one amend verb for every table are GAP-013's remainder.
_NOT_AMENDABLE_SVE = {
    **dict.fromkeys(("extraction_id", "ref_id", "slug", "parameter_id", "provision_term_id"),
                    "the row's key: a figure about another source, slug, parameter or provision is another row"),
    **dict.fromkeys(("identity_code", "icf_code", "needs_code"),
                    "the lens is a set of links (migration 131): db.py add-lens-link / retire-lens-link"),
    **dict.fromkeys(("claim_type", "claim_text", "source_section"),
                    "the claim and the place the source says it: a different one is a SECOND ROW and a contest (D-0168)"),
    **dict.fromkeys(("file_anchor", "locator_scheme", "loc_note", "clause_id",
                     *(f"loc_{k}{end}" for k in ("division", "part", "section", "subsection", "paragraph", "clause",
                                                 "subclause") for end in ("", "_end"))),
                    "where in the held file the quote stands: checked against the file when the row was written"),
    **dict.fromkeys(("echo_of", "measurement_paradigm", "root_population_note", "root_classification_basis",
                     "contested", "harm_finding", "promoted_to_rdc_id"),
                    "set with the row (or its promotion) by the writer that grades it; no ruling opens it to amendment"),
    **dict.fromkeys(("notes", "created_at", "created_by_session", "updated_at", "updated_by_session"),
                    "the ledger the writer keeps: amend_extraction appends to it and stamps it"),
    **dict.fromkeys(("retired_at", "retired_by_session", "retirement_reason"),
                    "set once by db.py retire-extraction (migration 158) and never cleared"),
}


def _sve_locator_fields():
    """The fields of a figure that say where its quote stands: the `_NOT_AMENDABLE_SVE` group of that reason (less the
    clause pointer itself) and R3's prose locator, `source_section`. `add-extraction --clause-id` refuses each (T-031)."""
    why = _NOT_AMENDABLE_SVE["loc_clause"]
    return {c for c, w in _NOT_AMENDABLE_SVE.items() if w == why and c != "clause_id"} | {"source_section"}


def _amendable_sve_fields(conn):
    """The columns `amend_extraction` may change: the live columns of source_value_extractions less `_NOT_AMENDABLE_SVE`."""
    return [c for c in dbcore.columns(conn, "source_value_extractions") if c not in _NOT_AMENDABLE_SVE]


# A minus that is a sign: directly before a digit and not after a word character or a point (so the hyphen of `0-4.8`
# and of `1-2` is not one, while `-8` and `0 to -4.8` are).
_SIGNED = re.compile(r"(?<![\w.])[-\u2212](?=\d)")


def _figure_numbers(text):
    """The numbers a figure states, in order, each as its set of readings (`retrieval_log.number_tokens`, the reader
    T-008's number rule uses); a ratio gives its two operands. `1:20` -> [{1}, {20}]; `30,0` -> [{30.0}];
    `30,000` -> [{30000, 30.000}] (a lone group of three after a comma is ambiguous)."""
    out = []
    for kind, readings, _whole in _retrieval_log().number_tokens(text or ""):
        if kind == "ratio":
            out += [{r[0] for r in readings}, {r[1] for r in readings}]
        else:
            out.append(set(readings))
    return out


def _unit_not_registered(conn, unit):
    """The sentence that refuses a `claimed_unit` that is not a row of `base_units`, else None (no unit: None).

    Premise check F27 (2026-12-14): the unit cell held conditions, English prose and a Swedish word, and one scale under
    two spellings was read as "different units". A unit is a scale the engine knows (T-030), one fact in its cell (owner,
    2026-11-06). `base_units` is the vocabulary; no verb writes it, so a unit it lacks is added by a schema migration with
    its quantity kind and exact factor."""
    u = (unit or "").strip()
    if not u or dbcore.unit_kind(conn, u):
        return None
    held = ", ".join(repr(x) for x in dbcore.load_units(conn))
    return (f"--claimed-unit {u!r} is not a unit of base_units, which holds {held}. Write the unit as a row of base_units "
            f"spells it; put a condition in its own row (--figure-role condition, joined by --relation condition_on), "
            f"applicability in --setting and commentary in --notes. A scale base_units lacks is added by a schema "
            f"migration with its quantity kind and exact factor (premise check F27; T-030); until then file a gap "
            f"(db.py add-gap) rather than write the figure")


def _refuse_unless_reformat(conn, row, field, value):
    """OR-3 (owner 2026-10-29, "Yes, reformat in place"): what a reformat of a stored figure is. Anything else is a
    second row and a contest (D-0168). Called by `amend_extraction` for a changed claimed_value, claimed_unit or
    setting.

      setting        only when the row's setting is empty.
      claimed_value  a quantity claim (`dbcore.QUANTITY_CLAIM_TYPES`) only; the new value states the same numbers
                     in the same order, each one of the old number's readings (so `6%` -> `6`, `30,0` -> `30.0`,
                     `0-4.8` -> `0 to 4.8`, `1 in 12` -> `1:12`; never `1:20` -> `1:2.0` or `6` -> `60`); then
                     T-008's number rule against the row's own quote, and the figure must read under the row's unit.
      claimed_unit   `dbcore.unit_refusal`, and a row of `base_units` (F27); the new unit LEADS the old cell, exactly as written and followed by
                     whitespace or the end (a reformat drops the words after the unit, as in `% longitudinal gradient
                     (maximum) where the rise is <= 0.6 m` -> `%`; it never picks another word of the cell, so
                     `m` out of that cell, `MM` out of `mm`, and `dB` out of `dB(A)` are refused); then the row's
                     value must read under the new unit. Or, under OD-41 (a), a unit that is a row of `base_units`
                     whose last word is the old cell exactly (`ratio` -> `rise:run ratio`), when the figure reads
                     under it.
      all three      the row must not become a copy of another row (the measure `insert_extraction` uses).
      claimed_value  a sign is part of the number: a `-` directly before a digit (not the hyphen of `0-4.8`) is
                     counted in the old and the new text and the counts must agree.

    NOT GUARDED: a stored value that is ambiguous (`30,000`) is read through T-008's rule only as far as the quote
    settles it; no stored row is ambiguous today (checked with `retrieval_log.number_tokens` over every row), so the
    rule is not built for it. A row of that shape is a second row with --value-as-written."""
    ctx = f"amend-extraction --field {field}: extraction {row['extraction_id']}"
    if field == "setting":
        if (row["setting"] or "").strip():
            raise Refusal(f"{ctx} already states setting {row['setting']!r}. Only an EMPTY setting is filled in "
                          f"place (OR-3); a different applicability is a second row (db.py add-extraction). "
                          f"Nothing was written.")
        return
    if field == "claimed_value":
        if row["claim_type"] not in dbcore.QUANTITY_CLAIM_TYPES:
            raise Refusal(f"{ctx} is a {row['claim_type']!r} claim, not a quantity: a reformat keeps a figure's "
                          f"numbers, and a changed qualitative value is a second row (D-0168). Nothing was written.")
        old, new = _figure_numbers(row["claimed_value"]), _figure_numbers(value)
        if len(old) != len(new) or not all(len(n) == 1 and n <= o for n, o in zip(new, old)):
            raise Refusal(f"{ctx}: {value!r} does not state the same numbers, in the same order, as "
                          f"{row['claimed_value']!r}. A reformat keeps the numbers (OR-3); a different figure is a "
                          f"second row and a contest (D-0168), and a figure the row holds in words is a second row "
                          f"with --value-as-written. Nothing was written.")
        if len(_SIGNED.findall(row["claimed_value"] or "")) != len(_SIGNED.findall(value)):
            raise Refusal(f"{ctx}: {value!r} carries a different number of minus signs from "
                          f"{row['claimed_value']!r}. A sign is part of the number (the engine reads -8 as minus eight); "
                          f"turning a range hyphen into a minus, or dropping one, is a different figure, a second row "
                          f"and a contest (D-0168). Nothing was written.")
        _require_stated_numbers(row["claim_text"] or "", value, row["claim_type"], row["value_as_written"],
                                "--claimed-value", "amend-extraction")
        figure, unit = value, row["claimed_unit"]
    else:
        why = dbcore.unit_refusal(value)
        if why:
            raise Refusal(f"{ctx}: {why}. Nothing was written.")
        cell = row["claimed_unit"] or ""
        # OD-41 (a): a unit that is a row of `base_units` and whose LAST word is the old cell, exactly (case included),
        # is the same notation spelled out (`ratio` -> `rise:run ratio`). The old cell must hold a word: an empty cell
        # is no unit and gains none, and no other unit gains words.
        tail = (value.split() or [""])[-1]
        grows = bool(dbcore.unit_kind(conn, value)) and bool(cell.strip()) and cell.strip() == tail and cell.strip() != value.strip()
        if not (grows or (cell.startswith(value) and (len(cell) == len(value) or cell[len(value)].isspace()))):
            raise Refusal(f"{ctx}: {value!r} does not lead the row's unit cell {cell!r}. A reformat drops the words "
                          f"AFTER the unit (the cell reads unit first, then its conditions); choosing another word of "
                          f"the cell, or another spelling of it, names a unit the row did not state, a new reading, "
                          f"a second row (D-0168). Nothing was written.")
        figure, unit = row["claimed_value"], value
    why = dbcore.figure_refusal(conn, figure, unit, row["comparator"], row["claim_type"])
    if why:
        raise Refusal(f"{ctx}: the figure would still not be readable: {why}. When both the value and the unit "
                      f"need reformatting, reformat claimed_value first. Nothing was written.")
    if field == "claimed_unit" and (why := _unit_not_registered(conn, value)):
        raise Refusal(f"{ctx}: {why}. Nothing was written.")


_AMEND_COPY_IGNORE = frozenset({"extraction_id", "notes", "extraction_status", "extraction_method", "contested",
                                "created_at", "created_by_session", "updated_at", "updated_by_session"})


def _refuse_copy_after_amend(conn, row, field, value):
    """An amendment must not leave the row a byte-identical copy of another (the measure `insert_extraction` applies
    to a new row: every column the source supplies, not the notes, status, method, contest flag, ledger or id). A
    reformat of one of two rows that restate the same fact would otherwise end in exactly the pair add-extraction
    refuses, counted twice by anything that counts rows."""
    cols = [c for c in row.keys() if c not in _AMEND_COPY_IGNORE]
    vals = [value if c == field else row[c] for c in cols]
    dup = conn.execute("SELECT extraction_id FROM source_value_extractions WHERE extraction_id <> ? AND "
                       + " AND ".join(f'"{c}" IS ?' for c in cols) + " LIMIT 1", [row["extraction_id"], *vals]).fetchone()
    if dup:
        raise Refusal(f"amend-extraction --field {field}: extraction {row['extraction_id']} would become a "
                      f"byte-identical copy of extraction {dup[0]} (same source, parameter, claim, value, unit, "
                      f"text and locator). A copy is not a second reading; state the same figure in another lens "
                      f"code with add-lens-link on one of them, and retire the other. Nothing was written.")


def amend_extraction(extraction_id: int, field: str, value: str, reason: str,
                     session: str, dry_run: bool = False):
    """Change an amendable column (`_amendable_sve_fields`) of an EXISTING row -- and ONLY those.

    Every other refusal here mirrors the one `insert_extraction` runs at write
    time, because grading a pre-existing row after the fact must not be able to
    reach a state add-extraction itself refuses to create.
    claimed_value, claimed_unit and setting take only a reformat (OR-3, _refuse_unless_reformat).
    """
    with dbcore.connect(dry_run) as conn:
        amendable = _amendable_sve_fields(conn)
        if field not in amendable:
            raise Refusal(
                f"amend-extraction: --field {field!r} refused. Only "
                f"{sorted(amendable)} may be amended here -- a wrong "
                f"claim_text, or a claimed_value with different numbers, is a SECOND ROW "
                f"and a contest (D-0168), not an overwrite; a reformat with the same "
                f"numbers is amended here (OR-3). Write another `db.py add-extraction` if "
                f"the disagreement is over the value or the claim itself.")
        reason = (reason or "").strip()
        if not reason:
            raise Refusal(
                "amend-extraction: --reason is required. An amendment that cannot say "
                "why cannot be contested.")
        value = (value or "").strip()
        if not value:
            raise Refusal("amend-extraction: --value is required and must not be blank.")
        # SELECT * rather than a hand-listed column set. The list here was
        # "extraction_id, ref_id, figure_role, comparator, claim_type, notes" and
        # broke with IndexError the moment the amendable set grew -- a second
        # place naming the amendable columns, one line below the constant that
        # names them. Two lists, one truth.
        row = conn.execute(
            "SELECT * FROM source_value_extractions WHERE extraction_id=?",
            (extraction_id,)).fetchone()
        if row is None:
            raise Refusal(f"amend-extraction: extraction_id {extraction_id}: no "
                          f"such row.")
        _refuse_retired_figure(conn, extraction_id, "amend-extraction")
        if row["provision_term_id"] is not None:
            _refuse_figure_on_provision({field: value}, f"amend-extraction: extraction {extraction_id}")
        # BOTH GATES, DERIVED, ON EVERY AMENDABLE FIELD. The first version of this gated
        # one column by name -- `if field == "root_ref_id"` -- twenty lines below a
        # generic check_declared in amend_source, which is the field-by-field shape rule 8
        # forbids and which this very commit had just criticised. fk_declared reads
        # PRAGMA foreign_key_list, so it is a no-op where no FK is declared and covers
        # every amendable reference the day one becomes amendable.
        dbcore.fk_declared(conn, "source_value_extractions", field, value,
                           f"amend-extraction --field {field}")
        dbcore.check_declared(conn, "source_value_extractions", field, value,
                              "amend-extraction")
        if field == "jurisdiction":
            # No CHECK or FK on the column; the declared vocabulary is base_jurisdictions (I7),
            # checked exactly as amend-source --field jurisdiction checks it.
            dbcore.check_jurisdiction(value, "amend-extraction --field jurisdiction")

        old = row[field]
        if field == "value_as_written":
            # The shared number rule, against the row's own quote and figure: a stored row is
            # brought into line without touching either. (The quote was verified when written.)
            _require_stated_numbers(row["claim_text"] or "", row["claimed_value"], row["claim_type"],
                                    value, "--claim-text", "amend-extraction")
        if field == "extraction_status" and value == "verified":
            _require_full_scan_for_verified(conn, row["ref_id"], row["parameter_id"],
                                            "amend-extraction")
        if field == "figure_role":
            if row["claim_type"] == "absent" and value != "finding":
                raise Refusal(
                    f"amend-extraction: extraction {extraction_id} has "
                    f"claim_type='absent' -- absence IS a finding, so figure_role "
                    f"must stay 'finding', not {value!r}.")
            if value == "derived":
                base_edge = conn.execute(
                    "SELECT 1 FROM extraction_relations WHERE from_extraction_id=? "
                    "AND relation='derived_from' AND input_role='base'",
                    (extraction_id,)).fetchone()
                if not base_edge:
                    raise Refusal(
                        f"amend-extraction: figure_role='derived' requires at "
                        f"least one derived_from edge carrying input_role=base. "
                        f"extraction {extraction_id} has none -- add one with "
                        f"relate-extraction first.")
            if _why := dbcore.comparator_refusal(value, row["claim_type"], row["comparator"]):
                raise Refusal(f"amend-extraction: extraction {extraction_id}: {_why}. Set it first with "
                              f"amend-extraction --field comparator. Nothing was written.")
            if value == "claim":
                bad = conn.execute(
                    "SELECT relation FROM extraction_relations "
                    "WHERE from_extraction_id=? AND relation IN "
                    "('insufficient','audited_against') LIMIT 1",
                    (extraction_id,)).fetchone()
                if bad:
                    raise Refusal(
                        f"amend-extraction: extraction {extraction_id} carries a "
                        f"{bad[0]!r} edge -- a row finding the baseline inadequate "
                        f"or audited against it asserts no absolute value, so "
                        f"figure_role cannot be 'claim'. Leave it 'finding'.")

        if old == value:
            # THE REASON IS STILL RECORDED. This path used to return early and DISCARD
            # --reason, although the flag's own help says it is "Appended to notes, never
            # overwriting it". A session that re-examined a row, found the value already
            # right, and wrote down what it had learned got a silent no-op -- the finding
            # vanished. Measured on this batch: a correction recording that a quote had
            # been confirmed against a rendered page image, and that the row's page
            # locator means the one-based PDF page rather than the index an earlier note
            # called it, was written and lost.
            #
            # "I checked, and it was already correct, and here is what I found" is a real
            # result and often a more useful one than a change, because it is the only
            # trace that the checking happened at all.
            stamp = dbcore.now()
            marker = f" || {stamp[:10]} {field} CONFIRMED {value} ({reason})"
            conn.execute(
                "UPDATE source_value_extractions SET notes=?, updated_at=?, "
                "updated_by_session=? WHERE extraction_id=?",
                ((row["notes"] or "").rstrip() + marker, stamp, session, extraction_id))
            return {"extraction_id": extraction_id, "field": field, "changed": False,
                    "reason": "already this value; the reason is recorded on notes",
                    "dry_run": dry_run}

        if field == "figure_role" and row["figure_role"] == "derived" and value != "derived" \
                and not (row["claim_text"] or "").strip():
            raise Refusal(
                f"amend-extraction --field figure_role: extraction {extraction_id} is a derived figure and has no "
                f"words of its own (OD-40); turning it into a {value!r} row would assert a value with no quote and "
                f"no locator, which add-extraction refuses at the verbatim floor. Retire it and extract the figure "
                f"from the source's own sentence. Nothing was written.")
        if field == "comparator":
            if row["figure_role"] == "derived":
                raise Refusal(
                    f"amend-extraction --field comparator: extraction {extraction_id} is a derived figure and its "
                    f"comparator is its inputs' (_derived_comparator); amend an input and derive again. "
                    f"Nothing was written.")
            _used = [r[0] for r in conn.execute(
                "SELECT r.from_extraction_id FROM extraction_relations r JOIN source_value_extractions d "
                "ON d.extraction_id = r.from_extraction_id AND d.retired_at IS NULL "
                "WHERE r.to_extraction_id=? AND r.relation='derived_from'", (extraction_id,))]
            if _used:
                raise Refusal(
                    f"amend-extraction --field comparator: extraction {extraction_id} is an input of derived "
                    f"figure(s) {_used}, whose bound is computed from this comparator and would be left stale. Retire "
                    f"the derived row(s) first, amend, and derive again. Nothing was written.")
        if field in ("claimed_value", "claimed_unit", "setting"):
            _refuse_unless_reformat(conn, row, field, value)
        if field in ("claimed_value", "claimed_unit", "setting", "comparator"):
            _refuse_copy_after_amend(conn, row, field, value)

        # A CHANGE of a column the engine reads (figure_role, comparator, extraction_method here)
        # decides what a row supplies (a value, direction, a confirmation) and what bound it
        # composes, so the marker and the interval; a live determination was written on the
        # grading it had. Recording that a value was checked and is already right (above) changes nothing,
        # and a row of a superseded source is never gathered, so neither is refused.
        if field in dbcore.ENGINE_EXTRACTION_COLUMNS and conn.execute(
                "SELECT 1 FROM evidence_sources WHERE ref_id=? AND superseded_by_ref_id IS NULL",
                (row["ref_id"],)).fetchone():
            live = dbcore.live_determinations_linked(conn, extraction_id)
            if live:
                raise Refusal(
                    f"amend-extraction: extraction {extraction_id} is in the provenance of live "
                    f"determination(s) {', '.join(map(str, live))}; amending {field} would "
                    f"change what that answer rests on without re-deciding it. Retire the "
                    f"specification first (db.py retire-specification), amend, then "
                    f"re-determine. Nothing was written.")

        stamp = dbcore.now()
        old_disp = "NULL" if old is None else old
        marker = f" || {stamp[:10]} {field} SET {old_disp} -> {value} ({reason})"
        merged = (row["notes"] or "").rstrip() + marker
        conn.execute(
            f"UPDATE source_value_extractions SET {field}=?, notes=?, "
            f"updated_at=?, updated_by_session=? WHERE extraction_id=?",
            (value, merged, stamp, session, extraction_id))
        if field == "figure_role" and value == "derived":
            # Checked on the UPDATED row, so the view sees it: a base edge alone is accepted above (the delta
            # may come next), and relate-extraction runs this same check when the delta edge arrives.
            _refuse_derived_mismatch(conn, extraction_id, "amend-extraction")
    return {"extraction_id": extraction_id, "field": field, "old": old, "new": value,
            "changed": True, "dry_run": dry_run}


def _derived_comparator(base_cmp, delta_cmp):
    """The comparator of base + delta, by interval arithmetic: a point delta ('=') keeps the base's bound; a delta
    bounded the same way as the base keeps that bound; anything else (a range, 'approx', opposite or mixed bounds,
    a base with no comparator) bounds nothing, and None is returned."""
    if delta_cmp == "=" and base_cmp in ("=", ">=", ">", "<=", "<"):
        return base_cmp
    if delta_cmp == base_cmp and base_cmp in (">=", ">", "<=", "<"):
        return base_cmp
    return None


def derive_extraction(*, ref_id: str = None, parameter_id: int, base: int,
                      delta: int, session: str,
                      dry_run: bool = False, identity: str = None, icf: str = None,
                      needs: str = None,
                      lens_basis: str = None, lens_basis_text: str = None,
                      lens_basis_reason: str = None, lens_connection_ref: str = None,
                      claimed_value: str = None):
    """Write a figure_role='derived' row computed as base + delta, plus the two
    derived_from edges `v_derived_figure_check` (migration 075) re-verifies it
    against -- a derived figure is never a number trusted on faith.

    Reads --base/--delta with a READ-ONLY pass first (their claimed_value/unit are
    needed to compute or check this row's own before `insert_extraction` can be
    called at all); the actual WRITE -- the row and both derived_from edges -- is
    the ONE transaction inside that single `insert_extraction` call, the same
    guarantee every other caller of it gets.

    WHAT IT DERIVES, and what it never asks for (T-063, OD-40): the comparator (`_derived_comparator`) and the
    unit are the inputs' (two inputs in two units are refused: no check recomputes a converted figure); the quote
    and the locator are the inputs' too, reached through the two edges, each of which carries its input's quote.
    A derived row stores neither; it is refused when an input lacks a quote or a locator. `ref_id` is NOT NULL, so
    it is a POINTER to the base input's source (as `root_ref_id` is), not an attribution of the figure to it.
    The refusals reached through it carry the prefix `add-extraction:` (the writer is shared).
    """
    with dbcore.connect(dry_run, readonly=True) as conn:
        cols = "*"
        base_row = conn.execute(f"SELECT {cols} FROM source_value_extractions WHERE extraction_id=?", (base,)).fetchone()
        if base_row is None:
            raise Refusal(
                f"derive-extraction: --base {base}: no such extraction. A derived "
                f"figure is computed from a row this project actually holds, never "
                f"invented -- extract the base figure first with add-extraction.")
        delta_row = conn.execute(f"SELECT {cols} FROM source_value_extractions WHERE extraction_id=?", (delta,)).fetchone()
        if delta_row is None:
            raise Refusal(
                f"derive-extraction: --delta {delta}: no such extraction. Extract "
                f"the delta figure first with add-extraction.")
        if base == delta:
            raise Refusal("derive-extraction: --base and --delta must be different "
                          "rows -- a figure cannot be derived from itself twice.")
        for _id, _row in ((base, base_row), (delta, delta_row)):
            _refuse_bad_derived_input(conn, "derive-extraction", _row)
        if base_row["ref_id"] != delta_row["ref_id"]:
            raise Refusal(
                f"derive-extraction: base {base} is from {base_row['ref_id']} and delta {delta} from "
                f"{delta_row['ref_id']}. This verb adds figures ONE source states; a derivation across two documents "
                f"is a synthesis act this verb does not write. Nothing was written.")
        if ref_id is not None and ref_id != base_row["ref_id"]:
            raise Refusal(
                f"derive-extraction: --ref-id {ref_id} is not the inputs' source ({base_row['ref_id']}); the "
                f"derived row is filed under its inputs' source and the flag is only a check. Omit it. "
                f"Nothing was written.")
        ref_id = base_row["ref_id"]

        base_unit, delta_unit = base_row["claimed_unit"], delta_row["claimed_unit"]
        if base_unit != delta_unit:
            raise Refusal(
                f"derive-extraction: base {base} is stated in {base_unit!r} and delta {delta} in {delta_unit!r}. "
                f"This verb adds figures stated in one unit; a converted figure is not recomputed by any check "
                f"(v_derived_figure_check joins on equal units). Nothing was written.")
        comparator = _derived_comparator(base_row["comparator"], delta_row["comparator"])
        if comparator is None:
            raise Refusal(
                f"derive-extraction: the sum of base {base} ({base_row['comparator'] or 'no comparator'}) and delta "
                f"{delta} ({delta_row['comparator'] or 'no comparator'}) is not a bound. A point delta ('=') moves "
                f"the base's bound; two bounds of the same kind add. Set a missing comparator with "
                f"amend-extraction --field comparator. Nothing was written.")

        def _num(x):
            try:
                return float(x)
            except (TypeError, ValueError):
                return None
        bn, dn = _num(base_row["claimed_value"]), _num(delta_row["claimed_value"])
        if bn is None or dn is None or base_unit is None:
            raise Refusal(
                f"derive-extraction: base {base} ({base_row['claimed_value']!r} {base_unit!r}) and delta {delta} "
                f"({delta_row['claimed_value']!r} {delta_unit!r}) cannot be summed: both must be plain numerals in "
                f"one stated unit (a ratio, a range or a figure with no unit is not added, and no check could "
                f"recompute it, v_derived_figure_check). Nothing was written.")
        # A supplied --claimed-value is compared with base + delta by `_refuse_derived_mismatch`
        # (the one home of that arithmetic), inside `insert_extraction`'s transaction.
        if claimed_value is None:
            claimed_value = _fmt_num(bn + dn)

        data = {"ref_id": ref_id, "parameter_id": parameter_id,
                "identity_code": identity, "icf_code": icf, "needs_code": needs,
                "lens_basis": lens_basis,
                "lens_basis_text": lens_basis_text, "lens_basis_reason": lens_basis_reason,
                "lens_connection_ref": lens_connection_ref,
                "claim_type": "numerical",
                "claimed_value": claimed_value, "claimed_unit": base_unit,
                "figure_role": "derived",
                "comparator": comparator, "extraction_method": "auto-mined",
                "root_type": "derived_calculation", "root_ref_id": base_row["ref_id"]}
        # EACH EDGE CARRIES ITS OWN TARGET'S QUOTE, not this row's (a derived row has none: OD-40).
        # Every edge quote is checked as a byte-substring of a persisted retrieval artefact. The base and
        # delta rows' own claim_text values already passed that check when those rows were written, so using
        # them is an APPLICATION of the rule rather than a carve-out from it -- and it is also the truer
        # record: the warrant for "this figure derives from that one" is what that one says. (Corrected
        # 2026-09-13: passing the analyst's computation statement as both edge quotes made this verb
        # structurally unable to succeed, which is worse than a missing verb because it looks implemented;
        # T-063 then removed that statement, the locator and the comparator it also lacked.)
        relations = [
            {"relation": "derived_from", "to_extraction": base, "stated": "named",
             "quote": base_row["claim_text"], "input_role": "base"},
            {"relation": "derived_from", "to_extraction": delta, "stated": "named",
             "quote": delta_row["claim_text"], "input_role": "delta"},
        ]
    return insert_extraction(data, session=session, dry_run=dry_run,
                             relations=relations)


def _next_local_ref_id(conn, slug: str) -> str:
    """The next unused local_ref_id for `slug`, INHERITING that slug's scheme.

    A slug labelled ACG-01..ACG-09 gets ACG-10, not "10". Mixing two schemes in
    one slug breaks citation_mining, which copies this label out of
    source_slug_links and joins it as a string.

    This lives here, on the single writer, because `add-source` needs the same
    answer: its refusal used to tell the operator to run the SELECT by hand and
    pass the result, which is rule 8's anti-pattern -- a field that can only be
    right or wrong, never informative.

    The scheme is INFERRED from the rows rather than declared, because
    source_slug_links has nowhere to declare it. That is a real limit and it is
    why the mixed-scheme case refuses instead of guessing; see GAP-013.
    """
    taken = [r[0] for r in conn.execute(
        "SELECT local_ref_id FROM source_slug_links WHERE slug=?", (slug,))]
    # One pass. The `*` form subsumes a prefix-required `+` form -- a bare "10"
    # matches with an empty group(1) -- so `if m.group(1)` recovers that half
    # without a second pattern that could drift from this one.
    parsed = [m for m in (re.match(r"^([A-Za-z]*[-_]?)(\d+)$", t or "")
                          for t in taken) if m]
    prefixes = {m.group(1) for m in parsed if m.group(1)}
    if len(prefixes) > 1:
        raise Refusal(
            f"slug '{slug}' already mixes local_ref_id label schemes "
            f"({sorted(set(taken))[:6]}); a derived label cannot be trusted to "
            f"match. Pass --local-ref-id with the label you mean (add-source and "
            f"link-source-slug both take it), or reconcile the scheme (GAP-013). "
            f"Nothing was written.")
    nxt = max((int(m.group(2)) for m in parsed), default=0) + 1
    if not prefixes:
        return str(nxt)
    width = max(len(m.group(2)) for m in parsed)
    return f"{prefixes.pop()}{nxt:0{width}d}"


def _check_slug_filable(conn, slug: str) -> str:
    """Refuse a slug nothing should be filed into. Returns its status.

    On the single writer rather than on one caller: `add-source --slug` reaches
    the same INSERT, so a guard on the new verb alone would leave the older path
    able to create exactly the row the new one refuses.
    """
    row = conn.execute("SELECT status, merged_into FROM slugs WHERE slug=?",
                       (slug,)).fetchone()
    if row is None:
        raise Refusal(
            f"slug '{slug}' is not in the slugs registry. The vocabulary is "
            f"the table's own, never a guess.")
    if row[0] == "MERGED":
        raise Refusal(
            f"slug '{slug}' is MERGED into '{row[1]}'. Filing evidence into a "
            f"folded topic hides it from every reader that scopes to the live "
            f"set. File under '{row[1]}' instead.")
    return row[0]


def _check_link_label(conn, slug: str, local_ref_id, ref_id: str) -> str:
    """The label `ref_id` would file under on `slug`: the supplied one, stripped, or
    the derived next one. Refuses a blank supplied label, and a label another ref_id
    already holds on that slug.

    source_slug_links has no UNIQUE(slug, local_ref_id) -- check it with
    `select sql from sqlite_master where name='source_slug_links'` -- so nothing but
    this refusal stops two sources sharing the one label that exists to tell them
    apart inside the slug.
    """
    if local_ref_id is None:
        return _next_local_ref_id(conn, slug)
    label = local_ref_id.strip()
    if not label:
        raise Refusal(
            "--local-ref-id is blank. Omit it to derive the slug's next label, or "
            "give one. Nothing was written.")
    holder = conn.execute(
        "SELECT ref_id FROM source_slug_links WHERE slug=? AND local_ref_id=? "
        "AND ref_id<>?", (slug, label, ref_id)).fetchone()
    if holder:
        raise Refusal(
            f"local_ref_id {label!r} is already held on slug '{slug}' by "
            f"{holder[0]}. A label names one source inside its slug. Choose an "
            f"unused label. Nothing was written.")
    return label


def insert_source_slug_link(ref_id: str, slug: str, local_ref_id: str | None,
                             session: str, dry_run: bool = False,
                             relevance_note: str | None = None, conn=None):
    """Link an evidence source to a slug. THE ONLY INSERT into this table.

    `relevance_note` is the GROUNDS -- which claim of this source bears on this
    slug. D-0174 (ADOPTED) named the defect it exists against: "the adjudication
    is made every time and recorded never." Count it rather than trusting a
    figure here (rule 7a):

        select count(relevance_note), count(*) from source_slug_links;

    `local_ref_id=None` DERIVES the label from the slug's own scheme; a supplied
    label is refused if another ref_id holds it on the slug (_check_link_label).
    Both the guards and the derivation live here, not in a caller, because every
    caller lands the same row.

    `conn`, when given, is a write transaction the caller owns (see _txn).

    Returns (inserted, label). `inserted` is True only when a row was actually
    inserted: the INSERT is OR IGNORE, and a caller that reports success on
    rowcount 0 reports a write it did not perform.
    """
    with _txn(conn, dry_run) as conn:
        _check_slug_filable(conn, slug)
        local_ref_id = _check_link_label(conn, slug, local_ref_id, ref_id)
        cur = conn.execute(
            "INSERT OR IGNORE INTO source_slug_links "
            "(ref_id, slug, local_ref_id, relevance_note, created_at, "
            "created_by_session, updated_at, updated_by_session) "
            "VALUES (?,?,?,?,?,?,?,?)",
            [ref_id, slug, local_ref_id, relevance_note,
             *audit(session).values()]
        )
        return cur.rowcount > 0, local_ref_id


def link_source_slug(ref_id: str, slug: str, rationale: str,
                     session: str, dry_run: bool = False, local_ref_id: str | None = None):
    """Cross-file an ALREADY-ADMITTED source to an ADDITIONAL slug (R9).

    `local_ref_id` is optional and DERIVED when omitted. It exists for the slug whose
    labels already mix schemes, where derivation refuses (GAP-013) and the label could
    otherwise not be said at all; a supplied label another ref_id holds is refused.

    WHY THIS EXISTS. `add-source` refuses a second call for a ref_id with
    R9_REMEDY's instruction -- and until 2026-09-18 no command carried it out,
    so the CLI named an action it could not perform and single-slug filing was
    the only expressible outcome. Derive the shape rather than trusting a
    number here (rule 7a):

        select n, count(*) from (select ref_id, count(distinct slug) n
          from source_slug_links group by ref_id) group by n order by n;

    Owner directive 2026-09-18: "you search by slug, but you have to adjudicate
    by all slugs in a category and stuff for each source" -- the search is
    scoped, the ADMISSION is not.

    A link that exists WITHOUT grounds is backfillable here; one that already
    carries grounds is not overwritten, because that is an amendment and
    amend-source is the shape for those.
    """
    if not (rationale or "").strip():
        raise Refusal(
            "--rationale is required. The link is a JUDGEMENT that this source "
            "speaks to this slug; without the warrant it cannot be told apart "
            "from a mis-file. It is stored in source_slug_links.relevance_note, "
            "the column D-0174 named as recorded never. Name the claim that "
            "bears on this slug.")
    ref_id = dbcore.fold_ref(ref_id)
    with connect(readonly=True) as conn:
        row = conn.execute(
            "SELECT superseded_by_ref_id FROM evidence_sources WHERE ref_id=?",
            (ref_id,)).fetchone()
        if row is None:
            raise Refusal(
                f"{ref_id} is not in evidence_sources. This command cross-files "
                f"an ADMITTED source to a further slug; it does not admit one. "
                f"Use add-source first.")
        if (row[0] or "").strip():
            raise Refusal(
                f"{ref_id} is superseded by {row[0]}. Neither row is a live "
                f"claim, which is the ground add-source's own R9 check uses to "
                f"exclude superseded rows. Cross-file the superseding ref_id.")
        status = _check_slug_filable(conn, slug)
        existing = conn.execute(
            "SELECT local_ref_id, relevance_note FROM source_slug_links "
            "WHERE ref_id=? AND slug=?", (ref_id, slug)).fetchone()
    if existing is not None:
        if (existing[1] or "").strip():
            raise Refusal(
                f"{ref_id} is already linked to '{slug}' AND already carries "
                f"grounds. Refusing to overwrite a recorded judgement.")
        if local_ref_id is not None and local_ref_id.strip() != existing[0]:
            # The backfill below writes grounds only. Accepting a different label here
            # would report a relabel that never happened.
            raise Refusal(
                f"{ref_id} is already linked to '{slug}' under label "
                f"{existing[0]!r}; --local-ref-id {local_ref_id!r} would not be "
                f"written. This verb backfills grounds; it does not relabel. "
                f"Nothing was written.")
        u = _upd(session)
        with connect(dry_run) as conn:
            conn.execute(
                "UPDATE source_slug_links SET relevance_note=?, updated_at=?, "
                "updated_by_session=? WHERE ref_id=? AND slug=?",
                [rationale, u["updated_at"], u["updated_by_session"],
                 ref_id, slug])
        local_ref_id, action = existing[0], "backfilled"
    else:
        wrote, local_ref_id = insert_source_slug_link(
            ref_id, slug, local_ref_id, session, dry_run=dry_run,
            relevance_note=rationale)
        if not wrote:
            raise Refusal(
                f"the INSERT for {ref_id} -> '{slug}' affected no row, so the "
                f"link was NOT written. A concurrent write most likely landed "
                f"it between the check and the insert. Re-run and read the "
                f"refusal.")
        action = "inserted"
    return {"ref_id": ref_id, "slug": slug, "local_ref_id": local_ref_id,
            "slug_status": status, "action": action,
            "relevance_note": rationale, "dry_run": dry_run}


def _refuse_tombstone(conn, ref_id: str, what: str):
    """Refuse to file new work against a SUPERSEDED source (a tombstone).

    supersede-source leaves the superseded row in place, and the determination engine
    gathers nothing from it (assess_cell.gather_sources: `superseded_by_ref_id IS NULL`).
    A writer that still accepted it filed an extraction, an observed term or a population
    grade that the engine then dropped without a word: work filed and lost. The same
    ground link-source-slug already refuses on, applied to the writers whose rows the
    engine would drop: add-extraction (and derive-extraction through it), observe-term,
    add-population-match.

    NOT ROUTED THROUGH HERE, on purpose:
      * log-search --admitted-ref-id, link-admission, resolve-candidate --admitted-ref-id:
        they record which search admitted which id, or what a candidate became -- history
        still true of the tombstone, and test_db_integrity S01 reads those edges.
      * log-mining, log-search --mined-ref-id: citation_mining_completeness does not
        filter superseded rows, so a tombstone may still owe a mining row or a deferral,
        and refusing would make that record unwritable.
      * add-economics-entry, raise-determination-gate: nothing drops them by the
        source's liveness; a row pointing at the tombstone is listed among its dependents
        by supersede-source.
      * amend-source, correct-source, amend-extraction, amend-population-match: they
        correct a row's own record, which stays legitimate after supersession.
    """
    row = conn.execute("SELECT superseded_by_ref_id FROM evidence_sources WHERE ref_id=?",
                       (ref_id,)).fetchone()
    if row is not None and (row[0] or "").strip():
        raise Refusal(
            f"{what}: {ref_id} is superseded by {row[0]}. A superseded source is a "
            f"tombstone: the determination engine gathers nothing from it "
            f"(assess_cell.gather_sources reads superseded_by_ref_id IS NULL), so work "
            f"filed against it is silently dropped. File it against {row[0]}. Nothing "
            f"was written.")


def _source_dependents(conn, ref_id: str) -> list:
    """Every row that points at source `ref_id`, by table and column, with its count.

    DERIVED from `PRAGMA foreign_key_list` over every table in sqlite_master, never a
    list: a table that gains a foreign key into evidence_sources is reported the day it
    exists. A column that points at a source WITHOUT a declared foreign key is not seen
    here; `superseded_by_ref_id` is the one such pointer on evidence_sources itself
    (test_db_integrity A09 stands in for its missing FK), so it is added by name.
    """
    out = []
    for (table,) in conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name"):
        for fk in conn.execute('PRAGMA foreign_key_list("%s")' % table):
            # fk[2] is the parent table, fk[3] the child column, fk[4] the parent column
            # (None when the FK names the parent's primary key implicitly).
            if fk[2] != "evidence_sources" or fk[4] not in (None, "ref_id"):
                continue
            n = conn.execute('SELECT COUNT(*) FROM "%s" WHERE "%s" = ?'
                             % (table, fk[3]), (ref_id,)).fetchone()[0]
            if n:
                out.append({"table": table, "column": fk[3], "rows": n})
    n = conn.execute("SELECT COUNT(*) FROM evidence_sources WHERE superseded_by_ref_id=?",
                     (ref_id,)).fetchone()[0]
    if n:
        out.append({"table": "evidence_sources", "column": "superseded_by_ref_id",
                    "rows": n})
    return out


def supersede_source(ref_id: str, by: str, reason: str, session: str,
                     dry_run: bool = False) -> dict:
    """Mark admitted source `ref_id` as SUPERSEDED BY admitted source `by` (GAP-060).

    The merge path for a source admitted twice: a mirror of an official document, or a
    DOI-less re-entry that test_db_integrity D04 reports as an author+year+title
    collision. Until this verb the only ways to merge were a curated exemption list
    (D04's KNOWN_DUP_SOURCE_KEYS, which leaves the mirror live and counted) or hand SQL.

    NEITHER ROW IS DELETED. `ref_id` keeps its id and every row that points at it, and
    gains `superseded_by_ref_id` plus a dated SUPERSEDED line in `notes`. Its dependents
    are REPORTED, not moved. Some readers skip a superseded source: assess_cell's gather
    (`superseded_by_ref_id IS NULL`), D04, link-source-slug, add-source's DOI duplicate
    check, and (since the review fix of 2026-10-01) add-extraction, observe-term and
    add-population-match, which refuse it rather than file work the engine drops. A figure
    extracted from the superseded row stops being gathered, so re-extract it from `by` if
    `by` does not already carry it.

    KNOWN GAP, NOT FIXED HERE. Views: v_item_provenance and v_source_reach_all skip a
    tombstone (migration 106_views_filter_retired). v_convergence_sources,
    v_determination_provenance, v_evidence_authors and v_source_admission still show one,
    each for a reason in that migration's header. Readers that are not views still list it too. Re-derive the views:
        select name from sqlite_master where type='view' and sql like '%evidence_sources%'
           and sql not like '%superseded_by_ref_id%';

    Refuses: A == B; either missing; A already superseded; B itself superseded (no
    chains); a blank reason; and a LIVE determination resting on A
    (dbcore.determinations_resting_on) -- moving its source would change a written
    answer silently, so retire the specification first.

    Not refused, REPORTED: rows already superseded BY A. They appear in the dependents
    as evidence_sources.superseded_by_ref_id and, after this call, point at a tombstone.
    No verb re-points them; refusing would leave A's duplicate live with no way out.
    """
    a, b = dbcore.fold_ref(ref_id), dbcore.fold_ref(by)
    if not a or not b:
        raise Refusal("supersede-source needs both --ref-id and --by. Nothing was written.")
    reason = dbcore.require_reason(
        reason, f"supersede {a}",
        why="A supersession that cannot say why cannot be contested.")
    if a == b:
        raise Refusal(f"{a} cannot supersede itself. Nothing was written.")
    with connect(dry_run) as conn:
        rows = {r["ref_id"]: r for r in conn.execute(
            "SELECT ref_id, superseded_by_ref_id, notes FROM evidence_sources "
            "WHERE ref_id IN (?, ?)", (a, b))}
        for rid, flag in ((a, "--ref-id"), (b, "--by")):
            if rid not in rows:
                raise Refusal(
                    f"{flag} {rid} is not in evidence_sources. Supersession is between "
                    f"two ADMITTED sources. Nothing was written.")
        if (rows[a]["superseded_by_ref_id"] or "").strip():
            raise Refusal(
                f"{a} is already superseded by {rows[a]['superseded_by_ref_id']}. A "
                f"supersession is not amended by a second call. Nothing was written.")
        if (rows[b]["superseded_by_ref_id"] or "").strip():
            raise Refusal(
                f"{b} is itself superseded by {rows[b]['superseded_by_ref_id']}. No "
                f"chains: supersede {a} by {rows[b]['superseded_by_ref_id']} instead. "
                f"Nothing was written.")
        _refuse_if_resting(
            conn, a, "Superseding it would change the evidence set of a written answer without "
                     "re-deciding it.", "supersede")
        dependents = _source_dependents(conn, a)
        stamp = now()
        notes = dbcore.append_dated_note(rows[a]["notes"], "SUPERSEDED", session,
                                         f"by {b}: {reason}", stamp)
        conn.execute(
            "UPDATE evidence_sources SET superseded_by_ref_id=?, notes=?, updated_at=?, "
            "updated_by_session=? WHERE ref_id=?", (b, notes, stamp, session, a))
    return {"ref_id": a, "superseded_by": b, "reason": reason,
            "dependents_left_in_place": dependents, "dry_run": dry_run}


def get_unmined_for_all_slugs(tier_max: int = 3) -> list[dict]:
    """Return all unmined Tier 1–N sources across all slugs.

    Non-English sources (lang_detected not EN in any letter case, or NULL) sort first
    within each tier, per the citation-mining non-English priority ordering.
    """
    with connect(readonly=True) as conn:
        rows = conn.execute("""
            SELECT ssl.local_ref_id, ssl.slug,
                   es.doi, es.tier, es.pub_title AS title,
                   es.lang_detected AS lang,
                   COALESCE(es.citation_mining_status, '') AS citation_mining_status,
                   cm.deferred_reason,
                   COALESCE(cm.backward, 0) AS backward,
                   COALESCE(cm.forward, 0) AS forward
            FROM source_slug_links ssl
            JOIN evidence_sources es ON ssl.ref_id = es.ref_id
            LEFT JOIN citation_mining cm
                -- POINTER, NOT COPY (owner ruling 2026-08-24). This joined on
                -- local_ref_id, the per-slug LABEL, which is copied into both tables
                -- and had already drifted: source_slug_links held RAP-06/09/10 while
                -- citation_mining held RAP-F61/F69/F70 for the same three sources, so
                -- REF-00561/00969/00970 reported UNMINED after being fully mined. The
                -- reference id was in every row the whole time; join on it.
                ON cm.slug = ssl.slug AND cm.global_ref_id = ssl.ref_id
            WHERE es.tier <= ?
            -- SENTINEL MUST MATCH THE JOIN KEY. PD-0 repointed the join to
            -- global_ref_id and left this testing local_ref_id -- the old key. It
            -- works only while every mining row happens to carry a label, and
            -- log_mining LOOKS UP that label from source_slug_links, writing NULL
            -- when no link exists. A mined source with a NULL label would report
            -- UNMINED: the exact PD-0 false negative, surviving in the WHERE clause
            -- after the JOIN was fixed. Test the key the join actually uses.
            -- Same sweep as get_unmined_sources above: the owner ruling of 2026-09-18
            -- makes citation_mining_status the answer and the direction flags a
            -- different question. Kept in step deliberately -- two verbs answering
            -- "what is unmined" differently is how a backlog goes half-invisible.
            AND COALESCE(es.citation_mining_status, '') <> 'mined'
            ORDER BY es.tier ASC,
                     CASE WHEN UPPER(COALESCE(es.lang_detected, 'EN')) = 'EN' THEN 1 ELSE 0 END,
                     ssl.slug, ssl.local_ref_id
        """, [tier_max]).fetchall()
    return [dict(r) for r in rows]


def add_supersession_check(*, slug: str, local_ref_id: str, ref_id: str,
                           anchor_tier: int, anchor_evidence_type: str,
                           outcome: str,
                           superseding_ref_ids: list, superseding_dois: list,
                           refinement_dimension: str | None,
                           divergence_notes: str | None,
                           search_strategy_record: str,
                           candidates_returned: int, candidates_reviewed: int,
                           check_method: str,
                           notes: str | None,
                           session: str, dry_run: bool = False) -> str:
    """Insert a supersession_check row (DR-2026-05-24, migration 015).

    Returns the generated check_id. Uses a deterministic id based on
    (slug, local_ref_id, created_at) so repeat calls in the same session don't collide.
    """
    import hashlib
    from datetime import datetime, timezone
    created_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    seed = f"{slug}|{local_ref_id}|{created_at}|{session}"
    check_id = "SUPCHK-" + hashlib.sha256(seed.encode()).hexdigest()[:12]
    with connect(dry_run) as conn:
        conn.execute("""
            INSERT INTO supersession_check (
                check_id, slug, local_ref_id, ref_id,
                anchor_tier, anchor_evidence_type,
                outcome, superseding_ref_ids, superseding_dois,
                refinement_dimension, divergence_notes,
                search_strategy_record, candidates_returned, candidates_reviewed,
                created_at, created_by_session, check_method, notes
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, [
            check_id, slug, local_ref_id, ref_id,
            anchor_tier, anchor_evidence_type,
            outcome,
            json.dumps(superseding_ref_ids) if superseding_ref_ids else None,
            json.dumps(superseding_dois) if superseding_dois else None,
            refinement_dimension, divergence_notes,
            search_strategy_record, candidates_returned, candidates_reviewed,
            created_at, session, check_method, notes,
        ])
    return check_id


# ── DR-2026-05-26 helpers (migration 017) ─────────────────────────────────

def add_gap_mining(*, gap_id: str,
                   search_strategy_record: str,
                   candidates_returned: int, candidates_reviewed: int,
                   outcome: str,
                   discoveries_logged: list,
                   candidate_dois: list,
                   check_method: str,
                   notes: str | None,
                   session: str, dry_run: bool = False) -> int:
    """Insert a gap_mining row (DR-2026-05-26, migration 017).

    Returns the autoincrement gap_mining_id. Append-only: multiple attempts per
    gap_id are allowed; the most recent row (MAX(created_at)) is the operative
    outcome.
    """
    from datetime import datetime, timezone
    created_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    # A replayable record names at least one search (the column's own comment gives the
    # shape). `{"strategies": []}` landed on 2026-11-06: an attempt that ran nothing. The
    # JSON cell itself is a shape the 2026-11-06 ruling queues for its own change, so the
    # test lives in the writer rather than in a CHECK that would entrench the cell.
    try:
        _rec = json.loads(search_strategy_record or "")
    except ValueError:
        _rec = None
    if not isinstance(_rec, dict) or not isinstance(_rec.get("strategies"), list) \
            or not _rec["strategies"]:
        raise Refusal(
            "--search-strategy must be a JSON object whose \"strategies\" list names at least "
            "one search ({\"strategies\": [{\"tool\": ..., \"query\": ..., "
            "\"candidates_returned\": N}]}). An attempt that ran no search is not a mining "
            "attempt; a search deliberately not run is outcome 'deferred' with its blocker in "
            "--notes. Nothing was written.")
    with connect(dry_run) as conn:
        cur = conn.execute("""
            INSERT INTO gap_mining (
                gap_id, created_at, created_by_session,
                search_strategy_record, candidates_returned, candidates_reviewed,
                outcome, discoveries_logged, candidate_dois,
                check_method, notes
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, [
            gap_id, created_at, session,
            search_strategy_record, candidates_returned, candidates_reviewed,
            outcome,
            json.dumps(discoveries_logged) if discoveries_logged else None,
            json.dumps(candidate_dois) if candidate_dois else None,
            check_method, notes,
        ])
        return cur.lastrowid


def update_gap_addressability(*, gap_id: str, addressability: str,
                              session: str, dry_run: bool = False):
    """Set gaps.mining_addressability (DR-2026-05-26, migration 017).

    Per-gap classification of resolution path. Defaults from gaps.skill at
    triage time per DR §Addressability classification.
    """
    if addressability not in ("ADDRESSABLE", "NOT-ADDRESSABLE", "TRIAGE-NEEDED"):
        raise Refusal(f"Invalid addressability: {addressability}")
    u = _upd(session)
    with connect(dry_run) as conn:
        conn.execute(
            "UPDATE gaps SET mining_addressability=?, "
            "updated_at=?, updated_by_session=? "
            "WHERE gap_id=?",
            [addressability, u["updated_at"], u["updated_by_session"], gap_id]
        )


def get_unmined_gaps(*, gap_id: str | None = None,
                     priority: str | None = None,
                     include_not_addressable: bool = False,
                     include_recent: bool = False) -> list[dict]:
    """Query mining-eligible gaps (DR-2026-05-26).

    Returns OPEN gaps with mining_addressability=ADDRESSABLE (or all if
    include_not_addressable) that either have no gap_mining row OR whose most
    recent created_at is older than 6 months (per re-eligibility rules in
    DR §5). include_recent overrides the 6-month filter.

    Each result row includes: gap_id, priority, status, skill, section,
    description (truncated), mining_addressability, latest_attempt_at,
    latest_outcome (NULL if never mined).
    """
    from datetime import datetime, timezone, timedelta
    horizon_iso = (datetime.now(timezone.utc) - timedelta(days=183)).strftime("%Y-%m-%dT%H:%M:%SZ")

    where = ["g.status LIKE 'OPEN%'"]
    params: list = []
    if gap_id:
        where.append("g.gap_id = ?")
        params.append(gap_id)
    if priority:
        where.append("g.priority = ?")
        params.append(priority)
    if not include_not_addressable:
        # ADDRESSABLE or NULL (NULL treated as TRIAGE-NEEDED per DR);
        # exclude NOT-ADDRESSABLE explicitly
        where.append("(g.mining_addressability IN ('ADDRESSABLE', 'TRIAGE-NEEDED') "
                     "OR g.mining_addressability IS NULL)")
    where_sql = " AND ".join(where)

    sql = f"""
        SELECT g.gap_id, g.priority, g.status, g.skill, g.section,
               substr(g.description, 1, 180) AS description_snippet,
               g.mining_addressability,
               latest.created_at AS latest_attempt_at,
               latest.outcome    AS latest_outcome
          FROM gaps g
          LEFT JOIN (
              SELECT gm.gap_id, gm.created_at, gm.outcome
                FROM gap_mining gm
                JOIN (
                    SELECT gap_id, MAX(created_at) AS max_at
                      FROM gap_mining
                     GROUP BY gap_id
                ) m ON m.gap_id = gm.gap_id AND m.max_at = gm.created_at
          ) latest ON latest.gap_id = g.gap_id
         WHERE {where_sql}
    """
    rows = []
    with connect(readonly=True) as conn:
        conn.row_factory = sqlite3.Row
        for r in conn.execute(sql, params):
            d = dict(r)
            if not include_recent and d.get("latest_attempt_at"):
                # Skip if attempted within last 6 months UNLESS outcome was
                # partial_evidence_found or deferred (those re-eligible
                # immediately per DR §5).
                if d["latest_attempt_at"] >= horizon_iso and d["latest_outcome"] in (
                    "null_result", "closure_evidence_found", "gap_recategorized"
                ):
                    continue
            rows.append(d)
    # Sort: P1 first, then by gap_id
    priority_order = {"P1": 1, "P2": 2, "P3": 3}
    rows.sort(key=lambda r: (priority_order.get(r["priority"], 9), r["gap_id"]))
    return rows


# ===========================================================================
# ACT 2 (2026-08-25) — the five tables the CLI could not write, plus the stash.
#
# WHY THESE EXIST AT ALL. CLAUDE.md §4 said, in terms: db.py has no subcommand
# for search_candidates, evidence_population_match, economics_entries,
# case_studies or jurisdictional_values (since dropped), so "those need hand-written SQL against
# the scratch, and THAT GAP IS WHERE THE FABRICATION OF 2026-08-19 ENTERED."
# The gap was the cause, not the setting. These writers close it.
#
# WHAT THEY ARE FOR IS THE REFUSALS. A writer that merely INSERTs is worse than
# hand SQL, because it looks safe. Each one below pre-checks its foreign keys,
# derives its vocabulary from the live table (never a list in this file -- rule 5),
# and refuses rather than guesses. Every refusal here has a selftest case proving
# it fires AND a case proving the legitimate shape still passes; a refusal with
# only the first is a tool that stalls the next batch.
# ===========================================================================


def _check_surfaced_in(conn, exec_id, surfaced_in, surfaced_quote, locator, label):
    """Enforce DR-2026-09-26 section 2.2(d)'s refusal on `surfaced_in`/`surfaced_quote`.

    A thin wrapper: `retrieval_log.check_surfaced_in` is the ONE evaluation, shared
    with `provenance_artefact_audit.py`'s re-derivation (rule 5). `conn` is unused
    here -- retrieval_log opens its own read-only connection, on purpose, staying
    independent of the write path (dbcore.py's docstring: "a writer that verifies
    itself verifies nothing").
    """
    retrieval_log = _retrieval_log()
    try:
        return retrieval_log.check_surfaced_in(exec_id, surfaced_in, surfaced_quote, locator)
    except ValueError as e:
        raise Refusal(f"{label}: {e}")


def insert_search_candidate(data: dict, session: str, dry_run: bool = False) -> str:
    """Stage a screened-but-not-admitted candidate (research stage)."""
    _COLS = frozenset({
        "candidate_id", "exec_id", "found_under_slug", "suggested_slug", "disposition",
        "title", "locator", "locator_status", "tier_guess", "harm_finding",
        "why_not_admitted", "notes", "surfaced_in", "surfaced_quote",
    })
    dbcore.validate_cols(data.keys(), _COLS, "insert_search_candidate")
    with dbcore.connect(dry_run) as conn:
        if data.get("exec_id") is not None and not dbcore.exists(
                conn, "search_executions", "exec_id", data["exec_id"]):
            raise Refusal(
                f"exec_id {data['exec_id']!r} is not a live search_executions row. "
                f"A candidate is something a SEARCH surfaced; log the search first "
                f"(db.py log-search), then stage what it found.")
        _check_surfaced_in(conn, data.get("exec_id"), data.get("surfaced_in"),
                           data.get("surfaced_quote"), data.get("locator"),
                           "add-candidate")
        slugless = data.get("exec_id") is not None and conn.execute(
            "SELECT slug IS NULL FROM search_executions WHERE exec_id=?",
            [data["exec_id"]]).fetchone()[0]
        if data.get("found_under_slug") is None:
            if not slugless:
                raise Refusal(
                    "found_under_slug is required unless --exec-id names a search that has no "
                    "slug (one logged with --parameter or --mined-ref-id): a candidate found "
                    "under a slug says which.")
        elif slugless:
            raise Refusal(
                f"found_under_slug {data['found_under_slug']!r} on a candidate of exec "
                f"{data['exec_id']}, a search that searched no slug. A candidate is found under "
                f"the slug its search had; where it belongs is --suggested-slug.")
        elif not dbcore.exists(conn, "slugs", "slug", data["found_under_slug"]):
            raise Refusal(
                f"found_under_slug {data.get('found_under_slug')!r} is not in `slugs`.")
        dbcore.check_vocab(conn, "search_candidates", "disposition",
                           data.get("disposition"), "insert_search_candidate")
        # A candidate staged as not admitted says why (premise check F45; OM-11:8, "explicitly record all issues").
        if data.get("disposition") in ("OUT-OF-SCOPE", "EXHAUSTED") and not (data.get("why_not_admitted") or "").strip():
            raise Refusal(
                f"add-candidate: disposition {data['disposition']} with no --why-not-admitted. A candidate set aside "
                f"records why (OM-11:8: record every issue), so the next search does not take it up again or read the "
                f"gap as empty. Give --why-not-admitted. Nothing was written.")
        # The same destination rule resolve-candidate applies (_check_rehome_destination),
        # here too because staging is the other writer that can create a REHOME row --
        # and is how six live REHOME rows came to carry no destination at all.
        if data.get("disposition") == "REHOME":
            _check_rehome_destination(conn, "add-candidate", data.get("suggested_slug"),
                                      data.get("found_under_slug"))
        elif data.get("suggested_slug"):
            _check_slug_filable(conn, data["suggested_slug"])
        if data.get("locator_status") is not None:
            dbcore.check_vocab(conn, "search_candidates", "locator_status",
                               data["locator_status"], "insert_search_candidate")
        # R15: a staged description is a HYPOTHESIS. ADMITTED without a resolved
        # locator is the shape that lets a guess harden into a fact.
        if data.get("disposition") == "ADMITTED" and data.get("locator_status") != "RESOLVED":
            raise Refusal(
                "disposition=ADMITTED requires locator_status=RESOLVED. R15: a staged "
                "candidate description is a hypothesis, and admitting one whose locator "
                "was never resolved is how a guess becomes a fact.")
        row = dict(data)
        # `row["session"] = session` stood here until migration 085 renamed the
        # column to `created_by_session`. The stamp_for call on the next line
        # already supplied the right name from the live schema, so the literal
        # was both redundant and the only thing that broke.
        row.update(dbcore.stamp_for(conn, "search_candidates", session))
        if row.get("candidate_id") is None:
            nxt = conn.execute("SELECT COALESCE(MAX(candidate_id),0)+1 FROM search_candidates").fetchone()[0]
            row["candidate_id"] = nxt
        cols = ",".join(row)
        conn.execute(f"INSERT INTO search_candidates ({cols}) VALUES ({','.join('?'*len(row))})",
                     list(row.values()))
    return str(row["candidate_id"])


def insert_population_match(data: dict, session: str, dry_run: bool = False):
    """Grade population-of-STUDY against population-SERVED (R13)."""
    _COLS = frozenset({
        "match_id", "ref_id", "target_population", "study_population",
        "sample_size", "match_grade", "mismatch_note", "gap_id",
    })
    dbcore.validate_cols(data.keys(), _COLS, "insert_population_match")
    with dbcore.connect(dry_run) as conn:
        ref = dbcore.fold_ref(data.get("ref_id"))
        if not dbcore.exists(conn, "evidence_sources", "ref_id", ref):
            raise Refusal(
                f"ref_id {data.get('ref_id')!r} is not an admitted source. Grade the "
                f"match AFTER admission -- a match row for a source that does not exist "
                f"is a claim about nothing.")
        _refuse_tombstone(conn, ref, "add-population-match")
        dbcore.check_identity_live(conn, data.get("target_population"), "add-population-match --target-population")
        if not dbcore.exists(conn, "base_taxonomy_identity", "identity_code", data.get("target_population")):
            raise Refusal(
                f"target_population {data.get('target_population')!r} is not in `base_taxonomy_identity`. "
                f"The codes it holds: SELECT identity_code FROM base_taxonomy_identity.")
        dbcore.check_vocab(conn, "evidence_population_match", "match_grade",
                           data.get("match_grade"), "insert_population_match")
        if data.get("match_grade") == "MISMATCH" and not (data.get("mismatch_note") or "").strip():
            raise Refusal(
                "match_grade=MISMATCH requires --mismatch-note. A mismatch that does not "
                "say WHY cannot stop the source drifting into that population's cells later.")

        # DELIBERATELY NOT REFUSED: a second row for the same (ref_id, target_population).
        # DR-2026-08-19 §7 rules that a DISSENTING grade from an adversarial pass lands as
        # a second row distinguished by created_by_session, and that divergent grades read
        # as a contest. A uniqueness refusal here would silently abolish the adversarial
        # mechanic -- the CLI quietly overruling doctrine. If a duplicate is unintended the
        # author sees it in the same session; if it is intended it is the whole point.
        prior = conn.execute(
            "SELECT created_by_session FROM evidence_population_match "
            "WHERE ref_id=? AND target_population=?", (ref, data["target_population"])
        ).fetchall()
        if prior:
            print(f"NOTE: {ref} x {data['target_population']} already graded by "
                  f"{[r[0] for r in prior]}. Writing a second row -- divergent grades read "
                  f"as a contest (DR-2026-08-19 §7), not as an error.", file=sys.stderr)

        row = dict(data)
        row["ref_id"] = ref
        # source_ref is NOT NULL and holds the same value as ref_id -- a live rule-5 dual
        # home this CLI CANNOT remove (committed data migrations INSERT it, so it can never
        # be dropped). What the CLI can do is guarantee the two never disagree: it is
        # written from ref_id, never accepted as a separate argument.
        row["source_ref"] = ref
        row.update(dbcore.stamp_for(conn, "evidence_population_match", session))
        if row.get("match_id") is None:
            # The dissent above is only WRITABLE if the derived id can differ. Until
            # 2026-09-02 this was exactly f"{session}-{ref}-{pop}", so a dissenting grade
            # raised in the SAME session as the grade it dissents from collided on the
            # primary key -- the id derivation quietly abolishing the mechanic the comment
            # above defends. DR-2026-08-19 §7 says "distinguished by created_by_session",
            # which held while adversarial passes were separate sessions; under the
            # agonist/antagonist format they are routinely the same one. Suffix on
            # collision, so the contest can actually be recorded.
            base = f"{session[:24]}-{ref}-{data['target_population']}"
            row["match_id"] = base
            n = 1
            while conn.execute("SELECT 1 FROM evidence_population_match WHERE match_id=?",
                               (row["match_id"],)).fetchone():
                n += 1
                row["match_id"] = f"{base}-{n}"
        cols = ",".join(row)
        conn.execute(f"INSERT INTO evidence_population_match ({cols}) "
                     f"VALUES ({','.join('?'*len(row))})", list(row.values()))
    return row["match_id"]


def insert_economics_entry(data: dict, session: str, dry_run: bool = False):
    """Record a Part-13 economics finding."""
    _COLS = frozenset({
        "entry_id", "pillar", "entry_type", "ref_id", "source", "finding", "status",
        "value_numeric", "value_unit", "currency", "year", "journal", "jurisdiction",
        "evidence_tier", "study_design", "sample", "source_section", "notes",
    })
    dbcore.validate_cols(data.keys(), _COLS, "insert_economics_entry")
    # The column's DDL comment invites 'MULTI'; the declared code for work spanning
    # jurisdictions is INT, and the blocking audit fails on MULTI either way.
    dbcore.check_jurisdiction(data.get("jurisdiction"),
                              "add-economics-entry --jurisdiction")
    with dbcore.connect(dry_run) as conn:
        dbcore.check_vocab(conn, "economics_entries", "pillar",
                           data.get("pillar"), "insert_economics_entry")
        dbcore.check_vocab(conn, "economics_entries", "entry_type",
                           data.get("entry_type"), "insert_economics_entry")
        ref = dbcore.fold_ref(data.get("ref_id"))
        if ref and not dbcore.exists(conn, "evidence_sources", "ref_id", ref):
            raise Refusal(f"ref_id {data.get('ref_id')!r} is not an admitted source.")
        # THE DUAL-HOME REFUSAL, and a note on WHICH LAYER ENFORCES IT. The CLI does
        # not expose --year/--journal/--study-design/--sample at all, so through
        # `db.py` the restatement is structurally impossible rather than refused --
        # which is stronger. This guard therefore fires only on the PYTHON API path
        # (importers, capture tooling, future writers). Verified 2026-08-25 by calling
        # insert_economics_entry directly; through argparse it is unreachable, and that
        # is the point, not an oversight. Do not "fix" it by adding the flags.
        #
        # `source` is TEXT NOT NULL and sits beside a nullable
        # `ref_id` -- drift by construction once populated. The table is EMPTY today, so
        # the pointer discipline can be enforced before the first row rather than
        # migrated afterwards: when a ref_id is given, the bibliographic facts are
        # reached through it and must not be restated on this row.
        if ref:
            restated = [k for k in ("year", "journal", "study_design", "sample")
                        if data.get(k) is not None]
            if restated:
                raise Refusal(
                    f"--ref-id was given, so {restated} are reachable through it and must "
                    f"not be copied onto this row (CLAUDE.md rule 5: point, do not copy). "
                    f"Omit them; a reader follows ref_id to evidence_sources.")
            row_source = data.get("source") or ref
        else:
            if not (data.get("source") or "").strip():
                raise Refusal(
                    "an entry with no --ref-id must name its --source. `source` is "
                    "NOT NULL and is the only identity a ref-less entry has.")
            row_source = data["source"]
        row = dict(data)
        row["source"] = row_source
        if ref:
            row["ref_id"] = ref
        row.update(dbcore.stamp_for(conn, "economics_entries", session))
        cols = ",".join(row)
        conn.execute(f"INSERT INTO economics_entries ({cols}) "
                     f"VALUES ({','.join('?'*len(row))})", list(row.values()))
    return data.get("entry_id")


def insert_case_study(data: dict, session: str, dry_run: bool = False):
    """Record a Part-12 case study."""
    _COLS = frozenset({
        "case_study_id", "slug", "title", "building_type", "location", "year",
        "harm_finding", "status", "setting", "population_description", "sources",
        "tier", "notes", "part_section",
    })
    dbcore.validate_cols(data.keys(), _COLS, "insert_case_study")
    with dbcore.connect(dry_run) as conn:
        if not dbcore.exists(conn, "slugs", "slug", data.get("slug")):
            raise Refusal(f"slug {data.get('slug')!r} is not in `slugs`.")
        if dbcore.exists(conn, "case_studies", "case_study_id", data.get("case_study_id")):
            raise Refusal(f"case_study_id {data.get('case_study_id')!r} already exists.")
        # `sources` is prose where a junction to evidence_sources.ref_id is the ruling's
        # exact target ("for rendering a citation, we point towards the evidence table").
        # The table is empty, so refuse the copy shape now rather than migrate later:
        # a REF-NNNNN inside the prose field means a pointer was flattened into text.
        if dbcore.REF_ID_SHAPE.search(data.get("sources") or ""):
            raise Refusal(
                "--sources contains a REF-NNNNN. A reference id in a prose field is a "
                "flattened pointer (CLAUDE.md rule 5). A source that has a ref_id is an "
                "evidence_sources row; keep --sources for material that has no ref_id.")
        row = dict(data)
        row.update(dbcore.stamp_for(conn, "case_studies", session))
        cols = ",".join(row)
        conn.execute(f"INSERT INTO case_studies ({cols}) VALUES ({','.join('?'*len(row))})",
                     list(row.values()))
    return data.get("case_study_id")


def _lead_name_key(name) -> str:
    """A standard name with case, spacing and punctuation folded away.

    UNICODE-AWARE ON PURPOSE, as test_db_integrity D04's `_norm_title` is: `\\W` under
    re.UNICODE keeps every letter and digit of every script. The ASCII fold first
    proposed for this (`[^a-z0-9]`) erases Korean and Japanese names to the empty
    string, so every non-Latin standard in a jurisdiction would collide with every
    other -- enforcing dedup on the English corpus and blocking the multilingual one.
    """
    return re.sub(r"\W", "", (name or "").casefold(), flags=re.UNICODE)


def insert_code_lead(data: dict, session: str, dry_run: bool = False,
                     distinct_from=None, reason: str = None) -> int:
    """Write a code/standard lead into the research-stage lead store.

    Deliberately NOT a DOI-bearing writer. research_code_leads has no doi column
    (migration 066): a standard is retrieved by clause reference, and letting the two
    identifier shapes share a row format is what put 24 rows in source_locators
    carrying both a standard_number and a DOI.

    A NEAR-DUPLICATE IS REFUSED TOO (I8). The UNIQUE key is exact, so 'DIN 18040-1'
    and 'din 18040 1' could stand as two leads for one document. A name that folds to
    a held name's key (_lead_name_key) in the same jurisdiction is refused, naming the
    held lead, unless `distinct_from` names every such lead and `reason` says why they
    are different documents; the reason is appended to the new row's notes. The cost
    is named: two genuinely different standards whose names differ only in punctuation
    ('ISO 2154-2' beside 'ISO 21542') fold together, and need --distinct-from.
    """
    _COLS = frozenset({
        "jurisdiction", "standard_name", "clause", "status", "recovered_from", "notes",
    })
    dbcore.validate_cols(data.keys(), _COLS, "insert_code_lead")
    jur = (data.get("jurisdiction") or "").strip()
    std = (data.get("standard_name") or "").strip()
    # Both are NOT NULL in the schema; refusing here means the caller gets a sentence
    # instead of an IntegrityError, and refusing on blank means a whitespace string
    # cannot slip past a NOT NULL that only tests for NULL.
    if not jur:
        raise Refusal("--jurisdiction is required and may not be blank: a lead that "
                         "cannot say which jurisdiction it belongs to is not retrievable, "
                         "which is the only purpose this row has.")
    if not std:
        raise Refusal("--standard-name is required and may not be blank.")
    # The declared vocabulary (I7). This is also what makes the duplicate checks below
    # sound: they compare jurisdiction EXACTLY, so 'es' beside 'ES' would split one
    # jurisdiction's leads in two -- and check_jurisdiction refuses the variant.
    dbcore.check_jurisdiction(jur, "add-code-lead --jurisdiction")
    named = set(distinct_from or ())
    reason = (reason or "").strip()
    if reason and not named:
        raise Refusal("--reason is only read beside --distinct-from; it would be dropped. "
                      "Put a lead's own context in --notes. Nothing was written.")
    if named and not reason:
        raise Refusal("--distinct-from needs --reason: two names that differ only in case "
                      "or punctuation are the same document unless someone says why not. "
                      "Nothing was written.")
    notes = data.get("notes")
    with dbcore.connect(dry_run) as conn:
        dbcore.check_vocab(conn, "research_code_leads", "status", data.get("status"),
                           "insert_code_lead")
        # THE DEDUP REFUSAL. 109 archived rows were 83 leads because the same standard was
        # restated once per item. The UNIQUE constraint makes that impossible; this turns
        # it into a sentence naming the row that already holds it -- and, since
        # 2026-10-01, a remedy a verb performs (GAP-005: it used to say "Update that row
        # instead" when no verb could).
        hit = conn.execute(
            "SELECT lead_id FROM research_code_leads WHERE jurisdiction=? AND standard_name=?",
            (jur, std)).fetchone()
        if hit:
            raise Refusal(
                f"{jur} / {std!r} is already held as lead_id {hit[0]}. A code lead is keyed "
                f"on (jurisdiction, standard_name) — restating it is the duplication the "
                f"item-keyed shape produced. Update that row instead: "
                f"`db.py update-code-lead --lead-id {hit[0]} --append-note <what changed>`.")
        # An empty key (a name of symbols only) names nothing to compare; skipping it
        # keeps two such names from colliding on '' -- the ASCII fold's failure, in
        # miniature.
        key = _lead_name_key(std)
        near = [(lid, name) for lid, name in conn.execute(
                    "SELECT lead_id, standard_name FROM research_code_leads "
                    "WHERE jurisdiction=? ORDER BY lead_id", (jur,))
                if key and _lead_name_key(name) == key]
        stray = sorted(named - {lid for lid, _ in near})
        if stray:
            raise Refusal(
                f"--distinct-from {stray}: not a {jur} lead whose name folds to the same key "
                f"as {std!r}, so there is nothing to be distinct from. Nothing was written.")
        unnamed = [(lid, name) for lid, name in near if lid not in named]
        if unnamed:
            held = "; ".join(f"lead_id {lid} {name!r}" for lid, name in unnamed)
            raise Refusal(
                f"{jur} / {std!r} differs from a held lead only in case, spacing or "
                f"punctuation: {held}. That is the same document restated. Update that "
                f"row instead: `db.py update-code-lead --lead-id {unnamed[0][0]} "
                f"--append-note <what changed>`. If they are genuinely two documents, "
                f"re-run with --distinct-from <lead_id> for each and --reason <why>. "
                f"Nothing was written.")
        now = dbcore.now()
        if near:
            notes = dbcore.append_dated_note(
                notes, "DISTINCT-FROM", session,
                "; ".join(f"lead_id {lid} {name!r}" for lid, name in near)
                + f": {reason}", now)
        cur = conn.execute(
            "INSERT INTO research_code_leads (jurisdiction, standard_name, clause, status, "
            "recovered_from, notes, created_at, created_by_session) "
            "VALUES (?,?,?,?,?,?,?,?)",
            (jur, std, data.get("clause"), data.get("status") or "REFERENCE-ONLY",
             data.get("recovered_from"), notes, now, session))
        return cur.lastrowid


def update_code_lead(lead_id: int, append_note: str, session: str, status: str = None,
                     clause: str = None, dry_run: bool = False) -> dict:
    """Move a code lead's status or clause, APPENDING a dated note. GAP-005, I8.

    R15 could not be discharged against a lead: batch 10 retrieved the law behind lead 85,
    proved part of its note false, and nothing could move the status off REFERENCE-ONLY
    or put the correction where a reader of the lead would see it. This is that path.

    APPEND, NEVER REWRITE. The note is a hypothesis about a document someone had not yet
    read (R15); the correction goes after it in a dated ' || UPDATED ...' segment that
    also carries any replaced status or clause, so the next reader sees what was believed
    and what was established -- amend-search's shape, applied to the lead store.

    NO TRANSITION ORDER. The status vocabulary is the column's own CHECK. A forward-only
    order (REFERENCE-ONLY -> RETRIEVED -> SUPERSEDED) would be an ordering list kept
    beside that CHECK, which rule 8 forbids, and it would make a wrongly-set RETRIEVED
    uncorrectable -- the defect this verb exists to end. Every move is ledgered instead.

    A note alone is allowed (a lead re-described without a status change is still R15);
    an identical note already on the row is a no-op. A --status or --clause equal to the
    held value is refused: it asks to move something that is already there.
    """
    note = (append_note or "").strip()
    if not note:
        raise Refusal(
            f"lead {lead_id}: --append-note is required and may not be blank. R15: a lead "
            f"is updated because the source was read, and the note says what it said. "
            f"Nothing was written.")
    if clause is not None and not clause.strip():
        raise Refusal(
            f"lead {lead_id}: --clause may not be blank. Give the locator the retrieved "
            f"document carries; this verb does not clear one. Nothing was written.")
    with dbcore.connect(dry_run) as conn:
        row = conn.execute(
            "SELECT lead_id, jurisdiction, standard_name, clause, status, notes "
            "FROM research_code_leads WHERE lead_id=?", (lead_id,)).fetchone()
        if row is None:
            raise Refusal(f"lead {lead_id}: no such code lead. Nothing was written.")
        moves, sets = [], {}
        if status is not None:
            dbcore.check_vocab(conn, "research_code_leads", "status", status,
                               f"update-code-lead --lead-id {lead_id}")
            if status == row["status"]:
                raise Refusal(
                    f"lead {lead_id}: status is already {status!r}. Omit --status to "
                    f"append a note alone. Nothing was written.")
            moves.append(f"status {row['status']!r} -> {status!r}")
            sets["status"] = status
        if clause is not None:
            clause = clause.strip()
            if clause == (row["clause"] or ""):
                raise Refusal(
                    f"lead {lead_id}: clause is already {clause!r}. Omit --clause to "
                    f"append a note alone. Nothing was written.")
            moves.append(f"clause {row['clause']!r} -> {clause!r}")
            sets["clause"] = clause
        # EQUALITY, NOT CONTAINMENT. `note in notes` read a note that is merely a
        # SUBSTRING of the held text as already present, so appending "clause 4.2" to a
        # lead whose note read "... clause 4.2, not 4.3" wrote nothing. The held texts are
        # the original note and the detail of each UPDATED segment append_dated_note wrote.
        segments = (row["notes"] or "").split(" || ")
        held = {segments[0].strip()} | {
            m.group(1).strip() for seg in segments[1:]
            for m in [re.match(r"UPDATED \d{4}-\d{2}-\d{2} by \S+: (.*)$", seg.strip(),
                               re.S)] if m}
        if not moves and note in held:
            return {"lead_id": lead_id, "changed": False,
                    "reason": "this note is already on the row", "dry_run": dry_run}
        stamp = dbcore.upd(session)
        detail = ("; ".join(moves) + ". " if moves else "") + note
        sets["notes"] = dbcore.append_dated_note(row["notes"], "UPDATED", session, detail,
                                                 stamp["updated_at"])
        sets.update(stamp)
        conn.execute(
            "UPDATE research_code_leads SET %s WHERE lead_id=?"
            % ", ".join(f"{c}=?" for c in sets), [*sets.values(), lead_id])
    return {"lead_id": lead_id, "changed": True, "jurisdiction": row["jurisdiction"],
            "standard_name": row["standard_name"], "moves": moves,
            "status": sets.get("status", row["status"]),
            "clause": sets.get("clause", row["clause"]), "appended": detail,
            "dry_run": dry_run}


def insert_locator(data: dict, session: str, dry_run: bool = False) -> str:
    """Write a lead into the clue store."""
    _COLS = frozenset({
        "ref_id", "doi", "pmid", "pmcid", "isbn", "issn", "url", "standard_number",
        "title", "authors", "pub_year", "tier_claimed", "recovered_from", "status",
        "used_in_bpcs", "notes",
    })
    dbcore.validate_cols(data.keys(), _COLS, "insert_locator")
    # OMITTED, THE ID IS COMPUTED (dbcore.next_ref_id); GIVEN, IT MUST EQUAL IT. A flag whose
    # only right answer is the computed value is a field that can only be right or wrong
    # (CLAUDE.md rule 8), so it is optional, as `add-connection --con-id` is.
    ref = dbcore.fold_ref(data["ref_id"]) if data.get("ref_id") else None
    if ref is not None and not dbcore.REF_ID_SHAPE.fullmatch(ref):
        raise Refusal(
            f"--ref-id {data.get('ref_id')!r} is not a global reference id. Expected "
            f"REF-NNNNN (or REF-VERIFIED-NNN / Co1-NN). Omit --ref-id to have it computed.")
    with dbcore.connect(dry_run) as conn:
        if ref and dbcore.exists(conn, "source_locators", "ref_id", ref):
            raise Refusal(f"{ref} already exists in source_locators. Use update-locator.")
        # NEVER COMPUTED BY HAND (CLAUDE.md section 4). A typed id above the high-water
        # mark moves the mark: REF-99999 landed on 2026-11-06 and the next id became
        # REF-100000, which the shape regex then refuses -- the allocator jammed by one row.
        _nxt = dbcore.next_ref_id(conn)
        ref = ref or _nxt
        if ref != _nxt:
            raise Refusal(f"--ref-id {ref} is not the next reference id, which is {_nxt} "
                          f"(db.py next-id ref); omit --ref-id to have it computed. "
                          f"Nothing was written.")
        dbcore.check_vocab(conn, "source_locators", "status", data.get("status"),
                           "insert_locator")
        doi = dbcore.norm_doi(data.get("doi"))
        if doi:
            # THE DUPLICATE-IDENTITY REFUSAL. Same DOI under a DIFFERENT ref_id is two
            # identities for one source -- the defect R9a/R9b detect after the fact.
            # Case-folded, because 10.1044/2019_AJA-19-0010 and ..._aja-19-0010 are the
            # same DOI and were once stored as two.
            for table in ("source_locators", "evidence_sources"):
                hit = conn.execute(
                    'SELECT ref_id FROM "%s" WHERE LOWER(TRIM(doi))=? AND ref_id<>?' % table,
                    (doi, ref)).fetchone()
                if hit:
                    raise Refusal(
                        f"DOI {data['doi']!r} is already held as {hit[0]} in {table}. "
                        f"{R9_REMEDY}; never mint a second identity "
                        f"for one source. Nothing was written.")
            data = dict(data, doi=doi)
        row = dict(data)
        row["ref_id"] = ref
        # Schema-aware: source_locators carries NO audit columns. Assuming the
        # convention was universal is what refused all 8 rehearsal writes.
        row.update(dbcore.stamp_for(conn, "source_locators", session))
        cols = ",".join(row)
        conn.execute(f"INSERT INTO source_locators ({cols}) VALUES ({','.join('?'*len(row))})",
                     list(row.values()))
    return ref


# --- translations (T-049) ---------------------------------------------------------------------
# A translation POINTS at the cell it translates (translations.source_*) and never replaces or copies it; the
# original is untouched by construction. The default stage a request falls due at is a RULE held once in
# governance/pipeline-contract.yaml, read through `_translation_contract` and computed when listed, never stored
# and never written in this block. The pointer is resolved by `dbcore.read_cell` and nothing else.


def _translation_contract(contract_path=None):
    """The pipeline contract through its schema model: the one reader of the translation rule and of the stage ids.
    `contract_path` exists so a test can load a changed copy; the CLI does not expose it."""
    from schemas.pipeline_contract import PipelineContract
    return PipelineContract.load(contract_path or dbcore.REPO_ROOT / "governance" / "pipeline-contract.yaml")


def _translation_stage(contract, stage, flag):
    ids = [st.id for st in contract.stages]
    if stage not in ids:
        raise Refusal(f"{flag} {stage!r} is not a stage id of governance/pipeline-contract.yaml "
                      f"({', '.join(ids)}). Nothing was written.")
    return stage


def _cell_language(conn, table, key):
    """The language the pointed row records: its own `lang_detected`, else its own `language` (whichever the table
    has and is not NULL), else, when it has a `ref_id`, that source's `evidence_sources.lang_detected`. None when the
    row leads to none. Compared upper-cased by the caller: stored values are mixed-case."""
    cols = {c[1] for c in conn.execute('PRAGMA table_info("%s")' % table)}
    pk = dbcore.single_key(conn, table)
    for col in ("lang_detected", "language"):
        if col in cols:
            r = conn.execute('SELECT "%s" FROM "%s" WHERE "%s" = ?' % (col, table, pk), (key,)).fetchone()
            if r and r[0]:
                return r[0]
    if "ref_id" in cols:
        r = conn.execute('SELECT e.lang_detected FROM evidence_sources e JOIN "%s" t ON t.ref_id = e.ref_id '
                         'WHERE t."%s" = ?' % (table, pk), (key,)).fetchone()
        if r and r[0]:
            return r[0]
    return None


def translation_sha256(text):
    """The hash of a cell's text, as `translations.source_sha256` holds it. One home: the verbs and the audit."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def translation_claimed_value(conn, source_table, source_column, source_row_key):
    """The verified `claimed_value` of the figure whose `claim_text` a translation translates, else None. It is the
    numeral of a number the source may write in words, so the translation may state it."""
    if (source_table, source_column) != ("source_value_extractions", "claim_text"):
        return None
    r = conn.execute("SELECT claimed_value FROM source_value_extractions WHERE extraction_id = ?",
                     (source_row_key,)).fetchone()
    return r[0] if r else None


def translation_number_gaps(original, translation, claimed_value=None):
    """(dropped, added): the numbers `original` states that `translation` does not, and the numbers `translation`
    states that neither `original` nor `claimed_value` does. The fidelity rule of `record-translation`.

    The reader is `retrieval_log.number_tokens` (T-008). Both texts first pass through `_cjk_to_arabic` (so 十二分の一
    states 12 and 1 and a correct `1:12` is not an added figure) and are read on the quote side, where the operands of
    a symbol ratio and the pieces of a space-grouped number count as stated. The sets of readings are compared, not
    ratio tokens and not counts: a number is matched when one of its readings is a reading of some number of the other
    (an ambiguous `1.200` matches 1.2 or 1200), and a number stated twice need not be stated twice. `claimed_value`
    is read on the claim side (no CJK step, no operands).
    """
    rl = _retrieval_log()

    def stated(text, **kw):
        return [set(readings) for kind, readings, _ in rl.number_tokens(text, **kw) if kind == "num"]

    def shown(sets):
        return sorted({"/".join(sorted(str(x) for x in s)) for s in sets})

    orig = stated(_cjk_to_arabic(original or ""), quote_side=True)
    trans = stated(_cjk_to_arabic(translation or ""), quote_side=True)
    extra = stated(str(claimed_value)) if claimed_value is not None else []
    return (shown(o for o in orig if not any(o & t for t in trans)),
            shown(t for t in trans if not any(t & o for o in orig + extra)))


def _current_translation(conn, table, column, key, language, excluding=None):
    """The id and status of the current (translated or reviewed, not retired) translation of this cell into this
    language other than `excluding`, else None."""
    return conn.execute(
        "SELECT translation_id, status FROM v_translations_current WHERE source_table=? AND source_column=? "
        "AND source_row_key=? AND target_language=? AND translation_id IS NOT ?",
        (table, column, key, language, excluding)).fetchone()


def _refuse_second_translation(conn, table, column, key, language, excluding, context):
    held = _current_translation(conn, table, column, key, language, excluding)
    if held:
        raise Refusal(f"{context}: this cell is already translated into {language} as translation "
                      f"{held['translation_id']} ({held['status']}). A corrected translation is a new row that "
                      f"retires the old one: record-translation --supersedes {held['translation_id']}. "
                      f"Nothing was written.")


def _require_translation_session(session, context):
    if not (session or "").strip():
        raise Refusal(f"{context}: --session is required and may not be blank. Nothing was written.")


def _open_translation_request(conn, table, column, row_key, language, stage, due_stage, contract, session, context,
                              replacing=None):
    """Validate a pointer against the live schema and open the request, or find the one already open for the same
    pointer, hash and language. Returns (translation_id, created)."""
    text, key, why = dbcore.read_cell(conn, table, column, row_key)
    if why:
        raise Refusal(f"{context}: the pointer does not resolve: {why}. Nothing was written.")
    _refuse_retired_cell(conn, table, key, context)
    lang = _check_language(conn, language, "translation", "--target-language")
    src = _cell_language(conn, table, key)
    if src and src.strip().upper() == lang.upper():
        raise Refusal(f"{context}: the pointed row is recorded in {src.strip().upper()}, the target language. "
                      f"There is nothing to translate. Nothing was written.")
    _translation_stage(contract, stage, "--stage")
    if due_stage is not None:
        _translation_stage(contract, due_stage, "--due-stage")
    _refuse_second_translation(conn, table, column, key, lang, replacing, context)
    sha = translation_sha256(text)
    open_one = conn.execute(
        "SELECT translation_id FROM translations WHERE source_table=? AND source_column=? AND source_row_key=? "
        "AND source_sha256=? AND target_language=? AND status='requested' AND superseded_by_translation_id IS NULL",
        (table, column, key, sha, lang)).fetchone()
    if open_one:
        return open_one[0], False
    row = {"source_table": table, "source_column": column, "source_row_key": key, "source_sha256": sha,
           "target_language": lang, "status": "requested", "requested_at_stage": stage, "due_stage": due_stage}
    row.update(dbcore.stamp_for(conn, "translations", session))
    cur = conn.execute(f"INSERT INTO translations ({','.join(row)}) VALUES ({','.join('?' * len(row))})",
                       list(row.values()))
    return cur.lastrowid, True


def request_translation(source_table, source_column, source_row_key, target_language, stage, due_stage=None, *,
                        session, dry_run=False, contract_path=None):
    """Ask for a translation of one cell. The cell is read here and only its hash is stored: no argument carries
    the original. Refused: a pointer that does not resolve (no such table or column, a table with no single-column
    primary key, no such row, a cell that is not text or is empty), a target language lang_jur_map does not hold or
    that is the pointed row's own language, a stage that is not a stage id of the contract, and a cell that already
    has a current translation into that language (the refusal names `--supersedes`)."""
    _require_translation_session(session, "request-translation")
    contract = _translation_contract(contract_path)
    with connect(dry_run) as conn:
        tid, created = _open_translation_request(conn, source_table, source_column, source_row_key, target_language,
                                                 stage, due_stage, contract, session, "request-translation")
    return {"translation_id": tid, "created": created, "status": "requested", "dry_run": dry_run}


def record_translation(text, translator_kind, translator_name, *, translation_id=None, source_table=None,
                       source_column=None, source_row_key=None, target_language=None, stage=None, due_stage=None,
                       supersedes=None, session, dry_run=False, contract_path=None):
    """Answer a request by id, or open and answer one in one call by pointer (exactly one of the two forms).

    Refused: both forms or neither; a translation that adds, drops or changes a number of the original
    (`translation_number_gaps`); a cell whose hash no longer matches the request's (request it again); a request
    that is not `requested`. `--supersedes M` retires translation M in place, in the same transaction; it is refused
    unless M is translated or reviewed, not already retired, and translates the same pointer into the same language.
    The original is never touched."""
    ctx = "record-translation"
    _require_translation_session(session, ctx)
    pointer = (source_table, source_column, source_row_key, target_language, stage)
    if translation_id is not None and any(p is not None for p in pointer + (due_stage,)):
        raise Refusal(f"{ctx}: pass --translation-id OR the pointer (--source-table, --source-column, "
                      f"--source-row-id, --target-language, --stage), never both. Nothing was written.")
    if translation_id is None and not all((p or "").strip() for p in pointer):
        raise Refusal(f"{ctx}: pass --translation-id, or the whole pointer: --source-table, --source-column, "
                      f"--source-row-id, --target-language and --stage. Nothing was written.")
    text, name = (text or "").strip(), (translator_name or "").strip()
    if not text:
        raise Refusal(f"{ctx}: --text is blank. Nothing was written.")
    if not name:
        raise Refusal(f"{ctx}: --translator-name is required: the model id, the tool and version, or the person. "
                      f"Nothing was written.")
    contract = _translation_contract(contract_path)
    with connect(dry_run) as conn:
        dbcore.check_declared(conn, "translations", "translator_kind", translator_kind, ctx)
        old = None
        if supersedes is not None:
            old = conn.execute("SELECT * FROM translations WHERE translation_id=?", (supersedes,)).fetchone()
            if not old or old["status"] not in ("translated", "reviewed") or old["superseded_by_translation_id"]:
                raise Refusal(f"{ctx}: --supersedes {supersedes} is not a current translation (translated or "
                              f"reviewed, and not already retired). Nothing was written.")
        if translation_id is None:
            tid, _ = _open_translation_request(conn, source_table, source_column, source_row_key, target_language,
                                               stage, due_stage, contract, session, ctx, replacing=supersedes)
        else:
            tid = translation_id
        req = conn.execute("SELECT * FROM translations WHERE translation_id=?", (tid,)).fetchone()
        if not req:
            raise Refusal(f"{ctx}: no translation request {tid}. Nothing was written.")
        if req["status"] != "requested":
            raise Refusal(f"{ctx}: translation {tid} is {req['status']}, not requested. A corrected translation "
                          f"is a new row: record it against the pointer with --supersedes {tid}. "
                          f"Nothing was written.")
        where = (req["source_table"], req["source_column"], req["source_row_key"], req["target_language"])
        _refuse_retired_cell(conn, where[0], where[2], ctx)
        if old and (old["source_table"], old["source_column"], old["source_row_key"],
                    old["target_language"]) != where:
            raise Refusal(f"{ctx}: --supersedes {supersedes} translates a different cell or language. "
                          f"Nothing was written.")
        _refuse_second_translation(conn, *where, supersedes, ctx)
        original, _, why = dbcore.read_cell(conn, *where[:3])
        if why:
            raise Refusal(f"{ctx}: the pointer no longer resolves: {why}. Nothing was written.")
        if translation_sha256(original) != req["source_sha256"]:
            raise Refusal(f"{ctx}: the original cell has changed since request {tid} was made (its hash no longer "
                          f"matches). Request the translation again. Nothing was written.")
        dropped, added = translation_number_gaps(original, text, translation_claimed_value(conn, *where[:3]))
        if dropped or added:
            raise Refusal(f"{ctx}: the translation does not state the original's numbers. Dropped: "
                          f"{dropped or 'none'}; added: {added or 'none'}. Every number the original states as a "
                          f"numeral is stated in the translation, and every number the translation states is the "
                          f"original's (or the figure's verified claimed_value). Nothing was written.")
        stamp = dbcore.upd(session)
        conn.execute("UPDATE translations SET translated_text=?, status='translated', translator_kind=?, "
                     "translator_name=?, updated_at=?, updated_by_session=? WHERE translation_id=?",
                     (text, translator_kind, name, stamp["updated_at"], stamp["updated_by_session"], tid))
        if old:
            conn.execute("UPDATE translations SET superseded_by_translation_id=?, updated_at=?, "
                         "updated_by_session=? WHERE translation_id=?",
                         (tid, stamp["updated_at"], stamp["updated_by_session"], supersedes))
    return {"translation_id": tid, "status": "translated", "supersedes": supersedes, "dry_run": dry_run}


def review_translation(translation_id, verdict, reviewer_kind, reviewer_name, reason=None, *, session,
                       dry_run=False):
    """Review a translation: `reviewed` (a reader may be shown it) or `rejected` (`--reason` required, written to
    `review_reason`). OD-30: a translation shown to a reader is reviewed by an Opus-class instance other than its
    translator; the database records the reviewer's name and cannot verify its class, and render shows only
    `reviewed` rows. Refused: a verdict other than the two statuses a review sets, a blank reviewer, the translator
    as reviewer (compared case-insensitively), a row that is not `translated` or is retired, and a `reviewed`
    verdict on a cell whose hash no longer matches (reject it and request again)."""
    ctx = "review-translation"
    _require_translation_session(session, ctx)
    if verdict not in ("reviewed", "rejected"):
        raise Refusal(f"{ctx}: --verdict is reviewed or rejected, not {verdict!r}. Nothing was written.")
    name, reason = (reviewer_name or "").strip(), (reason or "").strip() or None
    if not name:
        raise Refusal(f"{ctx}: --reviewer-name is required: the model id, the tool or the person who reviewed it. "
                      f"Nothing was written.")
    if verdict == "rejected" and not reason:
        raise Refusal(f"{ctx}: --reason is required to reject a translation. Nothing was written.")
    with connect(dry_run) as conn:
        dbcore.check_declared(conn, "translations", "reviewed_by_kind", reviewer_kind, ctx)
        row = conn.execute("SELECT * FROM translations WHERE translation_id=?", (translation_id,)).fetchone()
        if not row:
            raise Refusal(f"{ctx}: no translation {translation_id}. Nothing was written.")
        if row["status"] != "translated" or row["superseded_by_translation_id"]:
            raise Refusal(f"{ctx}: translation {translation_id} is {row['status']}"
                          f"{' and retired' if row['superseded_by_translation_id'] else ''}; only a translated, "
                          f"current translation is reviewed. Nothing was written.")
        _refuse_retired_cell(conn, row["source_table"], row["source_row_key"], ctx)
        if name.casefold() == row["translator_name"].casefold():
            raise Refusal(f"{ctx}: the reviewer ({name}) is the translator. A translation shown to a reader is "
                          f"reviewed by an Opus-class instance other than its translator (OD-30). "
                          f"Nothing was written.")
        if verdict == "reviewed":
            original, _, why = dbcore.read_cell(conn, row["source_table"], row["source_column"],
                                                row["source_row_key"])
            if why or translation_sha256(original) != row["source_sha256"]:
                raise Refusal(f"{ctx}: the original cell no longer matches the one translated "
                              f"({why or 'its hash changed'}). Reject this translation and request it again. "
                              f"Nothing was written.")
        stamp = dbcore.upd(session)
        conn.execute("UPDATE translations SET status=?, reviewed_by_kind=?, reviewed_by_name=?, reviewed_at=?, "
                     "review_reason=?, updated_at=?, updated_by_session=? WHERE translation_id=?",
                     (verdict, reviewer_kind, name, stamp["updated_at"], reason, stamp["updated_at"],
                      stamp["updated_by_session"], translation_id))
    return {"translation_id": translation_id, "status": verdict, "dry_run": dry_run}


def _translations_owed(conn):
    """The cells owed an English translation that nobody has asked for: the title of each source recorded in another
    language, and the claim_text of each live figure from one, with no current translation and no open request
    (owner 2026-11-20: "the base has to record all the translation work for me"). The language is the one
    `_cell_language` reads (a source's lang_detected); a source recording none is not listed."""
    en = _check_language(conn, "EN", "translation", "--target-language")
    held = {tuple(r) for r in conn.execute(
        "SELECT source_table, source_column, source_row_key FROM translations WHERE target_language=? "
        "AND superseded_by_translation_id IS NULL AND status IN ('requested', 'translated', 'reviewed')", (en,))}
    cells = conn.execute(
        "SELECT 'evidence_sources', 'pub_title', ref_id FROM evidence_sources s "
        "WHERE UPPER(COALESCE(s.lang_detected, ?)) <> UPPER(?) AND pub_title IS NOT NULL "
        "UNION ALL SELECT 'source_value_extractions', 'claim_text', CAST(x.extraction_id AS TEXT) "
        "FROM source_value_extractions x JOIN evidence_sources s USING (ref_id) WHERE x.retired_at IS NULL "
        "AND x.claim_text IS NOT NULL AND UPPER(COALESCE(s.lang_detected, ?)) <> UPPER(?) "
        "ORDER BY 1, 3", (en,) * 4).fetchall()
    return [{"translation_id": None, "source_table": t, "source_column": c, "source_row_key": k,
             "target_language": en, "requested_at_stage": None} for t, c, k in cells if (t, c, k) not in held]


def translations_shown():
    """What a reader is shown (OD-30): each current `reviewed` translation beside the original it was made from,
    with who translated it and who reviewed it. The original is read through the one pointer rule
    (`dbcore.read_cell`), so any pointed cell works and no table or column is listed here; a pointer that no
    longer resolves, or whose cell changed since it was translated, shows `original: null` and the reason, never
    a translation beside the wrong text."""
    with connect(readonly=True) as conn:
        rows = conn.execute(
            "SELECT * FROM translations WHERE status='reviewed' AND superseded_by_translation_id IS NULL "
            "ORDER BY source_table, source_column, CAST(source_row_key AS INTEGER), source_row_key").fetchall()
        out = []
        for r in rows:
            original, _, why = dbcore.read_cell(conn, r["source_table"], r["source_column"], r["source_row_key"])
            if not why and translation_sha256(original) != r["source_sha256"]:
                original, why = None, "the original cell changed after it was translated"
            out.append({"source": f"{r['source_table']}.{r['source_column']}[{r['source_row_key']}]",
                        "original": original, "problem": why, "translation": r["translated_text"],
                        "target_language": r["target_language"],
                        "translated_by": f"{r['translator_kind']}: {r['translator_name']}",
                        "reviewed_by": f"{r['reviewed_by_kind']}: {r['reviewed_by_name']}",
                        "reviewed_at": r["reviewed_at"], "review_note": r["review_reason"]})
    return out


def translations_due(stage, contract_path=None):
    """The open requests (`requested`, not retired) that fall due at `stage`: the row's own `due_stage` where it has
    one, else the translation rule's default stage, read from the contract when asked and never stored. At the
    default stage it also lists each cell owed a translation and not yet requested (`_translations_owed`,
    `due_by` "owed"), so the stage that reads them sees what it is owed. Refused when the contract holds no
    translation rule."""
    contract = _translation_contract(contract_path)
    _translation_stage(contract, stage, "--due-at")
    if contract.translation is None:
        raise Refusal("governance/pipeline-contract.yaml holds no translation rule, so no request has a default "
                      "stage. Nothing was read.")
    default = contract.translation.default_stage
    with connect(readonly=True) as conn:
        rows = conn.execute(
            "SELECT translation_id, source_table, source_column, source_row_key, target_language, "
            "requested_at_stage, due_stage FROM translations "
            "WHERE status='requested' AND superseded_by_translation_id IS NULL "
            # a request on a retired figure is not owed (retire-extraction); the row stays as history
            "AND NOT (source_table = 'source_value_extractions' AND source_row_key IN "
            "(SELECT CAST(extraction_id AS TEXT) FROM source_value_extractions WHERE retired_at IS NOT NULL)) "
            "ORDER BY translation_id").fetchall()
        owed = _translations_owed(conn) if stage == default else []
    return [dict(r, due_stage=r["due_stage"] or default, due_by="row" if r["due_stage"] else "rule")
            for r in rows if (r["due_stage"] or default) == stage] + \
        [dict(o, due_stage=default, due_by="owed") for o in owed]


if __name__ == "__main__":
    # REFUSALS ARE MESSAGES, NOT STACK TRACES. This CLI's whole value is that it says no
    # (CLAUDE.md §4), and its refusals are careful: they cite the ruling, name the remedy
    # and say what was written, which is nothing. Every one of them reached the terminal
    # as the last line of a traceback until 2026-09-10 -- the message at the bottom of a
    # stack the operator did not ask for and has to read past. Same refusals, same exit 1,
    # no stack. Refusal only: anything else keeps its traceback, because anything else is
    # a defect and its location is the evidence.
    try:
        main()
    except Refusal as exc:
        _record(str(exc))
        sys.exit(f"REFUSING: {exc}")
    except Exception as exc:   # a defect, kept and then raised unchanged: traceback and exit code are the evidence
        _record(f"{type(exc).__name__}: {exc}")
        raise

