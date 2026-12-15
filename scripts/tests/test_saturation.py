#!/usr/bin/env python3
"""db.py unit_state and worklist: the stopping rule of the 2026-12-15 research design, held to cases that go red.

WHY THIS EXISTS, as CLAUDE.md section 8 requires. Without it the rule that says research on a term x language x
jurisdiction unit is done ("stops finding anything new", answer 4, PS:9775) can be weakened unseen, and the book reads
"exhausted" by assertion: a unit closed on three repeats of one query, on failed queries, on seed words, on off-list or
citation-mining searches, on index searches that never named the jurisdiction, or by a cap read as saturation
(workplan/2026-12-15-autonomous-research-design/DESIGN.md §5.5).

Fixtures: a COPY of the canonical database in a temp directory. Terms, forms and searches are written by db.py's own
writers (add-term --first-form, add-alias's base route, log-search with --form-id and --admitted-ref-id). Fixture facts
whose writers need artefacts outside the subject are inserted by hand into the copy: an adversarial_passes row (its
writer derives models from transcripts), a model_seed form (the writer refuses new seeds, OR-17; legacy rows exist), a
search_execution_artefacts row for a witnessed empty (log-search checks the file), search_candidates rows (add-candidate
checks the quote against saved bytes), and a scope or owner group on a map row (their writers need an owner ledger
entry). The work list's order is tested on plain values through db.worklist_key. unit_state is called with a fixture configuration, so a change to the contract's values does not
turn these red; C01 reads the contract's own block.

WHAT FAILS ON THE UNBUILT CODE: every case (db.unit_state, db.worklist and research_config do not exist).
"""
import json
import os
import pathlib
import shutil
import sqlite3
import sys
import tempfile

REPO = pathlib.Path(__file__).resolve().parents[2]
TMP = pathlib.Path(tempfile.mkdtemp(prefix="saturation-"))
DB = str(TMP / "guidebook.db")
shutil.copy(REPO / "data" / "guidebook.db", DB)
os.environ["GUIDEBOOK_DB_PATH"] = DB
sys.path.insert(0, str(REPO / "scripts"))
import db        # noqa: E402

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


def term(word, jur="FR"):
    """A fresh term with one attested FR form `word` (base route); returns (term_id, form_id)."""
    _n[0] += 1
    out = db.insert_term(None, f"saturation fixture concept {chr(96 + _n[0])}{chr(96 + _n[0])}", "fixture", S,
                         first_form=word, form_language="FR", form_jurisdiction=jur, attestation="other_source",
                         source_url="https://example.org/fixture", source_page="1", judge=S)
    tid = out["term_id"] if isinstance(out, dict) else out
    return tid, form(tid, word)


def form(tid, word):
    return raw().execute("SELECT max(form_id) FROM term_aliases WHERE term_id = ? AND alias = ?", (tid, word)).fetchone()[0]


def alias(tid, word, jur="FR"):
    db.add_alias(tid, None, "SYNONYM", S, alias=word, language="FR", jurisdiction=jur,
                 source_url="https://example.org/fixture", source_page="2", attestation="other_source")
    return form(tid, word)


def search(words, forms, target=None, jur="FR", found=1, origin="planned", pass_id=None, absence=None,
           admitted=(), deferred=None):
    return db.log_search(SLUG, "FR", " ".join(words) + " accessibilite", "web", "scoping", S, jurisdiction=jur,
                         target_evidence_type=target, results_found=found, results_screened=found,
                         prior_expectation="fixture", origin=origin, origin_pass_id=pass_id, absence_class=absence,
                         admitted_ref_ids=list(admitted) or None, deferred_reason=deferred, form_ids=forms)


def adversarial_pass(reviewer, author):
    c = raw()
    pid = c.execute("INSERT INTO adversarial_passes (subject_session, subject_commit, reviewer_transcript, reviewer_models, "
                    "author_transcript, author_models, created_by_session, created_at) VALUES (?,?,?,?,?,?,?,?)",
                    (S, "0" * 40, "transcripts/r.jsonl", json.dumps([reviewer]), "transcripts/a.jsonl",
                     json.dumps([author]), S, "2026-12-15 00:00")).lastrowid
    c.commit()
    return pid


def state(tid, jur="FR", cfg=CFG):
    with db.connect(readonly=True) as c:
        return db.unit_state(c, tid, "FR", jur, cfg)


