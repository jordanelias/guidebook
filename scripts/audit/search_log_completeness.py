#!/usr/bin/env python3
"""scripts/audit/search_log_completeness.py — every search the session RAN is a search it LOGGED, planned first.

WHY THIS EXISTS (I5, process-gap plan WP14). `search_executions` is the one event home of a
discovery step (pipeline contract evidence/discovery-provenance). Every coverage claim built on
it -- `v_coverage_jurisdiction`, R14's absence reasoning -- assumes a search that ran is a search
that was logged. Nothing checked that assumption: the only witness to a search the agent ran and
never logged was the transcript, and only a reviewer diffing it by hand could find the gap. A
coverage claim resting on an unscreened search reaches the book through those views.

THE WITNESS IS THE HARNESS, NOT THE AGENT. `.claude/hooks/record-command.py` is wired as a
PostToolUse hook on WebSearch, WebFetch and the search connectors its WEB_TOOLS names (beside its
`Bash` wiring) and appends one line per call
to scratchpad/<session>/commands.jsonl, routed by the same `open_session()` as the Bash log. The
agent being audited writes neither the hook nor its lines. This script compares that ledger
(the artefact) against `search_executions` (the record).

WHAT IS WITNESSED, AND WHAT IS NOT. A SEARCH LINE is a ledger line carrying `query`: the hook
writes that key for WebSearch and for each search connector in its WEB_TOOLS (rank 4 of
workplan/2026-12-15-autonomous-research-design/DESIGN.md 6.1), so this script keeps no tool list.
WebFetch leaves a `url` line; Bash leaves a line read for curl/wget hosts and for plans. A search
tool outside WEB_TOOLS leaves NO line, so a search run through one and never logged is invisible
here. The script prints this session's rows that no search line matches, by engine. Search lines
written before 2026-12-15 are WebSearch only.

A DEAD WITNESS LOOKS LIKE A QUIET SESSION. If the hook never fired -- unwired, a renamed
payload field, a harness that does not run PostToolUse for these tools -- the ledger holds no
web line and the verdict is NOTHING-IN-SCOPE, exactly as for a session that ran no search. So
when that verdict is reached, the database can be read, the ledger holds lines for the session,
and this session logged `engine='web'` rows, a REPORTED line names the contradiction. It does
not FAIL (advisory first, per the registry note), but it is never silent. Every session before
the hook was wired shows it, which is correct: nothing witnessed those searches.

RULES
  FAIL      A WebSearch ledger line whose query, casefolded and whitespace-collapsed, equals or
            is contained in no `search_executions.query_text` (same fold) written by this
            session. A WebSearch line with NO query also FAILs: the hook could not read the
            field, so the line cannot be shown to be logged, and passing it would be a check
            that examined nothing and said green (CLAUDE.md 5(a)). Containment is the
            generous direction, deliberately: a logged query_text may carry a `site:`
            prefix or context the tool call did not. The cost is stated, not hidden -- a
            very short ledger query is matched by any logged query that contains it, and
            `allowed_domains`/`blocked_domains` are not compared, so repeated calls with one
            query and different domain filters all match a single logged row. The remedy
            the FAIL names is `db.py log-search --backfill 1`: the row is a reconstruction,
            and the `--prior-expectation` log-search requires is then written after the
            results, so it is post hoc and must say so.
  FAIL      A row of this session that ran and is not a backfill, whose first matching search
            line (the same containment) has no EARLIER Bash ledger line carrying `log-search`,
            `--dry-run`, `--prior-expectation` and the row's folded query_text: the prior was not
            witnessed before the search (DESIGN.md 2.2 G1, 2.3; R8). Earlier is the hook's append
            order. Accepted, not closed (DESIGN.md 2.3): a peek by a variant query; a ledger file a
            Bash command can edit, unseen when that command carries a git-query or `session
            command log` substring; a shell quoting of the query that defeats the fold fails a
            true plan loudly; a short row query is matched by a plan of any query containing it.
  REPORTED  A WebFetch URL found in neither this session's `query_text` nor its retrieval-log
            manifest. WebFetch hands back a model-written summary, not bytes, so R10
            persistence cannot apply to it; it is surfaced for a reviewer, never failed.
  REPORTED  A host reached by a bare `curl`/`wget` in a Bash ledger line that no URL in this
            session's manifest names -- a probe or retrieval outside `retrieval_log.fetch`.
            URLs are read only from the lines of a command that invoke curl or wget, after
            joining backslash continuations; a URL elsewhere in the same command is not one
            the tool fetched.

EXAMINED is the number of search + WebFetch ledger lines -- the subject the FAIL rule and the
first REPORTED rule are about. Bash lines are scanned for the third rule and counted in their own
words, never under the EXAMINED token: a session with no web-tool lines is NOTHING-IN-SCOPE
whatever its Bash history, because nothing in it could FAIL. Every session before this hook was
wired is in that state. The REPORTED lines still print under that verdict, and run_checks.py
renders a NOTHING-IN-SCOPE run as "not evidence of anything": read the lines in its output, do
not read the verdict as clearing them.

THE SESSION. `--session` takes the stem, bare or with `.md`. The ledger is
scratchpad/<stem>/commands.jsonl, which is where the hook files lines while scratchpad/CURRENT
holds the stem AND the folder is named identically to it (CLAUDE.md section 7). A ledger the hook
misfiled elsewhere is not found here; `--ledger PATH` reads one explicitly.

THE MANIFEST is read through `retrieval_log._manifest_records`, the one reader of it, so this
script inherits its `GUIDEBOOK_RETRIEVAL_LOG` override and its cwd-relative default: run it from
the repository root, as run_checks.py and /batch-done do. The path read and its line count are
printed, so an empty manifest is visible rather than inferred.

Exit: 0 PASS or NOTHING-IN-SCOPE; 1 FAIL; 2 cannot run (no database when one is needed).
"""
import argparse
import json
import re
import sqlite3
import sys
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import dbcore                                                        # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "research"))
import retrieval_log                                                 # noqa: E402

