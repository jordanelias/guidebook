#!/usr/bin/env python3
"""`.claude/hooks/record-command.py` — which session does a Bash call get filed under?

WHY THIS EXISTS, stated as CLAUDE.md §1 requires. This one function has been wrong
twice in three days, both times invisibly, and both times the wrong answer looked
like a correct file:

  2026-08-23  read `.claude/session`, a pointer moved at close-out -> every command
              of one session filed under the previous session's directory.
  2026-08-23  "fixed" by reading `sessions/LATEST` instead. LATEST is ALSO moved at
              close-out. Three sessions' logs ended up in one file named after the
              earliest (5 + 405 + 274 lines) before anyone noticed, and the two
              later sessions had no log at all.
  2026-08-25  derivation added; found by test, before shipping, to fall back to a
              STALE open session the moment a session writes its own close-out
              record and keeps working -- which is the documented ritual.

The wrong thing that reaches the guidebook without this test is a provenance record
that misattributes which session did which work, against a directive the owner has
now stated twice ("the scratchpad needs to be getting saved always for provenance",
2026-08-20; "so that we actually have a surface to review", 2026-08-25). It is not
apparatus about apparatus: it guards the review surface itself.

The hook cannot be imported -- it reads stdin and exits at module scope -- so this
execs the text above its `try:` block, which is exactly the helper under test. The H
cases (2026-10-01, WP14) instead RUN the hook on a payload, because what they test is
the line it writes: the WebSearch|WebFetch ledger that search_log_completeness reads,
the Bash line's schema, and settings.json wiring each tool to it exactly once.
"""
import ast, sys, json, os, pathlib, re, subprocess, tempfile, shutil

HOOK = pathlib.Path(__file__).resolve().parents[2] / ".claude" / "hooks" / "record-command.py"

results = []
def record(tid, name, passed, details=""):
    results.append(bool(passed))
    print(f"  [{'✓' if passed else '✗'}] {tid}: {name}")
    if details and not passed:
        print(f"      {details}")

def load():
    src = HOOK.read_text()
    ns = {}
    exec(src.split("\ntry:\n", 1)[0], ns)
    return ns["open_session"]

def build(tmp, dirs):
    """Rebuild `tmp` to hold EXACTLY `dirs`. {name: (lines_or_None, closed_bool)}

    WIPES FIRST, deliberately. An additive version leaked fixtures between cases:
    a directory left behind by S01 changed which session A03 resolved to, so two
    assertions passed on the order they happened to run in rather than on the code.
    Caught by adding a case, not by the suite going red -- which is the point.
    """
    shutil.rmtree(tmp, ignore_errors=True)
    (tmp / "sessions").mkdir(parents=True, exist_ok=True)
    (tmp / "scratchpad").mkdir(parents=True, exist_ok=True)
    for name, (lines, closed) in dirs.items():
        d = tmp / "scratchpad" / name
        d.mkdir(exist_ok=True)
        if lines is not None:
            (d / "commands.jsonl").write_text(
                "".join(json.dumps(x) + "\n" for x in lines))
        if closed:
            (tmp / "sessions" / f"{name}.md").write_text("record\n")
    return tmp

OPEN, CLOSED = False, True

if not HOOK.exists():
    print(f"  [✗] HOOK MISSING: {HOOK}")
    sys.exit(1)