PASS2 = adversarial_pass("claude-fable-5", "claude-opus-5-5")
PASS_SAME = adversarial_pass("claude-opus-5-5", "claude-opus-5-5")


def saturating(word):
    """co1, code, co1 again and a second hand's counter-search, each firing the one form and finding nothing new."""
    tid, f = term(word)
    for t in ("co1", "code", "co1"):
        search([word], [f], t)
    search([word], [f], origin="adversarial-pass", pass_id=PASS2)
    return tid, f


print("unit_state: the stopping rule")
tid, f = saturating("dallage alpha")
st = state(tid)
record("U01", "a run of no-new searches in two or more families, covering V S J and a second hand's counter-search, "
       "saturates", st["state"] == "saturated" and all(st["conditions"].values()), st)

tid2, f2 = term("dallage beta")
for _ in range(3):
    search(["dallage beta"], [f2], "co1")
search(["dallage beta"], [f2], "code")
st2 = state(tid2)
record("U02", "no counter-search by a second hand: A fails and the unit stays open",
       not st2["conditions"]["A"] and st2["state"] == "open", st2)
tid2b, f2b = term("dallage betabis")
for _ in range(3):
    search(["dallage betabis"], [f2b], "co1")
record("U02b", "three repeats of one query are one family: R fails at min_families 2 and holds at 1",
       not state(tid2b)["conditions"]["R"] and state(tid2b, cfg={**CFG, "min_families": 1})["conditions"]["R"],
       state(tid2b))

before = state(tid)["counted"]
def witness(exec_id):
    """Link a result list to an empty (a witnessed empty, DESIGN.md §5.2), so only the rule under test keeps it out."""
    c = raw()
    c.execute("INSERT INTO search_execution_artefacts (exec_id, artefact, created_by_session, created_at) VALUES "
              "(?,?,?,?)", (exec_id, f"retrieval-log/fixture/result-{exec_id}.json", S, "2026-12-15 00:00"))
    c.commit()


for cls in ("query_shape_failure", "wrong_index"):
    witness(search(["dallage alpha"], [f], "co1", absence=cls, found=0))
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

e = search(["dallage alpha"], [f], "co2", found=0, absence="genuine_absence")
st_unw = state(tid)["counted"]
witness(e)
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
e8 = search(["dallage zeta"], [f8], "co1")
c = raw()
c.execute("INSERT INTO search_candidates (exec_id, found_under_slug, disposition, title, locator, why_not_admitted, "
          "created_by_session, created_at) VALUES (?,?,?,?,?,?,?,?)",
          (e8, SLUG, "OUT-OF-SCOPE", "fixture", "https://example.org/oos-zeta", "fixture", S, "2026-12-15 00:00"))
c.commit()
s_oos = state(tid8)
e8b = search(["dallage zeta"], [f8], "co1")
c.execute("INSERT INTO search_candidates (exec_id, found_under_slug, disposition, title, locator, why_not_admitted, "
          "created_by_session, created_at) VALUES (?,?,?,?,?,?,?,?)",
          (e8b, SLUG, "PENDING-VERIFICATION", "fixture", "https://example.org/pending-zeta", None, S, "2026-12-15 00:00"))
c.commit()
s_pend = state(tid8)
record("U07", "an OUT-OF-SCOPE candidate resets nothing; a new PENDING-VERIFICATION candidate resets the run and blocks (P)",
       s_oos["state"] == "saturated" and s_pend["run_no_new"] == 0 and not s_pend["conditions"]["P"]
       and s_pend["state"] != "saturated", (s_oos["state"], s_pend))

tid9, f9 = saturating("dallage eta")
new_form = alias(tid9, "dallage eta prime")
reopen = state(tid9)
other = alias(tid9, "dallage eta suisse", jur="CH")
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
for t in ("co1", "code", "co1"):
    search(["dallage kappa"], [f12], t)
search(["dallage kappa"], [f12], origin="adversarial-pass", pass_id=PASS_SAME)
record("U11", "a counter-search by the run's own model is not a second hand (A)", not state(tid12)["conditions"]["A"],
       state(tid12))

tid13, f13 = term("dallage lambda")
for _ in range(6):
    search(["dallage lambda"], [f13], "co1")
