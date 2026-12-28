#!/usr/bin/env python3
"""scripts/dbcore.py — the one place this repository opens, stamps and keys the database.

WHY THIS EXISTS. Measured 2026-08-25: 104 raw `sqlite3.connect(` call sites across 55 live
files, 48 independent resolutions of GUIDEBOOK_DB_PATH, and 37+ files computing their own
repo root -- while `scripts/db.py` already held a correct connect() that NOTHING IMPORTED.
Every lesson that connect() had learned (read-only URI, query_only, the journal_mode trap
below) was therefore un-inherited by 55 files. Owner directive 2026-08-25: "we only need one
set of tools that manages how to write to a table, read a table, and cross-reference them."

WHAT BELONGS HERE: mechanics. Connection, paths, audit stamps, the case-folded join keys, the
reference-id rules, and the one list of tables a session may write.

WHAT DELIBERATELY DOES NOT, each for a reason that outlives this docstring:
  * schemas/*.py Pydantic mirrors -- "schema drift is a bug, not a convention" (CLAUDE.md §8)
    only works while the mirror is independent of the thing it mirrors.
  * scripts/research/retrieval_log.py -- its whole value is being OUTSIDE the write path.
    `--verify-authors` diffs stored rows against the bytes actually received; a writer that
    verifies itself verifies nothing.
  * Check and audit SQL -- a gate that imports the library it polices fails together with it.
    Rule 5 forbids two STORED homes of a fact, not two independent COMPUTATIONS of it;
    re-derivation is precisely what a gate is for.
  * emit_data_migration.py / migrate_db.py internals -- the sanctioned write pair works.
  * Query/business logic -- that stays in db.py. This module is mechanics, not model.

IMPORTING IT. Consumers need one preamble, because you cannot import a shared module without
first locating it:

    import sys; from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[N] / "scripts"))
    import dbcore

That relative hop is the one piece of boilerplate consolidation cannot remove. It replaces
3-6 lines of per-file path/root/connect duplication and is identical everywhere but `N`.
"""

import argparse
import functools
import gzip
import hashlib
import io
import json
import math
import os
import re
import sqlite3
import subprocess
import sys
import uuid
import zlib
from collections import namedtuple
from contextlib import contextmanager
from datetime import datetime, timezone
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path

# ---------------------------------------------------------------------------
# Refusal — the exception a writer raises when it will not do the thing asked.
# ---------------------------------------------------------------------------


class Refusal(ValueError):
    """A deliberate refusal by a writer, addressed to the operator.

    THE REFUSALS ARE THE PRODUCT. CLAUDE.md §4: "`db.py` refuses, and that is its whole
    value. A writer that merely INSERTs is worse than hand SQL because it looks safe."
    Those refusals cite rulings, name the remedy and say `Nothing was written` — and
    until 2026-09-10 every one of them arrived at the terminal as the last line of a
    Python traceback, with the part the operator needs at the bottom of a stack they did
    not ask for. A `db.py`/`dbcore` refusal is now printed as a sentence.

    A SUBCLASS RATHER THAN A BARE `except ValueError`, and the distinction is
    load-bearing. `ValueError` is also what `int('abc')` raises, what a mis-typed
    conversion raises, and what pydantic's `ValidationError` IS. Those are DEFECTS, not
    refusals, and a defect's traceback is the evidence of where it lives. Catching the
    base class would print them as one-line refusals and teach their reader to retry the
    command instead of reading the bug. So: raise `Refusal` where the writer is saying
    no on purpose; leave everything else alone, and let it keep its stack.

    `scripts/assess/assess_cell.py` carries its own class of the same name for the same
    reason. It is a deliberate second definition, not an oversight: that engine's import
    roster is documented per PILOT-MANIFEST.md §4 and imports only `schemas.*`, and
    coupling a determination engine to the write library to share an exception class
    would buy nothing either surface can use — neither ever catches the other's.
    """


# ---------------------------------------------------------------------------
# Paths — one resolution each, and no other module should compute these.
# ---------------------------------------------------------------------------

REPO_ROOT = Path(__file__).resolve().parents[1]


def is_tracked(rel_path: str) -> bool:
    """True iff `rel_path` (repo-relative) is in the git index (staged counts, committed or not).

    An untracked transcript is not an artefact (CLAUDE.md rule 6): its entire contents live in
    ephemeral container storage until committed, so a session could name a file that a later
    clone will never see. The one home of the test; `db.py` and `retrieval_log.py` call it.
    """
    result = subprocess.run(
        ["git", "-C", str(REPO_ROOT), "ls-files", "--error-unmatch", rel_path],
        capture_output=True)
    return result.returncode == 0


def db_path() -> Path:
    """The database this process should use.

    Resolved at CALL time, not import time. The research runbook points
    GUIDEBOOK_DB_PATH at a scratch copy inline on every invocation because the
    harness resets env between shells; a module-level constant captured at import
    would silently ignore that and write the canonical file.
    """
    unpack_db()     # whichever file is chosen, the canonical one beside it must not be stale
    return Path(os.environ.get("GUIDEBOOK_DB_PATH", str(REPO_ROOT / "data" / "guidebook.db")))


CANONICAL_DB = REPO_ROOT / "data" / "guidebook.db"


def is_canonical(path=None) -> bool:
    """True when the given path IS the committed database.

    Callers that must never touch the canonical file (CLAUDE.md rule 3: migrations
    only) use this to refuse, rather than trusting that GUIDEBOOK_DB_PATH was set.
    """
    p = Path(path) if path is not None else db_path()
    try:
        return p.resolve() == CANONICAL_DB.resolve()
    except OSError:
        return False


# ---------------------------------------------------------------------------
# The packed database
# ---------------------------------------------------------------------------
# git holds data/guidebook.db.gz and never data/guidebook.db (owner, 2026-12-27: "compress the database and
# keep it on github"). Every tool still reads data/guidebook.db, which is unpacked here and only here: by
# db_path() and connect(), by each script that opens the file itself, and by the SessionStart and PostToolUse
# hooks. migrate_db.py packs it again. No git hook: one would run whatever a checked-out branch ships.
# A branch that holds the raw file merges as modify/delete: `git rm -f data/guidebook.db`, then
# `python3 scripts/migrate_db.py` applies that branch's migrations to the merged side's database and packs it.
# A direct write never packed is lost if a commit from before 2026-12-27 is checked out or merged over it,
# because git overwrites an ignored file.

# The packed stream restarts at every chunk, so an unchanged stretch of the database packs to unchanged
# bytes and git can delta one commit's file against the last; a plain gzip stream adds itself whole each time.
PACK_CHUNK = 32768


def packed_path(db=None) -> Path:
    return Path(f"{db or CANONICAL_DB}.gz")


def pack_bytes(raw: bytes) -> bytes:
    """Deterministic gzip: no file name, mtime 0."""
    out = io.BytesIO()
    with gzip.GzipFile(filename="", mode="wb", fileobj=out, compresslevel=6, mtime=0) as gz:
        for i in range(0, len(raw), PACK_CHUNK):
            gz.write(raw[i:i + PACK_CHUNK])
            gz.flush(zlib.Z_FULL_FLUSH)
    return out.getvalue()


def packed_bytes(db=None) -> bytes:
    """The database the packed file holds."""
    return gzip.decompress(packed_path(db).read_bytes())


def _file_state(path) -> str:
    st = os.stat(path)
    return f"{st.st_size}:{st.st_mtime_ns}"


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _replace_bytes(path, data: bytes) -> None:
    tmp = Path(f"{path}.{os.getpid()}.tmp")
    tmp.write_bytes(data)
    os.replace(tmp, path)


def _stamp_path(db: Path) -> Path:
    """In the git directory of the database's own worktree, so no checkout ever lists it; beside the
    database where there is none."""
    top = db.resolve().parent.parent
    dot = top / ".git"
    if dot.is_file():                       # a linked worktree holds "gitdir: <path>"
        dot = top / dot.read_text().partition(":")[2].strip()
    return dot / f"{db.name}.stamp" if dot.is_dir() else Path(f"{db}.stamp")


def _stamp(db: Path, packed_sha: str, raw_sha: str) -> None:
    """Record the packed file and the unpacked bytes last seen holding the same database."""
    _replace_bytes(_stamp_path(db), f"{_file_state(packed_path(db))} {packed_sha} {raw_sha}".encode())


def unpack_db(db=None) -> None:
    """Bring the database up to date with its packed file: unpack when it is missing or the packed file moved.

    Unpacked changes are never lost here. While the packed file holds what it held, a changed database is
    left alone (migrate_db.py has yet to pack it, and migration_reproducibility goes red until it does).
    When a new packed file overtakes it, it is kept as `.replaced-<hash of its bytes>`. No packed file (an
    older commit): nothing to do. When nothing moved, this is two stats and one small read.
    """
    db = Path(db or CANONICAL_DB)
    packed = packed_path(db)
    if not packed.exists():
        return
    stamp = _stamp_path(db)
    seen = stamp.read_text().split() if stamp.exists() else []
    state, packed_sha, raw_sha = seen if len(seen) == 3 else ("", "", "")
    if db.exists() and state == _file_state(packed):
        return
    blob = packed.read_bytes()
    if db.exists() and packed_sha == _sha(blob):        # rewritten with the same content
        _stamp(db, packed_sha, raw_sha)
        return
    raw = gzip.decompress(blob)
    held = db.read_bytes() if db.exists() else None
    if held != raw:
        keep = held is not None and _sha(held) != raw_sha
        kept = f"{db}.replaced-{_sha(held)[:16]}" if keep else None
        for sidecar in ("-journal", "-wal", "-shm"):    # they belong to the file being replaced
            side = Path(f"{db}{sidecar}")
            if side.exists():
                os.replace(side, kept + sidecar) if keep else side.unlink()
        if keep:
            os.replace(db, kept)
            print(f"dbcore: {db} held changes that were never packed; kept as {kept}", file=sys.stderr)
        _replace_bytes(db, raw)
    _stamp(db, _sha(blob), _sha(raw))


def pack_db(db=None) -> None:
    """Write the database into its packed file, leaving the file alone when it already holds it."""
    db = Path(db or CANONICAL_DB)
    raw = db.read_bytes()
    if not (packed_path(db).exists() and packed_bytes(db) == raw):
        _replace_bytes(packed_path(db), pack_bytes(raw))
    _stamp(db, _sha(packed_path(db).read_bytes()), _sha(raw))


def db_at(ref: str, dest) -> None:
    """The database a commit holds, written to `dest`: packed since 2026-12-27, raw before."""
    for name, unpack in (("data/guidebook.db.gz", gzip.decompress), ("data/guidebook.db", bytes)):
        got = subprocess.run(["git", "-C", str(REPO_ROOT), "show", f"{ref}:{name}"], capture_output=True)
        if got.returncode == 0:
            Path(dest).parent.mkdir(parents=True, exist_ok=True)
            Path(dest).write_bytes(unpack(got.stdout))
            return
    raise Refusal(f"db_at: {ref} holds no database")


# ---------------------------------------------------------------------------
# Connection
# ---------------------------------------------------------------------------

@contextmanager
def connect(dry_run: bool = False, readonly: bool = False, path=None):
    """Open the database at GUIDEBOOK_DB_PATH (or `path`).

    `readonly=True` opens the file with URI mode=ro and sets PRAGMA query_only,
    so a read cannot write. Every caller that only SELECTs passes it.

    PRAGMA journal_mode is deliberately NOT set here. journal_mode is persisted
    in the database header, so setting it rewrote the committed blob on EVERY
    invocation of this module -- including pure reads and including --dry-run.
    That made `git status` dirty after a query and defeated the sha256 check
    the research runbook uses to prove the canonical database was untouched.
    The default (delete) is what the committed file already carries.
    """
    target = Path(path) if path is not None else db_path()
    if is_canonical(target):
        unpack_db()
    if not readonly and is_canonical(target):
        # CLAUDE.md rule 3: the canonical database is written by migrations only.
        # is_canonical() existed solely to enforce this and had no caller but its own
        # selftest until 2026-08-27, while db_path() defaults to canonical when
        # GUIDEBOOK_DB_PATH is unset -- so a script that forgot the variable wrote the
        # committed file. This is the wiring.
        #
        # NO OVERRIDE, deliberately. migrate_db.py opens the database with raw
        # sqlite3.connect and never imports this module, so migrations do not pass
        # through here and need nothing unblocked. Every db.py write is required by the
        # runbook to target a scratch copy. There is no legitimate canonical write on
        # this path to permit, and a bypass that exists will be used.
        #
        # dry_run is refused too, not just committing writes: it still opens the
        # committed blob read-write, and this file already records an incident of that
        # exact class -- PRAGMA journal_mode "rewrote the committed blob on EVERY
        # invocation ... including pure reads and including --dry-run".
        # A Refusal, not a RuntimeError: this is the guard an operator meets by forgetting
        # GUIDEBOOK_DB_PATH, and the message is already written to be read -- it names
        # rule 3 and gives the two commands. The OTHER RuntimeError in this module
        # (ref_id_high_water, no homes) stays what it is: its own docstring says the
        # caller is pointed somewhere unexpected, which is a defect, and a defect keeps
        # its traceback.
        raise Refusal(
            "dbcore.connect: refusing to open the CANONICAL database read-write "
            f"({target}). CLAUDE.md rule 3 -- migrations only. Copy it and point "
            "GUIDEBOOK_DB_PATH at the copy:\n"
            "    cp data/guidebook.db $SCRATCH/guidebook.db\n"
            "    GUIDEBOOK_DB_PATH=$SCRATCH/guidebook.db python3 scripts/db.py ...\n"
            "Then ship the delta with scripts/research/emit_batch_sql.py -> "
            "emit_data_migration.py -> migrate_db.py. To READ canonical, pass readonly=True."
        )
    if readonly:
        conn = sqlite3.connect(f"file:{target}?mode=ro", uri=True, timeout=10)
    else:
        conn = sqlite3.connect(str(target), timeout=10)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys=ON")
    if readonly:
        # After foreign_keys: query_only blocks further schema-affecting pragmas.
        conn.execute("PRAGMA query_only=ON")
    else:
        conn.execute("PRAGMA synchronous=NORMAL")
    try:
        yield conn
        if readonly:
            pass          # nothing to commit; mode=ro would refuse anyway
        elif not dry_run:
            conn.commit()
        else:
            conn.rollback()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


# ---------------------------------------------------------------------------
# Audit stamps
# ---------------------------------------------------------------------------

def now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")


def session_stem(session):
    """The session as the DB stores it: the bare stem, never the `.md` pointer form.

    CLAUDE.md section 7: "bare stem in the DB, `.md` in pointers". A stamp carrying `.md`
    scopes every gate that joins on the stem to nothing, and it passes green. ONE home:
    `audit`, `upd` (and so `stamp_for`) and db.py's `main` (for the writers that stamp the
    session themselves) all go through here (R3-15)."""
    return session[:-3] if isinstance(session, str) and session.endswith(".md") else session


def audit(session: str) -> dict:
    ts, session = now(), session_stem(session)
    return {
        "created_at": ts, "created_by_session": session,
        "updated_at": ts, "updated_by_session": session,
    }


def upd(session: str) -> dict:
    return {"updated_at": now(), "updated_by_session": session_stem(session)}


# ---------------------------------------------------------------------------
# Amendment trailers -- the "change a row, say why on the row" shape
# ---------------------------------------------------------------------------
#
# A writer that amends a row in place keeps what it replaced, and why, in a text column
# on that row: a table with no updated_* pair has no other audit record, so the dated
# line IS it. `evidence_population_match` is that shape (append-only by convention, a
# dissenting grade lands as a second row rather than an update). `search_candidates` WAS
# too until migration 100 (GAP-053, 2026-09-28) gave it the pair for a different reader
# (an audit that scopes by column suffix, not by narrative text) -- its writers now write
# both, from one stamp, and the dated line stays because a human reader still wants it.
# Batch 20 (2026-09-25) added the
# sixth and seventh hand-written copies of the same composition, and of the "--reason
# is required" guard in front of it, before a review pointed out the pattern. These two
# functions are that shape once. The five older writers (amend-search, amend-gap,
# reattribute-candidate, amend-source, amend-extraction) keep their own historical
# trailer formats -- '|| CORRECTED <date>:', '\n\nREATTRIBUTED ...', '|| <date> field
# SET a -> b' -- because rows already carry them and a reader greps for them; migrating
# them would change what a future row looks like beside every past one.

