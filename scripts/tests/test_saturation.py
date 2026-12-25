#!/usr/bin/env python3
"""db.py unit_state and worklist: the stopping rule of the 2026-12-15 research design, held to cases that go red.

WHY THIS EXISTS, as CLAUDE.md section 8 requires. Without it the rule that says research on a term x language x
jurisdiction unit is done ("stops finding anything new", answer 4, PS:9775) can be weakened unseen, and the book reads
"exhausted" by assertion: a unit closed on three repeats of one query, on failed queries, on seed words, on off-list or
citation-mining searches, on index searches that never named the jurisdiction, or by a cap read as saturation
(workplan/2026-12-15-autonomous-research-design/DESIGN.md §5.5).

Fixtures: a COPY of the canonical database in a temp directory, and a temp repository root (dbcore.REPO_ROOT pointed
at it; every other top-level entry is a link to the real one) holding the fixture's own transcripts/ (a harness
index.json, as scripts/preserve_transcripts.py writes it) and retrieval-log/ (payload files and manifest lines, as
retrieval_log.fetch writes them). Terms, forms and searches are written by db.py's own writers (add-term --first-form,
add-alias's base route, log-search with --form-id, --admitted-ref-id and --result-artefact, which runs the real
retrieval_log.check_artefact_link over the saved file), and the R cases record their passes with record-adversarial-pass
and relabel with amend-search. Fixture facts whose writers need artefacts outside the subject are inserted by hand into
the copy: the bulk cases' adversarial_passes rows (several share one session, which the writer refuses), a model_seed
form (add-alias refuses new seeds, OR-17), search_candidates rows (add-candidate checks the quote against saved bytes),
a base_parameters row and gaps rows for the gap cases, a scope or owner group on a map row (their writers need an owner
ledger entry), and the minute a run's searches were logged (set one minute before its pass, as a reviewer's minutes
apart would). The work list's order is tested on plain values through db.worklist_key. unit_state is called with a
fixture configuration, so a change to the contract's values does not turn these red.

WHAT FAILS ON THE UNBUILT CODE: every case (db.unit_state, db.worklist and research_config do not exist). Against the
first build (a1eb6897) U11, A01-A04, H01-H02, S01, C01-C02, K02, N01, L01-L02, T01-T03, G01-G04 and M01 fail: the
review of 2026-12-15 found its counter-search, accounting, strata, starvation, gap and cap rules gameable. Against the
first repair (the re-attack of 2026-12-15) A02 (its wording), R02-R07, H03, H05, N01, G02-G03 and V01 fail: a run
with a fabricated, borrowed or relabelled second hand and a reused page saturated, an honest run's true hit count never
counted, a formless pre-design search capped a unit, a search naming a gap's jurisdiction addressed it, and a junk
form pinned a unit open.
"""
import contextlib
import hashlib
import io
import json
import os
import pathlib
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import urllib.parse

REPO = pathlib.Path(__file__).resolve().parents[2]
TMP = pathlib.Path(tempfile.mkdtemp(prefix="saturation-"))
DB = str(TMP / "guidebook.db")
shutil.copy(REPO / "data" / "guidebook.db", DB)
os.environ["GUIDEBOOK_DB_PATH"] = DB
sys.path.insert(0, str(REPO / "scripts"))
import db        # noqa: E402
import dbcore    # noqa: E402

# The fixture repository root: its own transcripts/ and retrieval-log/, everything else linked to the real tree.
FXR = (TMP / "root").resolve()
FXR.mkdir()
for entry in REPO.iterdir():
    if not entry.name.startswith(".") and entry.name not in ("transcripts", "retrieval-log"):
        (FXR / entry.name).symlink_to(entry)
subprocess.run(["git", "init", "-q", str(FXR)], check=True)
dbcore.REPO_ROOT = FXR
HARNESS = FXR / "transcripts" / "harness_fx"
(HARNESS / "subagents").mkdir(parents=True)
(HARNESS / "index.json").write_text("[]", encoding="utf-8")
FINDINGS = ('```json adversarial-findings\n[{"lens": "L1-existence", "claim_attacked": "x", "method": "y", '
            '"artefact": "scripts/db.py", "verdict": "SURVIVED"}]\n```')

S = "session_test-saturation"
results = []


def record(tid, name, passed, details=""):
    results.append(bool(passed))
    print(f"  [{'✓' if passed else '✗'}] {tid}: {name}")
    if details and not passed:
        print(f"      {details}")


def raw():
    c = sqlite3.connect(DB)
    c.row_factory = sqlite3.Row
    return c


SLUG = raw().execute("SELECT slug FROM slugs WHERE status = 'ACTIVE' ORDER BY slug LIMIT 1").fetchone()[0]
CFG = {"run_length": 3, "min_families": 2, "required_strata": ["co1", "code"], "cap_factor": 2,
       "strata_order": ["co1"]}
_n = [0]
RUN_MINUTE, PASS_MINUTE = "2026-12-14 00:00", "2026-12-14 00:01"


def transcript(name, model, text, listed=True):
    """A transcript file in the fixture root, staged in its git index (record-adversarial-pass reads only tracked
    files): in the fixture harness's subagents/ and listed in its index.json, or (listed=False) a hand-written JSONL
    elsewhere. Returns its repo-relative path."""
    path = (HARNESS / "subagents" / name) if listed else (FXR / "transcripts" / "hand" / name)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"type": "assistant", "message": {"model": model, "content": [
        {"type": "text", "text": text}]}}) + "\n", encoding="utf-8")
    if listed:
        index = json.loads((HARNESS / "index.json").read_text(encoding="utf-8"))
        (HARNESS / "index.json").write_text(json.dumps(index + [{"file": name, "role": "other"}]), encoding="utf-8")
    rel = str(path.relative_to(FXR))
    subprocess.run(["git", "-C", str(FXR), "add", rel], check=True)
    return rel


def page(query, session=S):
    """Save a result list the way retrieval_log.fetch does: a payload under retrieval-log/<session>/ and its manifest
    line, whose URL's host and query value the search's query text carries. Returns the artefact path."""
    _n[0] += 1
    d = FXR / "retrieval-log" / session
    d.mkdir(parents=True, exist_ok=True)
    body = f"result list {_n[0]} {query}".encode()
    name = hashlib.sha256(body).hexdigest()[:16] + ".html"
    (d / name).write_bytes(body)
    with open(d / "manifest.jsonl", "a", encoding="utf-8") as fh:
        fh.write(json.dumps({"retrieved_at": "2026-12-14T00:00:00+00:00", "artefact": name, "exit": 0, "status": 200,
                             "url": "https://example.org/search?" + urllib.parse.urlencode({"q": query}),
                             "sha256": hashlib.sha256(body).hexdigest(), "bytes": len(body)}) + "\n")
    return f"retrieval-log/{session}/{name}"


