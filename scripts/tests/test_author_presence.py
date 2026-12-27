#!/usr/bin/env python3
"""retrieval_log --verify-authors, PRESENCE MODE (I6): every verdict proven on fixtures.

WHY THIS EXISTS, as CLAUDE.md section 8 requires. A session whose payloads are
publication pages and PDFs -- the form Co-1, DPO and standards evidence arrives in --
has no Crossref record to diff against, and `--verify-authors` used to stop at
INDETERMINATE there. So a person-author typed from memory onto such a source passed
every gate: the 2026-08-19 failure (CLAUDE.md 5(c)) with nothing pointed at it.
Presence mode looks for each stored surname and the title in the persisted bytes.
What reaches the guidebook without these cases: an invented co-author on an HTML or
PDF source, cited in the book as a person who wrote the work.

The cases prove: a present author passes and the verdict is never CLEAN; an absent
author or title fails with the source named; a one-word title head is not taken as
evidence; a two-letter surname inside a longer word does not count as present; a PDF is read through its text-extraction child; a source with no
artefact, or only a failed (403) retrieval, is UNEXAMINABLE and not counted; an absent
corporate author is reported, not failed; and the JSON path's exit codes are unchanged. Section L (premise check F21,
F14): add-source refuses a VERIFIED source whose surname or title is absent from its logged bytes, and a Co-1 source
none of whose author rows occurs in them (OD-146 remainder); correct-source --contributor credits only a name in the
bytes, as role 'contributor', off the byline; amend-source refuses a move to co1 on the same condition.

Runs on a COPY of the canonical database and an empty temporary retrieval log, through
the module's own environment variables (GUIDEBOOK_DB_PATH, GUIDEBOOK_RETRIEVAL_LOG).
Fixture sources are admitted through `db.py add-source` on the copy. Manifest lines are
written by hand because the only writer of a retrieved line is `fetch()`, which needs
the network; each line has the shape `fetch()` writes.
"""
import hashlib
import json
import os
import pathlib
import shutil
import sqlite3
import subprocess
import sys
import tempfile

REPO = pathlib.Path(__file__).resolve().parents[2]
TMP = tempfile.mkdtemp(prefix="author-presence-")
DB = os.path.join(TMP, "guidebook.db")
LOG = os.path.join(TMP, "retrieval-log")
sys.path.insert(0, str(REPO / "scripts"))
sys.path.insert(0, str(REPO))
os.environ["GUIDEBOOK_DB_PATH"] = DB          # before dbcore resolves a path
import dbcore  # noqa: E402
dbcore.unpack_db()
shutil.copy(REPO / "data" / "guidebook.db", DB)
from schemas.tier_derivation import VALID_SCOPES_BY_TYPE, derive_tier  # noqa: E402

ENV = dict(os.environ, GUIDEBOOK_DB_PATH=DB, GUIDEBOOK_RETRIEVAL_LOG=LOG)
GREY_TIER = str(derive_tier("grey", next(iter(VALID_SCOPES_BY_TYPE["grey"]))))
results = []


def record(tid, name, passed, details=""):
    results.append(bool(passed))
    print(f"  [{'✓' if passed else '✗'}] {tid}: {name}")
    if details and not passed:
        print(f"      {details}")


def next_ref():
    c = sqlite3.connect(DB)
    try:
        return dbcore.next_ref_id(c)
    finally:
        c.close()


def admit(session, title, authors, *extra):
    """One fixture source through db.py add-source on the copy. Returns its ref_id."""
    ref = next_ref()
    args = [sys.executable, str(REPO / "scripts" / "db.py"), "add-source",
            "--ref-id", ref, "--year", "2020", "--title", title,
            "--tier", GREY_TIER, "--evidence-type", "grey", "--session", session,
            "--verification-status", "UNVERIFIED",
            "--source-type", dbcore.schema_choices("evidence_sources", "source_type")[0]]
    for a in authors:
        args += ["--author", a]
    r = subprocess.run(args + list(extra), env=ENV, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"fixture add-source refused: {r.stderr[-400:]}")
    return ref


