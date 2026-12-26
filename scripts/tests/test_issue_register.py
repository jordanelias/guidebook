#!/usr/bin/env python3
"""The issue register (migration 180) and the writer repairs that shipped with it, each shown to fire and to pass.

WHAT REACHES THE GUIDEBOOK WITHOUT THESE CASES. A fault that recurs in every research run reads as many small ones, or is
lost with the terminal, so it is met again; a label or class recorded wrongly is corrected by a hand statement that no
rule holds; a Co-1 source held as a PDF cannot be admitted, or is admitted on a name its bytes do not carry.

Everything runs on a copy of the database and a temporary tree with its own scratchpad/ (rows marked TASK-FIXTURE).
"""
import contextlib
import io
import json
import os
import shutil
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
os.chdir(REPO)
TMP = Path(tempfile.mkdtemp(prefix="guidebook-ir-"))
DB = TMP / "guidebook.db"
shutil.copy(REPO / "data" / "guidebook.db", DB)
os.environ["GUIDEBOOK_DB_PATH"] = str(DB)
sys.path[:0] = [str(REPO / "scripts"), str(REPO / "scripts" / "research"), str(REPO)]
import db                                                              # noqa: E402
import dbcore                                                          # noqa: E402
import preserve_transcripts                                            # noqa: E402
import retrieval_log                                                   # noqa: E402

S = "session_2026-01-09-issue-register-fixture"
results = []


def record(tid, name, passed, details=""):
    results.append(bool(passed))
    print(f"  [{'✓' if passed else '✗'}] {tid}: {name}")
    if details and not passed:
        print(f"      {str(details)[:700]}")


def refusal(fn, *a, **k):
    """The refusal's sentence, or None when the call was accepted."""
    try:
        fn(*a, **k)
    except dbcore.Refusal as exc:
        return str(exc)
    return None


def q(sql, *a):
    c = sqlite3.connect(DB)
    try:
        return c.execute(sql, a).fetchall()
    finally:
        c.close()


def hand(sql, *a):
    c = sqlite3.connect(DB)
    with c:
        c.execute(sql, a)
    c.close()


def folder(stem, refusals=(), issues=(), fixes=()):
    d = TMP / "load" / stem
    d.mkdir(parents=True, exist_ok=True)
    rows = {"refusals": [{"refusal_id": f"{stem}-{i}", "ts": f"2026-01-0{i + 1} 10:00:00.000001", "session": stem,
                          "script": "scripts/db.py", "verb": "fixture-verb", "argv": ["fixture-verb", "x"], "sentence": s,
                          "db": "x"} for i, s in enumerate(refusals)],
            "issues": [{"session": stem, "tool": "fixture tool", "command": "c", "held_back": "h", **r} for r in issues],
            "spot-repairs": list(fixes)}
    for name, lines in rows.items():
        (d / f"{name}.jsonl").write_text("".join(json.dumps(r) + "\n" for r in lines), encoding="utf-8")
    return d


# ---- the loader -----------------------------------------------------------------------------------------------------
A, B = "session_2026-01-01-ir-a", "session_2026-01-02-ir-b"
MSG = "TASK-FIXTURE {} parameter {} refused: 'x' is not in ['a', 'b']. Nothing was written."
fix = {"issue_key": "ir-label", "model": "m", "table": "source_clauses", "row_key": "clause_id=1", "column": "loc_section",
       "before": 6, "after": None, "statement": "UPDATE x", "reason": "r", "recheck": "ok"}
fa = folder(A, [MSG.format("REF-00001", 3), MSG.format("REF-00002", 44)],
            [{"issue_key": "ir-label", "ts": "2026-01-01T09:00:00Z", "message": "TASK-FIXTURE no verb corrects a label"},
             {"issue_key": "ir-same", "ts": "2026-01-01T09:30:00Z", "message": "REFUSING: " + MSG.format("REF-00009", 7)}],
            [fix, {**fix, "column": "loc_part"}, {**fix, "issue_key": "ir-unknown"}])
one = db.load_issues(fa, S)
again = db.load_issues(fa, S)
record("IR-01", "two refusals of one shape and an issue line repeating them are one problem that happened twice; a different "
       "issue is a second one; a hand fix whose key names no problem is reported, not dropped",
       one["occurrences_added"] == 3 and len(one["gaps_opened"]) == 2 and one["handfixes_added"] == 2
       and len(one["problems"]) == 1 and "ir-unknown" in one["problems"][0], one)
record("IR-02", "loading the same folder again adds nothing",
       (again["occurrences_added"], again["gaps_opened"], again["handfixes_added"]) == (0, [], 0), again)