REPO_ROOT = dbcore.REPO_ROOT

_FETCHER = re.compile(r"\b(curl|wget)\b")
_URL = re.compile(r"https?://[^\s\"'<>()\[\]{}|\\]+")


def fold(s):
    """Casefolded and whitespace-collapsed: the comparison form of a query."""
    return " ".join(str(s or "").casefold().split())


def fold_url(u):
    """A URL in comparison form: casefolded, fragment dropped, no trailing slash."""
    u = fold(u).split("#", 1)[0]
    return u.rstrip("/")


def fetched_urls(command):
    """URLs on the lines of `command` that invoke curl or wget."""
    out = []
    for line in str(command or "").replace("\\\n", " ").splitlines():
        if _FETCHER.search(line):
            out.extend(m.rstrip(".,;:") for m in _URL.findall(line))
    return out


def host(u):
    try:
        return (urllib.parse.urlsplit(u).hostname or "").casefold()
    except ValueError:
        return ""


def read_ledger(path):
    """(lines, unparseable). A missing file is an empty ledger."""
    lines, bad = [], 0
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return None, 0
    for raw in text.splitlines():
        if not raw.strip():
            continue
        try:
            rec = json.loads(raw)
        except ValueError:
            bad += 1
            continue
        if isinstance(rec, dict):
            lines.append(rec)
        else:
            bad += 1
    return lines, bad


def session_rows(stem):
    """[(query_text, engine, subject_to_plan)] this session wrote to search_executions; None with no
    database. subject_to_plan: the search ran (no deferral) and is not a backfill, whose prior is post hoc
    by its own flag."""
    db = dbcore.db_path()
    if not db.exists():
        return None
    conn = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    try:
        return conn.execute(
            "SELECT query_text, engine, deferred_reason IS NULL AND COALESCE(backfill, 0) = 0 "
            "FROM search_executions "
            "WHERE created_by_session IN (?, ?)", (stem, stem + ".md")).fetchall()
    finally:
        conn.close()


# The engine value the dead-witness cross-check reads: a session that logged `web` rows ran WebSearch.
WITNESSED_ENGINE = "web"


def is_plan(command, query):
    """True when a Bash command is the plan of `query`: `log-search --dry-run` carrying the prior and the
    folded query (DESIGN.md 2.2 G1). It proves the command was issued, not that it succeeded."""
    c = fold(command)
    return ("log-search" in c and "--dry-run" in c and "--prior-expectation" in c
            and fold(query) in c)