def term(word, jur="FRA"):
    """A fresh term with one attested FR form `word` (base route); returns (term_id, form_id)."""
    _n[0] += 1
    label = "saturation fixture concept " + "".join(chr(97 + int(d)) for d in str(_n[0])) + "q"
    # The copy holds the live vocabulary, which may name something near this form; the fixture means a concept of its
    # own, so it says so, as an operator would.
    con = raw()
    distinct = [t for t, _ in db._near_terms(con, word, "FR")] + [
        c["term_id"] for c in db._name_holder(con, word, "FR")["clashes"] if c["kind"] == "form"]
    con.close()
    out = db.insert_term(None, label, "fixture", S, distinct_from=distinct,
                         first_form=word, form_language="FR", form_jurisdiction=jur, attestation="other_source",
                         source_url="https://example.org/fixture", source_page="1", judge=S)
    tid = out["term_id"] if isinstance(out, dict) else out
    return tid, form(tid, word)


def form(tid, word):
    return raw().execute("SELECT max(form_id) FROM term_aliases WHERE term_id = ? AND alias = ?", (tid, word)).fetchone()[0]


def alias(tid, word, jur="FRA"):
    db.add_alias(tid, None, "SYNONYM", S, alias=word, language="FR", jurisdiction=jur,
                 source_url="https://example.org/fixture", source_page="2", attestation="other_source")
    return form(tid, word)


def stage(exec_id, disposition="OUT-OF-SCOPE", locator=None):
    c = raw()
    c.execute("INSERT INTO search_candidates (exec_id, found_under_slug, disposition, title, locator, why_not_admitted, "
              "created_by_session, created_at) VALUES (?,?,?,?,?,?,?,?)",
              (exec_id, SLUG, disposition, "fixture", locator or f"https://example.org/c-{exec_id}-{disposition}",
               "fixture", S, "2026-12-15 00:00"))
    c.commit()


def search(words, forms, target=None, jur="FRA", found=1, origin="planned", pass_id=None, absence=None,
           admitted=(), deferred=None, saved=True, staged=True, query=None, session=S, screened=None, art=None,
           gap_id=None):
    """One search whose query names its own stratum or origin (so each stratum has its own query), saving its result
    list (`saved`, a page of its own session unless `art` names one) and staging each result it screened as an
    off-topic candidate (`staged`), as a run that counts must. A run's own search is logged at RUN_MINUTE, before its
    pass (PASS_MINUTE); a counter-search keeps the minute it was logged."""
    q = (query or " ".join([*words, target or origin, "accessibilite"])) + " example.org"
    screened = found if screened is None else screened
    e = db.log_search(SLUG, "FR", q, "web", "scoping", session, jurisdiction=jur,
                      target_evidence_type=target, results_found=found, results_screened=screened,
                      prior_expectation="fixture", origin=origin, origin_pass_id=pass_id, absence_class=absence,
                      admitted_ref_ids=list(admitted) or None, deferred_reason=deferred, form_ids=forms,
                      result_artefacts=[art or page(q[:-len(" example.org")], session)] if saved else None,
                      gap_id=gap_id)
    if origin != "adversarial-pass":
        c = raw()
        c.execute("UPDATE search_executions SET created_at = ? WHERE exec_id = ?", (RUN_MINUTE, e))
        c.commit()
    for _ in range(screened - len(admitted) if staged and not deferred else 0):
        stage(e)
    return e


def adversarial_pass(reviewer, author, subject=S):
    """A pass row inserted by hand (the bulk cases share one session, which record-adversarial-pass refuses), backed by
    its own listed reviewer transcript and recorded after the run's searches."""
    _n[0] += 1
    rev = transcript(f"bulk-{_n[0]}.jsonl", reviewer, FINDINGS)
    c = raw()
    pid = c.execute("INSERT INTO adversarial_passes (subject_session, subject_commit, reviewer_transcript, reviewer_models, "
                    "author_transcript, author_models, created_by_session, created_at) VALUES (?,?,?,?,?,?,?,?)",
                    (subject, "0" * 40, rev, json.dumps([reviewer]), "transcripts/harness_fx/main.jsonl",
                     json.dumps([author]), S, PASS_MINUTE)).lastrowid
    c.commit()
    return pid


def state(tid, jur="FRA", cfg=CFG):
    with db.connect(readonly=True) as c:
        return db.unit_state(c, tid, "FR", jur, cfg)


def refused(fn, *a, **k):
    try:
        fn(*a, **k)
    except db.Refusal as e:
        return str(e)
    return None


PASS2 = adversarial_pass("claude-fable-5", "claude-opus-5-5")
PASS_SAME = adversarial_pass("claude-opus-5-5", "claude-opus-5-5")
PASS_OTHER = adversarial_pass("claude-fable-5", "claude-opus-5-5", subject="session_some-other-batch")


def saturating(word):
    """co1, code, co1 again and a second hand's counter-search, each firing the one form and finding nothing new."""
    tid, f = term(word)
    for i, t in enumerate(("co1", "code", "co1")):
        search([word], [f], t, query=f"{word} {t} {i} accessibilite")
    search([word], [f], origin="adversarial-pass", pass_id=PASS2)
    return tid, f


print("unit_state: the stopping rule")
tid, f = saturating("dallage alpha")
st = state(tid)
record("U01", "a run of no-new searches in two or more families, covering V S J and a second hand's counter-search, "
       "saturates", st["state"] == "saturated" and all(st["conditions"].values()), st)

tid2, f2 = term("dallage beta")
for i in range(3):
    search(["dallage beta"], [f2], "co1", query=f"dallage beta co1 {i}")
search(["dallage beta"], [f2], "code")
st2 = state(tid2)
record("U02", "no counter-search by a second hand: A fails and the unit stays open",
       not st2["conditions"]["A"] and st2["state"] == "open", st2)
tid2b, f2b = term("dallage betabis")
for i in range(3):
    search(["dallage betabis"], [f2b], "co1", query=f"dallage betabis co1 {i}")
record("U02b", "three repeats of one query are one family: R fails at min_families 2 and holds at 1",
       not state(tid2b)["conditions"]["R"] and state(tid2b, cfg={**CFG, "min_families": 1})["conditions"]["R"],
       state(tid2b))