def resolve_under(boundary, rel_path: str):
    """`rel_path` (REPO-RELATIVE, always resolved against REPO_ROOT) confirmed to sit
    under `boundary` (an absolute path -- REPO_ROOT itself, or a subdirectory of it),
    or None.

    A raw prefix check (`rel_path.startswith(str(boundary))`) or a bare string
    comparison accepts `<boundary>/../elsewhere` (escapes `boundary` while matching the
    prefix textually) and treats `x/./f` and `x/f` as different paths when they are the
    same file. Both were demonstrated as live bypasses of a transcript-path refusal
    during this project's own adversarial review (RC4). Normalise with
    os.path.normpath, then resolve, then check containment on the RESOLVED path --
    never on the string.
    """
    resolved = (REPO_ROOT / os.path.normpath(rel_path)).resolve()
    boundary = Path(boundary).resolve()
    try:
        resolved.relative_to(boundary)
    except ValueError:
        return None
    return resolved


def require_reason(reason, subject: str,
                   why: str = "An amendment that cannot say why cannot be contested.") -> str:
    """The stripped --reason, or a Refusal naming `subject` when it is blank."""
    reason = (reason or "").strip()
    if not reason:
        raise Refusal(f"{subject}: --reason is required. {why}")
    return reason


def append_dated_note(existing, verb: str, session: str, detail: str,
                      stamp: str = None) -> str:
    """`existing` with one audit line appended: ' || VERB YYYY-MM-DD by SESSION: DETAIL'.

    `stamp` is a now()-shaped timestamp; pass the one the caller also writes to an
    updated_at column, so the trailer's date and the column's cannot disagree.
    Append-only by construction: the existing text is kept verbatim except for
    trailing whitespace.
    """
    when = (stamp or now())[:10]
    return (existing or "").rstrip() + f" || {verb} {when} by {session}: {detail}"


#: RC3's normalisation (DR-2026-09-26-recurring-defect-shapes-remediation.md section
#: 4.2a): strip one leading comment/quote marker per line, join with spaces, collapse
#: whitespace -- so a quote that a `# `-wrap or a Markdown blockquote splits across
#: lines can still be found. `retrieval_log.normalise_quote` is a DIFFERENT normaliser
#: (letters-and-digits only, for matching a quote against retrieved payload bytes); this
#: one is for ledger/DR prose and keeps punctuation and word boundaries.
#: PUBLIC (no leading underscore): `supersession_backpointer_audit.py` needs the
#: per-line and grammar primitives, not just the whole-text form below, to find
#: paragraph boundaries -- the grammar and normalisation have one home, with a public
#: interface, rather than a caller reaching past a "private" name to get at them.
LEDGER_LINE_MARKER_RE = re.compile(r'^\s*(?:#|>|//|--)*\s?')
LEDGER_SUPERSEDES_RE = re.compile(
    r'^SUPERSEDES:\s*(\S+)\s*::\s*"(.+?)"\s*\n[ \t]*BY:\s*(\S+)\s*::\s*"(.+?)"\s*$',
    re.M)


def strip_ledger_line_marker(line: str) -> str:
    """One line with its leading comment/quote marker stripped and trimmed."""
    return LEDGER_LINE_MARKER_RE.sub("", line.rstrip("\n")).strip()


def normalise_ledger_quote(text: str) -> str:
    """`text` with each line's leading comment/quote marker stripped, space-joined,
    whitespace collapsed. The ONE normalisation a SUPERSEDES/BY quote is checked under."""
    joined = " ".join(strip_ledger_line_marker(l) for l in text.split("\n"))
    return normalise_quote_text(joined)


def normalise_quote_text(s: str) -> str:
    """`s` with internal whitespace collapsed to single spaces and trimmed.

    The smaller primitive `normalise_ledger_quote` and every SUPERSEDES/BY quote
    comparison share, so a bare quote string (already free of comment markers) is
    normalised the same way a multi-line text is.
    """
    return re.sub(r"\s+", " ", s.strip())


@functools.lru_cache(maxsize=4)
def _normalised_ledger(text: str) -> str:
    """`normalise_ledger_quote(text)`, kept for the last few texts. Checking N quotes
    against one ledger would otherwise re-normalise the whole ledger N times."""
    return normalise_ledger_quote(text)


def count_ledger_quote(text: str, quote: str) -> int:
    """How many times `quote` occurs in `text` under `normalise_ledger_quote`."""
    return _normalised_ledger(text).count(normalise_quote_text(quote))


def strip_supersedes_citations(text: str) -> str:
    """`text` with every SUPERSEDES/BY citation line pair removed.

    Two SUPERSEDES lines are allowed to cite the SAME ruling (seed 2 of
    DR-2026-09-26 section 4.2c reuses seed 1's BY quote, "with the same BY", rather
    than each pointing at a distinct sentence). A BY quote's "exactly once"
    requirement is checked against the ledger's SUBSTANTIVE prose, never against how
    many SUPERSEDES lines cite it -- a citation is not a second assertion of the fact.
    """
    return LEDGER_SUPERSEDES_RE.sub("", text)


#: The ledger an owner's words are quoted from, and the form a reference to one takes
#: wherever a record cites a ruling: `references/project-standards.md :: "<quote>"`.
LEDGER_PATH = REPO_ROOT / "references" / "project-standards.md"
LEDGER_REF_RE = re.compile(r'^references/project-standards\.md :: "(.+)"$', re.S)


def ledger_quote_count(quote: str) -> int:
    """How often `quote` occurs in the ledger's substantive prose (RC3 normalisation,
    SUPERSEDES/BY citation lines excluded)."""
    text = LEDGER_PATH.read_text(encoding="utf-8")
    return count_ledger_quote(strip_supersedes_citations(text), quote)


def ledger_heading_count(heading: str) -> int:
    """How many `## ` headings of the ledger read exactly `heading` (whitespace collapsed).

    A catalogue-minted term points at its approving ledger entry by that entry's dated
    heading (terms.catalogue_approval_ref), so the writer and validate_parameters P2 share
    this one lookup.
    """
    want = normalise_quote_text(heading)
    return sum(1 for l in LEDGER_PATH.read_text(encoding="utf-8").splitlines()
               if l.startswith("## ") and normalise_quote_text(l[3:]) == want)


def code_currency_vocabulary() -> list:
    """The `code_currency_status` values, read from the ratified enum line of governance/tier-system.md.

    The column carries no CHECK, so its vocabulary's one home is the governance sentence that ratified it
    ("`code_currency_status` enum: `A`, `B` ..."): read at call time, never retyped (rule 8). Empty if the
    sentence is gone, and the caller then refuses to guess."""
    text = (REPO_ROOT / "governance" / "tier-system.md").read_text(encoding="utf-8")
    m = re.search(r"`code_currency_status` enum:([^\n]*)", text)
    return re.findall(r"`([A-Z][A-Z-]+)`", m.group(1)) if m else []


def require_approval_heading(ref, subject: str) -> str:
    """The dated `## ` heading `ref` names, leading `## ` stripped, or a Refusal naming `subject`.

    ONE HOME for the check every base-vocabulary admission makes (T-025): the pointer must carry a date and
    be the heading of exactly ONE ledger entry. It proves a unique dated entry exists, not that the entry
    approves this act; the operator answers for the match. Reads LEDGER_PATH at call time (through
    ledger_heading_count), so a test can swap the ledger."""
    heading = re.sub(r"^##\s+", "", (ref or "").strip())
    if not re.search(r"\d{4}-\d{2}-\d{2}", heading):
        raise Refusal(f"{subject}: --approval-ref {heading!r} carries no date. Give the dated `## ` heading of "
                      f"the approving ledger entry.")
    n = ledger_heading_count(heading)
    if n != 1:
        raise Refusal(
            f"{subject}: --approval-ref {heading!r} is the heading of {n} ledger entries; it must be exactly "
            f"one. Record the owner's approving words in a dated entry of references/project-standards.md "
            f"first (CLAUDE.md rule 0), then give that entry's `## ` heading as written.")
    return heading


#: The two `term_aliases.attestation` values that say a source uses the form (migration 130).
#: The other three (owner_supplied, model_seed, unrecorded) are seeds or unknowns: search aids.
ATTESTED_FORMS = ("instrument", "other_source")

#: The ledger's own convention for an entry that is NOT the owner's words: a heading that
#: begins "Delegated resolution" (an Opus-class model resolving a register decision under the
#: owner's delegation of 2026-11-12). A typed prefix of the ledger, not a vocabulary list.
LEDGER_DELEGATED_PREFIX = "Delegated resolution"

#: The ledger's convention for an entry that records the OWNER's own words or answer: its heading begins "Owner"
#: ("Owner answers", "Owner statements", "Owner rulings", "Owner instruction"). A verb that makes a decision the owner
#: holds (base vocabulary, scope, the population taxonomy) points at one of these and at nothing else.
LEDGER_OWNER_PREFIX = "Owner"


def ledger_entry_names(heading: str, token: str) -> bool:
    """Does the ledger entry under `## <heading>` name `token` as a whole token?

    The entry is the text from its heading to the next `## ` heading. A whole token is the
    string not touched on either side by a letter, digit or dash, so `US` is not found in
    `US-CA` or `USA`, and a code is not found inside a longer word. Case-sensitive: codes
    are upper case. A heading found other than once names nothing (False).
    """
    body = _ledger_entry_body(heading)
    return body is not None and _names_token("\n".join(body), token)


def ledger_quote_line_names(heading: str, *tokens: str) -> bool:
    """Does ONE quoted line (`> `, the owner's own words) of the ledger entry under `## <heading>` name every one of
    `tokens` as a whole token (ledger_entry_names's rule)? An owner's table puts a code in a group on one line
    (`> P1, Core<TAB>US, UK, ...`); an entry that names a code in one place and a group in another, or only in the
    recorder's readings, places nothing. A heading found other than once names nothing (False)."""
    body = _ledger_entry_body(heading)
    return body is not None and any(
        l.startswith(">") and all(_names_token(l, t) for t in tokens) for l in body)


def former_code(code: str):
    """The two-letter code `code` replaced (OD-163, alpha-3), or None. Read from the ledger's own table of the rename
    (lines like "- `US` → `USA`"), the record a reader of an older entry uses; never typed here."""
    was = re.findall(r"^- `([A-Z]{2})` → `%s`$" % re.escape(code), LEDGER_PATH.read_text(encoding="utf-8"), re.M)
    return was[0] if len(was) == 1 else None


def _names_token(text: str, token: str) -> bool:
    return re.search(r"(?<![A-Za-z0-9-])%s(?![A-Za-z0-9-])" % re.escape(token), text) is not None


def _ledger_entry_body(heading: str):
    """The lines of the ledger entry under `## <heading>` (to the next `## `), or None unless the heading is found
    exactly once."""
    want = normalise_quote_text(heading)
    lines = LEDGER_PATH.read_text(encoding="utf-8").splitlines()
    starts = [i for i, l in enumerate(lines)
              if l.startswith("## ") and normalise_quote_text(l[3:]) == want]
    if len(starts) != 1:
        return None
    body = []
    for l in lines[starts[0] + 1:]:
        if l.startswith("## "):
            break
        body.append(l)
    return body


def require_ledger_quote_once(quote: str, subject: str, hint: str = "") -> None:
    """Refuse unless `quote` is in the ledger exactly once -- tied to one recorded ruling.

    `subject` names what carries the quote ("rename-term: the --ruling-quote") and opens
    the refusal; `hint` closes it with whatever the caller can add.
    """
    n = ledger_quote_count(quote)
    if n != 1:
        raise Refusal(
            f"{subject} occurs {n} time(s) in the ledger's substantive prose "
            f"({LEDGER_PATH.relative_to(REPO_ROOT)}, RC3 normalisation, SUPERSEDES citation "
            f"lines excluded); it must occur exactly once." + (f" {hint}" if hint else ""))


#: EXTRACTION METHODS WHOSE FIGURES MAY NOT SET A PUBLISHED VALUE. Owner, 2026-10-09,
#: answering D1 of catalogue-plan-v2: "D1: yes figure from source filed by another slug
#: allowed. skimmed values are not publishable" (ledger, "Owner statements 2026-10-09").
#: A skimmed figure is still recorded and shown, marked as skimmed; it is left out of the
#: set that sets a value and recorded as an EXCLUDED link with its reason, so K02 still
#: counts it as accounted for. A RULING, not a vocabulary: the members of
#: `extraction_method` stay in the column's own CHECK, and test_scan_contract asserts this
#: value is still one of them, so a renamed method cannot silently disarm the rule.
#:
#: DELIBERATELY NOT HERE: `extraction_status = 'preliminary'`. A figure read in full but
#: not yet reviewed is a different question (D1c in catalogue-plan-v2 Addendum 1), which
#: the owner has NOT decided; such rows keep governing exactly as before. Do not add the
#: status here without that answer recorded in the ledger.
#:
#: HERE, NOT IN assess_cell, because the `data` and `db_integrity` batteries are stdlib
#: only (governance/check-registry.yaml `deps: []`) and assess_cell imports pydantic. The
#: engine, extraction_follow_up_audit and test_db_integrity K02 all read this one tuple.
NOT_PUBLISHABLE_METHODS = ("skim",)

#: Columns held for matching and never displayed (OD-23, owner 2026-11-12: "clause NOT shown"). The one home: the
#: owner-browser build passes it to the page, which reads no column named here, and test T031-08 holds every view and
#: the page to it.
NOT_SHOWN = {"source_clauses": ("clause_text",)}


def clause_pinpoint_sql(conn, fig: str = "x") -> str:
    """SQL true when the figure aliased `fig` points at a clause (source_clauses) recorded by a reading of the figure's
    OWN source and naming a place (a non-blank level of the hierarchy, levels read from the table). The one test of
    "the clause pointer is a pinpoint" for add-extraction's R3, the derived-input rule and the batch gate's R3 (T-031)."""
    levels = [c for c in columns(conn, "source_clauses")
              if c.startswith("loc_") and not c.endswith("_end") and c != "loc_note"]
    place = " OR ".join(f"trim(COALESCE(c.{c}, '')) <> ''" for c in levels) or "0"
    return (f"EXISTS (SELECT 1 FROM source_clauses c JOIN source_scans s ON s.scan_id = c.scan_id "
            f"WHERE c.clause_id = {fig}.clause_id AND s.ref_id = {fig}.ref_id AND ({place}))")

#: The `extraction_follow_ups.reason` that means "an absence finding (claim_type = 'absent')
#: whose tested value is still to be found by backward citation mining and context" (owner
#: OR-22, 2026-10-29). A NAME for one declared value, not a list: db.py raise-follow-up
#: refuses it on a row of any other claim_type, and extraction_follow_up_audit lists it, and
#: both stop (the audit exits 2) if the column's own CHECK no longer declares it.
ABSENCE_FOLLOW_UP_REASON = "absence-needs-tested-value"

#: What `assess_cell` reads of a source (`_gather` builds its SELECT from this tuple) and what
#: of an extraction row it grades by or composes a value from. A determination's stored answer
#: is a cache over these, so `db.py` refuses to change one of them on a source or a row a LIVE
#: determination was written from (`amend-source`, `amend-extraction`). Here for the reason
#: above: the writers and the stdlib-only checks read them without importing the engine.
ENGINE_SOURCE_COLUMNS = ("tier", "evidence_type", "co1_source_type", "verification_status",
                         "verification_disposition", "scope", "jurisdiction")
ENGINE_EXTRACTION_COLUMNS = ("figure_role", "claim_type", "extraction_method", "claimed_value",
                             "claimed_unit", "comparator", "echo_of", "root_type", "root_ref_id")