shape_gap = q("SELECT gap_id FROM gap_occurrences WHERE occurred_in_session=? AND message LIKE '%refused%' LIMIT 1", A)[0][0]
two = db.load_issues(folder(B, [MSG.format("REF-00077", 5)]), S)
row = q("SELECT occurrences, session_count, sessions, first_at, last_at FROM v_issue_register WHERE gap_id=?", shape_gap)[0]
record("IR-03", "the same shape in another session files under the same row, and the view counts 3 in 2 sessions",
       two["gaps_opened"] == [] and row[:2] == (3, 2) and {A, B} == set(row[2].split(",")) and row[3] < row[4], (two, row))
label_gap = q("SELECT DISTINCT gap_id FROM gap_occurrences WHERE issue_key='ir-label'")[0][0]
hf = q("SELECT gap_id, occurrence_id, value_before, value_after FROM gap_handfixes WHERE fixed_in_session=? ORDER BY 1", A)
record("IR-04", "a hand fix points at its problem and at the occurrence in its own session, and holds before and after",
       len(hf) == 2 and all(h[0] == label_gap and h[1] and h[2:] == ("6", None) for h in hf), hf)
db.close_gap(label_gap, "CLOSED-DUPLICATE", shape_gap, S, resolution_kind="duplicate")
C = "session_2026-01-03-ir-c"
db.load_issues(folder(C, (), [{"issue_key": "ir-label", "ts": "2026-01-03T00:00:00Z", "message": "TASK-FIXTURE again"}]), S)
record("IR-05", "a new occurrence of a problem closed as a duplicate files under the original, and what the duplicate "
       "holds stays with it",
       q("SELECT gap_id FROM gap_occurrences WHERE occurred_in_session=?", C) == [(shape_gap,)]
       and q("SELECT COUNT(*) FROM gap_occurrences WHERE gap_id=?", label_gap) == [(1,)])
db.close_gap(shape_gap, "CLOSED-INVALID", "TASK-FIXTURE the refusal was right", S, resolution_kind="reason")
hand("UPDATE gap_occurrences SET occurred_at='2999-01-01 00:00' WHERE occurred_in_session=?", C)
record("IR-06", "a problem met again after it was closed says so",
       q("SELECT since_closed FROM v_issue_register WHERE gap_id=?", shape_gap) == [(1,)])
with contextlib.redirect_stdout(io.StringIO()) as listed:
    db.print_issues(open_only=True)
record("IR-31", "issues --open lists a problem closed as invalid and met again since",
       f"{shape_gap}  CLOSED-INVALID" in listed.getvalue(), listed.getvalue()[:600])
G, H = "session_2026-01-08-ir-g", "session_2026-01-09-ir-h"
seen = [{"issue_key": "ir-often", "ts": f"2026-01-08T0{i}:00:00Z", "message": "TASK-FIXTURE order: often"} for i in (1, 2, 3)]
wide = {"issue_key": "ir-wide", "ts": "2026-01-08T04:00:00Z", "message": "TASK-FIXTURE order: wide"}
db.load_issues(folder(G, (), [*seen, wide]), S)
db.load_issues(folder(H, (), [{**wide, "ts": "2026-01-09T04:00:00Z"}]), S)
with contextlib.redirect_stdout(io.StringIO()) as listed:
    db.print_issues(match="TASK-FIXTURE order")
text = listed.getvalue()
record("IR-32", "a problem met in two sessions is printed before one met more often in one",
       0 <= text.find("TASK-FIXTURE order: wide") < text.find("TASK-FIXTURE order: often") and "2 session(s), 2x" in text, text)
D = "session_2026-01-04-ir-d"
bad = folder(D)
(bad / "issues.jsonl").write_text('{"issue_key": \n', encoding="utf-8")
(TMP / "load" / "not-a-session").mkdir()
record("IR-07", "a file that is not JSON Lines and a folder not named for a session are refused",
       "not JSON" in (refusal(db.load_issues, bad, S) or "")
       and "not a folder named for a session" in (refusal(db.load_issues, TMP / "load" / "not-a-session", S) or ""))
with db.connect(readonly=True) as conn:
    order = dbcore.writable_tables(conn)
record("IR-08", "both tables are in the capture set, parents first",
       order.index("gaps") < order.index("gap_occurrences") < order.index("gap_handfixes"))

E = "session_2026-01-06-ir-f"
odd = folder(E, (), [{"issue_key": "ir-two", "ts": "2026-01-06T00:00:00Z", "message": m} for m in ("TASK-FIXTURE one", "TASK-FIXTURE two")]
             + [{"issue_key": "ir-bad", "ts": "10:05 today", "message": "x"}],
             [{**fix, "issue_key": "ir-two", "before": a, "after": b} for a, b in (("a", "b"), ("b", "c"))])
(odd / "refusals.jsonl").write_text("".join(json.dumps({"ts": "2026-01-06 10:00:00", "session": s, "script": "scripts/db.py", "verb": v,
    "argv": [], "sentence": m}) + "\n" for s, v, m in ((E, "v1", "KeyError: 'ref_id'"), (E, "v2", "KeyError: 'slug'"),
    ("session_2026-01-07-ir-elsewhere", "v1", "TASK-FIXTURE elsewhere"))) + json.dumps({"session": E, "sentence": "no time"}) + "\n", encoding="utf-8")
