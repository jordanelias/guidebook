#!/usr/bin/env python3
"""scripts/audit/search_log_completeness.py — a search the session RAN but never LOGGED fails.

WHY THIS EXISTS, as CLAUDE.md section 8 requires. Without the audit, a WebSearch whose results
fed a coverage claim but which never reached `search_executions` is visible only to a reviewer
diffing the transcript by hand, and the claim reaches `v_coverage_jurisdiction` and R14's
absence reasoning unscreened (I5). Without THIS test, the audit can go vacuous the way the
repo's gates have before: the hook and the audit must agree on field names (`tool`, `query`,
`url`), and nothing else checks that they do.

Fixtures: a COPY of the canonical database in a temp directory, with search rows written by
`db.py log-search` itself (the sanctioned writer, so a writer that changed what it stores would
show here), a temp retrieval-log root via GUIDEBOOK_RETRIEVAL_LOG, and hand-written
commands.jsonl ledgers. E01 instead drives `.claude/hooks/record-command.py` with a WebSearch
payload and audits the line it actually wrote. Nothing depends on a live id: the slug is read
from the copy.

WHAT FAILS ON THE UNBUILT CODE. With no audit script every case is red. With the audit but the
old hook, E01 is red: the old hook writes no line for a WebSearch payload, so the audit reports
NOTHING-IN-SCOPE where E01 requires a FAIL. Against the first version of the audit (cea5ec1),
D01 (a dead witness read as a quiet session), F04 (a remedy that omitted --backfill 1 and let a
post-hoc prior pass as a prior) and P05 (a PASS silent on the engines it cannot witness) are red.
Against the audit before 2026-12-15 (DESIGN.md 6.1 ranks 3 and 4), O01-O03 (no plan witnessed before
the search), K01-K03 and E03 (a connector search line not read as a search) and P05 (rows no search
line matches, by engine) are red; O04-O06 guard the plan rule against over-reach and pass on both.
Against the audit before 2026-12-16 (adjudication T1), a held row no ledger line carries was counted "NOT checked" and
passed: D01-D03, P05, P06 and U01-U04 are red (a search fired from Bash by its literal query is witnessed; one whose
query is read from a file FAILs as unwitnessed).
"""
import json
import os
import pathlib
import shutil
import sqlite3
import subprocess
import sys
import tempfile

REPO = pathlib.Path(__file__).resolve().parents[2]
AUDIT = REPO / "scripts" / "audit" / "search_log_completeness.py"
HOOK = REPO / ".claude" / "hooks" / "record-command.py"
S = "session_test-search-log-completeness"
OTHER = "session_test-search-log-completeness-other"
# One session per group that holds rows: a held row no ledger line carries FAILs, so a group's ledgers must
# witness every row of its session.
SO, SO5, SO6, SK, SR, SU = (f"session_test-search-log-completeness-{n}" for n in ("o", "o5", "o6", "k", "r", "u"))

results = []


def record(tid, name, passed, details=""):
    results.append(bool(passed))
    print(f"  [{'✓' if passed else '✗'}] {tid}: {name}")
    if details and not passed:
        print(f"      {details}")


TMP = pathlib.Path(tempfile.mkdtemp(prefix="search-log-completeness-"))
DB = TMP / "guidebook.db"
LOGROOT = TMP / "retrieval-log"
ENV = dict(os.environ, GUIDEBOOK_DB_PATH=str(DB), GUIDEBOOK_RETRIEVAL_LOG=str(LOGROOT))


def ledger(name, lines):
    p = TMP / f"{name}.jsonl"
    p.write_text("".join(json.dumps(x) + "\n" for x in lines), encoding="utf-8")
    return p


def audit(ledger_path, session=S):
    r = subprocess.run([sys.executable, str(AUDIT), "--session", session,
                        "--ledger", str(ledger_path)],
                       cwd=REPO, env=ENV, capture_output=True, text=True, timeout=120)
    return r.returncode, r.stdout + r.stderr


SLUG = None