#: The `source_value_extractions.claim_type` values that state a QUANTITY, so a `claimed_value` of
#: that type must contain a number. A JUDGED rule, not a derived one: no CHECK says which claim
#: types are quantities (a test holds every member inside the column's own vocabulary, so a
#: renamed type cannot leave this behind). Read by `db._require_stated_numbers`.
QUANTITY_CLAIM_TYPES = ("numerical", "range")


#: UNITS AND THEIR EXACT FACTORS ARE ROWS (T-030, migration 149): `base_units` names each unit as a source writes it, the
#: quantity kind it measures (`base_quantity_kinds`, T-020) and its factor to the kind's CANONICAL unit (the unit whose
#: factor is 1) as two integers, so every conversion is exact in Fraction and never a float. A unit is added by a row, not by
#: an edit here. This replaces `NOTATION_FAMILIES` (owner ruling 2026-09-17, "Present both -- don't choose between ratio or
#: percentage", extended to exact length units by OR-10, 2026-10-29): the gradient notations are two rows of the kind
#: `gradient`, and the lengths are rows of the kind `length`.
#:
#: A KIND IS NOT A GUESS ABOUT TWO NOTATIONS. Two units of one kind denote one quantity exactly (a metre is 1000 millimetres;
#: `1:12` is 100/12 percent); units of different kinds never convert (millimetres and percent, or a unit with no row, stay
#: apart and the engine refuses to compose them). `degrees` has no row: it is the ARCTANGENT of the gradient, not a
#: rescaling, so no exact factor relates it to percent.
#:
#: THE ROUNDING RULE, declared once, here (the owner's rulings, OD-22 and OD-42 in references/project-standards.md, "Delegated
#: resolution 2026-11-12 -- OD-22" and "Delegated resolution 2026-11-13 -- OD-42"; both resolved under delegation, the
#: owner's increment being OR-10): a figure shown in a unit of the SAME system as the unit the source stated (a change of
#: metric prefix) keeps the source's digits and is exact. A figure shown in a unit of the OTHER system (inch-foot to metric)
#: is shown at the nearest increment of the shown unit's system that does not fall on the wrong side of the source's
#: bound: a minimum is never shown below it, a maximum never above it; the stored bound stays exact. The increment is the
#: owner's, in the kind's canonical unit (5 mm; a quarter inch is 127/20 mm), keyed by (kind, system). A JUDGED RULE, not a
#: derived one, so it is a typed constant (the NON_QUANTITY_DOMAINS precedent below); a test holds its keys inside the
#: live rows (a renamed kind or system cannot silently disarm it).
SHOWN_STEPS = {("length", "metric"): Fraction(5), ("length", "inch-foot"): Fraction(127, 20)}
_RATIO_RE = re.compile(r"^\s*(\d+(?:\.\d+)?)\s*:\s*(\d+(?:\.\d+)?)\s*$")

UnitRow = namedtuple("UnitRow", "unit kind factor figure_form system")


def load_units(conn):
    """`base_units` as {unit: UnitRow}, ordered by factor then name (the canonical unit first, then up). A kind's
    members are the rows sharing its `kind` -- there is no second list. Raises sqlite3.OperationalError when the table
    is missing: a database without it cannot read a unit, and saying nothing would read every unit as standing alone."""
    return {r[0]: UnitRow(r[0], r[1], Fraction(r[2], r[3]), r[4], r[5]) for r in conn.execute(
        "SELECT unit, kind_id, factor_numerator, factor_denominator, figure_form, system FROM base_units "
        "ORDER BY CAST(factor_numerator AS REAL) / factor_denominator, unit")}


def unit_kind(conn, unit):
    """The quantity kind a stated unit measures, or None if it has no row and so stands alone."""
    row = load_units(conn).get((unit or "").strip())
    return row.kind if row else None


def kind_members(conn, kind):
    """The units of a kind, canonical first."""
    return [u for u, r in load_units(conn).items() if r.kind == kind]


def canonical_unit(conn, kind):
    """The unit whose factor is 1 (the unique index allows one). A kind with none cannot be composed, and falling
    through would read a number as if it were already on a scale: refused."""
    for u, r in load_units(conn).items():
        if r.kind == kind and r.factor == 1:
            return u
    raise NotImplementedError(
        "the quantity kind %r has units in base_units but none with factor 1, so no scale to compose on. A unit is a "
        "claim that two notations denote ONE quantity exactly; add the kind's canonical unit (factor 1) by migration, "
        "or remove the kind's units. Falling through would read the number as if it were already canonical." % (kind,))


def _ratio_member(conn, kind):
    """The first unit of `kind` whose figures are written a:b, or None."""
    return next((r for r in load_units(conn).values() if r.kind == kind and r.figure_form == "ratio"), None)


def to_canonical(conn, raw, unit):
    """One stated value -> an exact Fraction on its kind's canonical scale (the factor-1 unit, percent for gradient).

    Exact because it is done in Fraction, never float: `1:12` is 100/12, 8.333... and never rounded here. Rounding
    happens once, at render (`from_canonical`), and is marked inexact when it happens. A unit with no row stands
    alone: the number is read as written, on the scale of the unit itself.
    """
    txt = (raw or "").strip()
    if not txt:
        return None
    row = load_units(conn).get((unit or "").strip())
    if row is not None:
        canonical_unit(conn, row.kind)
        ratio = _ratio_member(conn, row.kind)
        m = _RATIO_RE.match(txt)
        if m and ratio:
            rise, run = Fraction(m.group(1)), Fraction(m.group(2))
            if run == 0:
                return None
            return rise / run * ratio.factor                 # a:b -> the canonical scale, exactly
    try:
        n = Fraction(txt)
    except (TypeError, ValueError):
        return None
    return n * row.factor if row is not None and row.figure_form == "number" else n


def _terminating(v):
    """A Fraction as its exact decimal text when it terminates, else None."""
    d = v.denominator
    for p in (2, 5):
        while d % p == 0:
            d //= p
    if d != 1:
        return None
    with localcontext() as ctx:
        ctx.prec = 200
        return format(Decimal(v.numerator) / Decimal(v.denominator), "f")


#: Significant digits a figure that does not terminate in decimal is shown to (8.33333 for 100/12): held once. The digits
#: are cut from the exact Fraction, on the safe side of the bound; no float is ever formatted.
SHOWN_DIGITS = 6


def _decimal_text(v, bound=None):
    """(text, exact) for a Fraction in a unit's own terms, produced from the exact Fraction and never from a float.
    The exact digits when it terminates. When it does not, `SHOWN_DIGITS` significant digits: a `min` is cut upward
    and a `max` downward (never on the wrong side of `v`), no bound to the nearest."""
    t = _terminating(v)
    if t is not None:
        return t, True
    e = 0                                                    # 10**e <= |v| < 10**(e+1), found with integers
    while abs(v) >= 10 ** (e + 1):
        e += 1
    while abs(v) < 10 ** e:
        e -= 1
    scale = Fraction(10) ** (SHOWN_DIGITS - 1 - e)
    k = v * scale
    n = math.ceil(k) if bound == "min" else math.floor(k) if bound == "max" else math.floor(k + Fraction(1, 2))
    return _terminating(Fraction(n) / scale), False


#: How a shown figure relates to what a source stated, in the notation record's `min_mark` / `max_mark` (T-030, OD-22:
#: "the shown figure is marked as converted"). A bound a source wrote in this very unit is `stated`; the rest are derived.
MARK_STATED = "stated"
MARK_CONVERTED = "converted"
MARK_NEAREST = "rounded to the nearest increment"
MARK_UP = "rounded up to the increment"
MARK_DOWN = "rounded down to the increment"
MARK_UNROUNDED = "converted, not rounded (the increment would show zero or cross the other bound)"


def from_canonical(conn, value, unit, bound=None, from_units=()):
    """A canonical Fraction -> (text, exact, mark) in `unit`.

    `exact` is False when the shown text is not the value -- 8.333...% is the case this project has -- and the caller
    shows it so, because ACTION (3) of the 2026-09-17 ruling forbids a rounded figure standing where a source's own
    figure would. `mark` is how it was derived (the MARK_ constants). `bound` ('min', 'max' or None for a figure that
    is no bound) and `from_units` (the units in which a source stated this figure) apply `SHOWN_STEPS`: a unit of the
    system a source stated it in is exact; a unit of the other system is shown at the owner's increment on the safe
    side of the bound (see the comment on SHOWN_STEPS), except that a positive figure is never shown as zero: it is
    then shown unrounded and marked so.
    """
    if value is None:
        return None, True, None
    units = load_units(conn)
    row = units.get((unit or "").strip())
    if row is None:
        raise NotImplementedError("no rendering defined for %r: it is not a row of base_units" % (unit,))
    if row.figure_form == "ratio":
        if value == 0:
            return "0", True, MARK_CONVERTED
        run = row.factor / value                             # canonical -> 1:n, exactly
        text, _ = _decimal_text(run)
        return "1:" + text, Fraction(text) == run, MARK_CONVERTED
    v = value / row.factor
    step = SHOWN_STEPS.get((row.kind, row.system))
    mark = MARK_CONVERTED
    if (step is not None and from_units
            and not any(units[u].kind == row.kind and units[u].system == row.system for u in from_units if u in units)):
        unit_step = step / row.factor
        k = v / unit_step
        n = math.ceil(k) if bound == "min" else math.floor(k) if bound == "max" else math.floor(k + Fraction(1, 2))
        if v > 0 and n == 0:
            mark = MARK_UNROUNDED                            # a positive allowance is never shown as zero
        else:
            v = n * unit_step
            mark = MARK_UP if bound == "min" else MARK_DOWN if bound == "max" else MARK_NEAREST
    text, _ = _decimal_text(v, bound)
    return text, Fraction(text) == value / row.factor, mark


def bound_on_scale(conn, claimed_value, unit, comparator, claim_type):
    """One governing claim -> (lo, hi) as exact Fractions on its family's scale.

    THE COMPARATOR IS THE BOUND, which is why migration 075 added it: "more than thirty
    centimetres" stored as a bare 30 turns a floor into a point, and a determination built
    from points has quietly dropped every inequality its sources stated.

      =, approx, or no comparator on a numerical claim -> a point:   (v, v)
      >=, >                                            -> a floor:   (v, None)
      <=, <                                            -> a ceiling: (None, v)
      between, or a range claim written "a to b"       -> (a, b)

    A bare number is read as a point, so a ceiling stored without `<=` contributes a floor as
    well; the writer therefore refuses a value-supplying numerical row with no comparator.
    STRICTNESS IS NOT MODELLED, deliberately: `>` and `>=` both land as (v, None), because the
    columns carry no open/closed flag and no render surface could show one.

    The NUMBER goes through `to_canonical`, so `1:20` and `5 %` (or `80 cm` and `800 mm`) land on one scale and can be
    compared: this answers "where does this claim sit relative to one written the other way"
    (owner ruling 2026-09-17). Returns None when the figure cannot be placed on a scale.
    """
    raw = (claimed_value or "").strip()
    if not raw:
        return None
    cmp_ = (comparator or "").strip()
    if cmp_ == "between" or claim_type == "range":
        parts = re.split(r"\s+to\s+", raw)
        if len(parts) == 2:
            lo, hi = to_canonical(conn, parts[0], unit), to_canonical(conn, parts[1], unit)
            if lo is not None and hi is not None:
                return (min(lo, hi), max(lo, hi))
        return None
    v = to_canonical(conn, raw, unit)
    if v is None:
        return None
    if cmp_ in (">=", ">"):
        return (v, None)
    if cmp_ in ("<=", "<"):
        return (None, v)
    return (v, v)


def scaled_bounds(conn, extraction_ids):
    """{extraction_id: ((low, high), unit, stated unit)}: each figure's own bounds (`bound_on_scale`), the unit a
    headline of it would be in, and the unit its source stated. A figure that cannot be placed on a scale is left out.
    Read by the engine's held and judged figures and by the `same_case_as` writer."""
    ids = sorted(set(extraction_ids))
    if not ids:
        return {}
    out = {}
    for eid, value, unit, comparator, claim_type in conn.execute(
            "SELECT extraction_id, claimed_value, claimed_unit, comparator, claim_type FROM source_value_extractions "
            f"WHERE extraction_id IN ({','.join('?' * len(ids))})", ids).fetchall():
        bound = bound_on_scale(conn, value, unit, comparator, claim_type)
        if bound is None:
            continue
        kind, stated = unit_kind(conn, unit), (unit or "").strip()
        out[eid] = (bound, canonical_unit(conn, kind) if kind else stated or None, stated)
    return out


#: A name or a unit may not state its own answer: digits, comparator symbols, min/max words. Moved here
#: from `db.py` (which keeps `_VALUE_BEARING = dbcore.VALUE_BEARING`): one definition for both screens.
VALUE_BEARING = re.compile(r"[0-9\u2265\u2264<>=]|\b(min|max|minimum|maximum)\b", re.I)

#: The `terms.domain` values under which lenses, methods and bodies of law are filed, not quantities under
#: determination (T-010). `add-parameter` refuses a term in one of them: promoted, it would become a
#: "parameter" every held source owes a reading for, which the engine determines as a pending cell with a gap
#: for any group named (the stress runs promoted a functional axis and a legal concept in one command each).
#: A JUDGED RULE DECLARED ONCE, in this stated place, as the owner's tenth statement of 2026-11-12 allows a rule
#: held in one place (`grep -n -F "isn't hardcoding necessarily" references/project-standards.md`; it can still be
#: hard-coding if restated, so nothing else types these names): which domains name a lens, a method or a body of
#: law cannot be computed. THE JUDGE is the T-010 task file's reading, not an owner statement; the owner may
#: amend the set. Measured 2026-11-15, the two queries that justify it: `select domain,
#: count(*) from terms group by 1` (each member below is a domain some term carries), and `select distinct
#: t.domain from base_parameters p join terms t using(term_id)` (no live parameter is in any of them).
#: It stays when a parameter states its quantity kind (T-020): the domain is a fact of the term, the kind a
#: fact of the parameter.
NON_QUANTITY_DOMAINS = frozenset({"functional_axis", "population", "medical", "methodology", "legal", "economics"})


def domain_key(domain) -> str:
    """A `terms.domain` as the rule reads it: trimmed, case-folded, hyphen and space as underscore. The column
    is free text (no CHECK, and `add-term --domain` stores any string), so an exact match would let `Legal`,
    ` legal` or `functional-axis` through. A NULL or blank domain is '' and is not in the rule."""
    return (domain or "").strip().casefold().replace("-", "_").replace(" ", "_")

#: The one UPDATE that points a retired determination at the one that replaced it (T-011). `db.py
#: retire-specification --superseded-by` runs it on a row retired earlier; the engine runs it, and emits it, when it
#: writes the determination that follows a retired row of the same cell. (`retire-specification --reason` may also
#: set the pointer in the same statement that retires a live row, when `--superseded-by` is given with it; that
#: statement is the retirement itself.) `updated_at` and `updated_by_session` take the run's stamp and session.
SUPERSEDE_SQL = ("UPDATE specifications SET superseded_by_specification_id=?, updated_at=?, "
                 "updated_by_session=? WHERE specification_id=?")

#: Which figure_role values supply a value to a determination. ONE HOME (migration 077; moved here from
#: `assess_cell`, which imports it back): `gather_sources` filters on it, `gather_extraction_links` grades
#: on it, K01 recomputes the sha from the links this produces, and the writers read it for the comparator rule.
VALUE_SUPPLYING_ROLES = ("claim", "derived")