def unplanned(lines, rows):
    """([(folded query_text, ts of its first search line)] for each row held to the plan rule whose first matching
    search line has no earlier Bash line that is its plan, n) where n counts the rows held to the plan rule that match
    no search line at all, so their plan could not be checked (a curl or retrieval_log search, or a search tool outside
    the hook's WEB_TOOLS). Line order is the hook's append order. The verdict says n, so NOTHING-IN-SCOPE or PASS is
    never read as "every search was planned" (2026-12-15 adversarial pass, finding 7)."""
    out, unchecked = [], 0
    for q, _eng, held in rows:
        t = fold(q)
        if not held or not t:
            continue
        first = next((i for i, r in enumerate(lines)
                      if "query" in r and fold(r.get("query")) and fold(r.get("query")) in t), None)
        if first is None:
            unchecked += 1
            continue
        if not any(r.get("tool", "Bash") == "Bash" and is_plan(r.get("command"), q)
                   for r in lines[:first]):
            out.append((t, lines[first].get("ts")))
    return sorted(set(out)), unchecked


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument("--session", required=True, help="session stem, bare or with .md")
    ap.add_argument("--ledger", help="commands.jsonl to read (default: scratchpad/<stem>/)")
    args = ap.parse_args(argv)

    stem = args.session[:-3] if args.session.endswith(".md") else args.session
    ledger = Path(args.ledger) if args.ledger else REPO_ROOT / "scratchpad" / stem / "commands.jsonl"
    lines, bad = read_ledger(ledger)
    try:
        ledger = ledger.resolve().relative_to(REPO_ROOT)
    except ValueError:
        pass  # a --ledger outside the repository prints as given

    print(f"Session: {stem}")
    if lines is None:
        print(f"Ledger: {ledger} -- absent. Either this session made no tool call the hook "
              f"records, or its lines were filed under another folder (CLAUDE.md section 7: "
              f"the folder must be named identically to scratchpad/CURRENT's content).")
        lines = []
    # A search line carries `query`: the hook writes the key on every line of a search tool in its
    # WEB_TOOLS (WebSearch and the search connectors), so no tool list is kept here (rule 8).
    searches = [r for r in lines if "query" in r]
    fetches = [r for r in lines if r.get("tool") == "WebFetch"]
    # A line with no `tool` predates the WebSearch|WebFetch branch and is a Bash line.
    bash = [r for r in lines if r.get("tool", "Bash") == "Bash"]
    if lines or bad:
        print(f"Ledger: {ledger} -- {len(lines)} line(s): search {len(searches)} (WebSearch "
              f"{sum(r.get('tool') == 'WebSearch' for r in searches)}, connector "
              f"{sum(r.get('tool') != 'WebSearch' for r in searches)}), "
              f"WebFetch {len(fetches)}, Bash {len(bash)}, other "
              f"{len(lines) - len(searches) - len(fetches) - len(bash)}"
              + (f"; {bad} unparseable line(s) skipped" if bad else ""))

    try:
        manifest = retrieval_log._manifest_records(stem)
        mnote = ""
    except (OSError, ValueError, KeyError) as exc:
        manifest, mnote = [], f" (unreadable: {exc.__class__.__name__}; treated as empty)"
    man_path = retrieval_log.LOG_ROOT / stem / "manifest.jsonl"
    man_urls = [fold_url(m.get("url")) for m in manifest if m.get("url")]
    man_hosts = {host(m.get("url") or "") for m in manifest} - {""}
    print(f"Manifest: {man_path} -- {len(manifest)} line(s){mnote}")

    examined = len(searches) + len(fetches)
    reports = []

    # Third rule first: it needs no database, and it runs whatever EXAMINED is.
    stray = {}
    for r in bash:
        for u in fetched_urls(r.get("command")):
            h = host(u)
            if h and h not in man_hosts:
                stray.setdefault(h, []).append(r.get("ts"))
    print(f"Bash lines scanned for bare curl/wget: {len(bash)}")
    for h, ts in sorted(stray.items()):
        reports.append(f"  curl/wget host absent from the manifest: {h} "
                       f"({len(ts)} line(s), first {ts[0]})")

    rows = session_rows(stem)
    unwitnessed = ""
    if rows is None:
        print(f"Database: none at {dbcore.db_path()} -- the record cannot be read.")
    else:
        by_engine = {}
        for _q, eng, _h in rows:
            by_engine[eng] = by_engine.get(eng, 0) + 1
        print(f"search_executions rows for this session: {len(rows)}"
              + (" (by engine: " + ", ".join(f"{e}={n}" for e, n in sorted(by_engine.items()))
                 + ")" if rows else ""))
        seen = [fold(r.get("query")) for r in searches if fold(r.get("query"))]
        bare = {}
        for q, eng, _h in rows:
            if not any(s in fold(q) for s in seen):
                bare[eng] = bare.get(eng, 0) + 1
        if bare:
            unwitnessed = (f"{sum(bare.values())} row(s) match no search line on the ledger (by "
                           f"engine: {', '.join(f'{e}={n}' for e, n in sorted(bare.items()))}): "
                           f"nothing the hook recorded witnesses them (a search tool outside the "
                           f"hook's WEB_TOOLS leaves no line; a curl call is read for its host only)")
            print(f"Unwitnessed: {unwitnessed}.")

    if examined == 0:
        print("EXAMINED: 0")
        if rows is None:
            print("  (with no database, the dead-witness cross-check did not run)")
        else:
            web_n = sum(1 for _q, eng, _h in rows if eng == WITNESSED_ENGINE)
            if web_n and lines:
                reports.insert(0, f"  {web_n} web search row(s) logged; no WebSearch/WebFetch "
                                  f"line on the ledger: the hook may not have fired")
        if reports:
            print("REPORTED (not failing):")
            print("\n".join(reports))
        unchecked = unplanned(lines, rows or [])[1]
        print("VERDICT: NOTHING-IN-SCOPE — no search or WebFetch line in this session's "
              "ledger, so no search can be shown unlogged"
              + (f"; {unchecked} logged search(es) held to the plan rule had no ledger line, so "
                 f"their plan was NOT checked (this is not a PASS for them)." if unchecked else "."))
        return 0

    if rows is None:
        print(f"[ERROR] no database; {examined} ledger line(s) cannot be compared.")
        print("EXAMINED: 0")
        return 2
    logged = [fold(q) for q, _eng, _h in rows]
    print(f"EXAMINED: {examined}")

    unlogged, queryless = {}, []
    for r in searches:
        q = fold(r.get("query"))
        if not q:
            queryless.append(r.get("ts"))
        elif not any(q in t for t in logged):
            unlogged.setdefault(q, []).append(r.get("ts"))

    for r in fetches:
        u = fold_url(r.get("url"))
        if not u:
            reports.append(f"  WebFetch line with no url ({r.get('ts')}); input_keys "
                           f"{r.get('input_keys')}")
        elif not (any(u in t for t in logged) or any(u in m for m in man_urls)):
            reports.append(f"  WebFetch url in neither query_text nor the manifest: "
                           f"{r.get('url')} ({r.get('ts')})")

    if reports:
        print("REPORTED (not failing):")
        print("\n".join(reports))

    noplan, unchecked = unplanned(lines, rows)
    if noplan:
        print(f"FAIL: {len(noplan)} logged search(es) with no plan on the ledger -- no Bash line "
              f"carrying `log-search`, `--dry-run`, `--prior-expectation` and the folded query "
              f"precedes the search's first ledger line (DESIGN.md 2.2 G1; R8):")
        for t, ts in noplan:
            print(f"  no plan: {t!r} (first search line {ts})")
        print("  The prior was not witnessed before the search, so the adversarial pass reads the "
              "search as not counted (DESIGN.md 5.6). The ledger is not rewritten to clear this.")

    if unlogged or queryless:
        n = sum(len(v) for v in unlogged.values()) + len(queryless)
        print(f"FAIL: {n} search ledger line(s) match no search_executions.query_text "
              f"written by this session:")
        for q, ts in sorted(unlogged.items()):
            print(f"  unlogged: {q!r} ({len(ts)} call(s), first {ts[0]})")
        for ts in queryless:
            print(f"  no query on the ledger line ({ts}) -- the hook could not read "
                  f"tool_input.query; its input_keys say what the payload carried")
        print("  Remedy: log each with `db.py log-search --backfill 1`. The row is a "
              "reconstruction, not a log made as the search ran (R8), and the "
              "--prior-expectation log-search still requires is written after the results: "
              "it is post hoc, and must say so. The ledger is not rewritten to clear this; "
              "the record is.")
    if unlogged or queryless or noplan:
        return 1

    print(f"VERDICT: PASS — {len(searches)} search call(s), each matched to a logged query "
          f"planned before it; {len(fetches)} WebFetch call(s), unmatched ones REPORTED above"
          + (f"; {unwitnessed}" if unwitnessed else "")
          + (f"; {unchecked} logged search(es) held to the plan rule had no ledger line, so their plan was "
             f"NOT checked." if unchecked else "."))
    return 0


if __name__ == "__main__":
    sys.exit(main())