got, more = db.load_issues(odd, S), db.load_issues(odd, S)
record("IR-24", "lines that share a time are kept apart; two crashes are two problems; a line that names another session is filed "
       "under it; a cell changed twice is two fixes; a line with no time is reported and stops nothing",
       got["occurrences_added"] == 5 and got["handfixes_added"] == 2 and len(got["problems"]) == 2 and len(got["gaps_opened"]) == 4
       and q("SELECT COUNT(*) FROM gap_occurrences WHERE occurred_in_session='session_2026-01-07-ir-elsewhere'") == [(1,)]
       and more["occurrences_added"] == more["handfixes_added"] == 0, (got, more))

# ---- capture: the scripts that kept nothing --------------------------------------------------------------------------
tree = TMP / "tree"
(tree / "scratchpad" / S).mkdir(parents=True)
(tree / "scratchpad" / "CURRENT").write_text(S + "\n", encoding="utf-8")


def run(script, *args, current=True):
    """Run a script with dbcore.REPO_ROOT pointed at the temporary tree; its exit code, and the lines it left there."""
    kept = tree / "scratchpad" / S / "refusals.jsonl"
    kept.unlink(missing_ok=True)
    code = ("import runpy, sys, pathlib; sys.path[:0] = ['scripts', 'scripts/research']; import dbcore; "
            f"dbcore.REPO_ROOT = pathlib.Path({str(tree if current else TMP)!r}); sys.argv = {[script, *args]!r}; "
            f"runpy.run_path({script!r}, run_name='__main__')")
    r = subprocess.run([sys.executable, "-c", code], cwd=REPO, capture_output=True, text=True,
                       env={**os.environ, "GUIDEBOOK_DB_PATH": str(TMP / "none" / "x.db")})
    return r.returncode, [json.loads(x) for x in kept.read_text(encoding="utf-8").splitlines()] if kept.is_file() else []


cases = {"scripts/migrate_db.py": ("--dry-run", "--rebuild", str(TMP / "r.db")),
         "scripts/research/emit_batch_sql.py": ("--scratch", str(DB), "--canonical", str(DB)),
         "scripts/research/page_image.py": ("--artefact", "none.pdf", "--session", S, "--pages", "1"),
         "scripts/research/retrieval_log.py": ("--session", S)}
got = {s: run(s, *a) for s, a in cases.items()}
record("IR-09", "migrate_db, emit_batch_sql, page_image and retrieval_log each fail as before and leave one line saying why",
       all(rc and len(ls) == 1 and ls[0]["script"] == s and ls[0]["sentence"] for s, (rc, ls) in got.items()), got)
(TMP / "none").mkdir()
(TMP / "none" / "x.db").write_text("not a database " * 99, encoding="utf-8")
crash = run("scripts/migrate_db.py")
record("IR-10", "a crash is kept with its exception; with no running session nothing is kept",
       crash[0] == 1 and len(crash[1]) == 1 and "DatabaseError" in crash[1][0]["sentence"]
       and run("scripts/migrate_db.py", current=False)[1] == [], crash)
_root, dbcore.REPO_ROOT, _log, retrieval_log.LOG_ROOT = dbcore.REPO_ROOT, tree, retrieval_log.LOG_ROOT, TMP / "log"
retrieval_log.fetch("http://127.0.0.1:9/x?q=1", S)
kept = [json.loads(x) for x in (tree / "scratchpad" / S / "issues.jsonl").read_text(encoding="utf-8").splitlines()]
dbcore.REPO_ROOT, retrieval_log.LOG_ROOT = _root, _log
record("IR-11", "a retrieval that failed is an issue line, owing no disposition, in the shape load-issues reads",
       len(kept) == 1 and kept[0]["issue_key"].startswith("retrieval: ") and kept[0]["session"] == S and "?q" not in kept[0]["command"]
       and db.load_issues(folder("session_2026-01-05-ir-e", (), [{**kept[0], "session": "session_2026-01-05-ir-e"}]), S)["occurrences_added"] == 1, kept)

# ---- correct-cell ----------------------------------------------------------------------------------------------------
form, term = q("SELECT form_id, term_id FROM term_aliases WHERE alias_type='SYNONYM' LIMIT 1")[0]
done = db.correct_cell("term_aliases", form, {"alias_type": "BROADER"}, "TASK-FIXTURE", S)
after = q("SELECT alias_type, notes, updated_by_session FROM term_aliases WHERE form_id=?", form)[0]
record("IR-12", "an alias type is corrected in place, with what it replaced and why in the row's notes",
       after[0] == "BROADER" and "'SYNONYM' -> 'BROADER': TASK-FIXTURE" in after[1] and after[2] == S, (done, after))