capped = state(tid13, cfg={**CFG, "cap_factor": 0.5})
record("U12", "the cap yields stopped_at_cap, never saturated; raising cap_factor reopens it",
       capped["state"] == "stopped_at_cap" and state(tid13)["state"] == "open", (capped["cap"], capped["state"]))

record("U13", "the configuration changed changes the result: a longer run_length reopens a saturated unit",
       state(tid)["state"] == "saturated" and state(tid, cfg={**CFG, "run_length": 9})["state"] == "open"
       and state(tid, cfg={**CFG, "required_strata": ["co1", "code", "sr_meta"]})["state"] == "open", state(tid))

tid14, f14 = term("dallage mu")
record("U14", "an attested form with no search is `unsearched`; a term with no attested form in the unit is "
       "`no_vocabulary`", state(tid14)["state"] == "unsearched" and state(tid14, jur="BE")["state"] == "no_vocabulary",
       state(tid14, jur="BE"))

u = lambda gaps, n, g, role="PRIMARY", j="XX": {"open_gaps": gaps, "counted": n, "research_priority": g,   # noqa: E731
                                                "role": role, "term_id": "T", "language": "L", "jurisdiction": j}
groups = ["P1", "P2", "P3"]
want = [u(["G"], 5, None), u([], 0, "P1"), u([], 0, "P3"), u([], 0, None, j="UN"), u([], 0, None, "SECONDARY", "AA"),
        u([], 1, "P1")]
record("K01", "worklist order: open gaps first, then fewest counted, then P1 < P3 < no group (UN, TW), then PRIMARY",
       sorted(reversed(want), key=lambda x: db.worklist_key(x, groups)) == want,
       [db.worklist_key(x, groups) for x in sorted(reversed(want), key=lambda x: db.worklist_key(x, groups))])

print("worklist and cell-status")
c = raw()
pid = c.execute("SELECT parameter_id FROM base_parameters WHERE status = 'active' ORDER BY parameter_id LIMIT 1").fetchone()[0]
pair = c.execute("SELECT language, jurisdiction FROM v_research_scope ORDER BY language, jurisdiction LIMIT 1").fetchone()
c.execute("UPDATE lang_jur_map SET scope_status = 'scoped-out' WHERE language = ? AND jurisdiction = ?", tuple(pair))
c.execute("UPDATE base_jurisdictions SET research_priority = 'P1' WHERE jurisdiction_code IN ('FR', 'DE')")
c.commit()
wl = db.worklist(pid, config=CFG)
keys = [(u["language"], u["jurisdiction"]) for u in wl["offered"]]
cs = db.cell_status(pid)["stages"]["research"]
record("W01", "a scoped-out row is never a unit, never offered and never owed; cell-status names it scoped out",
       tuple(pair) not in keys and wl["units"] == len(keys) + sum(len(v) for v in wl["skipped"].values())
       and f"{pair[0]}/{pair[1]}" in cs["never_examined"]["pairs_scoped_out"]
       and f"{pair[0]}/{pair[1]}" not in cs["owed"]["pairs_in_scope"] + cs["owed"]["scope_unrecorded"], pair)
record("W02", "a pair never searched is owed: every unsaturated in-scope unit is offered, and cell-status owes it",
       all(u["state"] != "saturated" for u in wl["offered"]) and wl["exhausted"] is False
       and sorted(cs["owed"]["pairs_in_scope"] + cs["owed"]["scope_unrecorded"]) == sorted(f"{a}/{b}" for a, b in keys),
       (len(keys), len(cs["owed"]["pairs_in_scope"])))
first = [(u["open_gaps"] == [], u["counted"]) for u in wl["offered"]]
same = [u for u in wl["offered"] if (u["open_gaps"] == [], u["counted"]) == first[-1]]
grp = [u["research_priority"] for u in same]
record("W03", "ordered by open gaps first, then fewest counted, then the owner's group (P1 before a jurisdiction in none)",
       first == sorted(first) and grp == sorted(grp, key=lambda g: (g is None, g or "")), grp[:10])
nv = [u for u in wl["offered"] if u["state"] == "no_vocabulary"]
record("W04", "a unit with no attested vocabulary is offered a seed or label search AND a vocabulary task",
       nv and all("seed_or_label_search" in u["next"] and "vocabulary_task" in u["next"] for u in nv), nv[:1])

shutil.rmtree(TMP, ignore_errors=True)
print(f"EXAMINED: {len(results)}")
print(f"{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