def limit_side(conn, parameter_id):
    """`higher_is_better` when every figure held for the parameter sets a least value, `lower_is_better` when every one
    sets a most value, else None: the half of the owner's condition for the project saying a direction itself that the
    rows can answer ("only where every rule found sets the limit on the same side", 2026-12-26, OD-187). The figures are
    the live value-supplying quantity rows of sources not superseded, less those a second reader rejected. A point, a
    range, an approximate figure or one with no comparator sets a limit on both sides or on neither, so one such row
    leaves no side; so does a parameter with no such row. Whether a source says the opposite is read, not computed.
    One definition, read by `db.py set-parameter-direction` when it writes and by `assess_cell` every time it computes."""
    sides = {{">=": "higher_is_better", ">": "higher_is_better", "<=": "lower_is_better", "<": "lower_is_better"}.get(c)
             for (c,) in conn.execute(
                 "SELECT x.comparator FROM source_value_extractions x JOIN evidence_sources e ON e.ref_id = x.ref_id "
                 "WHERE x.parameter_id = ? AND x.retired_at IS NULL AND e.superseded_by_ref_id IS NULL "
                 "AND x.extraction_status <> 'contradicted' "
                 f"AND x.figure_role IN ({','.join('?' * len(VALUE_SUPPLYING_ROLES))}) "
                 f"AND x.claim_type IN ({','.join('?' * len(QUANTITY_CLAIM_TYPES))})",
                 (parameter_id, *VALUE_SUPPLYING_ROLES, *QUANTITY_CLAIM_TYPES))}
    return sides.pop() if len(sides) == 1 else None


def judgment_bar(conn, parameter_id, direction):
    """Why the project cannot say `direction` for the parameter itself, else None (OD-187). A `conflicts` row that is
    not withdrawn says groups of disabled people need opposite things of it, so no one direction serves them; a settled
    conflict still says so, hence only RETIRED and SUPERSEDED rows are passed over. Then `limit_side`. One definition,
    read by `db.py set-parameter-direction` when it writes, by `assess_cell` every time it computes and by the
    dashboard when it counts."""
    named = [] if not conn.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='conflicts'").fetchone() else [
        c for (c,) in conn.execute("SELECT conflict_id FROM conflicts WHERE parameter_id = ? AND status NOT IN "
                                   "('RETIRED', 'SUPERSEDED') ORDER BY 1", (parameter_id,))]
    if named:
        return f"{', '.join(named)} records that groups of disabled people need opposite things of this parameter"
    if limit_side(conn, parameter_id) != direction:
        return "not every figure held sets the limit on that side"
    return None


def comparator_refusal(figure_role, claim_type, comparator):
    """The sentence that refuses a value-supplying numerical row with no comparator, else None. One definition
    for `add-extraction` and for `amend-extraction --field figure_role` (a `finding` row amended to `claim`)."""
    if figure_role in VALUE_SUPPLYING_ROLES and claim_type == "numerical" and not comparator:
        return ("a value-supplying numerical row needs --comparator ('=' for a point); a bare number is "
                "read as a point and adds a floor as well as a ceiling")
    return None


def ratio_notation(conn, unit):
    """True when `unit` is a row of `base_units` whose figures are written `a:b` (its `figure_form`)."""
    row = load_units(conn).get((unit or "").strip())
    return row is not None and row.figure_form == "ratio"


def ratio_units(conn, kind=None):
    """The units whose figures are written `a:b` (a row's `figure_form`), of `kind` when one is given."""
    return [u for u, r in load_units(conn).items() if r.figure_form == "ratio" and (kind is None or r.kind == kind)]


def ratio_unit(conn, kind):
    """The first unit of `kind` whose figures are written `a:b`, or None if the kind has none."""
    return next(iter(ratio_units(conn, kind)), None)


def _gradient_like(conn, unit):
    """True when `unit`'s kind has a unit written `a:b`, so a figure `1:12` can be read under any unit of the kind
    (`1:12` under `%` is 8.33 %, as before). Derived from the rows; no kind is named here."""
    row = load_units(conn).get((unit or "").strip())
    return row is not None and _ratio_member(conn, row.kind) is not None


def unit_refusal(unit):
    """The sentence that refuses a `claimed_unit` that is not a bare scale, else None. `dB(A)`, `cd/m2`, `m/min`
    and `min` pass.

    STRUCTURAL TESTS ONLY (rules 7a and 8: no word list). A unit is refused for: a clause separator (`;` or `,`);
    a comparator symbol; a token that is a number standing alone (`per 100 m`: a number in a unit is a quantity
    or a condition, and belongs in `--claimed-value` or its own row); `min`/`max` (or minimum/maximum) as one
    word among others (`ratio max`; the word alone, or inside `m/min`, is a unit); a parenthesis other than a
    one-capital weighting suffix (`dB(A)`, `dB (A)`).

    THE RESIDUAL, plainly: a sentence-like unit with none of these passes this screen (`ratio where steep`). Since
    premise check F27 the writers (db.py add-extraction, amend-extraction) also refuse a unit that is not a row of
    `base_units`, after this screen, which stays structural so that its refusal can name where the condition goes."""
    u = (unit or "").strip()
    if not u:
        return None
    words = u.split()
    # comparator symbols are VALUE_BEARING's own: search what is left once letters and digits are removed
    symbol = VALUE_BEARING.search(re.sub(r"[0-9A-Za-z]", "", u))
    if (re.search(r"[;,]", u) or symbol
            or any(re.fullmatch(r"\d+(?:[.,]\d+)?", w) for w in words)
            or (len(words) > 1 and any(VALUE_BEARING.fullmatch(w) for w in words))
            or ("(" in u and not re.fullmatch(r"[A-Za-z]+\s?\([A-Z]\)", u))):
        return ("a unit names the scale only. Put a number in `--claimed-value`; put a condition in its own row "
                "(`add-extraction --figure-role condition` on the parameter it measures) joined by `--relation "
                "condition_on`; put applicability (new build, alteration, building type) in `--setting`; put "
                "commentary in `--notes`")
    return None


def figure_refusal(conn, value, unit, comparator, claim_type):
    """The sentence that refuses a quantity figure the engine cannot read, else None.

    None when `claim_type` is not in `QUANTITY_CLAIM_TYPES`. Otherwise None only when `bound_on_scale` reads
    the figure AND it is none of: a non-ASCII digit; a slash fraction under a gradient-like unit (one whose kind has
    an `a:b` unit) or no unit (`bound_on_scale` reads `1/12` as 0.083 %, so that is tested first); under a ratio-notation unit, a figure
    that is not `a:b` (a bare `12` is read as 12 %); an inverted gradient ratio (`12:1`, in either end of a range).
    """
    if claim_type not in QUANTITY_CLAIM_TYPES:
        return None
    v, u = (value or "").strip(), (unit or "").strip()
    family = _gradient_like(conn, u)
    ratios = " or ".join(repr(x) for x in (ratio_units(conn, unit_kind(conn, u)) or ratio_units(conn)))   # the units, never kind ids
    if any(ch.isdecimal() and not ch.isascii() for ch in v):
        return "write ASCII digits (0-9): a full-width or other-script digit is not read"
    if re.search(r"\d\s*/\s*\d", v) and (family or not u):
        return ("write a gradient ratio as rise:run (1:12), not 1/12, which the engine reads as a fraction "
                "of the unit (0.083 %)")
    if bound_on_scale(conn, v, u, comparator, claim_type) is None:
        if re.search(r"\d\s*%", v):
            return f"write the number ({v.replace('%', '').strip()}) and put % in --claimed-unit"
        if re.search(r"\d\s+in\s+\d", v):
            return f"write '1 in 12' as 1:12 with --claimed-unit {ratios}"
        if re.search(r"\d,\d", v):
            return "write a decimal comma as a point (30,0 -> 30.0); the digits stay the same"
        if ":" in v and not family:
            return (f"the engine reads an a:b figure only under {ratios} (rise over HORIZONTAL run, a "
                    f"gradient). For another ratio, write the single number when the second term is 1 "
                    f"(4.5:1 -> 4.5, under the row of base_units for that ratio's scale); otherwise put "
                    f"each term in its own row. Where base_units has no row for that scale (a luminance contrast, "
                    f"say), no verb writes base_units: file the figure as a gap with `db.py add-gap` until a "
                    f"tooling PR adds the unit")
        if claim_type == "range":
            return "write a range as 'a to b' (e.g. '0 to 4.8')"
        if not re.search(r"\d", v):
            return ("a number written in words is entered as a numeral and unit, with the source's "
                    "wording in --value-as-written")
        return f"{v!r} with unit {u!r} cannot be placed on any scale"
    if ratio_notation(conn, u):
        canonical = canonical_unit(conn, unit_kind(conn, u))
        for part in re.split(r"\s+to\s+", v):
            if not _RATIO_RE.match(part):
                return (f"under {u!r} write the figure as a:b (1:12): a bare number is read on the scale of "
                        f"{canonical!r}. For a figure the source states in "
                        f"{canonical!r}, use that unit")
            rise, run = (Fraction(x) for x in part.split(":", 1))
            if rise > run:
                return ("an inverted ratio (rise larger than run): write 1:12, and record the "
                        "source's order in --notes")
    return None


def validate_cols(data_keys, whitelist: frozenset, context: str):
    unknown = set(data_keys) - whitelist
    if unknown:
        raise Refusal(
            f"{context}: unknown column(s) {unknown}. "
            f"Permitted: {whitelist}"
        )


# ---------------------------------------------------------------------------
# Join keys — case-folded, because plain equality has already failed here
# ---------------------------------------------------------------------------

def norm_doi(doi):
    """Canonical form for DOI comparison and storage.

    `10.1044/2019_AJA-19-0010` and `10.1044/2019_aja-19-0010` are the SAME DOI and
    were stored as two, in citation_mining against evidence_sources. Case-folded
    they match; to `=` they do not. Any join written with plain equality on a DOI
    is a defect waiting for its second row.
    """
    return None if doi is None else doi.strip().lower()


_DOI_IN_TEXT_RE = re.compile(r"10\.\d{4,9}/[^\s\"'<>()\[\]]+")
_DOI_TRAILING_PUNCT_RE = re.compile(r"[.,;:]+$")


def single_doi_in(text):
    """The one DOI in free prose, or None if it holds zero or more than one.

    DR-2026-09-26 section 2.2(d): a staged candidate's identifier is "the single
    DOI in `locator`" -- `locator` is a sentence ("deposited reference bb0030 in
    REF-01006's Crossref record"), not a DOI field, so this is a regex extraction
    over prose, not a lookup. AMBIGUOUS ON PURPOSE: two DOIs in one locator means
    the writer must say which one with --surfaced-quote instead of guessing.
    Trailing sentence punctuation is stripped; a DOI containing a literal
    trailing '.', ',', ';' or ':' is vanishingly rare, and none of this
    project's stored DOIs do:
    `select doi from evidence_sources where doi glob '*[.,;:]'`.
    """
    matches = [_DOI_TRAILING_PUNCT_RE.sub("", m) for m in _DOI_IN_TEXT_RE.findall(text or "")]
    distinct = {norm_doi(m) for m in matches}
    if len(distinct) != 1:
        return None
    return matches[0]


_CO1_REF = re.compile(r"co1-(\d{2,3})", re.I)


def fold_ref(ref_id):
    """Canonical form for reference-id comparison.

    REF-NNNNN and REF-VERIFIED-NNN are upper-case, and folding to upper case is what
    lets 'ref-00965' find REF-00965. But Co1-NN, the lived-experience namespace
    REF_ID_SHAPE recognises below, is MIXED case, and a blanket .upper() turned it into
    'CO1-NN' -- which matches no stored id and does not even match REF_ID_SHAPE. Every
    caller that folds and then looks the id up (link-admission, add-population-match,
    add-locator, the economics writer) would therefore have refused a genuine Co1 source
    as "not an admitted source". Latent until 2026-09-26 -- no Co1 row is live -- and
    found by review, not by any check. The namespace keeps its own spelling.
    """
    if ref_id is None:
        return None
    ref_id = ref_id.strip()
    m = _CO1_REF.fullmatch(ref_id)
    return f"Co1-{m.group(1)}" if m else ref_id.upper()


# REF-NNNNN is the global id. REF-VERIFIED-NNN are human-verified standards predating
# the DOI pipeline; Co1-NN are lived-experience records (schemas/evidence_source.py).
# Both are RECOGNISED but never MINTED -- they are closed namespaces.
REF_ID_SHAPE = re.compile(r"REF-\d{5}|REF-VERIFIED-\d{3}|Co1-\d{2,3}")

_MINTABLE = re.compile(r"REF-(\d{5})")

# Tables that hold a global reference id and therefore constrain the mint.
#
# DERIVED FROM THE SCHEMA, NEVER LISTED HERE. This was a hardcoded pair
# ("source_locators", "evidence_sources") until 2026-08-27. Two defects, and the
# second is the dangerous one:
#
#   (1) rule 5 -- a list in code is a second home for a fact the schema already
#       states. Any new table carrying a ref_id was silently outside the mint.
#   (2) the loop swallowed OperationalError with `continue`, so after a table
#       RENAME every home vanished, high water fell to 0, and next_ref_id minted
#       REF-00001 -- on top of live data, with no error. A silent wrong answer,
#       which is worse than a crash. Found by adversarial audit before the rename
#       that would have triggered it.
#
# The schema is the single home: any table with a `ref_id` column constrains the mint.
def ref_id_homes(conn) -> tuple:
    """Every table carrying a `ref_id` column, read from the schema."""
    homes = []
    for (name,) in conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'"
    ):
        cols = [r[1] for r in conn.execute('PRAGMA table_info("%s")' % name)]
        if "ref_id" in cols:
            homes.append(name)
    return tuple(sorted(homes))


def ref_id_high_water(conn) -> int:
    """Highest minted REF-NNNNN across EVERY table that holds one.

    CLAUDE.md said for weeks: "mint above the source_locators high-water mark."
    That was INCOMPLETE and would have collided. Measured 2026-08-25:
        source_locators  max REF-00964
        evidence_sources max REF-00970
    Minting at 965 -- exactly what the documented rule produced -- lands on a live
    evidence row. The high-water mark is the UNION, and this function is that rule.

    REFUSES rather than guessing: a database with no ref_id column at all means the
    caller is pointed somewhere unexpected, and returning 0 would mint onto live rows.
    """
    homes = ref_id_homes(conn)
    if not homes:
        raise RuntimeError(
            "ref_id_high_water: no table in this database carries a `ref_id` column. "
            "Refusing to return a high-water mark of 0, which would mint REF-00001 "
            "onto live data. Check GUIDEBOOK_DB_PATH points at the intended database."
        )
    high = 0
    for table in homes:
        for (ref,) in conn.execute(
            'SELECT ref_id FROM "%s" WHERE ref_id IS NOT NULL' % table
        ):
            m = _MINTABLE.fullmatch((ref or "").strip())
            if m:
                high = max(high, int(m.group(1)))
    return high


def next_ref_id(conn) -> str:
    """The next free global reference id.

    COMPUTED, NEVER STORED. A counter table or a `last_ref_id` column would be a
    second home for a fact the reference-id columns already jointly state, which is
    the copy rule 5 forbids. There is no allocator and there should not be one.
    """
    return "REF-%05d" % (ref_id_high_water(conn) + 1)


# ---------------------------------------------------------------------------
# The refusal record (T-088) — what a writer said no to, kept beside the batch that met it.
# ---------------------------------------------------------------------------

# What CLAUDE.md section 7 says `scratchpad/CURRENT` holds. No path separator, so a stem can never leave `scratchpad/`.
SESSION_STEM = re.compile(r"session_\d{4}-\d\d-\d\d[\w.-]*", re.ASCII)

# A flag whose NAME carries one of these WORDS (split on `-` and `_`, any case) has a secret for its value. Whole words, not
# substrings: `--tokens 5`, `--author` and `--pass-id` (real flags) are not secrets. `p` is `-p`.
#: HISTORY ONLY: the five zero-width characters migrations 156 and 159 spelled (U+200B, U+200C, U+200D, U+2060, U+FEFF).
#: No writer reads it: blank is blank_chars() below (T-078), and migration 161 replaced 156's CHECKs with that set. Test
#: T078-30 still pins committed migration 159's spelling to it.
ZERO_WIDTH = "\u200b\u200c\u200d\u2060\ufeff"

#: The tier from which an evidence source belongs to the regulatory stratum: governance/tier-system.md rows T4 to T6
#: (an international standard, a national framework, a code). It applies the ratified tier definition; it sets none.
#: Read by db.py (R3's locator refusals, code currency, the `context` lens basis and its warning) and by
#: scripts/audit/research_batch_dod.py and scripts/audit/code_value_identity_audit.py.
REGULATORY_FROM_TIER = 4

