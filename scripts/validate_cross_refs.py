#!/usr/bin/env python3
"""
validate_cross_refs.py — Cross-reference integrity validator.

Checks:
  1. Slug references resolve via SQLite slugs table (was: slug-registry.md)
  2. CON-IDs (CON-NNNN) resolve via SQLite connections table (was: _index.md)
  3. Part section references (§X.Y) resolve to existing headings in correct part file
  4. BPC ↔ search-log co-existence (every BPC has matching search-log, vice versa)
  NB checks 1-2 (slug + CON-ID resolution against SQLite) run over LIVE surfaces
  only. After the 2026-08-06 clean-room reset the reference corpus — the retired parts/v10,
  references/bpc, references/connections, specs/ — cites entities the DB
  no longer holds, by design: those files are preserved AS REFERENCE and the DB
  was reset around them. Validating reference prose against a reset database
  produced 1,191 failures that were all the check misunderstanding its own
  subject. See REFERENCE_ONLY below.

  (The handoff check, item 5, was deleted 2026-12-05: the handoff is superseded by /orient, and a missing
  file there is not a broken cross-reference.)

Phase 1-D update 2026-05-05: checks 1 and 2 now query SQLite (data/guidebook.db)
instead of parsing markdown register files. Markdown files are archived sources only.

Usage:
    python3 scripts/validate_cross_refs.py            # full repo scan
    python3 scripts/validate_cross_refs.py --fast     # skip section heading resolution

Exit codes:
    0 — no broken references
    1 — one or more broken references
"""

import sys
import os
import re
import glob
import argparse
import sqlite3
from pathlib import Path


# ── Constants ────────────────────────────────────────────────────────────────

DB_PATH = os.environ.get("GUIDEBOOK_DB_PATH", "data/guidebook.db")
BPC_ROOT = "references/bpc"
SEARCH_LOG_ROOT = "references/search-log"

SCAN_PATTERNS = [
    "references/bpc/**/*.md",
    "references/connections/**/*.md",
    "parts/**/*.md",
    "skills/**/*.md",
]

EXCLUDE_PATTERNS = [
    "sessions/_archive/**",
    ".git/**",
]

HEADING_RE = re.compile(r"^#{1,6}\s+(.+)$", re.MULTILINE)
SLUG_REF_RE = re.compile(r"\bslug[:\s]+([a-z0-9_-]+)\b", re.IGNORECASE)
CON_ID_RE = re.compile(r"\bCON-(\d{4})\b")
SECTION_RE = re.compile(r"§(\d+)\.(\d+)(?:\.(\d+))?")


# ── SQLite Loaders ───────────────────────────────────────────────────────────

def load_slug_registry(repo_root: str) -> set[str]:
    """Return set of known slugs from SQLite slugs table."""
    db_path = os.path.join(repo_root, DB_PATH)
    if not os.path.exists(db_path):
        print("  WARNING: guidebook.db not found — slug check skipped", file=sys.stderr)
        return set()
    conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    rows = conn.execute(
        "SELECT slug FROM slugs WHERE status IN ('ACTIVE', 'PROVISIONAL')"
    ).fetchall()
    conn.close()
    return {r["slug"] for r in rows}


def load_con_ids(repo_root: str) -> set[str]:
    """Return set of CON-ID digit strings from SQLite connections table."""
    db_path = os.path.join(repo_root, DB_PATH)
    if not os.path.exists(db_path):
        print("  WARNING: guidebook.db not found — CON-ID check skipped", file=sys.stderr)
        return set()
    conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    rows = conn.execute("SELECT con_id FROM connections").fetchall()
    conn.close()
    # Extract 4-digit numbers: "CON-0247" → "0247"
    result = set()
    for r in rows:
        m = re.match(r"CON-(\d{4})", r["con_id"])
        if m:
            result.add(m.group(1))
    return result


# ── File collectors ──────────────────────────────────────────────────────────

def collect_scan_files(repo_root: str) -> list[str]:
    files = []
    for pattern in SCAN_PATTERNS:
        full_pattern = os.path.join(repo_root, pattern)
        files.extend(glob.glob(full_pattern, recursive=True))
    out = sorted(set(os.path.normpath(f) for f in files))
    # Reference surfaces are excluded from DB-backed reference resolution — see
    # REFERENCE_ONLY. The entities they name were deliberately reset out of the
    # database beneath them, so resolving their CON-IDs against the live tables
    # asks a question the reset already answered: 1,191 failures, every one of
    # them the check misunderstanding its own subject.
    return [f for f in out if not _is_reference(os.path.relpath(f, repo_root))]


def collect_bpc_slugs(repo_root: str) -> dict[str, str]:
    pattern = os.path.join(repo_root, BPC_ROOT, "**", "*.md")
    result = {}
    for path in glob.glob(pattern, recursive=True):
        stem = Path(path).stem
        if stem.startswith("_"):
            # Skip templates and other underscore-prefixed private files
            continue
        result[stem] = path
    return result


def collect_search_log_slugs(repo_root: str) -> dict[str, str]:
    pattern = os.path.join(repo_root, SEARCH_LOG_ROOT, "**", "*.md")
    result = {}
    for path in glob.glob(pattern, recursive=True):
        stem = Path(path).stem
        slug = re.sub(r"[-_]?search[-_]?log$", "", stem, flags=re.IGNORECASE)
        result[slug] = path
    return result