def log_search(query, session=S, engine="web"):
    r = subprocess.run([sys.executable, str(REPO / "scripts" / "db.py"), "log-search",
                        "--slug", SLUG, "--language", "EN", "--query-text", query,
                        "--engine", engine, "--depth-method", "scoping",
                        "--results-found", "1",
                        "--session", session,
                        "--prior-expectation", "test fixture: no expectation"],
                       cwd=REPO, env=ENV, capture_output=True, text=True, timeout=120)
    if r.returncode != 0:
        raise RuntimeError(f"log-search refused the fixture: {(r.stderr or r.stdout)[:300]}")


def ws(query, ts="2026-10-01T00:00:00Z"):
    return {"ts": ts, "tool": "WebSearch", "query": query, "session_id": "SID"}


def wf(url, ts="2026-10-01T00:00:01Z"):
    return {"ts": ts, "tool": "WebFetch", "url": url, "session_id": "SID"}


def bash(command, tool=True):
    rec = {"ts": "2026-10-01T00:00:02Z", "command": command, "session_id": "SID"}
    if tool:
        rec["tool"] = "Bash"
    return rec


def plan(query, prior=True):
    """The Bash ledger line of the plan: `log-search --dry-run` carrying the prior (DESIGN.md §2.2 G1)."""
    return bash("python3 scripts/db.py log-search --dry-run --language EN --engine web "
                + ('--prior-expectation "expect two national codes" ' if prior else "")
                + f'--query-text "{query}" --session {S}')


def cs(query, tool="mcp__PubMed__search_articles"):
    """A connector search ledger line, as the hook writes one (rank 4)."""
    return {"ts": "2026-10-01T00:00:03Z", "tool": tool, "query": query, "session_id": "SID"}


if not AUDIT.exists():
    print(f"  [✗] AUDIT MISSING: {AUDIT}")
    print("EXAMINED: 0 assertion(s)")
    sys.exit(1)