#: The identity row that is a scope marker, not a group (its own display_name says "scope marker"; OD-31: "ALL leaves
#: the identity lens"). No column of base_taxonomy_identity marks it (its category, 'general', holds groups too), so
#: this is its one home until T-056 retires it; read by the context-basis refusal, the writer's warning, the maps'
#: proposals and scripts/audit/code_value_identity_audit.py.
SCOPE_MARKER_IDENTITY = "ALL"

@functools.lru_cache(maxsize=None)
def blank_chars() -> frozenset:
    """THE ONE DEFINITION OF A BLANK CHARACTER (T-078 repair): every code point of Unicode category Cc (controls), Cf
    (format: soft hyphen, zero-width and bidi marks, invisible operators), Zs, Zl, Zp (separators), plus the two
    letters that render as nothing, U+2800 BRAILLE PATTERN BLANK and U+3164 HANGUL FILLER. A text made only of these
    says nothing. Migration 160's triggers spell the same set (test T078-40 pins it). Computed once, on first use."""
    import unicodedata
    return frozenset(c for c in map(chr, range(0x110000))
                     if unicodedata.category(c) in ("Cc", "Cf", "Zs", "Zl", "Zp")) | frozenset("\u2800\u3164")


def is_blank(text) -> bool:
    """True when `text` is None or holds only `blank_chars()`."""
    return not text or all(c in blank_chars() for c in text)


def is_session_stem(text) -> bool:
    """The shape of a stored session: `session_` and a name, no `.md` (session_stem) and nothing blank in it. No
    sibling table's CHECK states a shape; this is read from the live stems, every one of which starts `session_`."""
    return isinstance(text, str) and text.startswith("session_") and len(text) > len("session_") \
        and not text.endswith(".md") and not any(c in blank_chars() or c.isspace() for c in text)

_SECRET_WORDS = frozenset("token secret passwd password passphrase pwd credential credentials auth authorization key "
                          "apikey pat bearer cookie p".split())

_NOT_PATH = r"(?<![\w/.:~-])"      # a private path is rewritten only where a path STARTS: never inside a URL or a word
_SCRUBS = (                         # (pattern, replacement), applied in this order to every stored string
    (re.compile(r"(?<![\w/.:~-])/tmp/claude-\d+/-[^/\s'\"]*(?:/[0-9a-f]{8}-[0-9a-f-]{27})?"), "<scratch>"),
    (re.compile(r"(\bhttps?://)[^/\s@'\"]+@"), r"\1<redacted>@"),
    (re.compile(r"(\bhttps?://[^\s?'\"<>]*)\?[^\s'\"<>]*"), r"\1?<redacted>"),
    (re.compile(r"(\bauthorization\s*[:=]\s*)(?:[A-Za-z]+\s+)?[^\s'\"]+", re.I), r"\1<redacted>"),
    (re.compile(r"(\bbearer\s+)[^\s'\"]+", re.I), r"\1<redacted>"),
    (re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+"), "<email>"),
    (re.compile(_NOT_PATH + r"(?:/home/[^/\s'\"\\]+|/Users/[^/\s'\"\\]+|/root(?![\w-])|[A-Za-z]:\\Users\\[^\\\s'\"]+|~[A-Za-z_][\w.-]*)"), "~"),
)


def _secret_flag(tok):
    """Whether `tok` is a flag (`--api_key`, `--auth=`, `-p`) whose value is a secret."""
    return tok.startswith("-") and bool(_SECRET_WORDS & set(re.split(r"[-_]", tok.lstrip("-").partition("=")[0].lower())))


def _secrets(argv):
    """The values the secret-named flags of `argv` carry (`--x v` and `--x=v`)."""
    out = set()
    for i, tok in enumerate(argv):
        if _secret_flag(tok):
            name, eq, val = tok.partition("=")
            nxt = argv[i + 1] if i + 1 < len(argv) else ""
            out.add(val if eq else ("" if nxt.startswith("-") else nxt))
    return out - {""}


def _scrub(text, secrets=()):
    """Nothing private reaches a line a pull request publishes (the repository is public and `scratchpad/` is committed).
    ONE function for argv, sentence and db: every redacted VALUE wherever it recurs, URL queries and userinfo, an
    Authorization or Bearer value, an email address, this repository's root (relative), a home or harness path (only
    where a path starts: `https://x/home/y`, `/var/root/x` and `/root-dir` are left alone)."""
    t = str(text)
    for v in sorted(secrets, key=len, reverse=True):
        t = re.sub(r"(?<!\w)" + re.escape(v) + r"(?!\w)", "<redacted>", t)
    t = re.sub(_NOT_PATH + re.escape(str(REPO_ROOT)) + r"(/|(?![\w.-]))", lambda m: "" if m.group(1) == "/" else ".", t)
    for pat, repl in _SCRUBS:
        t = pat.sub(repl, t)
    return t


def _flag_value(argv, flag):
    """The LAST value `--flag V` or `--flag=V` gives in `argv` (argparse takes the last), or None. Any prefix of `flag`
    counts, as argparse allows (`--s`): the smallest one argparse could accept, so a record is never missed. Whether it
    IS the flag is the caller's to check (`record_refusal` compares the value with the running session)."""
    found = None
    for i, tok in enumerate(argv):
        name, eq, val = tok.partition("=")
        if name.startswith("--") and name != "--" and flag.startswith(name):
            found = val if eq else (argv[i + 1] if i + 1 < len(argv) else None)
    return found


def append_line(path, text):
    """Append `text` as one line to `path`, starting a new line first when the file does not end with one (an interrupted
    write must not glue the next record onto its stump). Bytes that are not UTF-8 are written as `\\udcXX` escapes."""
    with open(path, "ab+") as fh:
        lead = b""
        if fh.seek(0, 2):
            fh.seek(-1, 2)
            lead = b"" if fh.read(1) == b"\n" else b"\n"
        fh.write(lead + text.encode("utf-8", "backslashreplace") + b"\n")


def record_refusal(script, argv, sentence, session=None, db=None, issue_key=None):
    """Keep one writer refusal in `scratchpad/<running session>/refusals.jsonl`; never raises.

    Called at every place a writer says no, before it exits, so the sentence (the only record of what the batch held
    and could not write) outlives the terminal. The session's command log keeps a hash of the output, not the words.
    Captured only when the call's session IS the running one (`scratchpad/CURRENT`, a `session_YYYY-MM-DD-...` stem
    whose folder exists under that exact name, CLAUDE.md section 7): a test or probe refusing under another session
    would otherwise fill the batch's record with fixtures. `session` and `db` are what the caller's argparse parsed
    (argparse takes abbreviations of any length); without them the argv is scanned for the smallest prefix argparse
    could accept.

    WHAT IS STORED, because the file is committed to a public repository (rule 6): `refusal_id` (a uuid: the key a
    disposition names, since two refusals can share a `ts`), `ts` (to the microsecond), `session`, `script`, `verb`
    (db.py's subcommand, else the script's own name), `argv` and `sentence` (both through `_scrub`) and `db` (a
    repository-relative path, else `<outside-repo>/<file name>`). No output, no environment, no user name. The stage,
    tables, rule ids and signature of a refusal are derived by its reader, never stored (rule 8).

    With `issue_key`, what happened is not a writer's refusal and owes no disposition (a retrieval that came back
    blocked): the line goes to `issues.jsonl` beside it, in the shape db.py load-issues reads.
    """
    try:
        argv = [str(a) for a in argv]
        stem = session_stem((REPO_ROOT / "scratchpad" / "CURRENT").read_text(encoding="utf-8-sig").strip())
        given = session if session is not None else _flag_value(argv, "--session")
        if not SESSION_STEM.fullmatch(stem) or session_stem(str(given)) != stem:
            return
        secrets = _secrets(argv)
        if issue_key:
            line = {"issue_key": issue_key, "ts": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ"),
                    "session": stem, "tool": script, "message": _scrub(sentence, secrets),
                    "command": " ".join(_scrub(a, secrets) for a in argv), "held_back": None}
            append_line(REPO_ROOT / "scratchpad" / stem / "issues.jsonl", json.dumps(line, ensure_ascii=False))
            return
        shown = db if db is not None else (_flag_value(argv, "--db") or db_path())
        try:
            shown = Path(str(shown)).resolve().relative_to(REPO_ROOT).as_posix()
        except (ValueError, OSError):
            shown = "<outside-repo>/" + re.split(r"[\\/]", str(shown))[-1]
        line = {"refusal_id": uuid.uuid4().hex, "ts": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S.%f"),
                "session": stem, "script": script,
                "verb": argv[0] if script == "scripts/db.py" and argv else Path(script).stem,
                "argv": [_scrub(a, secrets) for a in argv], "sentence": _scrub(sentence, secrets), "db": shown}
        append_line(REPO_ROOT / "scratchpad" / stem / "refusals.jsonl", json.dumps(line, ensure_ascii=False))
    except Exception:   # noqa: BLE001 -- the refusal's own message and exit are the product; the record is a courtesy
        return


def run_recorded(script, main):
    """Run `main()` and keep, through `record_refusal`, what the script said when it failed: the message it exited with,
    or the last unindented line it wrote to stderr before a non-zero exit, or the exception. Then it fails exactly as it
    would have. For a script that says no in many places and takes no --session of its own (migrate_db.py often gets
    none, emit_batch_sql.py has none): without the flag, the running session (`scratchpad/CURRENT`) is the one that met
    it. A --selftest is not a failure met."""
    real, kept = sys.stderr, io.StringIO()

    class Tee:
        def write(self, text):
            kept.write(text)
            return real.write(text)

        def __getattr__(self, name):
            return getattr(real, name)
    said, sys.stderr = None, Tee()
    try:
        return main()
    except SystemExit as exc:
        lines = [ln for ln in kept.getvalue().splitlines() if ln[:1].strip()]
        said = exc.code if isinstance(exc.code, str) else lines[-1] if exc.code and lines else None
        raise
    except Exception as exc:
        said = f"{type(exc).__name__}: {exc}"
        raise
    finally:
        sys.stderr = real
        if said and "--selftest" not in sys.argv:
            session = _flag_value(sys.argv[1:], "--session")
            current = REPO_ROOT / "scratchpad" / "CURRENT"
            if session is None and current.is_file():
                session = current.read_text(encoding="utf-8-sig", errors="replace").strip()
            record_refusal(script, sys.argv[1:], said.strip(), session=session)


class RecordingArgumentParser(argparse.ArgumentParser):
    """An ArgumentParser whose usage error is kept like any other refusal, then said as argparse says it (same words,
    same exit 2). The vocabularies are the schema's own CHECK, so `--category NEW-ONE` is a refusal to park, not noise.
    Sub-parsers are this class too (`add_subparsers` builds `type(self)`)."""

    def error(self, message):
        parts = Path(sys.argv[0]).resolve().parts
        script = "/".join(parts[len(parts) - 1 - parts[::-1].index("scripts"):]) if "scripts" in parts else parts[-1]
        record_refusal(script, sys.argv[1:], message)
        super().error(message)


# ---------------------------------------------------------------------------
# Refusal helpers — the CLI's value is that it REFUSES, and a refusal is only
# trustworthy if its vocabulary is the live one.
# ---------------------------------------------------------------------------

def columns(conn, table: str) -> list:
    """The table's real column names, read from the live schema."""
    return [r[1] for r in conn.execute('PRAGMA table_info("%s")' % table)]


def stamp_for(conn, table: str, session: str) -> dict:
    """Audit columns THIS table actually has, filled in.

    NOT every table carries created_at/created_by_session. `source_locators` carries
    NEITHER -- it is a pre-reset stash whose rows predate the audit convention. A
    writer that assumes the stamp is universal fails at INSERT with "table X has no
    column named created_at", which is how this function came to exist: the Act-2
    rehearsal refused all 8 writes for exactly that reason, and the refusal was mine,
    not the data's.

    Derive from the schema; never assume the convention holds.
    """
    have = set(columns(conn, table))
    return {k: v for k, v in audit(session).items() if k in have}


def exists(conn, table: str, column: str, value) -> bool:
    """Is `value` a live key in table.column? The FK check a CLI does before writing."""
    if value is None:
        return False
    row = conn.execute(
        'SELECT 1 FROM "%s" WHERE "%s" = ? LIMIT 1' % (table, column), (value,)
    ).fetchone()
    return row is not None


def single_key(conn, table: str):
    """The name of `table`'s single-column declared primary key, else None (no key, or a key of several columns)."""
    pk = [c[1] for c in conn.execute('PRAGMA table_info("%s")' % table) if c[5]]
    return pk[0] if len(pk) == 1 else None


def read_cell(conn, table: str, column: str, row_key):
    """The text cell a translation pointer names: (text, key, None), or (None, None, why it does not resolve).

    ONE RULE for resolving `translations.source_*` (T-049), read by the three translation verbs and by
    translation_pointer_audit alike. The table and the column are looked up in the live schema, so any text cell
    of any table can be pointed at provided the table has a single-column declared primary key (`single_key`;
    never a rowid, which a table without an integer key can renumber on a rebuild). The cell must be text and not
    blank. `key` is the row's key as the table stores it, as text, so `019` and `19` name one row once.
    """
    if not conn.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (table,)).fetchone():
        return None, None, f"{table!r} is not a table of this database"
    if column not in {c[1] for c in conn.execute('PRAGMA table_info("%s")' % table)}:
        return None, None, f"{table!r} has no column {column!r}"
    pk = single_key(conn, table)
    if pk is None:
        return None, None, (f"{table!r} has no single-column primary key, so a row of it cannot be pointed at "
                            f"(never by rowid)")
    row = conn.execute('SELECT typeof("%s"), "%s", "%s" FROM "%s" WHERE "%s" = ?' % (column, column, pk, table, pk),
                       (row_key,)).fetchone()
    if row is None:
        return None, None, f"{table!r} has no row {pk} = {row_key!r}"
    if row[0] != "text" or not row[1].strip():
        return None, None, (f"{table}.{column} at {pk} = {row_key!r} is "
                            f"{'blank' if row[0] == 'text' else row[0]}, not text")
    return row[1], str(row[2]), None


def live_vocab(conn, table: str, column: str) -> set:
    """The set of values a column actually holds today.

    DERIVED, NEVER LISTED IN CODE. A hardcoded vocabulary in the CLI would be a
    second home for a fact the table already states (rule 5) and would drift the
    first time doctrine adds a value -- the §2(b) defect. Where a vocabulary has
    no table (a status enum), point at the guard that owns it in
    scripts/emit_data_migration.py (ENUM_GUARDS / RANGE_GUARDS) rather than
    copying its members here.

    A refusal built on this is only as good as the corpus: on an EMPTY table it
    returns the empty set and would refuse everything. Callers must therefore
    treat an empty vocabulary as "unconstrained", not as "nothing is valid" --
    `check_vocab` below does exactly that, and says so.
    """
    return {r[0] for r in conn.execute(
        'SELECT DISTINCT "%s" FROM "%s" WHERE "%s" IS NOT NULL' % (column, table, column)
    )}


def _strip_sql_line_comments(sql: str) -> str:
    """Drop `-- ...` line comments from a DDL fragment, respecting quoted strings.

    Found 2026-09-13: `check_values` below pulled quoted values out of the raw CHECK
    text without removing `-- explanatory prose` comments first, so a comment fragment
    that happened to contain an apostrophe (`the document's...`) or that simply sat
    before a real quoted value on the next line was captured as if it were a
    vocabulary member -- 8 of `processing_blocked_reason`'s 9 "values" were comment
    text, not data. The comments also embed bare parens ("(DR 3.1)"), which truncated
    check_values' own `[^)]*` scan early and silently dropped the tail of the
    vocabulary (`tool` in verification_method); stripping the comment text removes
    those stray parens too, so the caller's paren-scan reaches the real close.

    A `--` INSIDE a quoted string literal is data, not comment syntax, and must
    survive (a legitimate vocabulary value could contain it) -- so this walks the
    fragment tracking single-quote string state rather than regexing line by line.
    SQL's own escape for an embedded quote is a doubled `''`, which is tracked here
    so the second quote of an escape is never mistaken for the string's end.
    """
    out = []
    in_string = False
    i, n = 0, len(sql)
    while i < n:
        ch = sql[i]
        if in_string:
            out.append(ch)
            if ch == "'":
                if i + 1 < n and sql[i + 1] == "'":
                    out.append(sql[i + 1])
                    i += 2
                    continue
                in_string = False
            i += 1
            continue
        if ch == "'":
            in_string = True
            out.append(ch)
            i += 1
            continue
        if ch == "-" and i + 1 < n and sql[i + 1] == "-":
            j = sql.find("\n", i)
            i = n if j == -1 else j  # leave the newline for the next pass to append
            continue
        out.append(ch)
        i += 1
    return "".join(out)