def artefact(session, body, url, ref_id=None, status=200, content_type="text/html",
             derived_from=None, kind=None):
    """Write `body` and its manifest line, in the shape fetch()/_append_derived write."""
    d = pathlib.Path(LOG) / session
    d.mkdir(parents=True, exist_ok=True)
    raw = body if isinstance(body, bytes) else body.encode("utf-8")
    sha = hashlib.sha256(raw).hexdigest()
    ext = ".pdf" if raw.startswith(b"%PDF-") else (
        ".json" if raw.lstrip()[:1] in (b"{", b"[") else
        ".txt" if derived_from else ".html")
    name = sha[:16] + ext
    (d / name).write_bytes(raw)
    line = {"retrieved_at": "2099-01-01T00:00:00+00:00", "url": url, "purpose": "fixture",
            "ref_id": ref_id, "sha256": sha, "bytes": len(raw), "exit": 0,
            "status": None if derived_from else status, "artefact": name,
            "content_type": content_type}
    if derived_from:
        line.update({"url": f"derived:{kind}/{sha[:16]}/{derived_from}", "derived": True,
                     "derived_from": derived_from, "derivation_kind": kind})
    with open(d / "manifest.jsonl", "a", encoding="utf-8") as fh:
        fh.write(json.dumps(line, ensure_ascii=False) + "\n")
    return name


def verify(session):
    return subprocess.run([sys.executable, str(REPO / "scripts" / "research" /
                                               "retrieval_log.py"),
                           "--session", session, "--verify-authors"],
                          env=ENV, capture_output=True, text=True)


def examined(out):
    lines = [ln.strip() for ln in out.splitlines() if ln.strip().startswith("EXAMINED:")]
    return lines[0] if lines else None