said = [refusal(db.correct_cell, *a, S) for a in (
    ("term_aliases", form, {"alias_type": "TRANSLATION"}, "r"), ("term_aliases", form, {"alias_type": "NOPE"}, "r"),
    ("term_aliases", form, {"alias_type": "BROADER"}, "r"), ("term_aliases", form, {"alias": "x"}, "r"),
    ("term_aliases", 10**9, {"alias_type": "SYNONYM"}, "r"), ("term_aliases", form, {"alias_type": "SYNONYM"}, " "),
    ("specifications", 1, {"state": "x"}, "r"))]
wants = ("no writer gives", "does not accept", "already", "not correctable", "no such row", "--reason", "not one of")
record("IR-13", "refused: a type no writer gives, one outside the CHECK, the value held, a cell outside the list (the form "
       "itself), an unknown row, no reason, another table", all(w in (s or "") for w, s in zip(wants, said)), said)
cl = q("SELECT clause_id, loc_section FROM source_clauses WHERE loc_section IS NOT NULL AND loc_paragraph IS NOT NULL LIMIT 1")[0]
db.correct_cell("source_clauses", cl[0], {"loc_section": "TASK-FIXTURE section", "loc_paragraph": None}, "misread", S)
record("IR-14", "two labels of a clause move together, one of them emptied; which reading it is from is not correctable",
       q("SELECT loc_section, loc_paragraph FROM source_clauses WHERE clause_id=?", cl[0]) == [("TASK-FIXTURE section", None)]
       and "not correctable" in refusal(db.correct_cell, "source_clauses", cl[0], {"scan_id": "1"}, "r", S))
ran = q("SELECT exec_id FROM search_executions WHERE results_found > 0 LIMIT 1")[0][0]
filed = q("SELECT e.exec_id FROM search_executions e JOIN search_candidates c USING (exec_id) WHERE e.slug IS NOT NULL LIMIT 1")[0][0]
zero = q("SELECT exec_id FROM search_executions WHERE absence_class='wrong_index' AND deferred_reason IS NULL AND "
         "exec_id NOT IN (SELECT exec_id FROM search_execution_forms) LIMIT 1")[0][0]
other = q("SELECT slug FROM slugs WHERE slug NOT IN (SELECT slug FROM search_executions WHERE slug IS NOT NULL) LIMIT 1")[0][0]
said = [refusal(db.correct_cell, "search_executions", *a, "r", S) for a in (
    (ran, {"absence_class": "wrong_index"}), (filed, {"slug": other}), (zero, {"absence_class": "genuine_absence"}),
    (zero, {"language": "XX"}), (zero, {"slug": "no-such-slug"}))]
db.correct_cell("search_executions", zero, {"absence_class": "query_shape_failure"}, "TASK-FIXTURE", S)
record("IR-15", "a search's absence class is corrected; refused: a class on a search that found something, a slug its "
       "candidates do not share, genuine_absence with no attested form fired, an unknown language or slug",
       q("SELECT absence_class FROM search_executions WHERE exec_id=?", zero) == [("query_shape_failure",)]
       and all(w in (s or "") for w, s in zip(("ran and found nothing", "found under", "genuine_absence", "XX", "no-such-slug"), said))
       and "states why" in (refusal(db.correct_cell, "search_executions", zero, {"absence_class": None}, "r", S) or ""), said)
record("IR-16", "an edition not in the text logged for the source is refused, one that is there lands",
       "not in the text logged" in (refusal(db.correct_cell, "evidence_sources", "REF-01121", {"edition": "99. Auflage"}, "r", S) or "")
       and "too short" in (refusal(db.correct_cell, "evidence_sources", "REF-01121", {"edition": "2"}, "r", S) or "")
       and refusal(db.correct_cell, "evidence_sources", "REF-01121", {"edition": "2. Auflage 05/2024"}, "r", S) is None)

for table, pk, col, value in (("search_candidates", "candidate_id", "harm_finding", "1"), ("search_candidates", "candidate_id", "notes", "right"),
                              ("source_scans", "scan_id", "notes", "right"), ("extraction_lens_links", "link_id", "basis_reason", "right"),
                              ("observed_terms", "observation_id", "locator", "p. 9"), ("extraction_relations", "relation_id", "to_label", "right"),
                              ("evidence_population_match", "match_id", "sample_size", "7"), ("connections", "con_id", "description", "right"),
                              ("gaps", "gap_id", "description", "right"), ("base_parameters", "parameter_id", "direction_rationale", "right"),
                              ("evidence_sources", "ref_id", "pub_year_note", "right"),
                              ("source_slug_links", "ref_id || '/' || slug", "relevance_note", "right"),
                              ("citation_mining", "slug || '/' || local_ref_id", "notes", "right")):
    trail = db._CORRECTABLE_CELLS[table][0]
    was = "= 0" if col == "harm_finding" else "NOT LIKE '%|| %'" if col == trail else "IS NOT NULL"
    key = q(f"SELECT {pk} FROM {table} WHERE {col} {was} LIMIT 1")[0][0]
    db.correct_cell(table, key, {col: value}, "TASK-FIXTURE", S)
    now, note = q(f"SELECT {col}, {trail} FROM {table} WHERE {pk}=?", key)[0]
    record(f"IR-25 {table}.{col}", "a recorder's cell is corrected in place, the reason dated beside it",
           str(now).startswith(value) and note.endswith("TASK-FIXTURE") and (col != trail or note.startswith("right || CORRECTED")), (now, note))