def check_values(conn, table: str, column: str) -> set:
    """The value set a column's own CHECK constraint declares, or empty if none.

    EMPTY MEANS "NO VOCABULARY DECLARED", and callers act on that by permitting
    anything -- so a parse failure that returns empty disables the guard silently.
    Both the plain `c IN (...)` and the nullable `c IS NULL OR c IN (...)` forms are
    read; a third form would need adding here, not working around at the call site.

    THE SCHEMA IS THE SINGLE HOME OF A CLOSED VOCABULARY. `source_locators.status`
    declares CHECK(status IN ('REFERENCE-ONLY','PROMOTED','RETIRED')) in the table
    definition; listing those three in this file would be a second home (rule 5) and
    would drift the first time a migration changes them. Read the declaration.

    Found by walking into it: the Act-2 rehearsal passed status='UNVERIFIED' -- a
    legitimate value of a DIFFERENT column (search_candidates.locator_status) -- and
    got `CHECK constraint failed` from SQLite, which is correct but tells the caller
    nothing about what WOULD be accepted. A refusal that cannot name the alternative
    is a worse tool than hand SQL.
    """
    row = conn.execute(
        "SELECT sql FROM sqlite_master WHERE type='table' AND name=?", (table,)
    ).fetchone()
    if not row or not row[0]:
        return set()
    # THE NULLABLE FORM COUNTS. This read only `CHECK (c IN (...))` until 2026-09-10,
    # and 16 of the 108 live vocabularies are written `CHECK (c IS NULL OR c IN (...))`
    # -- among them evidence_sources.scope, the discriminator the ratified tier is
    # derived from. For all sixteen this returned the empty set, and check_declared's
    # `if allowed and ...` treats empty as NO CONSTRAINT, so the CLI's vocabulary
    # refusal was silently OFF for every one of them.
    #
    # The defect is the conflation in this function's own docstring -- "or empty if
    # none" -- between "the column declares no vocabulary" and "I could not parse the
    # one it declares". A reader that cannot tell those apart reports the second as the
    # first, which is how a guard comes to permit anything while looking like it reads
    # the schema (CLAUDE.md §4: "Vocabularies come from the schema, not a list in
    # code"). It read the schema for 92 of 108 and guessed for the rest.
    ddl = _strip_sql_line_comments(row[0])
    # AN OPTIONAL OPENING PAREN AFTER `IS NULL OR`, added 2026-09-13. Migration 078
    # writes `CHECK (c IS NULL OR (c IN (...) AND sibling IS NOT NULL))` -- the only way
    # SQLite lets an ALTER TABLE ADD COLUMN require a value and its warrant together,
    # since a table-level CHECK cannot be added that way. Without the `\(?` this reader
    # returned the empty set for that column, and an empty set means "no vocabulary
    # declared", which `check_declared` treats as UNCONSTRAINED -- the guard silently off,
    # which is the exact failure this function's own docstring records. Deliberately
    # narrow: it still requires the CHECK to OPEN by naming this column, so a constraint
    # belonging to a different column cannot be mistaken for this one's vocabulary.
    m = re.search(
        r"CHECK\s*\(\s*(?:%s\s+IS\s+NULL\s+OR\s+)?\(?\s*%s\s+IN\s*\(([^)]*)\)"
        % (re.escape(column), re.escape(column)), ddl, re.I)
    if not m:
        return set()
    return {v.strip().strip("'\"") for v in m.group(1).split(",") if v.strip()}


def check_expression(conn, table: str, column: str) -> str:
    """The raw CHECK expression a column declares, or None if it declares none.

    `check_values` above answers "which values does this column permit", and can only
    answer it for CHECKs written as a closed `IN (...)` list. A CHECK can also declare
    a SHAPE rather than a set -- `gaps.status` declares
    `CHECK(status LIKE 'OPEN%' OR status LIKE 'CLOSED%')` -- and for those
    `check_values` returns the empty set, which its own docstring warns means
    "no vocabulary declared" to every caller that reads it.

    A checker that wants to assert the column's own rule, whatever shape it is in, asks
    for the EXPRESSION and evaluates it in SQL. That is strictly derived: whatever the
    schema declares is what gets asserted, and a migration that changes the declaration
    changes the assertion in the same commit. It replaces the pattern rule 8 names
    outright -- a list maintained alongside the thing it describes, where the list and
    the thing drift and only the list is checked. Measured 2026-09-18: test_db_integrity
    B06 kept a 12-value tuple for this column, narrower than the LIKE form the column
    itself declares, and turned red on a value the writer and the schema both accepted.
    """
    row = conn.execute(
        "SELECT sql FROM sqlite_master WHERE type='table' AND name=?", (table,)
    ).fetchone()
    if not row or not row[0]:
        return None
    ddl = _strip_sql_line_comments(row[0])
    # Balanced-paren scan from each `CHECK (` that mentions this column, so a CHECK
    # containing its own parens (a LIKE disjunction, a nested AND) is returned whole.
    # A regex with `[^)]*` truncates those at the first inner `)` -- which is exactly
    # the bug the `\(?` patch above works around for one migration's shape.
    for m in re.finditer(r"CHECK\s*\(", ddl, re.I):
        depth, i = 1, m.end()
        while i < len(ddl) and depth:
            depth += (ddl[i] == "(") - (ddl[i] == ")")
            i += 1
        expr = ddl[m.end():i - 1].strip()
        if re.search(r"\b%s\b" % re.escape(column), expr):
            return expr
    return None


def check_declared(conn, table: str, column: str, value, context: str):
    """Refuse a value the column's CHECK constraint would reject, naming the set."""
    allowed = check_values(conn, table, column)
    if allowed and value not in allowed:
        raise Refusal(
            "%s: %s.%s does not accept %r. The schema's own CHECK declares: %s. "
            "Pass one of them. Nothing was written."
            % (context, table, column, value, sorted(allowed)))


# THE THREE LENSES (owner 2026-08-28, the medical lens deleted 2026-11-16; CHECK relaxed to "at least one" by D-0182): each lens
# column, the registry its real FK points into, and that registry's key. `assess_cell.LENS_COLUMNS` is this dict, and `db._LENS_COLUMNS`
# is this same object (test_icf_hierarchy HI-0 asserts `is`).
LENS_COLUMNS = {
    "identity_code": ("base_taxonomy_identity", "identity_code"),
    "icf_code": ("base_icf", "icf_code"),
    "needs_code": ("access_needs", "need_code"),
}


def icf_key(code):
    """One key for an ICF code or span however it is typed: a hyphen, an em dash, a hyphen with spaces or an en dash with spaces
    all become the unspaced en dash the stored ranges use (`b750\u2013b789`)."""
    return re.sub(r"\s*[-\u2010-\u2015\u2212]\s*", "\u2013", (code or "").strip())


def family_sql(conn, col):
    """`(code, then every code below it)` for a lens column, one `?` for the code. A lens HAS a hierarchy when its registry carries
    `parent_code` (identity: T-055; ICF: OD-75, migration 167): derived from the schema, never listed (rule 8), so the access-need
    lens is flat because `access_needs` has no such column, and a database that predates the column reads every code as its own
    family. A cell keyed on a code gathers the figures linked to that code or to any code below it. UNION, so a cycle ends.
    One home for `assess_cell._lens_clause`, `db.py cell-status` and the derivation-handshake audit."""
    table, key = LENS_COLUMNS[col]
    if "parent_code" not in columns(conn, table):
        return "(SELECT ? AS code)"
    return (f"(WITH RECURSIVE family AS (SELECT ? AS code UNION SELECT c.{key} FROM {table} c "
            f"JOIN family f ON c.parent_code = f.code) SELECT code FROM family)")


LENS_ORDER = ("identity_code", "icf_code", "needs_code")


def lens_families(conn, lens):
    """{lens column: the cell's code and its descendants} for each lens the cell states (a code with nothing below it is its own
    family)."""
    return {col: {r[0] for r in conn.execute("SELECT code FROM " + family_sql(conn, col), (lens[col],))}
            for col in LENS_COLUMNS if lens.get(col)}


def lens_differs(row, lens, families):
    """True when `row` (a gate or a gap) names a code in a lens the cell states that is not the cell's: outside the cell's code and
    its descendants (`families`, from `lens_families`). A parent's cell gathers its descendants' figures, so a gate on a descendant
    reaches it. One home for the engine, `db.py cell-status` and the derivation-handshake audit."""
    cols = row.keys()
    return any(c in cols and row[c] and lens.get(c) and row[c] not in families.get(c, ()) for c in LENS_ORDER)


def question_shows(conn, question, lens, families):
    """True when an open QUESTION is shown on the cell `lens` (owner, 2026-12-28, OD-204: only on the answers for the group
    it was raised for). One naming no group shows everywhere. Otherwise it names the cell's code or a descendant of it, or
    a code the owner has tied to it (`identity_need_icf`, state `stated`). `identity_icf_map` is not read: it is frozen
    (OD-77). Display only: a gate that caps a cell, and a gap, still go by `lens_differs`."""
    if lens_differs(question, lens, families):
        return False
    cols = question.keys()
    named = {c: question[c] for c in LENS_ORDER if c in cols and question[c]}
    if not named or any(code in families.get(c, ()) for c, code in named.items()):
        return True
    try:
        ties = [dict(zip(LENS_ORDER, row)) for row in conn.execute(
            "SELECT identity_code, icf_code, need_code FROM identity_need_icf "
            "WHERE state = 'stated' AND retired_at IS NULL")]
    except sqlite3.OperationalError:      # an engine test fixture without the table: no ties
        return False
    return any(any(tied.get(c) == code for c, code in named.items())
               and any(tied[c] in families.get(c, ()) for c in LENS_ORDER) for tied in ties)


def check_identity_live(conn, code, context: str):
    """Refuse an identity code that has been retired (deprecated), naming the successor to use instead (T-054).

    A retired code is not newly stated: a writer given one is pointed at the access need or identity code that
    carries it, read from whichever successor column is set. A code the registry does not hold is not this
    function's business (the existence check says so). Tolerates a database that predates the successor columns."""
    try:
        r = conn.execute("SELECT status, superseded_by_need, superseded_by_identity FROM base_taxonomy_identity "
                         "WHERE identity_code = ?", (code,)).fetchone()
    except sqlite3.OperationalError:
        return
    if r is None or r[0] != "deprecated":
        return
    use = (f"the access need {r[1]!r} (--needs / a need lens)" if r[1]
           else f"the identity code {r[2]!r}" if r[2] else "the live code that replaced it")
    raise Refusal(f"{context}: identity code {code!r} is deprecated, so nothing is newly stated against it. Use {use} "
                  f"instead. Nothing was written.")


def fk_declared(conn, table: str, column: str, value, context: str, remedy: str = ""):
    """Refuse a value no row satisfies the column's own FOREIGN KEY, naming the target.

    The derived sibling of check_declared above, and added for the same reason. A writer
    that gates one named column by hand -- `if field == "root_ref_id": ...` -- is the
    field-by-field shape rule 8 forbids: it protects the column someone remembered and
    silently admits every other foreign key that becomes writable later. This reads
    PRAGMA foreign_key_list, so it is a no-op on a column that declares no FK and arms
    itself the day a migration gives one, with nothing to update here.

    WHY IT IS CHECKED HERE AND NOT LEFT TO SQLITE. `PRAGMA foreign_keys` is off by
    default on a fresh connection, so a bad reference can land silently; and even when it
    is on, the IntegrityError names the constraint rather than the value, which is not a
    refusal an operator can act on.
    """
    if value is None:
        return
    for f in conn.execute('PRAGMA foreign_key_list("%s")' % table):
        parent, from_col, to_col = f[2], f[3], f[4]
        if from_col != column:
            continue
        to_col = to_col or "rowid"
        if conn.execute('SELECT 1 FROM "%s" WHERE "%s"=?' % (parent, to_col),
                        (value,)).fetchone():
            if parent == "base_taxonomy_identity":
                check_identity_live(conn, value, context)
            return
        raise Refusal(
            "%s: %s.%s=%r has no matching row in %s.%s. A reference must point at "
            "something this project actually holds.%s Nothing was written."
            % (context, table, column, value, parent, to_col,
               " List the codes with `%s`." % remedy if remedy else ""))


# Read-only connections reused by schema_choices, keyed on the RESOLVED db path.
_CHOICES_CONNS: dict = {}


def schema_choices(table: str, column: str):
    """argparse `choices=` READ FROM THE COLUMN'S OWN CHECK (CLAUDE.md rule 8).

    Twenty `choices=` lists in db.py restated a vocabulary the schema already declares.
    Each was a second home, and one had already drifted: `--verification-method` was
    missing `direct-render` for as long as that value had existed, so the CLI refused a
    value the schema admits -- the safe-looking direction of the failure, which is why
    nobody noticed. The comment added when it was fixed said "the schema is the authority
    (CLAUDE.md section 4), so the CLI's list was the thing out of date", and then kept the
    list.

    WHY choices AT ALL, rather than deleting it and validating only at runtime: `--help`
    and shell completion read it, and a refusal that arrives before the command runs is
    cheaper for an operator than one that arrives after. Deriving keeps the affordance and
    removes the drift, which is the whole of rule 8 in one function.

    RETURNS None RATHER THAN RAISING when the schema cannot be read -- a missing or
    unreadable database must not make `db.py --help` fail, and the vocabulary is not lost
    by returning None: `check_declared()` refuses the same values at write time, with a
    better message. Degraded, never wrong.
    """
    # ONE CONNECTION PER PROCESS, NOT ONE PER CALL, and the measurement is why. This
    # opened, queried and closed its own read-only connection every time. A fresh SQLite
    # connection's first query forces a parse of the whole schema -- 77 tables and 20
    # views -- so the call costs 2.28 ms where connect+close alone is 0.03 ms.
    #
    # db.py builds its argparse tree in main(), and that tree contains 23 schema_choices
    # calls, so EVERY db.py invocation paid 62.6 ms before doing anything -- about 35% of
    # `db.py --help` (0.178 s wall), including subcommands that never touch the column in
    # question. The research sessions in this repo run db.py 60-136 times each, so it was
    # 3.4-7.7 seconds per session of pure startup. Through one shared connection the same
    # 23 calls cost 6.8 ms; cached, 4.6 ms.
    #
    # KEYED ON THE RESOLVED PATH, so the GUIDEBOOK_DB_PATH semantics db_path() provides
    # survive: point the variable at a scratch copy and the next call opens that file
    # instead of reusing the canonical handle. Read-only throughout, so a stale handle
    # cannot write anything; the worst case is a vocabulary read before a migration in
    # the same process, which is what the degraded-never-wrong contract above already
    # covers by returning None.
    conn = _cached_ro_conn()
    if conn is None:
        return None
    try:
        return sorted(check_values(conn, table, column)) or None
    except sqlite3.Error:
        return None


def _cached_ro_conn():
    """The one shared read-only connection `schema_choices`/`schema_range` reuse, or None.

    Keyed on the resolved path (see `schema_choices`'s docstring for the measurement that
    justifies caching at all): pointing `GUIDEBOOK_DB_PATH` at a scratch copy opens that
    file on the next call rather than reusing the canonical handle.
    """
    key = str(db_path())
    conn = _CHOICES_CONNS.get(key)
    if conn is None:
        try:
            conn = sqlite3.connect("file:%s?mode=ro" % key, uri=True)
        except sqlite3.Error:
            return None
        _CHOICES_CONNS[key] = conn
    return conn