try:
    # ── A: every asserted field present ────────────────────────────────────────
    SA = "session_2099-01-01-author-presence-a"
    TITLE = "Ramp gradients and wheelchair users: a field study"
    RA1 = admit(SA, TITLE, ["Okonkwo|Adaeze", "Pérez-Lindqvist|M."],
                "--url", "https://example.org/ramp-study")
    artefact(SA, "<html><h1>Ramp gradients and wheelchair users</h1>"
                 "<p>Adaeze Okonkwo and M. P&eacute;rez-Lindqvist</p></html>",
             "https://example.org/ramp-study")                       # matched by url
    RA2 = admit(SA, "Kerb ramps for blind pedestrians — a survey", ["Tanaka-Holm|J."])
    pdf = artefact(SA, b"%PDF-1.4\n%fixture bytes, not a text layer\n",
                   "https://example.org/kerb.pdf", ref_id=RA2,
                   content_type="application/pdf")
    artefact(SA, "Kerb ramps for blind pedestrians\nJ. Tanaka-\nHolm, 2020",
             None, derived_from=pdf, kind="text-extraction", content_type=None)
    RA3 = admit(SA, "Accessible counters, a guide", ["corp|Fixture Gloss Council"])
    artefact(SA, "<title>Accessible counters, a guide</title>",
             "https://example.org/counters", ref_id=RA3)
    RA4 = admit(SA, "A source this session filed and never retrieved", ["Mbeki|T."])

    r = verify(SA)
    out = r.stdout
    # THE CASE THAT FAILS ON THE OLD CODE: it printed INDETERMINATE and exited 1 for
    # every session whose payloads were not JSON.
    record("P01", "every asserted field present -> exit 0, PRESENT-IN-BYTES 3 of 3, "
           "EXAMINED 3", r.returncode == 0 and examined(out) == "EXAMINED: 3"
           and "PRESENT-IN-BYTES: 3 of 3 source(s); not Crossref-diffed; cannot detect "
           "an omitted author" in out, f"rc={r.returncode} {out[-900:]!r}")
    record("P02", "the verdict never says CLEAN", r.returncode == 0 and "CLEAN" not in out,
           out[-400:])
    record("P03", "a PDF is read through its text-extraction child (a name split by a "
           "line-break hyphen still counts)", r.returncode == 0 and f"✗ {RA2}" not in out,
           out[-600:])
    record("P04", "a filed source with no artefact is UNEXAMINABLE and not counted",
           "UNEXAMINABLE" in out and RA4 in out.split("UNEXAMINABLE", 1)[-1].split(
               "EXAMINED:", 1)[0], out[-600:])
    record("P05", "an absent corporate author is REPORTED, not failed",
           r.returncode == 0 and "Fixture Gloss Council" in out and "REPORTED" in out,
           out[-600:])
    record("P06", "the url match and the HTML entity both work (the row tagged by url "
           "only, with an accented surname written as &eacute;)",
           r.returncode == 0 and f"✗ {RA1}" not in out, out[-600:])

    # ── B: a person who is not in the bytes ────────────────────────────────────
    SB = "session_2099-01-01-author-presence-b"
    RB = admit(SB, "Threshold heights and walking frames", ["Okonkwo|A.", "Fabricatedson|Q."])
    artefact(SB, "<h1>Threshold heights and walking frames</h1><p>A. Okonkwo</p>",
             "https://example.org/thresholds", ref_id=RB)
    r = verify(SB)
    record("P07", "an absent person-author -> exit 1, the source and the surname named",
           r.returncode == 1 and f"✗ {RB}" in r.stdout and "Fabricatedson" in r.stdout
           and "PRESENT-IN-BYTES: 0 of 1" in r.stdout, f"rc={r.returncode} {r.stdout[-600:]!r}")

    # ── C: a short surname only inside a longer word ───────────────────────────
    SC = "session_2099-01-01-author-presence-c"
    RC = admit(SC, "Reliable ramp surfaces", ["Li|W."])
    artefact(SC, "<h1>Reliable ramp surfaces</h1><p>A reliable, slip-resistant finish.</p>",
             "https://example.org/surfaces", ref_id=RC)
    r = verify(SC)
    record("P08", "'Li' inside 'reliable' is NOT present (whole words for a Latin name)",
           r.returncode == 1 and f"✗ {RC}" in r.stdout and "'Li'" in r.stdout,
           f"rc={r.returncode} {r.stdout[-600:]!r}")

    # ── D: the title is not in the bytes ───────────────────────────────────────
    SD = "session_2099-01-01-author-presence-d"
    RD = admit(SD, "An invented title: with a subtitle", ["Okonkwo|A."])
    artefact(SD, "<h1>Something else entirely</h1><p>A. Okonkwo</p>",
             "https://example.org/other", ref_id=RD)
    r = verify(SD)
    record("P09", "an absent title -> exit 1, its first segment named",
           r.returncode == 1 and f"✗ {RD}" in r.stdout and "'An invented title'" in r.stdout,
           f"rc={r.returncode} {r.stdout[-600:]!r}")
    SD2 = "session_2099-01-01-author-presence-d2"
    RD2 = admit(SD2, "FAQ: Ramps that were never published", ["Okonkwo|A."])
    artefact(SD2, "<h1>FAQ</h1><p>A. Okonkwo answers questions about lifts.</p>",
             "https://example.org/faq", ref_id=RD2)
    r = verify(SD2)
    record("P10", "a one-word first segment ('FAQ') is not evidence: the whole title is "
           "asserted, and it is absent", r.returncode == 1 and f"✗ {RD2}" in r.stdout,
           f"rc={r.returncode} {r.stdout[-600:]!r}")

    # ── E: only a failed retrieval ─────────────────────────────────────────────
    SE = "session_2099-01-01-author-presence-e"
    RE_ = admit(SE, "Blocked page", ["Okonkwo|A."])
    artefact(SE, "<html><title>Just a moment...</title></html>",
             "https://example.org/blocked", ref_id=RE_, status=403)
    r = verify(SE)
    record("P11", "a 403 interstitial is not read as the source: UNEXAMINABLE, EXAMINED 0, "
           "exit 1 (INDETERMINATE, not a pass)",
           r.returncode == 1 and examined(r.stdout) == "EXAMINED: 0"
           and "failed retrieval: HTTP 403" in r.stdout and "INDETERMINATE" in r.stdout,
           f"rc={r.returncode} {r.stdout[-600:]!r}")

    # ── J: the JSON path, unchanged ────────────────────────────────────────────
    for sid, tid, family, want_rc in (("f", "P12", "Okonkwo", 0),
                                      ("g", "P13", "Someoneelse", 1)):
        SJ = f"session_2099-01-01-author-presence-{sid}"
        doi = f"10.99999/fixture-author-presence-{sid}"
        title = f"Crossref-shaped fixture {sid}"
        admit(SJ, title, ["Okonkwo|Adaeze"], "--doi", doi)
        artefact(SJ, json.dumps({"message": {
            "DOI": doi, "title": [title], "issued": {"date-parts": [[2020]]},
            "author": [{"family": family, "given": "Adaeze"}]}}),
            f"https://api.crossref.org/works/{doi}", content_type="application/json")
        r = verify(SJ)
        record(tid, f"JSON path unchanged: a payload whose author is {family!r} -> exit "
               f"{want_rc}, and presence mode does not run",
               r.returncode == want_rc and "PRESENCE MODE" not in r.stdout
               and (("CLEAN FOR" in r.stdout) == (want_rc == 0)),
               f"rc={r.returncode} {r.stdout[-500:]!r}")

    # ── K: the corpus-wide pass (--all-sessions) and the VERIFIED-needs-a-retrieval refusals ──────────────────────
    # Every source in the copy is in its scope, and the real ones have no line in this fixture log, so these cases
    # read the line naming each fixture source, never the exit code alone.
    def corpus():
        return subprocess.run([sys.executable, str(REPO / "scripts" / "research" / "retrieval_log.py"),
                               "--verify-authors", "--all-sessions"], env=ENV, capture_output=True, text=True)

    def hand(sql, *p):
        c = sqlite3.connect(DB)
        c.execute(sql, p)
        c.commit()
        c.close()

    SK = "session_2099-01-01-author-presence-k"
    doi_k = "10.99999/fixture-author-presence-k"
    RK1 = admit(SK, "Corpus fixture with a byline", ["Okonkwo|Adaeze", "Tanaka|Jun"], "--doi", doi_k)
    artefact(SK, json.dumps({"message": {"DOI": doi_k, "title": ["Corpus fixture with a byline"],
                                         "issued": {"date-parts": [[2020]]},
                                         "author": [{"family": "Okonkwo", "given": "Adaeze"},
                                                    {"family": "Mbeki", "given": "Thandi"},
                                                    {"family": "Tanaka", "given": "Jun"}]}}),
             f"https://api.crossref.org/works/{doi_k}", content_type="application/json")
    RK2 = admit(SK, "Corpus fixture read by presence", ["Lindqvist|M."], "--url", "https://example.org/k2")
    artefact(SK, "<h1>Corpus fixture read by presence</h1><p>M. Lindqvist</p>", "https://example.org/k2")
    RK3 = admit(SK, "Corpus fixture never retrieved", ["Haddad|R."], "--verification-method", "tool",
                "--verified-by-tool", "fixture")
    hand("UPDATE evidence_sources SET verification_status='VERIFIED' WHERE ref_id=?", RK3)
    r = corpus()
    record("P14", "corpus: a stored byline that OMITS an author of the JSON payload is a cross naming the source",
           f"✗ {RK1} AUTHORS DISAGREE" in r.stdout and r.returncode == 1, r.stdout[-800:])
    record("P15", "corpus: a presence-only source is printed NOT-DETECTABLE, and the EXAMINED line counts it so",
           RK2 in r.stdout.split("NOT-DETECTABLE --", 1)[-1].split("\n\n")[0]
           and "NOT-DETECTABLE (presence only" in (examined(r.stdout) or ""), r.stdout[-800:])
    record("P16", "corpus: a VERIFIED source with no logged retrieval is a cross naming it",
           f"✗ {RK3} is VERIFIED and no usable retrieval" in r.stdout, r.stdout[-800:])
    db_py = [sys.executable, str(REPO / "scripts" / "db.py")]
    hand("UPDATE evidence_sources SET verification_status='UNVERIFIED' WHERE ref_id=?", RK3)
    r_amend = subprocess.run(db_py + ["amend-source", "--ref-id", RK3, "--field", "verification_status",
                                      "--replacement", "VERIFIED", "--reason", "fixture", "--session", SK],
                             env=ENV, capture_output=True, text=True)
    record("P17", "amend-source refuses verification_status VERIFIED with no logged retrieval",
           r_amend.returncode != 0 and "needs a logged retrieval" in r_amend.stderr, r_amend.stderr[-400:])
    try:
        admit(SK, "Corpus fixture admitted VERIFIED unlogged", ["Haddad|R."], "--verification-status", "VERIFIED",
              "--verification-method", "tool", "--verified-by-tool", "fixture", "--url", "https://example.org/k4")
        refused = ""
    except SystemExit as exc:
        refused = str(exc)
    artefact(SK, "<h1>Corpus fixture admitted VERIFIED logged</h1><p>R. Haddad</p>", "https://example.org/k5")
    try:
        admit(SK, "Corpus fixture admitted VERIFIED logged", ["Haddad|R."], "--verification-status", "VERIFIED",
              "--verification-method", "tool", "--verified-by-tool", "fixture", "--url", "https://example.org/k5")
        accepted = True
    except SystemExit as exc:
        accepted = str(exc)
    record("P18", "add-source refuses VERIFIED with no logged retrieval of its url, and accepts it once one is logged",
           "needs a logged retrieval" in refused and accepted is True, f"{refused[-300:]} / {accepted}")

    # ── L: the record against its bytes AT ADMISSION (F21), and Co-1's credited co-producer (F14) ─────────────────
    def refusal(*args):
        try:
            admit(*args)
            return ""
        except SystemExit as exc:
            return str(exc)

    def q(sql, *p):
        c = sqlite3.connect(DB)
        try:
            return c.execute(sql, p).fetchall()
        finally:
            c.close()

    SL = "session_2099-01-01-author-presence-l"
    V = ["--verification-status", "VERIFIED", "--verification-method", "tool", "--verified-by-tool", "fixture"]
    artefact(SL, "<h1>Admission fixture with an invented co-author</h1><p>A. Okonkwo</p>", "https://example.org/l1")
    why = refusal(SL, "Admission fixture with an invented co-author", ["Okonkwo|A.", "Inventedsson|B."], *V,
                  "--url", "https://example.org/l1")
    record("P19", "add-source refuses a VERIFIED source whose stored surname is not in its logged bytes, naming it",
           "Inventedsson" in why and "not in the bytes" in why
           and not q("SELECT 1 FROM evidence_sources WHERE pub_title = 'Admission fixture with an invented co-author'"),
           why[-400:])
    def admit_r(session, title, authors, *extra):
        """add-source on the copy, returning (ref_id, the CompletedProcess) whether or not it was refused."""
        ref = next_ref()
        args = db_py + ["add-source", "--ref-id", ref, "--year", "2020", "--title", title, "--tier", GREY_TIER,
                        "--evidence-type", "grey", "--session", session, "--verification-status", "UNVERIFIED",
                        "--source-type", dbcore.schema_choices("evidence_sources", "source_type")[0]]
        for a in authors:
            args += ["--author", a]
        return ref, subprocess.run(args + list(extra), env=ENV, capture_output=True, text=True)

    artefact(SL, "<h1>Admission fixture whose title was bent</h1><p>A. Okonkwo</p>", "https://example.org/l2")
    RL2, r20 = admit_r(SL, "A different title typed from memory", ["Okonkwo|A."], *V, "--url", "https://example.org/l2")
    record("P20", "add-source admits a VERIFIED source whose title is not in its logged bytes, with a WARNING naming the "
           "words the bytes lack (a composite code title is not one unbroken phrase; PR-1 adversarial finding 8)",
           r20.returncode == 0 and "WARNING" in r20.stderr and "words not in the bytes: different, typed, from, memory" in r20.stderr
           and q("SELECT verification_status FROM evidence_sources WHERE ref_id = ?", RL2) == [("VERIFIED",)],
           r20.stderr[-400:])
    CO1 = ["--evidence-type", "co1", "--co1-provenance", "fixture: co-produced with its members",
           "--co1-source-type", "dpo_position_statement", "--tier", "1"]
    artefact(SL, "<h1>Co-1 fixture with no credited name</h1><p>Published by a council.</p>", "https://example.org/l3")
    why = refusal(SL, "Co-1 fixture with no credited name", ["corp|Fixture Federation of Blind People"], *CO1,
                  "--url", "https://example.org/l3")
    record("P21", "add-source refuses Co-1 when no author row occurs in the logged bytes (OD-146 remainder)",
           "OD-146" in why and "correct-source --contributor" in why          # admit() keeps the refusal's tail
           and not q("SELECT 1 FROM evidence_sources WHERE pub_title = 'Co-1 fixture with no credited name'"), why[-400:])
    artefact(SL, "<h1>Co-1 fixture with its federation named</h1><p>Fixture Federation of Blind People</p>"
                 "<p>With thanks to contributor Mirela Vasquez-Oduya.</p>", "https://example.org/l4")
    RL4 = admit(SL, "Co-1 fixture with its federation named", ["corp|Fixture Federation of Blind People"], *CO1,
                "--url", "https://example.org/l4")
    record("P22", "add-source admits Co-1 when its credited corporate author occurs in the logged bytes",
           q("SELECT evidence_type, tier FROM evidence_sources WHERE ref_id = ?", RL4) == [("co1", 1)])
    db_cs = db_py + ["correct-source", "--ref-id", RL4, "--session", SL]
    r_bad = subprocess.run(db_cs + ["--contributor", "Neverwrote|Q."], env=ENV, capture_output=True, text=True)
    r_ok = subprocess.run(db_cs + ["--contributor", "Vasquez-Oduya|Mirela"], env=ENV, capture_output=True, text=True)
    r_again = subprocess.run(db_cs + ["--contributor", "Vasquez-Oduya|Mirela"], env=ENV, capture_output=True, text=True)
    record("P23", "correct-source --contributor refuses a name absent from the bytes, writes one present as role "
           "'contributor', and a second call changes nothing",
           r_bad.returncode != 0 and "Neverwrote" in r_bad.stderr and r_ok.returncode == 0 and r_again.returncode == 0
           and q("SELECT role, position, last_name FROM evidence_source_authors WHERE ref_id = ? ORDER BY role", RL4)
           == [("author", 1, None), ("contributor", 1, "Vasquez-Oduya")],
           f"{r_bad.stderr[-300:]} / {r_ok.stderr[-300:]}")
    record("P24", "a contributor is credited off the byline: v_evidence_authors prints it in contributor_display, and "
           "author_display holds the authors only (PR-1 adversarial finding 10)",
           q("SELECT author_count, author_display, contributor_count, contributor_display FROM v_evidence_authors "
             "WHERE ref_id = ?", RL4) == [(1, "Fixture Federation of Blind People", 1, "Vasquez-Oduya M")],
           q("SELECT * FROM v_evidence_authors WHERE ref_id = ?", RL4))
    artefact(SL, "<h1>Grey fixture to be re-typed</h1><p>A. Okonkwo</p>", "https://example.org/l5")
    RL5 = admit(SL, "Grey fixture to be re-typed", ["Someoneabsent|C."], "--url", "https://example.org/l5")
    r_rt = subprocess.run(db_py + ["amend-source", "--ref-id", RL5, "--field", "evidence_type", "--replacement", "co1",
                                   "--co1-provenance", "fixture", "--co1-source-type", "dpo_position_statement",
                                   "--reason", "fixture", "--session", SL], env=ENV, capture_output=True, text=True)
    record("P25", "amend-source refuses a move to co1 when no author or contributor row occurs in the logged bytes",
           r_rt.returncode != 0 and "Co-1 needs a credited co-producer" in r_rt.stderr
           and q("SELECT evidence_type FROM evidence_sources WHERE ref_id = ?", RL5) == [("grey",)], r_rt.stderr[-400:])

    # ── M: PR-1 adversarial findings 3, 4, 8 and 9 ──────────────────────────────────────────────────────────────────
    SM = "session_2099-01-01-author-presence-m"
    M_METHOD = ["--verification-method", "tool", "--verified-by-tool", "fixture"]

    def amend_verified(ref):
        return subprocess.run(db_py + ["amend-source", "--ref-id", ref, "--field", "verification_status",
                                       "--replacement", "VERIFIED", "--reason", "fixture", "--session", SM],
                              env=ENV, capture_output=True, text=True)

    artefact(SM, "<h1>Amend fixture with an invented co-author</h1><p>A. Okonkwo</p>", "https://example.org/m1")
    RM1 = admit(SM, "Amend fixture with an invented co-author", ["Okonkwo|A.", "Inventedsson|B."], *M_METHOD,
                "--url", "https://example.org/m1")
    r26 = amend_verified(RM1)
    record("P26", "amend-source --field verification_status VERIFIED refuses a source whose stored surname is not in "
           "its logged bytes, as add-source does (finding 3)",
           r26.returncode != 0 and "Inventedsson" in r26.stderr
           and q("SELECT verification_status FROM evidence_sources WHERE ref_id = ?", RM1) == [("UNVERIFIED",)],
           r26.stderr[-400:])
    artefact(SM, "<h1>National Fixture Code 2022 (NFC 2022)</h1><p>Volume One</p><p>A. Okonkwo</p>", "https://example.org/m2")
    RM2 = admit(SM, "National Fixture Code 2022 Volume One", ["Okonkwo|A."], *M_METHOD, "--url", "https://example.org/m2")
    r27 = amend_verified(RM2)
    record("P27", "...and admits one whose title is not unbroken in the bytes, printing a WARNING that says every word "
           "is there but not in that order (finding 8)",
           r27.returncode == 0 and "WARNING" in r27.stdout and "not in this order" in r27.stdout
           and q("SELECT verification_status FROM evidence_sources WHERE ref_id = ?", RM2) == [("VERIFIED",)],
           (r27.stdout[-400:], r27.stderr[-400:]))
    artefact(SM, b"%PDF-1.4\n%section M fixture bytes, no text layer and no extraction\n", "https://example.org/m3.pdf",
             content_type="application/pdf")
    RM3, r28 = admit_r(SM, "Fixture whose bytes cannot be read", ["Okonkwo|A."], *V, "--url", "https://example.org/m3.pdf")
    record("P28", "a VERIFIED source whose logged bytes cannot be read is admitted and the output SAYS it was not "
           "checked, never a silent pass (finding 8)",
           r28.returncode == 0 and "NOT CHECKED" in r28.stderr and "no text extraction logged" in r28.stderr,
           r28.stderr[-400:])
    artefact(SM, "<h1>Co-1 fixture by a federation with a gloss</h1><p>Fixture Federation of Deaf People</p>",
             "https://example.org/m4")
    RM4, r29 = admit_r(SM, "Co-1 fixture by a federation with a gloss",
                       ["corp|Fixture Federation of Deaf People（Fixture gloss, in English）"], *CO1,
                       "--url", "https://example.org/m4")
    sys.path.insert(0, str(REPO / "scripts" / "research"))
    import retrieval_log  # noqa: E402 -- the pure name rule only
    names = retrieval_log.corporate_names({"corporate_name": "Fixture Kai (Fixture gloss)", "corporate_name_en": "Fixture Society"})
    record("P29", "Co-1 credit finds an organisation by its name without a parenthetical gloss, and corporate_names also "
           "tries corporate_name_en (finding 4)",
           r29.returncode == 0 and q("SELECT evidence_type FROM evidence_sources WHERE ref_id = ?", RM4) == [("co1",)]
           and names == ["Fixture Kai (Fixture gloss)", "Fixture Kai", "Fixture Society"], (r29.stderr[-400:], names))
    RM5 = next_ref()
    artefact(SM, "<p>Fixture Union of Wheelchair Users</p>", "https://elsewhere.example.net/m5", ref_id=RM5)
    artefact(SM, "<h1>Co-1 fixture read against another host</h1><p>Published by a council.</p>", "https://example.org/m5")
    _r5, r30 = admit_r(SM, "Co-1 fixture read against another host", ["corp|Fixture Union of Wheelchair Users"], *CO1,
                       "--ref-id", RM5, "--url", "https://example.org/m5")
    RM6 = next_ref()     # RM5's id again (refused, so unminted); RM5's other-host line is not read for it either
    artefact(SM, "<p>Fixture Union of Ramp Users</p>", "https://example.org/m6-appendix", ref_id=RM6)
    artefact(SM, "<h1>Co-1 fixture read against its own host</h1><p>Published by a council.</p>", "https://example.org/m6")
    _r6, r30b = admit_r(SM, "Co-1 fixture read against its own host", ["corp|Fixture Union of Ramp Users"], *CO1,
                        "--ref-id", RM6, "--url", "https://example.org/m6")
    record("P30", "a line tagged with a source's ref_id but fetched from another host is not that source's bytes, so "
           "it credits no co-producer; a tagged line from the source's own host does (finding 9)",
           r30.returncode != 0 and "Co-1 needs a credited co-producer" in r30.stderr
           and not q("SELECT 1 FROM evidence_sources WHERE pub_title = 'Co-1 fixture read against another host'")
           and r30b.returncode == 0, (r30.stderr[:300], r30b.stderr[-300:]))
finally:
    shutil.rmtree(TMP, ignore_errors=True)

print("\n" + "=" * 70)
print(f"EXAMINED: {len(results)} assertion(s)")
print(f"RESULTS: {sum(results)}/{len(results)} tests passed")
if sum(results) < len(results):
    print(f"FAILED: {len(results) - sum(results)}")
print("=" * 70)
sys.exit(0 if results and all(results) else 1)