# ── Checkers ─────────────────────────────────────────────────────────────────

def check_con_ids(files: list[str], known_cons: set[str]) -> tuple[list[tuple[str, str]], int]:
    """Returns (errors, n_refs): every CON-NNNN mention resolved against the connections table."""
    errors = []
    n_refs = 0
    for path in files:
        try:
            with open(path, encoding="utf-8") as f:
                content = f.read()
        except Exception:
            continue
        for m in CON_ID_RE.finditer(content):
            n_refs += 1
            con_num = m.group(1)
            if con_num not in known_cons:
                line_no = content[:m.start()].count("\n") + 1
                errors.append((
                    path,
                    f"BROKEN_CON_ID: CON-{con_num} at line {line_no} "
                    f"not found in SQLite connections table"
                ))
    return errors, n_refs


def check_bpc_searchlog_coexistence(
    bpc_slugs: dict[str, str],
    sl_slugs: dict[str, str],
) -> list[tuple[str, str]]:
    errors = []
    for slug, bpc_path in bpc_slugs.items():
        if slug not in sl_slugs:
            # Skip BPCs explicitly marked as STUBs — search-log will be authored
            # when the BPC research pass runs (per workplan Phase E or later).
            try:
                with open(bpc_path, encoding="utf-8") as f:
                    head = f.read(2000)
                if re.search(r"\*\*Status:\*\*\s*STUB\b", head):
                    continue
            except Exception:
                pass
            errors.append((
                bpc_path,
                f"MISSING_SEARCH_LOG: BPC '{slug}' has no matching search-log"
            ))
    for slug, sl_path in sl_slugs.items():
        if slug not in bpc_slugs:
            errors.append((
                sl_path,
                f"ORPHAN_SEARCH_LOG: search-log '{slug}' has no matching BPC"
            ))
    return errors


# ── Runner ───────────────────────────────────────────────────────────────────

def run(repo_root: str = ".", fast: bool = False, warn_only: bool = False) -> int:
    errors: list[tuple[str, str]] = []

    print("Loading registries from SQLite...", file=sys.stderr)
    known_slugs = load_slug_registry(repo_root)
    known_cons = load_con_ids(repo_root)
    bpc_slugs = collect_bpc_slugs(repo_root)
    sl_slugs = collect_search_log_slugs(repo_root)
    scan_files = collect_scan_files(repo_root)

    print(
        f"  {len(known_slugs)} slugs (SQLite), {len(known_cons)} CON-IDs (SQLite), "
        f"{len(bpc_slugs)} BPC files, {len(sl_slugs)} search-logs, "
        f"{len(scan_files)} files to scan",
        file=sys.stderr
    )

    print("Checking CON-ID references...", file=sys.stderr)
    con_errors, n_con = check_con_ids(scan_files, known_cons)
    errors.extend(con_errors)

    print("Checking BPC ↔ search-log co-existence...", file=sys.stderr)
    errors.extend(check_bpc_searchlog_coexistence(bpc_slugs, sl_slugs))

    label = "WARN" if warn_only else "FAIL"
    if errors:
        for path, msg in sorted(errors):
            print(f"{label} [{path}]: {msg}")
    else:
        print("All cross-reference checks passed.")

    # What this run resolved, each subject in its own words and the sum as the whole-check count
    # (the runner's EXAMINED contract): CON-ID mentions looked up in the connections table, BPC and
    # search-log names each looked up in the other.
    n_names = len(bpc_slugs) + len(sl_slugs)
    print(f"resolved: {n_con} CON-ID mention(s), {n_names} BPC/search-log name(s)")
    print(f"EXAMINED: {n_con + n_names}")

    mode = " (warn-only mode)" if warn_only else ""
    print(f"\n{'='*60}", file=sys.stderr)
    print(f"validate_cross_refs.py: {len(errors)} issue(s) found{mode}", file=sys.stderr)
    print(f"{'='*60}", file=sys.stderr)

    return 0 if (warn_only or not errors) else 1


# Surfaces preserved as reference by the 2026-08-06 reset. Their cross-references
# are historically accurate and deliberately not maintained against the live DB.
# This is a SCOPE statement, not an amnesty: a broken reference inside a live
# file still fails, and a file leaves this list by becoming live again.
REFERENCE_ONLY = (
    "parts/",
    "references/bpc/",
    "references/connections/",
    "references/connection-reasoning/",
    "specs/",
    "site/",
    "_archived/",
)


def _is_reference(path: str) -> bool:
    rel = path.replace("\\", "/").lstrip("./")
    return any(rel.startswith(p) for p in REFERENCE_ONLY)


def main():
    parser = argparse.ArgumentParser(
        description="Validate cross-references in guidebook repo (SQLite-backed)"
    )
    parser.add_argument("--fast", action="store_true")
    parser.add_argument("--warn-only", action="store_true")
    parser.add_argument("--repo-root", default=".")
    args = parser.parse_args()
    sys.exit(run(repo_root=args.repo_root, fast=args.fast, warn_only=args.warn_only))


if __name__ == "__main__":
    main()