try:
    shutil.copy(REPO / "data" / "guidebook.db", DB)
    con = sqlite3.connect(DB)
    SLUG = con.execute("SELECT slug FROM slugs WHERE status = 'ACTIVE' ORDER BY slug "
                       "LIMIT 1").fetchone()[0]
    con.close()
    sys.path.insert(0, str(REPO / "scripts"))
    import run_checks                                                    # noqa: E402

    # ── N: nothing in scope ──────────────────────────────────────────────────
    rc, out = audit(ledger("bash-only", [bash("ls", tool=False), bash("echo hi")]))
    record("N01", "a ledger with no WebSearch/WebFetch line is NOTHING-IN-SCOPE, exit 0",
           rc == 0 and "EXAMINED: 0" in out and "VERDICT: NOTHING-IN-SCOPE" in out, out)
    record("N02", "and run_checks classifies that output as NOTHING-IN-SCOPE, not PASS",
           run_checks.nothing_in_scope(out), out)
    record("N04", "a session that logged no web row raises no dead-witness line",
           "may not have fired" not in out, out)
    rc, out = audit(TMP / "does-not-exist.jsonl")
    record("N03", "an absent ledger is NOTHING-IN-SCOPE and says where it looked",
           rc == 0 and "absent" in out and "VERDICT: NOTHING-IN-SCOPE" in out, out)

    # ── F: the FAIL rule ─────────────────────────────────────────────────────
    one = ledger("one-unlogged", [ws("ramp gradient TEK17 Norway")])
    rc, out = audit(one)
    record("F01", "one unlogged WebSearch query FAILs (exit 1) and is named",
           rc == 1 and "FAIL" in out and "ramp gradient tek17 norway" in out
           and "EXAMINED: 1" in out, out)
    # The remedy must not tell the operator to write a backfilled row as if it were
    # logged as it happened, with a prior written after the results passing as one.
    record("F04", "the FAIL remedy names --backfill 1 and says the prior is post hoc",
           "log-search --backfill 1" in out and "post hoc" in out, out)

    log_search("ramp gradient TEK17 Norway", session=OTHER)
    rc, out = audit(one)
    record("F02", "the same query logged by ANOTHER session does not clear it",
           rc == 1 and "unlogged" in out, out)

    rc, out = audit(ledger("queryless", [{"ts": "t", "tool": "WebSearch", "query": None,
                                          "input_keys": ["q"]}]))
    record("F03", "a WebSearch line with no query FAILs rather than passing unexamined",
           rc == 1 and "no query" in out, out)

    # ── P: the passing shape ─────────────────────────────────────────────────
    log_search("Ramp  Gradient TEK17   Norway")                    # equal after the fold
    log_search("site:dibk.no kerb ramp 1:15 max gradient regulation")  # contains the next
    two = ledger("all-logged", [plan("Ramp  Gradient TEK17   Norway"), ws("ramp gradient TEK17 Norway"),
                                plan("site:dibk.no kerb ramp 1:15 max gradient regulation"),
                                ws("kerb ramp 1:15 max gradient")])
    rc, out = audit(two)
    record("P01", "every query logged (equal after casefold/whitespace, or contained) PASSes",
           rc == 0 and "VERDICT: PASS" in out and "EXAMINED: 2" in out, out)
    record("P02", "and run_checks counts that as examined, not NOTHING-IN-SCOPE",
           not run_checks.nothing_in_scope(out), out)
    rc, out = audit(two, session=S + ".md")
    record("P03", "the .md pointer form scopes to the same rows",
           rc == 0 and "VERDICT: PASS" in out, out)
    rc, out = audit(ledger("not-contained", [ws("kerb ramp 1:15 max gradient Norway")]))
    record("P04", "containment runs one way: a ledger query LONGER than any logged one FAILs",
           rc == 1, out)

    # ── D: a dead witness must not read as a quiet session ───────────────────
    # S now holds two engine='web' rows (P01's) and, from the next line, one consensus
    # row; OTHER holds one web row. So "2" pins both the session filter and the engine
    # filter. A hook that never fired leaves a Bash-only ledger, which on its own is
    # indistinguishable from a session that ran no search.
    log_search("tactile walking surface indicator", engine="consensus")
    rc, out = audit(ledger("dead-witness", [bash("ls"), bash("echo hi", tool=False)]))
    record("D01", "web rows logged + a Bash-only ledger: the dead witness is REPORTED, and the rows no line carries FAIL",
           rc == 1 and "2 web search row(s) logged" in out and "may not have fired" in out
           and "VERDICT: NOTHING-IN-SCOPE" not in out, out)
    record("D03", "...each held row named as unwitnessed (no ledger line carries the query literally), none counted "
           "and passed (2026-12-16 T1)",
           "3 logged search(es) with no ledger line carrying the query literally" in out
           and "unwitnessed: 'tactile walking surface indicator'" in out and "NOT checked" not in out, out)
    rc, out = audit(TMP / "does-not-exist.jsonl")
    record("D02", "an absent ledger raises no dead-witness line (it already says 'absent'); its held rows FAIL as unwitnessed",
           rc == 1 and "absent" in out and "may not have fired" not in out and "unwitnessed" in out, out)

    rc, out = audit(two)
    record("P05", "a held row no ledger line carries FAILs as unwitnessed, named, with its engine counted",
           rc == 1 and "unwitnessed: 'tactile walking surface indicator'" in out
           and "consensus=1" in out.split("match no ledger line")[1].split("\n")[0], out)
    rc, out = audit(ledger("consensus-by-bash", [
        plan("Ramp  Gradient TEK17   Norway"), ws("ramp gradient TEK17 Norway"),
        plan("site:dibk.no kerb ramp 1:15 max gradient regulation"), ws("kerb ramp 1:15 max gradient"),
        plan("tactile walking surface indicator"),
        bash('curl -sS "https://api.example.org/search?q=Tactile+Walking%20Surface+Indicator"')]))
    record("P06", "...and PASSes once a Bash line fires it with the query in a URL (plus and percent escapes read), "
           "planned first, the Bash line counted into EXAMINED",
           rc == 0 and "VERDICT: PASS" in out and "EXAMINED: 3" in out and "match no ledger line" not in out, out)

    # ── O: the plan is witnessed before the search (rank 3; DESIGN.md §2.2 G1, §2.3) ──
    # A row of this session, not backfilled and run, whose first matching search line has no earlier
    # Bash line carrying `log-search`, `--dry-run`, `--prior-expectation` and the row's folded query.
    q = "rampe stigning byggteknisk forskrift"
    log_search(q, session=SO)
    _a = lambda ledger_path: audit(ledger_path, session=SO)
    rc, out = _a(ledger("no-plan", [ws(q)]))
    record("O01", "a logged search with no dry-run line before it FAILs and is named",
           rc == 1 and "no plan" in out and q in out, out)
    rc, out = _a(ledger("plan-after", [ws(q), plan(q)]))
    record("O02", "a dry-run line AFTER the search's first ledger line does not witness the plan",
           rc == 1 and "no plan" in out, out)
    rc, out = _a(ledger("plan-no-prior", [plan(q, prior=False), ws(q)]))
    record("O03", "a dry-run line that carries no --prior-expectation does not witness the plan",
           rc == 1 and "no plan" in out, out)
    rc, out = _a(ledger("plan-first", [plan(q), ws(q), ws(q)]))
    record("O04", "a dry-run line before the first search line witnesses the plan: PASS",
           rc == 0 and "VERDICT: PASS" in out, out)
    rc, out = _a(ledger("plan-by-function", [bash(f"P --slug s --query-text '{q}' --prior-expectation 'x' --dry-run"), ws(q)]))
    record("O06", "a plan written through a shell function that holds `log-search` witnesses the plan by its flags (GAP-869)",
           rc == 0 and "VERDICT: PASS" in out, out)
    rc, out = _a(ledger("log-by-function", [bash(f"P --query-text '{q}' --prior-expectation 'x'"), ws(q)]))
    record("O07", "the same call without --dry-run is the log, not the plan", rc == 1 and "no plan" in out, out)
    nonascii = "tillgänglighet ramp lutning vilplan BBR"
    log_search(nonascii, session=SO5)
    rc, out = audit(ledger("plan-nonascii", [plan("Tillgänglighet ramp  lutning vilplan BBR"), ws(nonascii)]), session=SO5)
    record("O05", "a non-ASCII query quoted in the dry-run line folds to the same query (DESIGN.md §2.3 [GAP])",
           rc == 0 and "VERDICT: PASS" in out, out)
    r = subprocess.run([sys.executable, str(REPO / "scripts" / "db.py"), "log-search", "--slug", SLUG,
                        "--language", "EN", "--query-text", "backfilled ramp query", "--engine", "web",
                        "--depth-method", "scoping", "--results-found", "1", "--session", SO6,
                        "--backfill", "1", "--prior-expectation", "post hoc: written after the results"],
                       cwd=REPO, env=ENV, capture_output=True, text=True, timeout=120)
    rc, out = audit(ledger("backfilled", [ws("backfilled ramp query")]), session=SO6)
    record("O06", "a backfilled row is not held to the plan rule (its prior is post hoc by its own flag)",
           r.returncode == 0 and rc == 0 and "VERDICT: PASS" in out, (r.stderr, out))

    # ── K: a connector search is a search line (rank 4; CRITIQUE-1 C12) ──────────
    rc, out = audit(ledger("connector-unlogged", [cs("wheelchair ramp gradient propulsion")]), session=SK)
    record("K01", "a connector search line whose query no row logs FAILs, like a WebSearch",
           rc == 1 and "wheelchair ramp gradient propulsion" in out and "EXAMINED: 1" in out, out)
    log_search("wheelchair ramp gradient propulsion effort", engine="pubmed", session=SK)
    rc, out = audit(ledger("connector-logged", [plan("wheelchair ramp gradient propulsion effort"),
                                                cs("wheelchair ramp gradient propulsion")]), session=SK)
    record("K02", "a connector search planned and logged PASSes", rc == 0 and "VERDICT: PASS" in out, out)
    rc, out = audit(ledger("connector-unplanned", [cs("wheelchair ramp gradient propulsion", "mcp__Consensus__search")]),
                    session=SK)
    record("K03", "a connector search with no dry-run line before it FAILs the plan rule",
           rc == 1 and "no plan" in out, out)

    # a row that holds the URL as it was fired carries the same + and percent-escapes as the command (run 1, 2026-12-23)
    _url, SE = "https://example.org/s?q=barrierefrei+bauen%5Bla%5D", S + "-escaped-url"
    log_search(_url, session=SE)
    rc, out = audit(ledger("escaped-url", [plan(_url), bash(f"retrieval_log.fetch('{_url}')")]), session=SE)
    rc2, out2 = audit(ledger("escaped-url-other", [plan(_url), bash("retrieval_log.fetch('https://example.org/s?q=other')")]), session=SE)
    record("K05", "a logged URL with + and percent-escapes is witnessed by the command that fired it, and by no other",
           rc == 0 and rc2 == 1 and "unwitnessed" in out2, (out, out2))

    # ── R: the REPORTED rules never fail ─────────────────────────────────────
    (LOGROOT / SR).mkdir(parents=True)
    log_search("Ramp  Gradient TEK17   Norway", session=SR)
    (LOGROOT / SR / "manifest.jsonl").write_text(
        json.dumps({"url": "https://www.dibk.no/regelverk/tek17/12-16",
                    "artefact": "a.html"}) + "\n", encoding="utf-8")
    rc, out = audit(ledger("fetches", [plan("Ramp  Gradient TEK17   Norway"), ws("ramp gradient TEK17 Norway"),
                                       wf("https://www.dibk.no/regelverk/tek17/12-16/"),
                                       wf("https://unpersisted.example.org/page")]), session=SR)
    record("R01", "a WebFetch URL absent from manifest and query_text is REPORTED, exit 0",
           rc == 0 and "unpersisted.example.org/page" in out and "REPORTED" in out, out)
    record("R02", "a WebFetch URL the manifest holds is not reported (trailing slash folded)",
           "tek17/12-16/" not in out, out)

    rc, out = audit(ledger("curls", [
        plan("Ramp  Gradient TEK17   Norway"), ws("ramp gradient TEK17 Norway"),
        bash('curl -sS "https://stray.example.net/x.pdf" -o /tmp/x.pdf'),
        bash('wget https://www.dibk.no/other'),
        bash('python3 -c "print(\'https://not-fetched.example.com/\')"\ncurl -sS \\\n'
             '  "https://continued.example.net/y"', tool=False)]), session=SR)
    record("R03", "a bare curl host absent from the manifest is REPORTED, never failed",
           rc == 0 and "stray.example.net" in out, out)
    record("R04", "a host the manifest names is not reported",
           "www.dibk.no" not in out, out)
    record("R05", "a URL on a non-curl line of the same command is not read as fetched",
           "not-fetched.example.com" not in out, out)
    record("R06", "a backslash-continued curl line is read whole; a tool-less line is Bash",
           "continued.example.net" in out, out)

    # ── U: a search fired from Bash is witnessed by its literal query (adjudication 2026-12-16 T1) ──
    # Run 1 to 3 fired Python-called searches whose ledger lines hold no search line; the old audit counted them
    # "NOT checked" and passed. Each case audits a session holding one held row.
    uq = "ramp gradient europe pmc"
    log_search(uq, session=SU)
    fire = bash("python3 -c \"import urllib.request as u; "
                "u.urlopen('https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ramp%20gradient%20europe%20pmc')\"")
    rc, out = audit(ledger("u-ok", [plan(uq), fire]), session=SU)
    record("U01", "a dry-run line, then a Bash fetch line carrying the literal URL query: PASS, the Bash line EXAMINED",
           rc == 0 and "VERDICT: PASS" in out and "EXAMINED: 1" in out, out)
    rc, out = audit(ledger("u-order", [fire, plan(uq)]), session=SU)
    record("U02", "the fetch before the dry-run: FAIL, no plan",
           rc == 1 and "no plan" in out, out)
    rc, out = audit(ledger("u-file", [plan(uq), bash("python3 fetch.py --queries-file queries.txt")]), session=SU)
    record("U03", "the query read from a file: FAIL, unwitnessed (no ledger line carries this query literally)",
           rc == 1 and "unwitnessed" in out and uq in out and "EXAMINED: 0" in out, out)
    rc, out = audit(ledger("u-logsearch-only", [plan(uq)]), session=SU)
    record("U04", "the dry-run line itself is not a firing: FAIL, unwitnessed",
           rc == 1 and "unwitnessed" in out, out)

    # ── E: end to end, through the hook that writes the ledger ───────────────
    # The audit and the hook must agree on `tool` and `query`. Each is tested alone
    # elsewhere; only this case fails if they drift apart.
    proj = TMP / "proj"
    stem = "session_test-search-log-e2e"
    (proj / "scratchpad" / stem).mkdir(parents=True)
    (proj / "sessions").mkdir()
    (proj / "scratchpad" / "CURRENT").write_text(stem + "\n")
    def hook(payload):
        subprocess.run([sys.executable, str(HOOK)], input=json.dumps(payload), text=True,
                       env=dict(os.environ, CLAUDE_PROJECT_DIR=str(proj)), timeout=60)
    jq = "tactile paving spacing Japan JIS T 9251"
    # The plan, as the hook records the Bash call that carries it, BEFORE the search.
    hook({"session_id": "SID-E2E", "tool_name": "Bash",
          "tool_input": {"command": "python3 scripts/db.py log-search --dry-run --language JA --engine web "
                                    f"--prior-expectation 'JIS sets the dot spacing' --query-text '{jq}'"},
          "tool_response": {"stdout": "", "stderr": "", "interrupted": False}})
    hook({"session_id": "SID-E2E", "tool_name": "WebSearch", "tool_input": {"query": jq},
          "tool_response": {"query": jq, "results": []}})
    written = proj / "scratchpad" / stem / "commands.jsonl"
    rc, out = audit(written, session=stem)
    record("E01", "a WebSearch the hook recorded and nobody logged FAILs",
           rc == 1 and "tactile paving spacing japan jis t 9251" in out, out)
    log_search(jq, session=stem)
    rc, out = audit(written, session=stem)
    record("E02", "and PASSes once db.py log-search records it, the hook's dry-run line witnessing the plan",
           rc == 0 and "VERDICT: PASS" in out, out)
    # Rank 4 end to end: a connector call the hook records is a search line the audit reads.
    cq = "ramp gradient wheelchair propulsion"
    hook({"session_id": "SID-E2E", "tool_name": "mcp__PubMed__search_articles",
          "tool_input": {"query": cq, "max_results": 20}, "tool_response": [{"type": "text", "text": "[]"}]})
    rc, out = audit(written, session=stem)
    record("E03", "a PubMed connector search the hook recorded and nobody logged FAILs",
           rc == 1 and cq in out, out)
    # ── C: what a search found is read from what it found (premise check F41, F42) ──
    # A search that found results and admitted none was screened, not "examined, empty"; a search whose query failed
    # (`query_shape_failure`, `wrong_index`) has not searched its pair, which stays owed in cell-status and in
    # v_coverage_priority (OD-138 (4)). Written by db.log_search on the copy, in-process.
    os.environ["GUIDEBOOK_DB_PATH"] = str(DB)
    os.environ["GUIDEBOOK_RETRIEVAL_LOG"] = str(LOGROOT)
    import db                                                            # noqa: E402
    c = sqlite3.connect(DB)
    PID = c.execute("SELECT parameter_id FROM base_parameters WHERE status='active' AND parameter_id NOT IN "
                    "(SELECT parameter_id FROM search_executions WHERE parameter_id IS NOT NULL) "
                    "ORDER BY parameter_id LIMIT 1").fetchone()[0]
    # a language with an attested form: a genuine absence fires one, in the query (G2, G2a)
    LANG, JUR = c.execute("SELECT language, jurisdiction FROM v_research_scope WHERE jurisdiction IN "
                          "(SELECT jurisdiction_code FROM base_jurisdictions) AND language IN "
                          "(SELECT language FROM v_attested_term_forms) ORDER BY 1, 2 LIMIT 1").fetchone()
    FORM, ALIAS = c.execute("SELECT form_id, alias FROM v_attested_term_forms WHERE language=? ORDER BY form_id LIMIT 1",
                            (LANG,)).fetchone()
    VIEW_PAIR = c.execute("SELECT language, jurisdiction FROM v_coverage_priority WHERE slug=? AND jurisdiction IN "
                          "(SELECT jurisdiction_code FROM base_jurisdictions) ORDER BY 1, 2 LIMIT 1", (SLUG,)).fetchone()
    c.close()
    kw = dict(engine="manual", depth_method="scoping", session=S, prior_expectation="test fixture: no expectation")
    screened = db.log_search(None, LANG, "C fixture: found two, admitted none", parameter_id=PID, jurisdiction=JUR,
                             results_found=2, results_screened=2, **kw)
    failed = db.log_search(None, LANG, "C fixture: the query was malformed", parameter_id=PID, jurisdiction=JUR,
                           results_found=0, absence_class="query_shape_failure", **kw)
    empty = db.log_search(None, LANG, f"C fixture: ran and found nothing: {ALIAS}", parameter_id=PID, jurisdiction=JUR,
                          results_found=0, absence_class="genuine_absence", form_ids=[FORM], **kw)
    r = db.cell_status(PID)["stages"]["research"]
    record("C01", "cell-status reads a search that found results and admitted none as held (screened), not examined, empty",
           screened in r["held"] and screened in r.get("found_none_admitted", []) and screened not in r["examined_empty"], r)
    record("C02", "a query_shape_failure search is owed, never examined, empty",
           failed in r["owed"].get("searches_failed", []) and failed not in r["examined_empty"], r)
    record("C03", "a search that ran and found nothing is examined, empty", empty in r["examined_empty"], r)
    COVER = {"v_coverage_language": "", "v_coverage_jurisdiction": "", "v_coverage_branch": "",
             "v_coverage_lens": " AND searches > 0"}

    def cover():
        cx = sqlite3.connect(DB)
        try:
            return {v: sorted(map(repr, cx.execute(f"SELECT * FROM {v} WHERE slug=?{w}", (SLUG,)).fetchall())) for v, w in COVER.items()}
        finally:
            cx.close()
    before = cover()
    only_failed = db.log_search(SLUG, VIEW_PAIR[0], "C fixture: wrong index for this pair", jurisdiction=VIEW_PAIR[1],
                                results_found=0, absence_class="wrong_index", **kw)
    after = cover()
    record("C05", "a failed search (wrong_index) is counted as a search by none of v_coverage_language, _jurisdiction, "
           "_branch and _lens, as v_coverage_priority already reads it (PR-1 adversarial finding 12; migration 176)",
           before == after, {v: (before[v][:3], after[v][:3]) for v in COVER if before[v] != after[v]})
    c = sqlite3.connect(DB)
    still = c.execute("SELECT COUNT(*) FROM v_coverage_priority WHERE slug=? AND language=? AND jurisdiction=?",
                      (SLUG, *VIEW_PAIR)).fetchone()[0]
    c.close()
    cov = db.get_coverage_completeness(SLUG)
    record("C04", "a pair whose only search failed (wrong_index) stays unsearched in v_coverage_priority and in coverage",
           still == 1 and list(VIEW_PAIR) in cov["pairs_unsearched"]
           and cov["pairs_searched"] + len(cov["pairs_unsearched"]) == cov["pairs_required"], (still, only_failed, cov))
finally:
    shutil.rmtree(TMP, ignore_errors=True)

print("\n" + "=" * 70)
print(f"EXAMINED: {len(results)} assertion(s)")
print(f"RESULTS: {sum(results)}/{len(results)} tests passed")
if sum(results) < len(results):
    print(f"FAILED: {len(results) - sum(results)}")
print("=" * 70)
sys.exit(0 if results and sum(results) == len(results) else 1)