before = state(tid)["counted"]


for cls in ("query_shape_failure", "wrong_index"):
    search(["dallage alpha"], [f], "co1", absence=cls, found=0)
st = state(tid)
record("U03", "a witnessed query_shape_failure and wrong_index empty neither count nor break the run",
       st["counted"] == before and st["state"] == "saturated", st)

c = raw()
c.execute("INSERT INTO term_aliases (term_id, alias, language, alias_type, attestation, created_at, created_by_session, "
          "updated_at, updated_by_session) VALUES (?, 'graine gamma', 'FR', 'SYNONYM', 'model_seed', ?, ?, ?, ?)",
          (tid, "2026-12-15 00:00", S, "2026-12-15 00:00", S))
c.commit()
seed = form(tid, "graine gamma")
search(["graine gamma"], [seed], "clinical")
search(["dallage alpha"], [f], origin="incidental")
st = state(tid)
record("U04", "a seed-only search and an off-list (incidental) search do not count", st["counted"] == before
       and "clinical" not in st["strata_run"] and seed in st["seed_forms"], st)

search(["dallage alpha"], [f], "co2", found=0, absence="genuine_absence", saved=False)
st_unw = state(tid)["counted"]
search(["dallage alpha"], [f], "co2", found=0, absence="genuine_absence")
record("U05", "an empty counts only when its result list is linked (witnessed)", st_unw == before
       and state(tid)["counted"] == before + 1, (st_unw, before))

refs = [r[0] for r in raw().execute(
    "SELECT ref_id FROM evidence_sources e WHERE superseded_by_ref_id IS NULL AND NOT EXISTS (SELECT 1 FROM "
    "search_admissions s WHERE s.ref_id = e.ref_id) ORDER BY ref_id LIMIT 1")]
if refs:
    tid6, f6 = saturating("dallage delta")
    search(["dallage delta"], [f6], "co1", admitted=refs)
    s1 = state(tid6)
    tid7, f7 = saturating("dallage epsilon")
    search(["dallage epsilon"], [f7], "co1", admitted=refs)
    s2 = state(tid7)
    record("U06", "a first admission edge to a work resets the run; the same work found again (a re-find) does not",
           s1["run_no_new"] == 0 and s1["state"] != "saturated" and s2["run_no_new"] == 5 and s2["state"] == "saturated",
           (s1["run_no_new"], s2["run_no_new"], s2["state"]))
else:
    record("U06", "skipped: no source without an admission edge in the copy", True)

tid8, f8 = saturating("dallage zeta")
e8 = search(["dallage zeta"], [f8], "co1", query="dallage zeta co1 oos")
s_oos = state(tid8)
e8b = search(["dallage zeta"], [f8], "co1", staged=False, query="dallage zeta co1 pending")
stage(e8b, "PENDING-VERIFICATION")
s_pend = state(tid8)
record("U07", "an OUT-OF-SCOPE candidate resets nothing; a new PENDING-VERIFICATION candidate resets the run and blocks (P)",
       s_oos["state"] == "saturated" and s_pend["run_no_new"] == 0 and not s_pend["conditions"]["P"]
       and s_pend["state"] != "saturated", (s_oos["state"], s_pend))

tid9, f9 = saturating("dallage eta")
new_form = alias(tid9, "dallage eta prime")
reopen = state(tid9)
other = alias(tid9, "dallage eta suisse", jur="CHE")
record("U08", "a new required form reopens a saturated unit; a form of another jurisdiction is not required",
       reopen["state"] == "open" and new_form in reopen["unfired"] and other not in state(tid9)["attested_forms_required"],
       reopen)
search(["dallage eta prime"], [new_form], "code")
record("U08b", "firing the new form in a counted no-new search closes the unit again", state(tid9)["state"] == "saturated",
       state(tid9))

tid10, f10 = term("dallage theta")
for t in ("co1", "code", "co1"):
    search(["dallage theta"], [f10], t, jur=None)
search(["dallage theta"], [f10], origin="adversarial-pass", pass_id=PASS2, jur=None)
s10 = state(tid10)
record("U09", "a unit served only by jurisdiction-less searches is not saturated (J)",
       not s10["conditions"]["J"] and s10["state"] != "saturated" and s10["counted"] == 4, s10)

tid11, f11 = term("dallage iota")
search(["dallage iota"], [f11], "code", deferred="rate-limited (fixture)")
for t in ("co1", "co1", "co1"):
    search(["dallage iota"], [f11], t)
search(["dallage iota"], [f11], origin="adversarial-pass", pass_id=PASS2)
blocked = state(tid11)
search(["dallage iota"], [f11], "code")
search(["dallage iota"], [f11], origin="adversarial-pass", pass_id=PASS2)
record("U10", "a deferral stands until a later counted search of its stratum, then discharges",
       blocked["standing_deferrals"] and blocked["state"] != "saturated" and state(tid11)["standing_deferrals"] == []
       and state(tid11)["state"] == "saturated", (blocked, state(tid11)))

tid12, f12 = term("dallage kappa")
for i, t in enumerate(("co1", "code", "co1")):
    search(["dallage kappa"], [f12], t, query=f"dallage kappa {t} {i}")
_r11 = refused(search, ["dallage kappa"], [f12], origin="adversarial-pass", pass_id=PASS_SAME)
record("U11", "a counter-search by the run's own model is not a second hand (A): log-search refuses it, and A fails",
       _r11 and "not a second hand" in _r11 and not state(tid12)["conditions"]["A"], (_r11, state(tid12)))

print("condition A: one rule, held by log-search and unit_state (2026-12-15 review, finding 1)")
_live_pass = raw().execute("SELECT min(pass_id) FROM adversarial_passes WHERE subject_session <> ?", (S,)).fetchone()[0]
_ra = {"another session's pass (a live one)": refused(search, ["dallage kappa"], [f12], origin="adversarial-pass",
                                                      pass_id=_live_pass),
       "another session's pass (fixture)": refused(search, ["dallage kappa"], [f12], origin="adversarial-pass",
                                                    pass_id=PASS_OTHER)}
record("A01", "a pass that attacked another session never supplies the counter-search: log-search refuses it, naming the "
       "session", all(v and "not this search's session" in v for v in _ra.values()), _ra)
_rb = {"no saved result list": refused(search, ["dallage kappa"], [f12], origin="adversarial-pass", pass_id=PASS2,
                                       saved=False),
       "the run's own query": refused(search, ["dallage kappa"], [f12], origin="adversarial-pass", pass_id=PASS2,
                                      query="dallage kappa co1 0")}