key, was = q("SELECT match_id, sample_size FROM evidence_population_match WHERE sample_size IS NOT NULL AND mismatch_note NOT LIKE '%|| %' LIMIT 1")[0]
db.correct_cell("evidence_population_match", key, {"sample_size": "7000", "mismatch_note": "right"}, "TASK-FIXTURE", S)
record("IR-26", "a cell corrected together with the note its trail goes to keeps its old value there",
       f"sample_size {was!r} -> '7000'" in q("SELECT mismatch_note FROM evidence_population_match WHERE match_id=?", key)[0][0])
key, = q("SELECT candidate_id FROM search_candidates WHERE harm_finding=1 LIMIT 1")[0]
r = refusal(db.correct_cell, "search_candidates", key, {"harm_finding": "0"}, "r", S)
record("IR-27", "a candidate's harm flag is not taken away", "never taken away" in (r or ""), r)
key, was = q("SELECT extraction_id, setting FROM source_value_extractions WHERE setting <> '' AND retired_at IS NULL AND clause_id IS NULL AND harm_finding=0 "
             "AND figure_role='finding' AND extraction_id NOT IN (SELECT from_extraction_id FROM extraction_relations) LIMIT 1")[0]
db.correct_cell("source_value_extractions", key, {"setting": "right", "loc_section": "9"}, "TASK-FIXTURE", S)
now = q("SELECT setting, loc_section, notes FROM source_value_extractions WHERE extraction_id=?", key)[0]
note = now[2].replace("CORRECTED", "right. || CORRECTED", 1)
said = refusal(db.correct_cell, "source_value_extractions", key, {"notes": "right"}, "r", S)
record("IR-29", "a note is rewritten around its dated lines, never without them",
       "drops the dated line" in (said or "") and refusal(db.correct_cell, "source_value_extractions", key, {"notes": note}, "r", S) is None, said)
key2, = q("SELECT extraction_id FROM source_value_extractions WHERE setting <> '' AND retired_at IS NULL AND extraction_status='verified' LIMIT 1")[0]
db.correct_cell("source_value_extractions", key2, {"setting": "TASK-FIXTURE"}, "r", S)
record("IR-30", "a verified figure whose setting is changed is to be read again",
       q("SELECT extraction_status FROM source_value_extractions WHERE extraction_id=?", key2)[0][0] == "preliminary")
gone, = q("SELECT extraction_id FROM source_value_extractions WHERE retired_at IS NOT NULL LIMIT 1")[0]
said = [refusal(db.correct_cell, "source_value_extractions", *a, "r", S) for a in (
    (gone, {"setting": "x"}), (key, {"setting": None}), (key, {"claimed_value": "1"}), (key, {"claim_text": "x"}),
    (key, {"harm_finding": "0"}), (key, {"harm_finding": "1"}))]
record("IR-28", "a figure's setting and place are corrected in place, the old words kept in its notes; refused: a retired figure, an "
       "emptied cell, its value, its quote, a harm flag with nothing said to fall short", now[:2] == ("right", "9") and f"setting {was!r} -> 'right'" in now[2]
       and all(w in (s or "") for w, s in zip(("was retired", "never emptied", "not correctable", "not correctable", "already", "what fell short"), said)), (now, said))

# ---- copied words, and the cells no verb reached (GAP-1049, 1050, 1055, 1064, 1074, 1075, 1086, 1091, 1093) ------------


def scoped(text, ref):
    return bool(text) and db._saved_text_has(text, ref)


def shorter(text):
    """The text less its last word: still a passage of the same file."""
    return text.rsplit(None, 1)[0]


clid, ref, words = next(r for r in q(
    "SELECT c.clause_id, s.ref_id, c.clause_text FROM source_clauses c JOIN source_scans s USING (scan_id) WHERE "
    "length(c.clause_text) > 80 AND c.clause_id NOT IN (SELECT clause_id FROM source_value_extractions WHERE clause_id "
    "IS NOT NULL) ORDER BY c.clause_id") if scoped(r[2], r[1]))
bad = refusal(db.correct_cell, "source_clauses", clid, {"clause_text": "TASK-FIXTURE words no file holds"}, "r", S)
db.correct_cell("source_clauses", clid, {"clause_text": shorter(words)}, "TASK-FIXTURE cut", S)
now, note = q("SELECT clause_text, notes FROM source_clauses WHERE clause_id=?", clid)[0]
used, claim = next((r for r in q(
    "SELECT c.clause_id, x.claim_text FROM source_clauses c JOIN source_scans s USING (scan_id) JOIN "
    "source_value_extractions x ON x.clause_id=c.clause_id WHERE x.retired_at IS NULL AND x.claim_text IS NOT NULL "
    "ORDER BY c.clause_id")))