def schema_range(table: str, column: str):
    """argparse `choices=` for a column whose CHECK is a `BETWEEN lo AND hi` shape.

    `schema_choices` above reads only a closed `IN (...)` list; a `BETWEEN` CHECK is a
    shape `check_values` returns nothing for. RC2 (DR-2026-09-26-recurring-defect-shapes-
    remediation.md section 3) found `--target-tier choices=range(1, 7)` mirroring
    `search_executions.target_tier`'s `BETWEEN 1 AND 6` with no derived form to replace it
    — this is that form, on the same cached-connection, degraded-never-wrong contract as
    `schema_choices`. Returns None (never raises) when the column declares no CHECK, or a
    CHECK that is not a `col BETWEEN lo AND hi` shape, or the database cannot be read.
    """
    conn = _cached_ro_conn()
    if conn is None:
        return None
    try:
        expr = check_expression(conn, table, column)
    except sqlite3.Error:
        return None
    if not expr:
        return None
    # search, not match/fullmatch: a nullable column's CHECK reads
    # "col IS NULL OR col BETWEEN lo AND hi" — the BETWEEN clause is a substring, not
    # the whole expression, and NULL is handled by argparse's own default=None.
    m = re.search(r'"?%s"?\s+BETWEEN\s+(-?\d+)\s+AND\s+(-?\d+)' % re.escape(column),
                  expr, re.I)
    if not m:
        return None
    return range(int(m.group(1)), int(m.group(2)) + 1)


def check_vocab(conn, table: str, column: str, value, context: str):
    """Refuse a value outside the live vocabulary -- unless there is no vocabulary yet.

    THE EMPTY-CORPUS CASE IS THE WHOLE SUBTLETY. `economics_entries` and
    `case_studies` hold 0 rows, so their vocabularies are empty and every value is
    "unknown". Refusing on that would make the first legitimate write impossible --
    the CLI stalling the next batch against its own tooling, which is the failure
    mode this consolidation was warned about in both directions. So: empty
    vocabulary means unconstrained, and the write proceeds.
    """
    # THE SCHEMA'S CHECK WINS WHERE ONE EXISTS. Live rows are a SAMPLE of a
    # vocabulary, not the vocabulary. Measured 2026-08-25:
    # search_candidates.disposition declares OUT-OF-SCOPE in its CHECK and no live
    # row uses it -- a live-rows refusal would have rejected a legitimate value and
    # stalled the next batch against its own tooling. Ask the declaration first.
    declared = check_values(conn, table, column)
    if declared:
        if value not in declared:
            raise Refusal(
                "%s: %s.%s does not accept %r. The schema's own CHECK declares: %s. "
                "Pass one of them. Nothing was written." % (context, table, column, value, sorted(declared)))
        return

    vocab = live_vocab(conn, table, column)
    if not vocab:
        return          # no corpus yet; the first writer defines the vocabulary
    if value not in vocab:
        raise Refusal(
            "%s: %r is not in the live vocabulary of %s.%s, which is %s. "
            "If this value is legitimately new, it is a doctrine change -- add it "
            "in a migration with its justification, not as a CLI argument."
            % (context, value, table, column, sorted(vocab))
        )


def declared_jurisdictions() -> set:
    """The codes `base_jurisdictions` holds: the one declared jurisdiction vocabulary.

    Read through its own read-only connection on GUIDEBOOK_DB_PATH (the canonical file when
    unset), so no writer's call site threads a connection through. A database below
    the migration that creates the table has no such table, and that is a Refusal, never an empty set: an empty
    vocabulary would refuse every code or (read the other way) admit every one, and either
    reading hides that the migrations were not applied. No caller catches it into a pass.
    """
    conn = _cached_ro_conn()
    try:
        if conn is None:
            raise sqlite3.OperationalError("cannot open %s" % db_path())
        return {r[0] for r in conn.execute("SELECT jurisdiction_code FROM base_jurisdictions")}
    except sqlite3.Error as exc:
        raise Refusal(
            "the declared jurisdiction vocabulary is the table base_jurisdictions, which "
            "could not be read from %s (%s). Apply the migrations with "
            "`python3 scripts/migrate_db.py`. Nothing was written." % (db_path(), exc))


def jurisdiction_declared(value) -> bool:
    """Is `value` a code `base_jurisdictions` holds? The same vocabulary
    `check_jurisdiction` refuses against, read without refusing, for a reader that needs
    to name the rows of another home (lang_jur_map) the declared vocabulary does not
    admit -- `db.py coverage` reports those rather than counting them as owed."""
    return value in declared_jurisdictions()


def check_jurisdiction(value, context: str):
    """Refuse a jurisdiction code `base_jurisdictions` does not hold (I7).

    WHY NOT check_declared. No `jurisdiction` column carries a CHECK or a foreign key, so
    the schema declares nothing for check_declared to read, and check_vocab's live-rows
    fallback would admit any value already written -- including the undeclared ones this
    exists to stop. The declared vocabulary is the table, and the blocking gate that
    enforces it on the database, `scripts/audit/jurisdiction_db_vocabulary.py`, reads the
    same table through `declared_jurisdictions()`. This is that gate moved to the moment of
    writing: before it, every writer accepted any string and the audit found it after it
    landed.

    ONE HOME: the members come from the table (rule 8). A code is admitted with
    `db.py add-jurisdiction`, not by editing a file. A code no row holds, such as a country's
    former two-letter code, is refused as undeclared.

    WHICH WRITERS CALL IT mirrors which tables the audit FAILS on: every table with a
    `jurisdiction` column except those in the audit's EXEMPT, CANDIDATE_TABLES and
    REPORT_ONLY sets (each with its reason, in the audit; not restated here). As of
    2026-10-01 no db.py writer sets jurisdiction on an excluded table, so there is nothing
    to exclude; re-derive by reading those sets against `grep -n jurisdiction scripts/db.py`.

    NULL passes: a search or a source scoped to no jurisdiction is a legitimate state.

    A CASE OR SPACING VARIANT IS REFUSED, NOT FOLDED. `'es'` names Spain, but stored codes
    are compared exactly -- by the audit, and by add-code-lead's duplicate check, which
    keys on (jurisdiction, standard_name) -- so a folded-on-write `'es'` would be a second
    spelling of one jurisdiction only for whichever writer forgot to fold. Refusing keeps
    one spelling in the corpus and tells the operator which one; a blank is refused for
    the same reason (the audit reads `''` as an undeclared code, not as NULL).
    """
    if value is None:
        return
    declared = declared_jurisdictions()
    if value in declared:
        return
    gate = "scripts/audit/jurisdiction_db_vocabulary.py"
    folded = str(value).strip().upper()
    if not folded:
        raise Refusal(
            "%s: a blank jurisdiction is not an absence -- it is stored as '' and read as "
            "an undeclared code. Omit the flag for a row scoped to no jurisdiction. "
            "Nothing was written." % context)
    if folded in declared:
        good = folded
        raise Refusal(
            "%s: jurisdiction %r is not a declared spelling; write %r. Codes are stored "
            "exactly as base_jurisdictions holds them and compared "
            "exactly (by %s, and by add-code-lead's duplicate check), so a case or "
            "spacing variant would be a second spelling of one jurisdiction. "
            "Nothing was written." % (context, value, good, gate))
    raise Refusal(
        "%s: jurisdiction %r is not held by base_jurisdictions, the "
        "vocabulary the blocking check %s gates the database against. Declared: %s. If "
        "it is a real jurisdiction the project now holds evidence for, admitting it is "
        "an owner decision: record it in references/project-standards.md, then "
        "`db.py add-jurisdiction --approval-ref <that heading>`; if it is not, the value "
        "is mis-filed. Nothing was written."
        % (context, value, gate, sorted(declared)))


# ---------------------------------------------------------------------------
# WHICH TABLES A SESSION MAY WRITE — DERIVED, NOT CURATED
# ---------------------------------------------------------------------------
# THE LIST THAT USED TO LIVE HERE WENT BLIND EIGHT TIMES. Its own comments recorded
# seven: evidence_source_authors (where the 2026-08-19 author fabrication happened, so
# the repair had to be hand-written through the same channel the fabrication entered
# by), source_locators, observed_terms/term_adjudications, terms,
# base_parameters/specifications, the medical-lens tables (deleted 2026-11-16) with their
# two crossing maps, and extraction_relations. The eighth was found on 2026-09-13 by an audit and
# then immediately reproduced: the orchestrator added `specification_extraction_links`
# in migration 077 and did not add it here — while reading the comment that recorded
# the previous seven. Four further tables had been writable and invisible for longer
# (connections, connection_targets, conflicts, bpc_metadata, gap_mining,
# item_audit_runs, supersession_check).
#
# WHAT THAT COSTS, precisely, because it is silent. `emit_batch_sql.py` diffs only the
# tables this names, and reports "no delta — nothing to emit" when it finds none.
# Reproduced 2026-09-13: a `gap_mining` row written through `db.py add-gap-mining` —
# the sanctioned writer, on the sanctioned path — was captured as NOTHING, and the
# session was told nothing had happened. The migration path is the ONLY route into the
# canonical database, so a table this list cannot see is a table whose rows cannot be
# committed.
#
# THE PREVIOUS FIX WAS THE WRONG SHAPE. Consolidating two copies into one constant
# (2026-08-25) stopped the CLI and the capture tool disagreeing WITH EACH OTHER. It did
# nothing about the list disagreeing with `db.py`'s actual write surface, which is
# where every one of the eight failures lived. The comment above the consolidation
# claimed "a table cannot again be writable by one and unknown to the other"; four
# tables were already in exactly that state when it was written.
#
# SO THE SET IS DERIVED FROM THE WRITERS. `_writer_tables()` reads the modules that
# write — scripts/db.py and scripts/assess/assess_cell.py — and takes every table named
# by an INSERT. Verified 2026-09-13 that neither module builds a table name
# dynamically, so a literal scan is complete rather than approximate. The failure mode
# inverts: a new table is captured the moment something can write it, and a table can
# only escape by being argued into NOT_CAPTURED below.
#
# ORDER IS DERIVED TOO, and that fixed a live defect the hand list carried: it placed
# `evidence_population_match` (index 8) ahead of `gaps` (index 13), which it references
# via gap_id. The list is replayed in order, so a batch touching both would have
# emitted the child before the parent. Latent only because they had not been co-emitted
# — CLAUDE.md rule 4's "treat a 0-row object as unproven, not clean", inside this
# module's own load-bearing list.

#: Tables a writer touches that must NOT be captured into a batch migration, each with
#: the reason it is excluded. This is the ONLY hand-maintained half, and the burden of
#: proof now sits here: a table is captured unless someone argues it out.
NOT_CAPTURED = {
    "data_migrations": "migrate_db.py's own ledger — written BY the replay, never in it",
    "sqlite_sequence": "SQLite internal; AUTOINCREMENT state, maintained by the engine",
}

_INSERT_RE = re.compile(r'INSERT\s+(?:OR\s+\w+\s+)?INTO\s+"?(\w+)"?', re.I)

#: The modules that write rows a session captures. Paths are relative to scripts/.
_WRITER_MODULES = ("db.py", "assess/assess_cell.py")


_DELETE_RE = re.compile(r'DELETE\s+FROM\s+"?(\w+)"?', re.I)


def _writer_tables(pattern=_INSERT_RE) -> set:
    """Every table a sanctioned writer INSERTs into (or, with _DELETE_RE, deletes from),
    read from the writers themselves."""
    here = os.path.dirname(os.path.abspath(__file__))
    found = set()
    for rel in _WRITER_MODULES:
        path = os.path.join(here, rel)
        try:
            with open(path, encoding="utf-8") as fh:
                found |= set(pattern.findall(fh.read()))
        except OSError:
            # A writer module that cannot be read is a real problem, but this module is
            # imported by the CLI itself; raising here would make every db.py invocation
            # fail on an unrelated missing file. Report by omission and let the selftest
            # catch it, which it does by asserting the result is non-empty.
            continue
    return found


def governing_refs(conn, specification_id) -> list:
    """The sources a determination rests on, read from the junction.

    ONE ACCESS PATH FOR ONE FACT. `specifications.governing_refs` holds the same
    ref_ids as a JSON array, and that copy is frozen history: twelve committed data
    migrations INSERT it, so rule 3 makes it undroppable, and rule 5's sequence for a
    column that cannot be dropped is writer-retire, reader-retire, NULL forward. A row
    written after that retirement carries NULL there, so a reader still parsing the
    JSON sees [] and its gate stops firing without going red -- which is precisely how
    the Tier-3-alone gate broke after migration 093 did this for convergence.

    The `role` filter is not decoration: `specification_source_links.role` carries a
    CHECK admitting only 'governing' today, and without the filter these two
    definitions agree only until a second role exists. Verified 2026-09-21 against all 8 live rows: the junction
    under role='governing' reproduces the JSON exactly.
    """
    return [r[0] for r in conn.execute(
        "SELECT ref_id FROM specification_source_links "
        "WHERE specification_id = ? AND role = 'governing' ORDER BY ref_id",
        (specification_id,))]


#: The convergence roles that count a source as evidence for an answer; 'down_weighted' and 'discounted' record how it
#: was weighed, not that the answer rests on it.
EVIDENCE_AXIS_ROLES = ("clinical", "co1", "co2")


def unverified_behind(conn, parameter_id, governing, cited, figure_ids, shows_value) -> set:
    """The sources an answer RESTS ON that are not VERIFIED: the one meaning of `specifications.has_unverified_sources`
    (GAP-1144), read by the engine that writes it and by the check that holds it.

    An answer rests on: `governing`, the sources whose figures it is taken from; `cited`, the sources its convergence
    record counts as evidence (`EVIDENCE_AXIS_ROLES`: a proxy's direction findings, a supporting study); where a value is
    shown, the source the parameter's direction was read from, which decides which figure that is; and the work a
    governing figure (`figure_ids`) is rooted in. A source that was gathered and set aside is none of these: it stays
    in the provenance junction with its reason, and saying an answer rests on it would be false."""
    refs = set(governing) | set(cited)
    if shows_value and "direction_ref_id" in columns(conn, "base_parameters"):
        refs |= {r[0] for r in conn.execute(
            "SELECT direction_ref_id FROM base_parameters WHERE parameter_id = ?", (parameter_id,))}
    ids = list(figure_ids)
    if ids and "root_ref_id" in columns(conn, "source_value_extractions"):
        refs |= {r[0] for r in conn.execute(
            f"SELECT root_ref_id FROM source_value_extractions WHERE extraction_id IN ({','.join('?' * len(ids))})", ids)}
    refs = sorted(refs - {None})
    return {r[0] for r in conn.execute(
        f"SELECT ref_id FROM evidence_sources WHERE ref_id IN ({','.join('?' * len(refs))}) "
        "AND COALESCE(verification_status, '') <> 'VERIFIED'", refs)} if refs else set()


def determinations_resting_on(conn, ref_id) -> list:
    """The LIVE determinations that rest on source `ref_id`, as sorted, distinct
    (junction, specification_id) pairs. Empty when none does.

    A determination rests on a source through one of three junctions:
    `specification_source_links` (the governing set, the one access path governing_refs
    above reads), `convergence_sources` (the weighing the specification's
    `convergence_id` points at) and `specification_extraction_links` (every extraction of the
    parameter, graded by the part it played, which reaches a source that only confirmed or
    measured). They are named here because they ARE the pointer;
    pipeline-contract.yaml has no table-to-stage map to derive them from.

    LIVE means `retired_at IS NULL`. A retired specification is history, not the cell's
    answer, and retire-specification is the remedy a caller's refusal names -- counting
    retired rows would make that remedy do nothing and the refusal permanent. A
    convergence counts only through a live specification that points at it.

    Callers refuse to move a source a determination stands on (supersede-source).
    """
    return sorted({tuple(r) for r in conn.execute(
        "SELECT 'specification_source_links', l.specification_id "
        "FROM specification_source_links l "
        "JOIN specifications s ON s.specification_id = l.specification_id "
        "WHERE l.ref_id = ? AND s.retired_at IS NULL "
        "UNION "
        "SELECT 'convergence_sources', s.specification_id "
        "FROM convergence_sources c "
        "JOIN specifications s ON s.convergence_id = c.convergence_id "
        "WHERE c.ref_id = ? AND s.retired_at IS NULL "
        "UNION "
        "SELECT 'specification_extraction_links', l.specification_id "
        "FROM specification_extraction_links l "
        "JOIN source_value_extractions x ON x.extraction_id = l.extraction_id "
        "JOIN specifications s ON s.specification_id = l.specification_id "
        "WHERE x.ref_id = ? AND s.retired_at IS NULL",
        (ref_id, ref_id, ref_id))})