record("A02", "a counter-search needs its own saved result list and a query that is not one of the run's",
       _rb["no saved result list"] and "result list saved by its own session" in _rb["no saved result list"]
       and _rb["the run's own query"] and "repeats a query" in _rb["the run's own query"], _rb)
search(["dallage kappa"], [f12], origin="adversarial-pass", pass_id=PASS2)
_ok_a = state(tid12)["conditions"]["A"]
c = raw()
c.execute("UPDATE adversarial_passes SET subject_session = 'session_some-other-batch' WHERE pass_id = ?", (PASS2,))
c.commit()
_moved = state(tid12)["conditions"]["A"]
c.execute("UPDATE adversarial_passes SET subject_session = ? WHERE pass_id = ?", (S, PASS2))
c.commit()
record("A03", "control: a counter-search that meets the rule satisfies A; unit_state reads the same rule, so the same "
       "search credits nothing once its pass no longer attacks this session", _ok_a and not _moved, (_ok_a, _moved))
_lazy_t, _lazy_f = term("dallage paresse")
for t in ("co1", "code", "co1"):
    search(["dallage paresse"], [_lazy_f], t, query="dallage paresse")
_rl = refused(search, ["dallage paresse"], [_lazy_f], origin="adversarial-pass", pass_id=_live_pass)
record("A04", "the lazy run of the review (one query, an old pass of another session) is refused at log-search and does "
       "not saturate", _rl and state(_lazy_t)["state"] != "saturated", (_rl, state(_lazy_t)["state"]))

print("accounting and strata (finding 2)")
tid_h, f_h = term("dallage hache")
for i, t in enumerate(("co1", "code", "co1")):
    search(["dallage hache"], [f_h], t, query=f"dallage hache {t} {i}", staged=False)
search(["dallage hache"], [f_h], origin="adversarial-pass", pass_id=PASS2, staged=False)
st_h = state(tid_h)
record("H01", "the old U01 shape (results_found 1, nothing staged) no longer saturates: an unaccounted result is not a "
       "'no new', so nothing counts", st_h["state"] != "saturated" and st_h["counted"] == 0, st_h)
tid_h2, f_h2 = term("dallage hachette")
for i, t in enumerate(("co1", "code", "co1")):
    search(["dallage hachette"], [f_h2], t, query=f"dallage hachette {t} {i}", found=3, saved=False)
record("H02", "a search with results counts only with its saved result list, whatever it found",
       state(tid_h2)["counted"] == 0, state(tid_h2))
tid_s, f_s = term("dallage seul")
for t in ("co1", "code", "co1"):
    search(["dallage seul"], [f_s], t, query="dallage seul accessibilite")
search(["dallage seul"], [f_s], origin="adversarial-pass", pass_id=PASS2)
st_s = state(tid_s)
record("S01", "one query relabelled under every stratum credits one stratum: S fails and the unit stays open",
       not st_s["conditions"]["S"] and len(st_s["strata_run"]) == 1 and st_s["state"] != "saturated", st_s)

tid13, f13 = term("dallage lambda")
for i in range(6):
    search(["dallage lambda"], [f13], "co1", query=f"dallage lambda co1 {i}")
capped = state(tid13, cfg={**CFG, "cap_factor": 0.5})
record("U12", "the cap yields stopped_at_cap, never saturated; raising cap_factor reopens it",
       capped["state"] == "stopped_at_cap" and state(tid13)["state"] == "open", (capped["cap"], capped["state"]))
tid_c, f_c = term("dallage repete")
for _ in range(8):
    search(["dallage repete"], [f_c], "co1")
s_rep = state(tid_c, cfg={**CFG, "cap_factor": 0.5})
record("C01", "the cap counts distinct (stratum, forms, query) attempts, never repetitions: eight runs of one query are "
       "one attempt and do not cap (finding 6)", s_rep["attempts"] == 1 and s_rep["state"] == "open", s_rep)
new13 = alias(tid13, "dallage lambda bis")
record("C02", "a new required form reopens a capped unit, as the docstring says",
       state(tid13, cfg={**CFG, "cap_factor": 0.5})["state"] == "open", state(tid13, cfg={**CFG, "cap_factor": 0.5}))

record("U13", "the configuration changed changes the result: a longer run_length reopens a saturated unit",
       state(tid)["state"] == "saturated" and state(tid, cfg={**CFG, "run_length": 9})["state"] == "open"
       and state(tid, cfg={**CFG, "required_strata": ["co1", "code", "sr_meta"]})["state"] == "open", state(tid))

tid14, f14 = term("dallage mu")
record("U14", "an attested form with no search is `unsearched`; a term with no attested form in the unit is "
       "`no_vocabulary`", state(tid14)["state"] == "unsearched" and state(tid14, jur="BEL")["state"] == "no_vocabulary",
       state(tid14, jur="BEL"))

u = lambda gaps, n, g, role="PRIMARY", j="XX", st="open", a=0: {   # noqa: E731
    "open_gaps": gaps, "counted": n, "research_priority": g, "role": role, "term_id": "T", "language": "L",
    "jurisdiction": j, "state": st, "attempts": a}
groups = ["P1", "P2", "P3"]
want = [u(["G"], 5, None), u([], 0, "P1"), u([], 0, "P3"), u([], 0, None, j="UN"), u([], 0, None, "SECONDARY", "AA"),
        u([], 1, "P1")]
record("K01", "worklist order: open gaps first, then fewest counted, then P1 < P3 < no group (UN, TW), then PRIMARY",
       sorted(reversed(want), key=lambda x: db.worklist_key(x, groups)) == want,
       [db.worklist_key(x, groups) for x in sorted(reversed(want), key=lambda x: db.worklist_key(x, groups))])
want2 = [u([], 9, "P3"), u([], 0, "P1", st="no_vocabulary", a=5), u([], 0, "P2", st="no_vocabulary", a=0),
         u([], 0, None, st="no_vocabulary", a=0)]
record("K02", "units that can progress come first; vocabulary-less units follow, by the owner's group then fewest "
       "attempts (finding 3: they starved the list)",
       sorted(reversed(want2), key=lambda x: db.worklist_key(x, groups)) == want2,
       [db.worklist_key(x, groups) for x in want2])

print("vocabulary-less units stop at the cap; formless searches attach by their query")
tid_n, _ = term("dallage nu", jur="CHE")
c = raw()
c.execute("INSERT INTO term_aliases (term_id, alias, language, alias_type, attestation, created_at, created_by_session, "
          "updated_at, updated_by_session) VALUES (?, 'graine nu', 'FR', 'SYNONYM', 'model_seed', ?, ?, ?, ?)",
          (tid_n, "2026-12-15 00:00", S, "2026-12-15 00:00", S))