open_session = load()
tmp = pathlib.Path(tempfile.mkdtemp(prefix="record-command-test-"))
try:
    # ── S: the guess, used only until a line exists to anchor to ──────────────
    # The CLOSED session is deliberately the NEWEST here. If it were the older one,
    # "pick the newest" and "pick the newest OPEN" would agree and this assertion
    # would pass without testing anything -- which is how it was first written.
    build(tmp, {"session_2026-08-24-mine": (None, OPEN),
                "session_2026-08-25-closed": (None, CLOSED)})
    record("S01", "no stated CURRENT and no line of ours: nothing is guessed, however many folders are open or closed",
           open_session(tmp, "SID-A") == "",
           f"got {open_session(tmp, 'SID-A')!r}")

    build(tmp, {"session_2026-08-25-mine": ([{"session_id": "SID-A"}], OPEN)})
    record("S02", "once a line exists the sid anchors the choice",
           open_session(tmp, "SID-A") == "session_2026-08-25-mine")

    # ── A: the anchor, and the hole it closes ────────────────────────────────
    # THE REGRESSION. Writing sessions/<stem>.md is the close-out ritual, and a
    # session routinely keeps working afterwards. Newest-open alone stops matching
    # the live session at that instant and falls into an older one.
    build(tmp, {"session_2026-08-25-mine":            ([{"session_id": "SID-A"}], CLOSED),
                "session_2026-08-21-stale-neverclosed": (None, OPEN)})
    record("A01", "REGRESSION: a session survives writing its own close-out record",
           open_session(tmp, "SID-A") == "session_2026-08-25-mine",
           f"got {open_session(tmp, 'SID-A')!r} — fell back to a stale open session")
    record("A02", "and without the anchor nothing is guessed (the newest-open inference was deleted 2026-12-05)",
           open_session(tmp, None) == "",
           "a guess came back")
    record("A03", "a NEW session inherits neither an anchored directory nor a guessed one",
           open_session(tmp, "SID-B") == "",
           f"got {open_session(tmp, 'SID-B')!r}")

    # ── R: never raise. This runs on every Bash call; an exception here would be
    #      a gap in the research, not just in the record.
    build(tmp, {"session_2026-08-25-mine":  ([{"session_id": "SID-A"}], OPEN),
                "session_2026-08-26-empty": ([], OPEN)})
    record("R01", "an empty log is tolerated",
           open_session(tmp, "SID-A") == "session_2026-08-25-mine")
    (tmp / "scratchpad" / "session_2026-08-26-empty" / "commands.jsonl").write_text("not json\n")
    record("R02", "a malformed log is tolerated",
           open_session(tmp, "SID-A") == "session_2026-08-25-mine")
    record("R03", "no scratchpad directory returns '' rather than raising",
           open_session(pathlib.Path(tempfile.mkdtemp()), "SID-A") == "")
    record("R04", "no open session and no anchor returns '' (caller then files loudly)",
           open_session(build(pathlib.Path(tempfile.mkdtemp()),
                              {"session_2026-08-25-x": (None, CLOSED)}), "SID-Z") == "")

    # --- scratchpad/CURRENT, added 2026-09-02 -------------------------------------
    # These four exist because the inference these tests cover was WRONG IN PRODUCTION
    # while every one of them passed: one harness sid spanned three project sessions,
    # so the sid anchor matched the first directory it ever wrote to and returned it
    # for all three. All 969 lines landed in one folder. A stated fact beats it.
    def with_current(dirs, current, sid="SID-A"):
        t = build(pathlib.Path(tempfile.mkdtemp()), dirs)
        if current is not None:
            (t / "scratchpad" / "CURRENT").write_text(current)
        return open_session(t, sid)

    ours = [{"session_id": "SID-A"}]
    record("C01", "CURRENT outranks the sid anchor pointing at another directory",
           with_current({"pr-127-batch-05": (None, OPEN),
                         "session_2026-09-01-batch-04": (ours, OPEN)},
                        "pr-127-batch-05") == "pr-127-batch-05")

    record("C02", "CURRENT naming a directory that does not exist falls back, never invents",
           with_current({"session_2026-09-01-batch-04": (ours, OPEN)},
                        "pr-999-does-not-exist") == "session_2026-09-01-batch-04")

    record("C03", "a pr-* directory participates in the fallback inference",
           with_current({"pr-127-batch-05": (ours, OPEN)}, None) == "pr-127-batch-05")

    record("C04", "CURRENT is stripped, so a trailing newline still resolves",
           with_current({"pr-127-batch-05": (None, OPEN)},
                        "pr-127-batch-05\n") == "pr-127-batch-05")

    # ── W: the writer must actually record the anchor the reader depends on ──
    src = HOOK.read_text()
    record("W01", "the hook writes session_id onto every line",
           '"session_id":sid' in src.replace(" ", ""),
           "open_session anchors on a field nothing writes — the anchor is dead")

    # W02 exists because THIS SUITE WENT GREEN OVER A DEAD HOOK. load() execs only
    # the text ABOVE the module-level `try:`, so a SyntaxError anywhere below it —
    # on 2026-09-03 a bare `return` at line 258, inside that try — is invisible to
    # every assertion here. settings.json swallows the failure (`2>/dev/null ||
    # true`), so the hook logged NOTHING for two hours and the suite still read
    # 14/14. Compiling the whole file is the one assertion that could have caught
    # it, and it costs a millisecond.
    try:
        compile(src, str(HOOK), "exec")
        record("W02", "the hook file compiles end to end, not just its header", True)
    except SyntaxError as exc:
        record("W02", "the hook file compiles end to end, not just its header", False,
               f"{exc.__class__.__name__} at line {exc.lineno}: {exc.msg}")

    # ── H: the WebSearch|WebFetch ledger (WP14, 2026-10-01) ──────────────────
    # The hook is RUN here, not exec'd in part: these cases are about what lands in
    # the file, which load() above cannot see. scripts/audit/search_log_completeness.py
    # reads these lines; an empty ledger makes it NOTHING-IN-SCOPE, so a hook that
    # silently stopped writing them would turn the audit vacuous, not red.
    def run_hook(payload, stem="session_2026-10-01-ledger"):
        t = build(pathlib.Path(tempfile.mkdtemp()), {stem: (None, OPEN)})
        (t / "scratchpad" / "CURRENT").write_text(stem)
        subprocess.run([sys.executable, str(HOOK)], input=json.dumps(payload), text=True,
                       env=dict(os.environ, CLAUDE_PROJECT_DIR=str(t)), timeout=60)
        f = t / "scratchpad" / stem / "commands.jsonl"
        got = ([json.loads(x) for x in f.read_text().splitlines()] if f.exists() else [])
        shutil.rmtree(t, ignore_errors=True)
        return got

    got = run_hook({"session_id": "SID-W", "tool_name": "WebSearch",
                    "tool_input": {"query": "ramp gradient TEK17", "allowed_domains": ["dibk.no"]},
                    "tool_response": {"query": "ramp gradient TEK17", "results": []}})
    record("H01", "a WebSearch payload writes ONE line: tool, query, session_id, response hash",
           len(got) == 1 and got[0].get("tool") == "WebSearch"
           and got[0].get("query") == "ramp gradient TEK17"
           and got[0].get("allowed_domains") == ["dibk.no"]
           and got[0].get("session_id") == "SID-W" and got[0].get("response_sha256"),
           f"got {got!r}")

    # A non-dict tool_input is truthy, so `d.get("tool_input") or {}` kept it and `.get`
    # raised inside the module try: no line at all. The docstring promises the line lands.
    got = run_hook({"session_id": "SID-W", "tool_name": "WebSearch",
                    "tool_input": "notadict", "tool_response": None})
    record("H06", "a WebSearch with a non-dict tool_input still writes its line (query null)",
           len(got) == 1 and got[0].get("tool") == "WebSearch" and got[0].get("query") is None
           and got[0].get("input_keys") is None, f"got {got!r}")

    got = run_hook({"session_id": "SID-W", "tool_name": "WebFetch",
                    "tool_input": {"url": "https://example.org/a", "prompt": "p"},
                    "tool_response": "a model-written summary"})
    record("H02", "a WebFetch payload writes ONE line carrying tool and url",
           len(got) == 1 and got[0].get("tool") == "WebFetch"
           and got[0].get("url") == "https://example.org/a", f"got {got!r}")

    # GAP-729: a web search counts towards the stopping rule only if its result list is saved, and the harness is the only
    # place that sees the list. The saved list must link to the query that ran and to no other, and must hold no summary.
    def saved(payload):
        t = build(pathlib.Path(tempfile.mkdtemp()), {"session_2026-10-01-ledger": (None, OPEN)})
        (t / "scratchpad" / "CURRENT").write_text("session_2026-10-01-ledger")
        subprocess.run([sys.executable, str(HOOK)], input=json.dumps(payload), text=True,
                       env=dict(os.environ, CLAUDE_PROJECT_DIR=str(t)), timeout=60)
        line = json.loads((t / "scratchpad" / "session_2026-10-01-ledger" / "commands.jsonl").read_text())
        return t, line.get("result_artefact")

    SEARCH = {"session_id": "SID-W", "tool_name": "WebSearch", "tool_input": {"query": "Rampe Rollstuhl 10.1/x"},
              "tool_response": {"query": "Rampe Rollstuhl 10.1/x", "results": [
                  {"tool_use_id": "u", "content": [{"title": "T", "url": "https://example.org/t"}]}, "SUMMARY-TEXT"]}}
    t, art = saved(SEARCH)
    sys.path.insert(0, str(HOOK.parents[2] / "scripts" / "research"))
    import retrieval_log                                                    # noqa: E402
    retrieval_log.dbcore_module().REPO_ROOT = t.resolve()
    retrieval_log.LOG_ROOT = t.resolve() / "retrieval-log"

    def links(query):
        try:
            return bool(retrieval_log.check_artefact_link(art, query_text=query))
        except ValueError:
            return False
    n_held = retrieval_log.check_artefact_link(art, query_text="Rampe Rollstuhl 10.1/x").get("results")
    record("H10", "a WebSearch's result list is saved under the running session, without the summary, and named on its line",
           bool(art) and json.loads((t / art).read_text())["results"] == [{"title": "T", "url": "https://example.org/t"}]
           and "SUMMARY-TEXT" not in (t / art).read_text(), f"got {art!r}")
    record("H11", "the saved list links to the query that ran, and to no other",
           links("rampe rollstuhl 10.1/x") and not links("Rampe Rollstuhl") and not links("Rampe Rollstuhl 10.1/x Neigung"))
    record("H12", "a saved list is never the retrieval of a source whose DOI or address was in the query",
           not retrieval_log.manifest_lines_for(doi="10.1/x") and not retrieval_log.manifest_lines_for(url="https://example.org/t"))
    shutil.rmtree(t, ignore_errors=True)
    t, art = saved({**SEARCH, "tool_response": {"query": "q", "results": ["Web search error: unavailable"]}})
    record("H13", "a search the engine refused saves no list", art is None and not (t / "retrieval-log").exists())
    record("H14", "the link reports how many results the list holds, which log-search compares with the row", n_held == 1)
    shutil.rmtree(t, ignore_errors=True)

    # The Bash line keeps every key it had and gains exactly one: `tool`.
    BASH_KEYS = {"ts", "cwd", "command", "exit", "is_error", "session_id", "interrupted",
                 "response_keys", "stdout_sha256", "bytes", "stderr_sha256", "stderr_bytes"}
    got = run_hook({"session_id": "SID-W", "tool_name": "Bash", "cwd": "/x",
                    "tool_input": {"command": "echo hi"},
                    "tool_response": {"stdout": "hi\n", "stderr": "", "interrupted": False}})
    record("H03", "the Bash path is unchanged: one line, its old keys plus `tool: Bash`",
           len(got) == 1 and set(got[0]) == BASH_KEYS | {"tool"}
           and got[0]["tool"] == "Bash" and got[0]["command"] == "echo hi",
           f"got {got!r}")

    got = run_hook({"session_id": "SID-W", "tool_name": "Read",
                    "tool_input": {"file_path": "/x"}, "tool_response": "text"})
    record("H04", "a tool that is neither Bash nor WebSearch/WebFetch writes nothing",
           got == [], f"got {got!r}")

    # Rank 4 (DESIGN.md §6.1; CRITIQUE-1 C12): a connector search writes a search line the audit reads,
    # carrying `query` under the same key as a WebSearch line.
    for tool in ("mcp__PubMed__search_articles", "mcp__Consensus__search",
                 "mcp__Scholar_Gateway__semanticSearch"):
        got = run_hook({"session_id": "SID-W", "tool_name": tool,
                        "tool_input": {"query": "ramp gradient wheelchair", "max_results": 20},
                        "tool_response": [{"type": "text", "text": "{\"results\": []}"}]})
        record("H07", f"a {tool} payload writes ONE search line: tool, query, response hash",
               len(got) == 1 and got[0].get("tool") == tool
               and got[0].get("query") == "ramp gradient wheelchair"
               and got[0].get("response_sha256") and "url" not in got[0], f"got {got!r}")
    got = run_hook({"session_id": "SID-W", "tool_name": "mcp__PubMed__find_related_articles",
                    "tool_input": {"pmids": ["1"]}, "tool_response": []})
    record("H08", "a connector tool that is not a query search writes nothing", got == [], f"got {got!r}")
    _uuid = "mcp__c1104884-ff76-428d-a0a4-aaf804ff7eab__"
    got = run_hook({"session_id": "SID-W", "tool_name": _uuid + "search_articles",
                    "tool_input": {"query": "ramp gradient wheelchair"}, "tool_response": []})
    got2 = run_hook({"session_id": "SID-W", "tool_name": _uuid + "find_related_articles",
                     "tool_input": {"pmids": ["1"]}, "tool_response": []}) + run_hook(
                    {"session_id": "SID-W", "tool_name": _uuid + "search", "tool_input": {"query": "private"}, "tool_response": []})
    record("H09", "a connector named by its id leaves a line for a research search and none for a lookup or a bare `search`",
           len(got) == 1 and got[0]["query"] == "ramp gradient wheelchair" and got2 == [], f"got {got!r} {got2!r}")

    # Correction 13: a `Bash|WebSearch|WebFetch` matcher beside the `Bash` one fires the
    # hook twice per Bash call. Matcher semantics are the harness's and were not measured
    # when this was wired, so BOTH readings are tested -- whole-name and substring.
    # The hook's WEB_TOOLS is the one home of which non-Bash tools it records; the matcher must fire for each.
    web_tools = next(ast.literal_eval(n.value) for n in ast.parse(HOOK.read_text()).body
                     if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "WEB_TOOLS")
    settings = json.loads((HOOK.parents[1] / "settings.json").read_text(encoding="utf-8"))
    wired = [h.get("matcher", "") for h in settings["hooks"]["PostToolUse"]
             if any("record-command.py" in x.get("command", "") for x in h.get("hooks", []))]
    fires = {tool: (sum(bool(re.fullmatch(m, tool)) for m in wired),
                    sum(bool(re.search(m, tool)) for m in wired))
             for tool in ("Bash",) + web_tools + (_uuid + "search_articles", _uuid + "semanticSearch")}
    record("H05", "settings.json wires the hook exactly ONCE for Bash and for each tool in the "
           "hook's WEB_TOOLS", "WebSearch" in web_tools and all(v == (1, 1) for v in fires.values()),
           f"(fullmatch, search) counts per tool: {fires}; matchers {wired}")
finally:
    shutil.rmtree(tmp, ignore_errors=True)

print("\n" + "=" * 70)
print(f"EXAMINED: {len(results)} assertion(s)")
print(f"RESULTS: {sum(results)}/{len(results)} tests passed")
if sum(results) < len(results):
    print(f"FAILED: {len(results) - sum(results)}")
print("=" * 70)
sys.exit(0 if sum(results) == len(results) else 1)