def live_determinations_linked(conn, extraction_id, *, governing_only=False, proxy_only=False) -> list:
    """The LIVE determinations that carry extraction `extraction_id` in their provenance
    (`specification_extraction_links`), as sorted specification ids. Empty when none does.

    The row-level counterpart of `determinations_resting_on`, which answers for a source. Every
    extraction of a parameter is linked when a determination is written, graded by the part it
    played; a figure whose live lens links do not carry every code the cell states is linked
    `excluded` with the reason "not stated in this cell's lens (...)" (T-019, so that K02 holds). So
    "linked" means "an extraction of this parameter", NOT "read for this answer": a figure added to
    or amended under the parameter later is linked to every live cell of it, in or out of its lens.
    `governing_only` narrows it to the rows
    that supplied the value; `proxy_only` to determinations that rest on a proxy inference, the
    only ones whose marker reads `confirms` edges. LIVE means `retired_at IS NULL`, as there.
    """
    return [r[0] for r in conn.execute(
        "SELECT DISTINCT l.specification_id FROM specification_extraction_links l "
        "JOIN specifications s ON s.specification_id = l.specification_id "
        "WHERE l.extraction_id = ? AND s.retired_at IS NULL "
        + ("AND l.role = 'governing' " if governing_only else "")
        + ("AND s.rests_on_proxy_inference = 1 " if proxy_only else "")
        + "ORDER BY 1", (extraction_id,))]


def writable_tables(conn) -> list:
    """Tables a session may write, in an order safe to replay: parents before children.

    Takes a connection because the ORDER is a property of the live schema, not of this
    module. A hardcoded order is a second home for the FK graph (rule 5) and is what
    carried the evidence_population_match-before-gaps defect.
    """
    live = {t for (t,) in conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table'")}
    named = _writer_tables()
    # A writer may name a view (specification_extraction_links): the rows land where that view's INSTEAD OF
    # trigger inserts them, so those are the tables to capture.
    for view, sql in conn.execute(
            "SELECT t.tbl_name, t.sql FROM sqlite_master t JOIN sqlite_master v "
            "ON v.name = t.tbl_name AND v.type = 'view' WHERE t.type = 'trigger'"):
        if view in named:
            named |= set(_INSERT_RE.findall(sql))
    wanted = (named & live) - set(NOT_CAPTURED)

    # Kahn's algorithm over the FK graph restricted to `wanted`. Self-references
    # (base_parameters.merged_into) are skipped: a row pointing at its own table is an
    # intra-table ordering question, not a table-level one, and counting it would make
    # the graph falsely cyclic.
    deps = {t: set() for t in wanted}
    for t in wanted:
        for fk in conn.execute('PRAGMA foreign_key_list("%s")' % t):
            parent = fk[2]
            if parent != t and parent in wanted:
                deps[t].add(parent)

    ordered, remaining = [], dict(deps)
    while remaining:
        ready = sorted(t for t, d in remaining.items() if not (d & set(remaining)))
        if not ready:
            # A genuine cycle. Emit the rest alphabetically so capture still happens and
            # the caller is told, rather than silently dropping tables — losing rows is
            # the failure this whole module exists to prevent.
            ordered.extend(sorted(remaining))
            break
        ordered.extend(ready)
        for t in ready:
            remaining.pop(t)
    return ordered


def deletable_tables(conn) -> set:
    """Tables a sanctioned writer DELETEs from -- derived exactly as writable_tables is.

    ADDED 2026-09-26. The capture path (scripts/research/emit_batch_sql.py) was additive
    only, and rightly refuses by default to turn a row missing from a scratch into a
    DELETE: that is usually a stale copy. But db.py has writers that delete on purpose,
    and an additive-only capture made such a write unshippable. (unlink-admission was the
    first; since T-050 it retires the edge in place and deletes nothing, so
    search_admissions is no longer in this set and --allow-delete refuses it by itself.)
    emit_batch_sql renders a DELETE only
    for a table in this set AND named by the operator (--allow-delete), so the default
    stays additive and nothing here is a list maintained beside the writers.
    """
    live = {t for (t,) in conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table'")}
    return (_writer_tables(_DELETE_RE) & live) - set(NOT_CAPTURED)


# WRITABLE_TABLES and TABLES are GONE, deliberately. Both were module-level constants,
# and a constant is exactly what let a snapshot of the write surface drift from the
# write surface eight times. `writable_tables(conn)` needs a connection, so a caller
# cannot hold a stale copy without noticing it is holding one.


def _selftest() -> int:
    """Prove the pieces that have already failed in this repository.

    Run: python3 scripts/dbcore.py --selftest
    """
    fails, examined = [], []

    def check(name, cond, detail=""):
        examined.append(name)
        print(("  [%s] %s" % ("PASS" if cond else "FAIL", name)) + (("  " + detail) if detail and not cond else ""))
        if not cond:
            fails.append(name)

    print("dbcore selftest")

    # The DOI case-drift that produced two identities for one source.
    check("norm_doi folds the drift that actually happened",
          norm_doi("10.1044/2019_AJA-19-0010") == norm_doi("10.1044/2019_aja-19-0010"))
    check("norm_doi passes None through", norm_doi(None) is None)
    check("fold_ref normalises whitespace and case", fold_ref("  ref-00965 ") == "REF-00965")
    check("fold_ref keeps the Co1 namespace's own spelling, and it still matches REF_ID_SHAPE",
          fold_ref(" co1-07") == "Co1-07" and bool(REF_ID_SHAPE.fullmatch(fold_ref("CO1-07"))),
          "got %r -- an upper-cased Co1 id matches no stored row" % fold_ref(" co1-07"))

    # The amendment trailer and its guard.
    check("append_dated_note appends one dated, attributed line and keeps the text",
          append_dated_note("old text  ", "AMENDED", "sess-x", "why", "2026-09-26 10:00")
          == "old text || AMENDED 2026-09-26 by sess-x: why")
    check("append_dated_note starts cleanly on an empty column",
          append_dated_note(None, "V", "s", "d", "2026-09-26 10:00") == " || V 2026-09-26 by s: d")
    try:
        require_reason("   ", "subject-x")
        check("require_reason refuses a blank reason", False, "no Refusal raised")
    except Refusal as exc:
        check("require_reason refuses a blank reason", "subject-x" in str(exc))
    check("require_reason returns the stripped reason",
          require_reason("  because  ", "s") == "because")

    # The mint rule. Build the exact live shape: the stash's high-water mark BELOW
    # a live evidence row. The old one-table rule returns a colliding id here.
    mem = sqlite3.connect(":memory:")
    mem.execute("CREATE TABLE source_locators (ref_id TEXT)")
    mem.execute("CREATE TABLE evidence_sources (ref_id TEXT)")
    mem.executemany("INSERT INTO source_locators VALUES (?)", [("REF-00964",), ("REF-VERIFIED-001",)])
    mem.executemany("INSERT INTO evidence_sources VALUES (?)", [("REF-00970",), ("Co1-07",)])
    got = next_ref_id(mem)
    check("next_ref_id spans BOTH ref-id homes, not just the stash", got == "REF-00971",
          "got %s -- the one-table rule would give REF-00965, which is a live evidence row" % got)
    check("closed namespaces are never minted from",
          ref_id_high_water(mem) == 970)

    # A fixture schema missing a table must not crash the mint.
    bare = sqlite3.connect(":memory:")
    bare.execute("CREATE TABLE evidence_sources (ref_id TEXT)")
    bare.execute("INSERT INTO evidence_sources VALUES ('REF-00042')")
    check("a missing ref-id home is skipped, not fatal", next_ref_id(bare) == "REF-00043")

    check("REF_ID_SHAPE accepts every live shape",
          all(REF_ID_SHAPE.fullmatch(x) for x in ("REF-00965", "REF-VERIFIED-011", "Co1-07")))
    check("REF_ID_SHAPE refuses a per-slug local label",
          not REF_ID_SHAPE.fullmatch("RAP-04"))

    # check_jurisdiction (I7): every declared member passes, read from base_jurisdictions
    # rather than typed here; the ruled rejected spelling refuses naming its replacement.
    def _jur_refusal(v):
        try:
            check_jurisdiction(v, "selftest")
        except Refusal as exc:
            return str(exc)
        return None
    _declared = declared_jurisdictions()
    _bad = [v for v in sorted(_declared) if _jur_refusal(v)]
    check("check_jurisdiction admits every base_jurisdictions member, and NULL",
          bool(_declared) and not _bad and _jur_refusal(None) is None, "refused %s" % _bad)
    check("check_jurisdiction refuses a code no row holds (the former two-letter UK)",
          bool(_jur_refusal("UK")) and "UK" not in _declared)

    # single_doi_in (RC1, DR-2026-09-26 2.2d): the identifier a staged candidate is
    # checked against is extracted from free prose, not a typed field.
    check("single_doi_in extracts the one DOI in a sentence",
          single_doi_in("deposited reference bb0030 in 10.1016/j.dialog.2026.100342's "
                        "Crossref record") == "10.1016/j.dialog.2026.100342")
    check("single_doi_in strips trailing sentence punctuation",
          single_doi_in("see 10.3390/ijerph18062953.") == "10.3390/ijerph18062953")
    check("single_doi_in returns None on zero DOIs", single_doi_in("no identifier here") is None)
    check("single_doi_in returns None on two DISTINCT DOIs (ambiguous)",
          single_doi_in("10.1000/a and 10.2000/b") is None)
    check("single_doi_in is not confused by one DOI repeated (not ambiguous)",
          single_doi_in("10.1000/a, also 10.1000/a") == "10.1000/a")

    # The write path must never be pointed at the committed blob by default in a
    # scratch run; and is_canonical must be able to say so.
    check("is_canonical identifies the committed database", is_canonical(CANONICAL_DB))
    check("is_canonical is False for a scratch path", not is_canonical("/tmp/scratch-xyz.db"))

    # THE CAPTURE SET, DERIVED. The assertion this replaces checked that the hand list
    # started with "evidence_sources" and contained "source_locators" -- which is to say
    # it verified the shape of a snapshot, and passed on every one of the eight occasions
    # the snapshot was missing a live table. These assert the properties that actually
    # matter, against the live schema.
    _st_con = sqlite3.connect("file:%s?mode=ro" % CANONICAL_DB, uri=True)
    try:
        _tbls = writable_tables(_st_con)
        check("writable_tables() is non-empty", bool(_tbls))
        check("writable_tables() covers every table a writer INSERTs into",
              not ((_writer_tables()
                    & {t for (t,) in _st_con.execute(
                        "SELECT name FROM sqlite_master WHERE type='table'")})
                   - set(NOT_CAPTURED) - set(_tbls)))
        # Parents before children, so a replay in this order never violates an FK. This
        # is the property the hand list silently broke (evidence_population_match ahead
        # of gaps, which it references via gap_id).
        _pos = {t: i for i, t in enumerate(_tbls)}
        _viol = [f"{t} before {fk[2]}" for t in _tbls
                 for fk in _st_con.execute('PRAGMA foreign_key_list("%s")' % t)
                 if fk[2] != t and fk[2] in _pos and _pos[fk[2]] > _pos[t]]
        check("writable_tables() is FK-ordered: every parent precedes its children",
              not _viol, "; ".join(_viol))
        check("every NOT_CAPTURED entry states a reason",
              all(isinstance(v, str) and v.strip() for v in NOT_CAPTURED.values()))
        _del = deletable_tables(_st_con)
        check("deletable_tables() is a subset of the capture set, and no longer holds search_admissions "
              "(unlink-admission retires in place, T-050: a table nothing deletes from is refused by --allow-delete)",
              "search_admissions" not in _del and _del <= set(_tbls),
              "got %s" % sorted(_del))
    finally:
        _st_con.close()

    # The packed database: the one unpacking path, on throwaway pairs.
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / "data").mkdir()
        (Path(tmp) / ".git").mkdir()
        db = Path(tmp) / "data" / "t.db"
        one, two, three = b"one " * 20000, b"two " * 20000, b"three " * 20000

        def kept():
            return {p.read_bytes() for p in db.parent.glob("t.db.replaced-*")}

        def move_packed(raw):
            packed_path(db).write_bytes(pack_bytes(raw))

        db.write_bytes(one)
        pack_db(db)
        first = packed_path(db).read_bytes()
        check("pack_bytes is deterministic: mtime 0 and the same bytes for the same input",
              first == pack_bytes(one) and first[4:8] == b"\0\0\0\0")
        pack_db(db)
        check("packing unchanged content leaves the packed file alone",
              packed_path(db).read_bytes() == first)
        check("the stamp is in the git directory, not beside the database",
              (Path(tmp) / ".git" / "t.db.stamp").exists() and not Path(f"{db}.stamp").exists())
        db.unlink()
        unpack_db(db)
        check("a missing database is unpacked", db.read_bytes() == one)
        move_packed(two)
        unpack_db(db)
        check("a moved packed file replaces an unchanged database, keeping no copy",
              db.read_bytes() == two and not kept())
        db.write_bytes(b"written here")
        os.utime(packed_path(db), ns=(1, 1))
        unpack_db(db)
        check("a changed database is left alone while the packed file holds what it held, rewritten or not",
              db.read_bytes() == b"written here" and not kept())
        move_packed(three)
        unpack_db(db)
        db.write_bytes(b"written again")
        move_packed(one)
        unpack_db(db)
        check("each changed database a new packed file overtakes is kept under its own name",
              db.read_bytes() == one and kept() == {b"written here", b"written again"})

    # A question is shown only on the answers for its group (OD-204).
    ties = sqlite3.connect(":memory:")
    ties.execute("CREATE TABLE identity_need_icf (identity_code TEXT, need_code TEXT, icf_code TEXT, state TEXT, "
                 "retired_at TEXT)")
    ties.execute("INSERT INTO identity_need_icf VALUES ('BLIND', 'A-NOSIGHT', 'b210', 'stated', NULL), "
                 "('MOB', 'A-X', 'd450', 'pending', NULL)")
    cell = lambda **k: (k, {c: (v,) for c, v in k.items()})                     # noqa: E731
    shows = lambda asked, on: question_shows(ties, asked, *on)                  # noqa: E731
    check("a question about one group does not show on another group's answer in a different lens",
          not shows({"identity_code": "BLIND"}, cell(icf_code="d450"))
          and not shows({"icf_code": "d450"}, cell(identity_code="BLIND")))
    check("it shows on its own group's answer, across a tie the owner stated, and everywhere when it names none",
          shows({"identity_code": "BLIND"}, cell(identity_code="BLIND"))
          and shows({"identity_code": "BLIND"}, cell(icf_code="b210"))
          and shows({"needs_code": "A-NOSIGHT"}, cell(identity_code="BLIND"))
          and shows({}, cell(needs_code="A-X")))
    check("a tie nobody has stated links nothing", not shows({"identity_code": "MOB"}, cell(icf_code="d450")))
    ties.close()

    # DERIVED, never written by hand. The first draft of this line hardcoded "12"
    # over 11 assertions -- CLAUDE.md §2(b)'s exact defect, in the selftest of the
    # module written to end duplicated facts. Count the list.
    print("EXAMINED: %d assertion(s)" % len(examined))
    print("SELFTEST: %s" % ("PASS" if not fails else "FAIL — " + ", ".join(fails)))
    return 0 if not fails else 1


if __name__ == "__main__":
    import sys as _sys
    if "--selftest" in _sys.argv:
        raise SystemExit(_selftest())
    if "--db-at" in _sys.argv:
        db_at(*_sys.argv[_sys.argv.index("--db-at") + 1:][:2])
    elif "--unpack" in _sys.argv:
        unpack_db()
    else:
        print(__doc__)