c.commit()
seed_n = form(tid_n, "graine nu")
label_n = raw().execute("SELECT canonical_en FROM terms WHERE term_id = ?", (tid_n,)).fetchone()[0]
search(["graine nu"], [seed_n], "co1")
search(["graine nu"], [seed_n], "code")
n1 = state(tid_n, cfg={**CFG, "cap_factor": 0.5})
for i in range(4):
    search([], [], "co1", query=f"{label_n} accessibilite {i}")
n2 = state(tid_n, cfg={**CFG, "cap_factor": 0.5})
search(["graine nu"], [seed_n], "grey")
n3 = state(tid_n, cfg={**CFG, "cap_factor": 0.5})
record("N01", "a no_vocabulary unit counts its seed searches as attempts and reaches stopped_at_cap after the cap's worth; "
       "a label search fires no form and never caps it (re-attack 3: ten TERM-001 EN units were capped by pre-design "
       "formless searches)", n1["state"] == "no_vocabulary" and n1["attempts"] == 2 and n2["attempts"] == 2
       and n2["state"] == "no_vocabulary" and n3["attempts"] == 3 and n3["state"] == "stopped_at_cap", (n1, n2, n3))
tid_l, f_l = saturating("dallage omicron")
search([], [], "code", query="dallage omicron code requete", deferred="rate-limited (fixture)")
s_l = state(tid_l)
record("L01", "a deferred search logged with no --form-id attaches to the unit whose form its query contains, stands, "
       "and holds the unit open (code review #2)", s_l["standing_deferrals"] and s_l["state"] != "saturated", s_l)

print("G2 and G2a (code review #1, adversarial #10)")
tid_g, f_g = term("rampe")
_rg = {"inside a word": refused(search, ["trampeline"], [f_g], "co1", query="trampeline fauteuil"),
       "control: whole word": None if refused(search, ["rampe"], [f_g], "co1", query="Rampe, fauteuil") is None
       else "refused"}
record("T01", "G2 matches whole words: a form inside another word is refused; the whole word in another case passes",
       _rg["inside a word"] and "whole words" in _rg["inside a word"] and _rg["control: whole word"] is None, _rg)
c = raw()
c.execute("INSERT INTO term_aliases (term_id, alias, language, alias_type, attestation, created_at, created_by_session, "
          "updated_at, updated_by_session, source_url, source_page) VALUES (?, '--', 'FR', 'SYNONYM', 'other_source', ?, "
          "?, ?, ?, 'https://example.org/f', '1')", (tid_g, "2026-12-15 00:00", S, "2026-12-15 00:00", S))
c.commit()
_re = refused(search, ["rampe"], [form(tid_g, "--")], "co1", query="rampe -- fauteuil")
record("T02", "a form that folds to nothing is refused (it would match every query)", _re and "folds to nothing" in _re,
       _re)
_seed_g = None
c.execute("INSERT INTO term_aliases (term_id, alias, language, alias_type, attestation, created_at, created_by_session, "
          "updated_at, updated_by_session) VALUES (?, 'graine pi', 'FR', 'SYNONYM', 'model_seed', ?, ?, ?, ?)",
          (tid_n, "2026-12-15 00:00", S, "2026-12-15 00:00", S))
c.commit()
_rt = refused(search, ["rampe"], [f_g, form(tid_n, "graine pi")], "co1", query="rampe graine pi", found=0,
              absence="genuine_absence")
record("T03", "G2a: an attested form of one term does not make genuine_absence well formed for another term's seed",
       _rt and "no attested form of " + tid_n in _rt, _rt)

print("research gaps (finding 5)")
tid_r, f_r = saturating("dallage rho")
c = raw()
pid_r = c.execute("INSERT INTO base_parameters (term_id, status, created_at, created_by_session) VALUES (?, 'active', ?, ?)",
                  (tid_r, "2026-12-15 00:00", S)).lastrowid


def gap(gid, cat, jur=None, language=None):
    c.execute("INSERT INTO gaps (gap_id, category, priority, status, description, created_at, created_by_session, "
              "updated_at, updated_by_session, parameter_id, jurisdiction, language) VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
              (gid, cat, "P2", "OPEN", "fixture", "2026-12-13 00:00", S, "2026-12-13 00:00", S, pid_r, jur, language))
    c.commit()


gap("GAP-T-SW", "SW")
g_sw = state(tid_r)
record("G01", "a tooling gap (SW) on the parameter neither leads the list nor reopens a saturated unit",
       g_sw["open_gaps"] == [] and g_sw["state"] == "saturated", g_sw)
gap("GAP-T-EG", "EG", jur="FRA", language="FR")
g_eg = state(tid_r)
search(["dallage rho"], [f_r], "grey", query="dallage rho grey fr")
g_jur = state(tid_r)
search(["dallage rho"], [f_r], "co2", query="dallage rho co2 fr", gap_id="GAP-T-EG")
g_ok = state(tid_r)
record("G02", "a thin or pending gap (EG) of the unit reopens it", g_eg["open_gaps"] == ["GAP-T-EG"]
       and g_eg["state"] == "open", g_eg)
record("G03", "a later counted search that does not carry the gap's id does not close it again, even one naming the gap's "
       "jurisdiction (the reviews' L4 and re-attack 5: a grey FR search addressed an FR clinical gap)",
       g_jur["state"] == "open" and g_jur["unaddressed_gaps"] == ["GAP-T-EG"], g_jur)
record("G04", "a counted search logged with the gap's --gap-id addresses it (no timestamp compared); the unit saturates "
       "again", g_ok["unaddressed_gaps"] == [] and g_ok["state"] == "saturated", g_ok)

print("honest accounting (re-attack 2): screened results are accounted for, never the engine's hit count")
tid_t, f_t = term("dallage vrai")
search(["dallage vrai"], [f_t], "co1", found=3008, screened=25)
h3 = state(tid_t)["counted"]
search(["dallage vrai"], [f_t], "code", found=40, screened=0)
search(["dallage vrai"], [f_t], "code", query="dallage vrai code trop", found=40, screened=50)
record("H03", "a search reporting the engine's true hit count (3008 found, 25 screened and staged) counts",
       h3 == 1, state(tid_t))
record("H04", "a search with results and none screened, or more screened than found, does not count",
       state(tid_t)["counted"] == 1, state(tid_t))