held_words, held_ref = q("SELECT c.clause_text, s.ref_id FROM source_clauses c JOIN source_scans s USING (scan_id) "
                         "WHERE c.clause_id=?", used)[0]
drops = refusal(db.correct_cell, "source_clauses", used, {"clause_text": claim[:len(claim) // 2]}, "r", S)
record("IR-35", "a clause's words are corrected to another passage of the file read, the old words not copied into its "
       "note (they are never shown); refused: words the file does not hold, and words that drop a figure's quote",
       "not a passage" in (bad or "") and now == shorter(words) and "clause_text rewritten" in note and words not in note
       and "not inside" in (drops or ""), (bad, note, drops))

oid, ref, form, quote = next(r for r in q(
    "SELECT observation_id, ref_id, surface_form, context_quote FROM observed_terms WHERE context_quote IS NOT NULL "
    "ORDER BY observation_id") if scoped(r[3], r[1]) and retrieval_log.phrase_in_quote(r[2], shorter(r[3]))
    and len(r[3]) > 80)
said = [refusal(db.correct_cell, "observed_terms", oid, {"context_quote": v}, "r", S)
        for v in (f"{form} TASK-FIXTURE words no file holds", None, next(
            w for w in quote.split() if len(w) > 3 and not retrieval_log.phrase_in_quote(form, w)))]
db.correct_cell("observed_terms", oid, {"context_quote": shorter(quote)}, "TASK-FIXTURE", S)
now, note = q("SELECT context_quote, notes FROM observed_terms WHERE observation_id=?", oid)[0]
record("IR-36", "an observed phrase's quote is corrected to words saved for its source, the old quote kept in its "
       "notes; refused: words no file holds, an emptied quote, words without the phrase",
       all(w in (s or "") for w, s in zip(("not in a file saved", "not in a file saved", "does not occur inside"), said))
       and now == shorter(quote) and repr(quote) in note, (said, now, note))

rel, ref, quote = next(r for r in q(
    "SELECT r.relation_id, x.ref_id, r.quote FROM extraction_relations r JOIN source_value_extractions x ON "
    "x.extraction_id=r.from_extraction_id WHERE r.to_label IS NOT NULL AND r.to_kind <> 'unnamed' ORDER BY 1")
    if scoped(r[2], r[1]) and len(r[2]) > 40)
hand("UPDATE extraction_relations SET stated='inferred', to_label='TASK-FIXTURE referent' WHERE relation_id=?", rel)
said = [refusal(db.correct_cell, "extraction_relations", rel, v, "r", S) for v in (
    {"quote": "TASK-FIXTURE words no file holds"}, {"stated": "named"}, {"stated": "nope"},
    {"to_kind": "unnamed"}, {"to_kind": None})]
db.correct_cell("extraction_relations", rel, {"quote": shorter(quote), "stated": "unnamed", "to_kind": "unnamed"},
                "TASK-FIXTURE", S)
now = q("SELECT quote, stated, to_kind, notes FROM extraction_relations WHERE relation_id=?", rel)[0]
row_edge = q("SELECT relation_id FROM extraction_relations WHERE to_extraction_id IS NOT NULL LIMIT 1")[0][0]
said.append(refusal(db.correct_cell, "extraction_relations", row_edge, {"to_kind": "standard"}, "r", S))
record("IR-37", "a relation's quote, stated and to_kind are corrected, together where the schema ties them; refused: a "
       "quote no file holds, named where the quote lacks the label, a word outside the CHECK, unnamed against a stated "
       "referent, a label left without a kind, a kind on a row referent",
       now[:3] == (shorter(quote), "unnamed", "unnamed") and "'inferred' -> 'unnamed'" in now[3]
       and all(w in (s or "") for w, s in zip(("not in a file saved", "does not hold that label", "does not accept",
                                               "schema refuses", "row referent", "row referent"), said)), (now, said))

gap = q("SELECT gap_id FROM gaps LIMIT 1")[0][0]
db.correct_cell("gaps", gap, {"section": "TASK-FIXTURE section"}, "TASK-FIXTURE", S)
cand = q("SELECT candidate_id FROM search_candidates WHERE tier_guess=5 LIMIT 1")[0][0]
word = refusal(db.correct_cell, "search_candidates", cand, {"tier_guess": "Co-1"}, "r", S)
high = refusal(db.correct_cell, "search_candidates", cand, {"tier_guess": "9"}, "r", S)
db.correct_cell("search_candidates", cand, {"tier_guess": "3"}, "TASK-FIXTURE", S)
three = q("SELECT tier_guess FROM search_candidates WHERE candidate_id=?", cand)
db.correct_cell("search_candidates", cand, {"tier_guess": None}, "TASK-FIXTURE", S)
record("IR-38", "a gap's section and a candidate's guessed tier are corrected or the guess emptied; a tier that is no "
       "number from 1 to 6 is refused",
       q("SELECT section FROM gaps WHERE gap_id=?", gap) == [("TASK-FIXTURE section",)] and three == [(3,)]
       and q("SELECT tier_guess FROM search_candidates WHERE candidate_id=?", cand) == [(None,)]
       and "schema refuses" in (word or "") and "schema refuses" in (high or ""), (word, high))

mid, ref = q("SELECT match_id, ref_id FROM evidence_population_match WHERE study_population IS NOT NULL LIMIT 1")[0]
db.correct_cell("evidence_population_match", mid, {"study_population": "TASK-FIXTURE people"}, "TASK-FIXTURE", S)
now = q("SELECT study_population, mismatch_note FROM evidence_population_match WHERE match_id=?", mid)[0]
pref, pwords = q("SELECT x.ref_id, l.basis_text FROM v_live_lens_links l JOIN source_value_extractions x USING "
                 "(extraction_id) WHERE l.basis='study_participants' LIMIT 1")[0]
rows = [m for (m,) in q("SELECT match_id FROM evidence_population_match WHERE ref_id=?", pref)]
for m in rows[1:]:
    hand("UPDATE evidence_population_match SET study_population='TASK-FIXTURE other' WHERE match_id=?", m)
hand("UPDATE evidence_population_match SET study_population=? WHERE match_id=?", pwords, rows[0])
drops = refusal(db.correct_cell, "evidence_population_match", rows[0], {"study_population": "TASK-FIXTURE nobody"}, "r", S)
record("IR-39", "a study population is corrected; refused where it drops the words a live lens link rests on",
       now[0] == "TASK-FIXTURE people" and "study_population" in now[1] and "which the new text drops" in (drops or ""),
       (now, drops))

con = q("SELECT conflict_id FROM conflicts LIMIT 1")[0][0]
blank = refusal(db.update_conflict, con, S, domain="  ")
db.update_conflict(con, S, domain="TASK-FIXTURE domain")
record("IR-40", "update-conflict corrects a conflict's domain and refuses a blank one",
       q("SELECT domain FROM conflicts WHERE conflict_id=?", con) == [("TASK-FIXTURE domain",)] and "blank" in (blank or ""),
       blank)

# ---- the smaller writer repairs ---------------------------------------------------------------------------------------
par, = q("SELECT parameter_id FROM base_parameters WHERE status='active' AND parameter_id NOT IN "
         "(SELECT parameter_id FROM gaps WHERE parameter_id IS NOT NULL) AND parameter_id NOT IN "
         "(SELECT parameter_id FROM specifications) LIMIT 1")[0]
g = {"category": "SW", "priority": "P3", "status": "OPEN", "description": "TASK-FIXTURE", "parameter_id": par}
first = db.insert_gap({**g, "gap_id": db.next_gap_id()}, S)
twin = refusal(db.insert_gap, {**g, "gap_id": db.next_gap_id()}, S)
second = db.insert_gap({**g, "gap_id": db.next_gap_id()}, S, distinct_from=[first])
third = refusal(db.insert_gap, {**g, "gap_id": db.next_gap_id()}, S, distinct_from=[first])
record("IR-17", "a second gap on one subject is refused until the held one is named as a different matter; a third must name both",
       first in (twin or "") and "--distinct-from" in twin and second != first and second in (third or ""), (twin, third))
both = refusal(db.insert_gap, {**g, "gap_id": db.next_gap_id()}, S)
record("IR-33", "one refusal names every open twin, and the flag that admits them all",
       f"--distinct-from {first} {second}. " in (both or ""), both)
into = q("SELECT parameter_id FROM base_parameters WHERE status='active' AND parameter_id <> ? AND parameter_id NOT IN "
         "(SELECT parameter_id FROM specifications) AND parameter_id NOT IN (SELECT parameter_id FROM determination_gates) "
         "LIMIT 1", par)[0][0]
db.merge_parameter(par, into, "TASK-FIXTURE", S)
record("IR-18", "merge-parameter moves the gaps of the folded parameter and names them on its own note",
       q("SELECT DISTINCT parameter_id FROM gaps WHERE gap_id IN (?, ?)", first, second) == [(into,)]
       and f"gaps {first}, {second}" in q("SELECT notes FROM base_parameters WHERE parameter_id=?", par)[0][0])


def cli(*args):
    return subprocess.run([sys.executable, "scripts/db.py", *args, "--session", S], cwd=REPO, capture_output=True, text=True)


par2, = q("SELECT parameter_id FROM base_parameters WHERE status='active' AND parameter_id NOT IN (?, ?) AND parameter_id NOT IN "
          "(SELECT parameter_id FROM gaps WHERE parameter_id IS NOT NULL) AND parameter_id NOT IN "
          "(SELECT parameter_id FROM specifications) LIMIT 1", par, into)[0]
g2 = {**g, "parameter_id": par2}
one_ = db.insert_gap({**g2, "gap_id": db.next_gap_id()}, S)
two_ = db.insert_gap({**g2, "gap_id": db.next_gap_id()}, S, distinct_from=[one_])
n_gaps = q("SELECT COUNT(*) FROM gaps")[0][0]
filed3 = cli("add-gap", "--category", "SW", "--priority", "P3", "--description", "TASK-FIXTURE third", "--parameter", str(par2),
             "--distinct-from", one_, "--distinct-from", two_)
record("IR-34", "add-gap takes each twin named with its own --distinct-from",
       filed3.returncode == 0 and q("SELECT COUNT(*) FROM gaps")[0][0] == n_gaps + 1, filed3.stderr[-400:])

plan = ["log-search", "--slug", other, "--language", "EN", "--engine", "web", "--depth-method", "scoping", "--query-text",
        "TASK-FIXTURE", "--prior-expectation", "nothing expected"]
p1, p2 = cli(*plan, "--dry-run"), cli(*plan)
record("IR-19", "the plan of a search (--dry-run) needs no absence class; the logged row still does",
       p1.returncode == 0 and p2.returncode != 0 and "--absence-class" in p2.stderr, (p1.stderr, p2.stderr))
with db.connect() as conn:
    clause = conn.execute("SELECT clause_id, loc_section FROM source_clauses WHERE clause_id=?", (cl[0],)).fetchone()
    head = db._clause_heading(conn, clause["clause_id"])
    ok = refusal(db._require_lens_warrant, conn, "heading", "TASK-FIXTURE section", "REF-1", "q", head, "t")
    typed = refusal(db._require_lens_warrant, conn, "heading", "TASK-FIXTURE section", "REF-01121", "q", head, "t", from_clause=True)
    read = refusal(db._require_lens_warrant, conn, "heading", "Autist:innen", "REF-01121", "q", "Vorschläge von Autist:innen", "t", from_clause=True)
    no = refusal(db._require_lens_warrant, conn, "heading", "absent words", "REF-1", "q", head, "t")
record("IR-20", "the heading basis reads the labels of the figure's clause, and refuses words that are not there or that only "
       "a session typed into the label",
       ok is None and typed and read is None and "absent words" in (no or ""), (head, ok, no))
record("IR-21", "minutes and kelvin are units", {"min": "time", "kelvin": "colour_temperature"}.items()
       <= dict(q("SELECT unit, kind_id FROM base_units")).items())

# ---- a PDF's own text layer stands for its missing extraction ----------------------------------------------------------
import pymupdf                                                         # noqa: E402
doc = pymupdf.open()
doc.new_page().insert_text((72, 72), "Fixture handbook by A. Okonkwo")
_log, retrieval_log.LOG_ROOT = retrieval_log.LOG_ROOT, TMP / "pdf-log"
(retrieval_log.LOG_ROOT / S).mkdir(parents=True)
doc.save(retrieval_log.LOG_ROOT / S / "f.pdf")
rec = {"url": "https://example.org/f.pdf", "artefact": "f.pdf", "exit": 0, "status": 200, "_session": S}
src = {"ref_id": "REF-1", "url": rec["url"], "doi": None, "pub_title": "Fixture handbook"}
who = [{"position": i, "is_corporate": 0, "last_name": n, "corporate_name": None, "corporate_name_en": None, "role": "author"}
       for i, n in enumerate(("Okonkwo", "Invented"), 1)]
missing, credited, unread = retrieval_log.bytes_check(src, who, [rec])
retrieval_log.LOG_ROOT = _log
record("IR-22", "a PDF with no extraction logged credits an author its text layer names and not one it does not",
       [a["last_name"] for a in credited] == ["Okonkwo"] and len(missing) == 1 and "Invented" in missing[0] and not unread,
       (missing, unread))

# ---- addresses in transcripts ------------------------------------------------------------------------------------------
raw = json.dumps({"t": "a\nsome.one+x@example.co.uk \u001bz@example.org q%40example.com pkg@1.2.3"}).encode()
out = preserve_transcripts.masked(raw)
record("IR-23", "a transcript copy masks every address, keeps its length and stays JSON; a version number is not an address",
       len(out) == len(raw) and b"example" not in out and json.loads(out)["t"].endswith("pkg@1.2.3")
       and json.loads(out)["t"].startswith("a\n*")
       and json.loads(json.loads(preserve_transcripts.masked(json.dumps(json.dumps("a\nb@example.org")).encode()))) == "a\n" + "*" * 13
       and preserve_transcripts.masked(b"a" * 3000000) == b"a" * 3000000, out)

shutil.rmtree(TMP, ignore_errors=True)
print(f"\nEXAMINED: {len(results)} assertion(s)")
print(f"RESULTS: {sum(results)}/{len(results)} tests passed")
sys.exit(0 if all(results) else 1)