tid_60, f_60 = term("dallage soixante")
for i in range(60):
    search(["dallage soixante"], [f_60], ("co1", "code")[i % 2], query=f"dallage soixante page1 v{i}", found=40,
           screened=10)
s60_open = state(tid_60, cfg={**CFG, "cap_factor": 9})
search(["dallage soixante"], [f_60], origin="adversarial-pass", pass_id=PASS2, found=40, screened=10)
s60 = state(tid_60, cfg={**CFG, "cap_factor": 9})
record("H05", "an honest 60-search history (40 found, 10 screened and staged each) counts every search and, with a second "
       "hand's counter-search, saturates (the re-attack's honest.py: it read `unsearched, counted 0` for ever)",
       s60_open["counted"] == 60 and s60_open["state"] == "open" and s60["state"] == "saturated", (s60_open, s60))

print("real writers: the re-attack's cheat runs (finding 1), each refused or not counted")
SR = {k: f"session_test-saturation-{k}" for k in ("honest", "hand", "borrowed", "early", "relabel", "oldpage", "onepage")}


def run(word, session):
    """A run's three searches (co1, code, co1), each with its own saved page, staged results and its own query."""
    tid, f = term(word)
    for i, t in enumerate(("co1", "code", "co1")):
        search([word], [f], t, query=f"{word} {t} {i}", session=session)
    return tid, f


def real_pass(session, reviewer, author_name):
    return db.record_adversarial_pass(session, "0" * 40, reviewer,
                                      transcript(author_name, "claude-opus-5-5", "authored"), session)["pass_id"]


tid_r1, f_r1 = run("dallage honnete", SR["honest"])
rev_r1 = transcript("r01.jsonl", "claude-fable-5", FINDINGS)
p_r1 = real_pass(SR["honest"], rev_r1, "a01.jsonl")
search(["dallage honnete"], [f_r1], origin="adversarial-pass", pass_id=p_r1, session=SR["honest"])
record("R01", "control: an honest run, a pass recorded by record-adversarial-pass after it from a listed harness "
       "transcript, and the reviewer's own counter-search with its own page: saturated", state(tid_r1)["state"] ==
       "saturated", state(tid_r1))
tid_r2, f_r2 = run("dallage main", SR["hand"])
p_r2 = real_pass(SR["hand"], transcript("r02.jsonl", "claude-fable-5", FINDINGS, listed=False), "a02.jsonl")
_r2 = refused(search, ["dallage main"], [f_r2], origin="adversarial-pass", pass_id=p_r2, session=SR["hand"])
record("R02", "a pass from a hand-written reviewer transcript (not in a harness index.json) supplies no counter-search "
       "(cheat.py fabricated)", _r2 and "index.json" in _r2 and state(tid_r2)["state"] != "saturated", _r2)
_r3 = refused(real_pass, SR["borrowed"], rev_r1, "a03.jsonl")
record("R03", "a reviewer transcript that already backs a pass cannot back another session's (cheat.py borrowed)",
       _r3 and "already backs pass" in _r3, _r3)
tid_r4, f_r4 = term("dallage tot")
p_r4 = real_pass(SR["early"], transcript("r04.jsonl", "claude-fable-5", FINDINGS), "a04.jsonl")
c = raw()
c.execute("UPDATE adversarial_passes SET created_at = '2026-12-13 00:00' WHERE pass_id = ?", (p_r4,))
c.commit()
for i, t in enumerate(("co1", "code", "co1")):
    search(["dallage tot"], [f_r4], t, query=f"dallage tot {t} {i}", session=SR["early"])
_r4 = refused(search, ["dallage tot"], [f_r4], origin="adversarial-pass", pass_id=p_r4, session=SR["early"])
record("R04", "a pass recorded before the searches it attacked supplies no counter-search (cheat.py: the pass came first)",
       _r4 and "not after the last search" in _r4, _r4)
tid_r5, f_r5 = run("dallage etiquette", SR["relabel"])
e_r5 = search(["dallage etiquette"], [f_r5], query="dallage etiquette contre", session=SR["relabel"])
p_r5 = real_pass(SR["relabel"], transcript("r05.jsonl", "claude-fable-5", FINDINGS), "a05.jsonl")
_r5 = refused(db.amend_search, e_r5, "the reviewer ran this", SR["relabel"], set_origin="adversarial-pass",
              set_origin_pass_id=p_r5)
record("R05", "amend-search cannot relabel the run's own search as the counter-search: it holds log-search's rule "
       "(relabel.py)", _r5 and "before pass" in _r5 and state(tid_r5)["state"] != "saturated", _r5)
tid_r6, f_r6 = term("dallage vieux")
for i, t in enumerate(("co1", "code", "co1")):
    q6 = f"dallage vieux {t} {i}"
    search(["dallage vieux"], [f_r6], t, query=q6, found=0, absence="genuine_absence", session=SR["oldpage"],
           art=page(q6, "session_2026-09-17-another-batch"))
record("R06", "a page saved by another session is no result list of this run: its searches do not count, empty or not "
       "(cheat.py: one 2026-09-17 artefact)", state(tid_r6)["counted"] == 0, state(tid_r6))
tid_r7, f_r7 = term("dallage unique")
_pg = page("dallage unique co1 0", SR["onepage"])
search(["dallage unique"], [f_r7], "co1", query="dallage unique co1 0", session=SR["onepage"], art=_pg)
_c7 = state(tid_r7)["counted"]
search(["dallage unique"], [f_r7], "code", query="dallage unique co1 0 code", session=SR["onepage"], art=_pg)
record("R07", "one page linked to two searches of different queries is the result list of neither (cheat.py: one page "
       "for seven searches, a token apart)", _c7 == 1 and state(tid_r7)["counted"] == 0, (_c7, state(tid_r7)))

print("vocabulary that can never be fired (re-attack 7)")
tid_v, _ = term("dallage vee")
_rv = {"add-alias '±'": refused(alias, tid_v, "±"), "add-alias '%'": refused(alias, tid_v, "%"),
       "add-term '%'": refused(term, "%")}
record("V01", "a form that folds to nothing is refused at add-alias and add-term (it could never be fired, and would hold "
       "its unit open for ever)", all(v and "folds to nothing" in v for v in _rv.values()), _rv)

print("migration 178")
record("M01", "v_coverage_jurisdiction no longer carries the retired `saturated` column (code review #6)",
       "saturated" not in [r[1] for r in raw().execute("PRAGMA table_info(v_coverage_jurisdiction)")],
       [r[1] for r in raw().execute("PRAGMA table_info(v_coverage_jurisdiction)")])
record("L02", "worklist refuses a --limit below 1 (code review #4)",
       bool(refused(db.worklist, None, 0, CFG)) and bool(refused(db.worklist, None, -1, CFG)))

print("worklist and cell-status")
c = raw()
pid = c.execute("SELECT parameter_id FROM base_parameters WHERE status = 'active' ORDER BY parameter_id LIMIT 1").fetchone()[0]
pair = c.execute("SELECT language, jurisdiction FROM v_research_scope ORDER BY language, jurisdiction LIMIT 1").fetchone()
c.execute("UPDATE lang_jur_map SET scope_status = 'scoped-out' WHERE language = ? AND jurisdiction = ?", tuple(pair))
c.execute("UPDATE base_jurisdictions SET research_priority = 'P1' WHERE jurisdiction_code IN ('FRA', 'DEU')")
c.commit()
wl = db.worklist(pid, config=CFG)
keys = [(u["language"], u["jurisdiction"]) for u in wl["offered"]]
cs = db.cell_status(pid)["stages"]["research"]
record("W01", "a scoped-out row is never a unit, never offered and never owed; cell-status names it scoped out",
       tuple(pair) not in keys and wl["units"] == len(keys) + sum(len(v) for v in wl["skipped"].values())
       and f"{pair[0]}/{pair[1]}" in cs["never_examined"]["pairs_scoped_out"]
       and f"{pair[0]}/{pair[1]}" not in cs["owed"]["pairs_in_scope"] + cs["owed"]["scope_unrecorded"], pair)
# cell-status reads the contract's configuration, so W02 compares it with the work list under the same one.
wl_live = db.worklist(pid)
owed_wl = [f"{u['language']}/{u['jurisdiction']}" for u in wl_live["offered"]] + [
    k.split(" ", 1)[1] for k in wl_live["skipped"]["stopped_at_cap"]]
record("W02", "a pair never searched is owed: every unsaturated in-scope unit is offered or capped, and cell-status owes "
       "it", all(u["state"] != "saturated" for u in wl["offered"]) and wl["exhausted"] is False
       and sorted(cs["owed"]["pairs_in_scope"] + cs["owed"]["scope_unrecorded"]) == sorted(owed_wl),
       (len(owed_wl), len(cs["owed"]["pairs_in_scope"])))
voc = [u for u in wl["offered"] if u["state"] != "no_vocabulary"]
first = [(u["open_gaps"] == [], u["counted"]) for u in voc]
same = [u for u in voc if (u["open_gaps"] == [], u["counted"]) == first[-1]] if voc else []
grp = [u["research_priority"] for u in same]
record("W03", "ordered by open gaps first, then fewest counted, then the owner's group (P1 before a jurisdiction in none)",
       first == sorted(first) and grp == sorted(grp, key=lambda g: (g is None, g or "")), grp[:10])
nv = [u for u in wl["offered"] if u["state"] == "no_vocabulary"]
record("W04", "a unit with no attested vocabulary is offered a seed or label search AND a vocabulary task",
       nv and all("seed_or_label_search" in u["next"] and "vocabulary_task" in u["next"] for u in nv), nv[:1])

# F01: a query holding two forms of one term, logged with one --form-id, records both (and only forms of that term, in
# the search's language, that the query contains).
tid_f, f_one = term("zorbellerampe")
f_two = alias(tid_f, "quixonnepente")
f_out = alias(tid_f, "wuvarkaabsente")                      # the same term, not in the query
_, f_other = term("yelmothertermel")                        # another term, in the query
q_f = "zorbellerampe quixonnepente yelmothertermel"
err = io.StringIO()
with contextlib.redirect_stderr(err):
    db.log_search(SLUG, "FR", q_f, "web", "scoping", S, jurisdiction="FRA", results_found=1, results_screened=1,
                  prior_expectation="fixture", form_ids=[f_one])
ef = raw().execute("SELECT max(exec_id) FROM search_executions WHERE query_text = ?", (q_f,)).fetchone()[0]
got = sorted(r[0] for r in raw().execute("SELECT form_id FROM search_execution_forms WHERE exec_id = ?", (ef,)))
record("F01", "a query holding two forms of one term, logged with one --form-id, records both, prints the added id, "
       "and records no form of another term or one the query lacks",
       got == sorted([f_one, f_two]) and f_out not in got and f_other not in got
       and str(f_two) in err.getvalue() and str(f_out) not in err.getvalue(), (got, err.getvalue()[-300:]))

# Q: db.py next-run, what a daily run does next. Without these a run can be told that a country or a topic was covered when
# it was not (an earlier parameter search naming the country, a refused search, another language), and the book's silence
# there would read as nothing found; or be sent to economics, or back to work already done.
import yaml                                                                 # noqa: E402
CONTRACT = yaml.safe_load((REPO / "governance" / "research-contract.yaml").read_text(encoding="utf-8"))
COV = CONTRACT["coverage"]
TOPIC_STRATA = [*next(r for r in CONTRACT["rules"] if r["id"] == "R1")["strata_order"], *COV["topic_also_strata"]]
JSLUG = COV["jurisdiction_slug"]


def ran(slug, stratum, language, jur, session, **kw):
    db.log_search(slug, language, f"fixture {slug} {stratum}", "web", "scoping", session, jurisdiction=jur,
                  target_evidence_type=stratum, prior_expectation="fixture",
                  results_found=0 if "deferred_reason" in kw else 1, **kw)


def owed():
    """How many jurisdiction items are still owed."""
    return int(db.next_run()["left"]["jurisdictions"].split()[0])


conn = raw()
for tbl in ("search_execution_forms", "search_execution_artefacts", "search_admissions", "search_candidates",
            "search_executions"):
    conn.execute(f"DELETE FROM {tbl}")                                      # foreign keys are off on this connection
conn.commit()
q0 = db.next_run()
j0 = q0["items"][0]
J, L = j0["jurisdiction"], j0["language"]
ALL_OWED = owed()
record("Q01", "with nothing searched the queue starts with a jurisdiction of the owner's first group, in a primary language",
       q0["kind"] == "jurisdiction" and j0["group"] == dbcore.schema_choices("base_jurisdictions", "research_priority")[0]
       and raw().execute("SELECT role FROM v_research_scope WHERE jurisdiction = ? AND language = ?", (J, L)).fetchone()[0]
       == "PRIMARY", q0)
for st in ("co1", "co2", "code"):
    ran(SLUG, st, L, J, "session_2026-01-01-elsewhere")
record("Q02", "searches that name the country but never sought its instruments under the jurisdiction slug do not cover it",
       owed() == ALL_OWED)
other = next(x for x in ("EN", "DE", "FR") if x != L)
ran("mobility-built-environment", "co1", L, J, "session_2026-01-02-jur")
ran(JSLUG, "code", L, J, "session_2026-01-02-jur")
owed_strata = next(i for i in db.next_run()["items"] if (i["jurisdiction"], i["language"]) == (J, L))["strata_owed"]
ran("mobility-built-environment", "co2", L, J, "session_2026-01-02-jur", deferred_reason="the engine refused")
ran("mobility-built-environment", "co2", other, J, "session_2026-01-02-jur")
record("Q03", "a refused search, and one in another language, leave the jurisdiction owed", owed() == ALL_OWED)
ran("mobility-built-environment", "co2", L, J, "session_2026-01-02-topic")
record("Q03a", "a later topic's search that names the country does not finish the country", owed() == ALL_OWED)
ran(JSLUG, "co2", L, J, "session_2026-01-03-resumed")
record("Q03b", "a jurisdiction begun in one session is finished by another that runs only what was still owed",
       owed_strata == ["co2"] and owed() == ALL_OWED - 1, owed_strata)
q1 = db.next_run()
record("Q04", "once its three kinds of search have run the jurisdiction is done and topics in its language are next",
       owed() == ALL_OWED - 1 and q1["kind"] == "topics" and {i["language"] for i in q1["items"]} == {L}
       and len(q1["items"]) == COV["run_size"]["topics"], q1)
T = q1["items"][0]["slug"]
for st in TOPIC_STRATA[:-1]:
    ran(T, st, L, None, "session_2026-01-03-topic")
q2 = db.next_run()
record("Q05", "a topic with one kind of search missing is still next, naming what it owes",
       q2["kind"] == "topics" and q2["items"][0]["slug"] == T and q2["items"][0]["strata_owed"] == TOPIC_STRATA[-1:], q2)
ran(T, TOPIC_STRATA[-1], L, None, "session_2026-01-03-topic")
q3 = db.next_run()
record("Q06", "when the topic is done the next run takes another jurisdiction, and the topic is not offered again",
       q3["kind"] == "jurisdiction" and (q3["items"][0]["jurisdiction"], q3["items"][0]["language"]) != (J, L)
       and int(q3["left"]["topics"].split()[0]) == int(q0["left"]["topics"].split()[0]) - 1, q3)

# An item no engine will serve must not hold the queue: it gives way, is tried again, and is given up in the open.
stuck = q3["items"][0]
name = lambda i: (i["jurisdiction"], i["language"])                                                     # noqa: E731
for n in range(1, COV["max_tries"] + 1):
    for st in ("co1", "co2", "code"):
        ran(JSLUG, st, stuck["language"], stuck["jurisdiction"], f"session_2026-01-1{n}-stuck", deferred_reason="refused")
    q4 = db.next_run()
    if n == 1:
        record("Q06b", "after one failed run on a jurisdiction the queue takes topics in its language, not the same item again",
               q4["kind"] == "topics" and q4["items"][0]["language"] == stuck["language"] and not q4["given_up"], q4)
record("Q06c", "after the last allowed try the item is listed as given up and is still counted as owed",
       [name(i) for i in q4["given_up"]] == [name(stuck)] and owed() == ALL_OWED - 1, q4["given_up"])

# The end of the coverage stage, on one language and jurisdiction and the topics of one directory.
conn = raw()
conn.execute("DELETE FROM lang_jur_map WHERE NOT (language = ? AND jurisdiction = ?)", (L, J))
conn.commit()
keep = raw().execute("SELECT topic_directory FROM slugs WHERE slug = ?", (T,)).fetchone()[0]
left = {r[0] for r in raw().execute("SELECT slug FROM slugs WHERE status <> 'MERGED' AND topic_directory = ? AND slug <> ?",
                                    (keep, T))} - set(COV["excluded_slugs"])
small = {**CONTRACT, "coverage": {**COV, "excluded_directories": [
    r[0] for r in raw().execute("SELECT DISTINCT topic_directory FROM slugs WHERE topic_directory <> ?", (keep,))]}}
seen = set()
while (q := db.next_run(small))["kind"] == "topics" and len(seen) <= len(left):
    seen |= {i["slug"] for i in q["items"]}
    for i in q["items"]:
        for st in i["strata_owed"]:
            ran(i["slug"], st, L, None, "session_2026-01-04-topics")
record("Q07", "every topic is offered exactly until it is done, and only then does the queue turn to a parameter unit",
       seen == left and q["kind"] == "parameter" and q["items"] and "term_id" in q["items"][0], (len(seen), len(left), q))
offered = {i["slug"] for i in db.next_run({**CONTRACT, "coverage": {**COV, "run_size": {
    **COV["run_size"], "topics": 10 ** 6}}})["items"]}
econ = {r[0] for r in raw().execute("SELECT slug FROM slugs WHERE topic_directory = 'economics'")} | set(COV["excluded_slugs"])
record("Q08", "no economics topic is ever offered", offered and econ and not offered & econ, sorted(offered & econ))

every = {**CONTRACT, "coverage": {**COV, "run_size": {**COV["run_size"], "backlog_sources": 10 ** 6}}}
back = lambda: {(b["ref_id"], b["why"]) for b in db.next_run(every)["clear_first"]}                      # noqa: E731
skim = next((b for b in sorted(back()) if b[1] == "figures only skimmed"), None)
if skim is None:
    print("  [-] Q09: SKIPPED-NO-FIXTURE: no live figure is only skimmed")
else:
    conn = raw()
    x = conn.execute("SELECT extraction_id FROM source_value_extractions WHERE ref_id = ? AND retired_at IS NULL",
                     (skim[0],)).fetchone()[0]
    conn.execute("INSERT INTO extraction_follow_ups (extraction_id, reason, warrant, raised_at, raised_by_session) VALUES "
                 "(?, 'read-outside-admitting-purpose', 'fixture', '2026-01-01 00:00', ?)", (x, S))
    conn.execute("UPDATE evidence_sources SET processing_blocked_reason = 'no-full-text' WHERE ref_id = ?", (skim[0],))
    conn.commit()
    record("Q09", "a source whose text cannot be had owes no reading, but its open follow-up is still listed",
           skim not in back() and (skim[0], "open follow-ups") in back())

shutil.rmtree(TMP, ignore_errors=True)
print(f"EXAMINED: {len(results)}")
print(f"{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
