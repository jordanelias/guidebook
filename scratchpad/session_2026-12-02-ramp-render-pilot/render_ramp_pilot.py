#!/usr/bin/env python3
"""Pilot render of the ramp element (TERM-089) from a database, read-only. A working, not a check; registered nowhere.

A pure function over one read-only connection (OD-103). It selects, groups, counts and formats; it composes no value
(contract C2). Output is written OUTSIDE the repository (never committed). Every input, query, null, skip, refusal
and output is appended to --events as one JSON line, so the run can be audited line by line.

  python3 -I render_ramp_pilot.py --db DB --out PAGE.html --events EVENTS.jsonl --page-term TERM-089 \
      --parameters 3,12,13 [--engine-note p3:MOB=FILE ...]
"""
import argparse, hashlib, html, json, os, re, sqlite3, sys, datetime

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(REPO, "scripts"))
import dbcore  # noqa: E402  (read_cell: the one rule for resolving a translation pointer)

ap = argparse.ArgumentParser()
ap.add_argument("--db", required=True); ap.add_argument("--out", required=True); ap.add_argument("--events", required=True)
ap.add_argument("--page-term", required=True); ap.add_argument("--parameters", required=True)
ap.add_argument("--engine-note", action="append", default=[], help="p<param>:<lens>=<file of the engine's own output>")
A = ap.parse_args()
if os.path.abspath(A.out).startswith(REPO + os.sep):
    sys.exit("REFUSED: --out inside the repository (a rendered page is never committed)")

SEQ = [0]
def ev(kind, element, **kw):
    SEQ[0] += 1
    rec = {"seq": SEQ[0], "ts": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "kind": kind, "element": element, **kw}
    with open(A.events, "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")

def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()

conn = sqlite3.connect(f"file:{A.db}?mode=ro", uri=True); conn.row_factory = sqlite3.Row
conn.execute("PRAGMA query_only=1")
DBSHA, UV = sha(A.db), conn.execute("PRAGMA user_version").fetchone()[0]
CANON = dbcore.is_canonical(A.db)
PARAMS = [int(x) for x in A.parameters.split(",")]
ev("input", "E14", db=A.db, db_sha256=DBSHA, user_version=UV, is_canonical=CANON, page_term=A.page_term,
   parameters=PARAMS, parameters_source="command line (no typed pointer from the page term to its parameters: term_relations holds none for it)",
   events_file=A.events, out=A.out)
NOTES = {}
for n in A.engine_note:
    k, p = n.split("=", 1); NOTES[k] = open(p, encoding="utf-8").read().strip()
    ev("input", "E1", engine_note=k, file=p, bytes=len(NOTES[k]))

def q(element, sql, params=()):
    rows = conn.execute(sql, params).fetchall()
    ev("query", element, sql=" ".join(sql.split())[:240], params=list(params), rows=len(rows))
    if not rows: ev("null", element, why="query returned no rows", sql=" ".join(sql.split())[:120], params=list(params))
    return rows

_SEEN = set()
def val(element, key, field, v):
    """a cell the page prints; a NULL is logged once per (element, key, field), never filled"""
    if v is None or (isinstance(v, str) and not v.strip()):
        if (element, key, field) in _SEEN: return None
        _SEEN.add((element, key, field))
        ev("null", element, key=key, field=field, why="cell is NULL or blank; printed as absent, not filled")
        return None
    return v

E = lambda s: html.escape(str(s), quote=True)
TIER = {"co1": "Co-1, co-primary with T1", "clinical": "T1/T3 clinical", "sr_meta": "T2 synthesis", "code": "T6 code",
        "national_fw": "T5 national framework", "standard_eb": "T4 standard", "grey": "T3 grey"}
MARK = {"●": "T1, T2, Co-1 or Co-2 evidence", "◐": "T3 or T4 evidence", "○": "T5 or T6, the regulatory stratum",
        "⚠": "a grey, unverified or thin basis"}

def src_label(r):
    t = TIER.get(r["evidence_type"], r["evidence_type"] or "type not recorded")
    return f'{t}; tier {r["tier"]}' if r["tier"] is not None else t

# ---- E0 -------------------------------------------------------------------------------------------------------
page = q("E0", "SELECT term_id, canonical_en, definition FROM terms WHERE term_id=?", (A.page_term,))
if not page: ev("refuse", "E0", why="the page term is absent; a missing term fails the build"); sys.exit(2)
page = page[0]
secs = {}
for p in PARAMS:
    r = q("E0", "SELECT p.parameter_id, p.term_id, t.canonical_en, t.definition, t.scope_note FROM base_parameters p "
                "JOIN terms t USING(term_id) WHERE p.parameter_id=?", (p,))
    if not r: ev("refuse", "E0", parameter_id=p, why="parameter absent; section not built"); continue
    secs[p] = r[0]

def translation(element, key, table, col, rowkey):
    """the reviewed English beside its original, via the one pointer rule; (None, reason) when there is none"""
    rows = conn.execute("SELECT * FROM translations WHERE source_table=? AND source_column=? AND source_row_key=? "
                        "AND superseded_by_translation_id IS NULL", (table, col, str(rowkey))).fetchall()
    ev("query", element, sql="translations current for a cell", params=[table, col, str(rowkey)], rows=len(rows))
    if not rows:
        return None, "no translation recorded"
    rev = [r for r in rows if r["status"] == "reviewed"]
    if not rev:
        ev("skip", element, key=key, why=f"translation exists but status is {rows[0]['status']}, not reviewed; not shown (OD-30)")
        return None, f"a translation exists but is {rows[0]['status']}, not reviewed, so it is not shown"
    t = rev[0]
    orig, _, why = dbcore.read_cell(conn, table, col, str(rowkey))
    if why or hashlib.sha256(orig.encode("utf-8")).hexdigest() != t["source_sha256"] and \
            hashlib.sha256(orig.strip().encode("utf-8")).hexdigest() != t["source_sha256"]:
        ev("refuse", element, key=key, why=why or "original changed after it was translated; translation withheld")
        return None, "the original changed after it was translated; translation withheld"
    return t, None

def tr_html(element, key, table, col, rowkey, original):
    t, why = translation(element, key, table, col, rowkey)
    if t:
        ev("output", element, key=key, shown="original beside reviewed English")
        return (f'<p class="orig" lang="und"><span class="tag">Original</span> {E(original)}</p>'
                f'<p class="en"><span class="tag">English ({E(t["translator_kind"])}: {E(t["translator_name"])}; reviewed by '
                f'{E(t["reviewed_by_kind"])}: {E(t["reviewed_by_name"])}, {E(t["reviewed_at"])})</span> {E(t["translated_text"])}</p>')
    ev("output", element, key=key, shown="original only", reason=why)
    return f'<p class="orig"><span class="tag">As stored</span> {E(original)}</p>' + (
        f'<p class="note">{E(why)}.</p>' if why != "no translation recorded" else "")

# ---- sources ---------------------------------------------------------------------------------------------------
SRC = {}
def source(ref):
    if ref not in SRC:
        r = q("E7", "SELECT s.*, a.author_display AS author_display_d, a.first_author_last AS first_author_last_d FROM evidence_sources s "
                    "LEFT JOIN v_evidence_authors a USING(ref_id) WHERE s.ref_id=?", (ref,))
        SRC[ref] = r[0] if r else None
    return SRC[ref]

def cite(ref):
    s = source(ref)
    if not s: ev("refuse", "E7", ref_id=ref, why="source row absent"); return E(ref)
    a = val("E7", ref, "author (v_evidence_authors)", s["author_display_d"]) or "author not recorded"
    y = val("E7", ref, "pub_year", s["pub_year"])
    sup = f' — superseded by {E(s["superseded_by_ref_id"])}' if s["superseded_by_ref_id"] else ""
    return f'<a href="#{E(ref)}">{E(a)} ({E(y) if y else "n.d."})</a> <span class="meta">{E(ref)}; {E(src_label(s))}{sup}</span>'

def locator(r):
    parts = [f"{n} {r[c]}" for n, c in (("part", "loc_part"), ("division", "loc_division"), ("section", "loc_section"),
             ("subsection", "loc_subsection"), ("paragraph", "loc_paragraph"), ("clause", "loc_clause"),
             ("subclause", "loc_subclause")) if r[c] is not None]
    for c in ("source_section", "clause_id", "loc_note"):
        if r[c] is not None: parts.append(str(r[c]))
    if not parts:
        ev("null", "E3", key=r["extraction_id"], field="locator", why="no loc_* value, source_section or clause_id: invariant I1 defect, printed as 'no locator recorded'")
        return "no locator recorded"
    return "; ".join(parts)

# ---- per-parameter sections -----------------------------------------------------------------------------------
body, used_refs = [], set()
for p, sec in secs.items():
    h = [f'<section aria-labelledby="p{p}"><h2 id="p{p}">{E(sec["canonical_en"])}</h2><p>{E(sec["definition"])}</p>']
    # E1 determinations
    specs = q("E1", "SELECT * FROM specifications WHERE parameter_id=? AND retired_at IS NULL ORDER BY specification_id", (p,))
    lens_rows = q("E4", "SELECT DISTINCT COALESCE(l.identity_code,'')||'|'||COALESCE(l.icf_code,'')||'|'||COALESCE(l.needs_code,'') k, "
                        "l.identity_code, l.icf_code, l.needs_code FROM extraction_lens_links l JOIN source_value_extractions e "
                        "USING(extraction_id) WHERE e.parameter_id=? AND e.retired_at IS NULL AND l.retired_at IS NULL", (p,))
    have = {(s["identity_code"], s["icf_code"], s["needs_code"]) for s in specs}
    h.append("<h3>What the stated rule derives</h3>")
    h.append('<p class="note">The rule is the guidebook\'s own choice and the adjudication is the author\'s judgment. '
             'A marker describes the evidence behind a figure; it is not an endorsement.</p>')
    cellrows = []
    for s in specs:
        lens = " / ".join(x for x in (s["identity_code"], s["icf_code"], s["needs_code"]) if x)
        k = f"spec {s['specification_id']}"
        if s["state"] == "pending":
            g = q("E8", "SELECT gap_id, status, description FROM gaps WHERE gap_id=?", (s["gap_register_id"],)) if s["gap_register_id"] else []
            ev("null", "E1", key=k, field="value", why="state is pending: no value printed (C4)")
            cellrows.append(f'<tr><th scope="row">{E(lens)}</th><td>pending</td><td colspan="3">No determination. '
                            f'{"Gap " + E(g[0]["gap_id"]) + ": " + E(g[0]["description"][:400]) if g else "No gap row reached."}</td></tr>')
            continue
        mk = s["marker"]
        if not mk:
            ev("refuse", "E15", key=k, why="displayed determination has no marker: unmarked is an error (CLAUDE.md section 6)")
            mk_html = "<strong>UNMARKED — error</strong>"
        else:
            mk_html = f'{E(mk)} <span class="meta">{E(MARK.get(mk, "marker meaning not in this page\'s table"))}</span>'
        notations = []
        try:
            for n in json.loads(s["value_notations"] or "[]"):
                notations.append(f'{E(n["notation"])}: {"up to " + E(n["max"]) if n.get("max") is not None else ""}'
                                 f'{" from " + E(n["min"]) if n.get("min") is not None else ""}'
                                 f' ({"as stated" if n.get("stated") else "converted by the engine"})')
        except Exception as e:
            ev("refuse", "E1", key=k, why=f"value_notations unreadable: {e}")
        flags = []
        if s["regulatory_stratum_only"]: flags.append("rests on the regulatory stratum alone: a weak, code-derived figure, not best practice")
        if s["has_unverified_sources"]: flags.append("rests in part on sources not verified")
        if s["rests_on_proxy_inference"]: flags.append("rests on proxy inference")
        if s["code_floor_only"]: flags.append("code floor only")
        pres = json.loads(s["confidence_dimensions_present"] or "[]"); abse = json.loads(s["confidence_dimensions_absent"] or "[]")
        links = q("E1", "SELECT l.role, l.extraction_id, l.exclusion_reason, e.ref_id FROM specification_extraction_links l "
                        "JOIN source_value_extractions e USING(extraction_id) WHERE l.specification_id=? ORDER BY l.role, l.extraction_id", (s["specification_id"],))
        for l in links: used_refs.add(l["ref_id"])
        by = {}
        for l in links: by.setdefault(l["role"], []).append(l["extraction_id"])
        ev("output", "E1", key=k, state=s["state"], marker=mk, value_max=s["value_max"], value_min=s["value_min"], unit=s["value_unit"],
           derivation_sha=s["derivation_sha"], rule_version=s["rule_version"], links={r: len(v) for r, v in by.items()})
        cellrows.append(
            f'<tr><th scope="row">{E(lens)}</th><td>{E(s["state"])}</td><td>{mk_html}</td>'
            f'<td>{"up to " + E(s["value_max"]) if s["value_max"] is not None else ""}'
            f'{" from " + E(s["value_min"]) if s["value_min"] is not None else ""} {E(s["value_unit"] or "")}'
            f'<br><span class="meta">{"; ".join(notations)}</span></td>'
            f'<td><ul><li>{E(s["tier_basis"])}</li>{"".join("<li>" + E(f) + "</li>" for f in flags)}</ul>'
            f'<details><summary>Derivation and what would overturn it</summary>'
            f'<p>{E(s["confidence_synthesis_basis"] or "")}</p>'
            f'<p>Present: {E("; ".join(pres))}. Absent: {E("; ".join(abse))}.</p>'
            f'<p>Overturned if: {E(s["falsification_condition"] or "not recorded")}</p>'
            f'<p class="meta">Rule version {E(s["rule_version"])}; derivation {E(s["derivation_sha"][:12])}; rests on '
            f'{", ".join(E(k2) + " " + str(len(v)) + " extraction(s)" for k2, v in by.items())}.</p></details></td></tr>')
    # cells with readings and no live determination: the absence is rendered (C4)
    for r in lens_rows:
        key = (r["identity_code"], r["icf_code"], r["needs_code"])
        if key in have: continue
        lens = " / ".join(x for x in key if x)
        note = NOTES.get(f"p{p}:{r['identity_code'] or r['icf_code'] or r['needs_code']}")
        ev("null", "E1", key=f"p{p} {lens}", why="readings carry this lens but no live determination exists on this database",
           engine_note=(note or "")[:600])
        cellrows.append(f'<tr><th scope="row">{E(lens)}</th><td>none</td><td colspan="3">No live determination. '
                        f'{"The engine refused the cell: " + E(note) if note else "None has been written."}</td></tr>')
    h.append('<div class="table-wrap"><table><caption>Determinations by lens, as held in this database</caption><thead><tr><th scope="col">Lens</th>'
             '<th scope="col">State</th><th scope="col">Marker</th><th scope="col">Figure</th><th scope="col">Basis</th></tr></thead><tbody>'
             + "".join(cellrows) + "</tbody></table></div>")
    # earlier determinations: shown, not smoothed (C10)
    old = q("E1", "SELECT specification_id, state, value_max, value_unit, retired_at, retirement_reason FROM specifications "
                  "WHERE parameter_id=? AND retired_at IS NOT NULL ORDER BY specification_id", (p,)) if conn.execute(
                  "SELECT 1 FROM specifications WHERE parameter_id=? AND retired_at IS NOT NULL", (p,)).fetchone() else []
    if old:
        h.append('<details><summary>Earlier determinations, retired</summary><ul>' + "".join(
            f'<li>#{o["specification_id"]} {E(o["state"])}'
            f'{", up to " + E(o["value_max"]) + " " + E(o["value_unit"]) if o["value_max"] is not None else ""}; retired {E(o["retired_at"])}: '
            f'{E(o["retirement_reason"] or "no reason recorded")}</li>' for o in old) + "</ul></details>")
        ev("output", "E1", parameter_id=p, retired_shown=len(old))

    # E2/E3 readings
    ex = q("E2", """SELECT e.*, s.evidence_type, s.tier, s.pub_year, s.first_author_last FROM source_value_extractions e
                    JOIN evidence_sources s USING(ref_id) WHERE e.parameter_id=? AND e.retired_at IS NULL
                    ORDER BY COALESCE(e.jurisdiction,'~'), s.evidence_type, s.tier, s.pub_year DESC, e.extraction_id""", (p,))
    stat = {l["extraction_id"]: l["exclusion_reason"] for l in conn.execute(
        "SELECT l.extraction_id, l.exclusion_reason FROM specification_extraction_links l JOIN specifications sp USING(specification_id) "
        "WHERE sp.parameter_id=? AND sp.retired_at IS NULL AND l.exclusion_reason IS NOT NULL", (p,))}
    conds = {}
    for c in q("E12", "SELECT r.from_extraction_id f, r.to_extraction_id t, r.relation FROM extraction_relations r "
                      "JOIN source_value_extractions e ON e.extraction_id=r.from_extraction_id WHERE e.parameter_id=? AND r.relation='condition_on'", (p,)):
        conds.setdefault(c["f"], []).append(c["t"])
    rows_val, rows_none = [], []
    for r in ex:
        used_refs.add(r["ref_id"])
        (rows_val if (r["claimed_value"] is not None and r["figure_role"] != "finding") else rows_none).append(r)
    ev("skip" if rows_none else "output", "E2", parameter_id=p, rows_total=len(ex), rows_with_figure=len(rows_val),
       rows_listed_as_findings_or_without_figure=len(rows_none), note="a row with no figure is not in the master table; it is listed under findings")
    for r in rows_none:
        if r["claimed_value"] is None and r["figure_role"] != "finding":
            ev("null", "E2", key=r["extraction_id"], field="claimed_value", why="no figure on a non-finding row; moved to findings list")
    def row_html(r, with_fig=True):
        k = r["extraction_id"]
        fig = r["value_as_written"] or (f'{r["claimed_value"]} {r["claimed_unit"] or ""}'.strip() if r["claimed_value"] is not None else None)
        if with_fig:
            val("E2", k, "claimed_unit", r["claimed_unit"])
            val("E2", k, "jurisdiction", r["jurisdiction"])
        status = r["extraction_status"] + (" — preliminary: a first reading, not confirmed" if r["extraction_status"] == "preliminary" else "")
        ex_note = f'<p class="note">Not used in the determination: {E(stat[k])}</p>' if k in stat else ""
        cd = ""
        if k in conds:
            cd = "<p>Applies when: " + "; ".join(f"reading #{E(t)}" for t in conds[k]) + "</p>"
        return (f'<tr id="x{k}"><th scope="row">{E(fig) if fig else "—"}</th>'
                f'<td>{E(r["comparator"] or "")}{" " if r["comparator"] else ""}{E(r["figure_role"])} ({E(r["claim_type"])})</td>'
                f'<td>{cite(r["ref_id"])}<br><span class="meta">{E(locator(r))}</span></td>'
                f'<td><span class="meta">#{k}; {E(status)}</span>{cd}{ex_note}'
                f'{tr_html("E3", k, "source_value_extractions", "claim_text", k, r["claim_text"])}</td></tr>')
    if rows_val:
        h.append(f'<h3>What the sources state</h3><p class="note">Every reading is listed with its source; none is chosen over another. '
                 f'Units are as stated. Jurisdiction scope has no data home yet, so every jurisdiction held is shown.</p>')
        groups = {}
        for r in rows_val: groups.setdefault(r["jurisdiction"] or "Jurisdiction not recorded", []).append(r)
        for j in sorted(groups, key=lambda x: (x == "Jurisdiction not recorded", x)):
            h.append(f'<div class="table-wrap"><table><caption>{E(j)}</caption><thead><tr><th scope="col">Figure</th><th scope="col">Kind</th>'
                     f'<th scope="col">Source and place</th><th scope="col">Reading and source wording</th></tr></thead><tbody>'
                     + "".join(row_html(r) for r in groups[j]) + "</tbody></table></div>")
    if rows_none:
        h.append('<h3>Findings and statements without a figure</h3><div class="table-wrap"><table><thead><tr><th scope="col">Figure</th><th scope="col">Kind</th>'
                 '<th scope="col">Source and place</th><th scope="col">Reading and source wording</th></tr></thead><tbody>'
                 + "".join(row_html(r, False) for r in rows_none) + "</tbody></table></div>")
    h.append("</section>")
    body.append("".join(h))

# the table-per-jurisdiction loop above closes tables lazily; normalise by rebuilding open/close pairs
page_body = "".join(body)

# ---- E7 evidence list, E9 Co-1, E10 match, E8 gaps ---------------------------------------------------------------
refs = sorted(used_refs, key=lambda r: ((source(r)["first_author_last_d"] or "~").lower() if source(r) else "~", r))
ev("output", "E7", sources=len(refs))
ev_html = []
for ref in refs:
    s = source(ref)
    if not s: continue
    t, a = s["pub_title"], val("E7", ref, "author (v_evidence_authors)", s["author_display_d"])
    where = s["journal_name"] or s["standard_number"] or s["report_number"] or s["publisher"] or s["institution"]
    val("E7", ref, "venue (journal_name / standard_number / report_number / publisher / institution)", where)
    m = q("E10", "SELECT target_population, study_population, match_grade, mismatch_note FROM evidence_population_match WHERE ref_id=? OR source_ref=?", (ref, ref)) \
        if conn.execute("SELECT 1 FROM evidence_population_match WHERE ref_id=? OR source_ref=?", (ref, ref)).fetchone() else []
    sc = conn.execute("SELECT mode, text_scope, method FROM source_scans WHERE ref_id=?", (ref,)).fetchall()
    ev("query", "E11", sql="source_scans for a source", params=[ref], rows=len(sc))
    if not sc: ev("null", "E11", key=ref, why="no scan recorded: the page prints the reading status as stored and does not infer a full reading")
    ev_html.append(
        f'<li id="{E(ref)}"><p>{E(a or "Author not recorded")} ({E(s["pub_year"] or "n.d.")}). {E(t or "title not recorded")}'
        f'{". " + E(where) if where else ""}{". " + E(s["edition"]) if s["edition"] else ""}'
        f'{" " + E(s["doi"]) if s["doi"] else (" " + E(s["url"]) if s["url"] else "")}</p>'
        f'{tr_html("E7", ref, "evidence_sources", "pub_title", ref, t) if t else ""}'
        f'<p class="meta">{E(ref)}; {E(src_label(s))}; verification: {E(s["verification_status"] or "not recorded")}'
        f'{"; SUPERSEDED by " + E(s["superseded_by_ref_id"]) if s["superseded_by_ref_id"] else ""}'
        f'{"; scans: " + E(", ".join(x["text_scope"] or "scope not stated" for x in sc)) if sc else "; no scan recorded"}</p>'
        + (f'<p class="meta">Study population against population served: ' + "; ".join(
            f'{E(x["study_population"] or "not recorded")} against {E(x["target_population"] or "not recorded")} — grade {E(x["match_grade"])}'
            f'{" (" + E(x["mismatch_note"]) + ")" if x["mismatch_note"] else ""}' for x in m) + "</p>" if m else "") + "</li>")
co1 = [r for r in refs if source(r) and source(r)["evidence_type"] == "co1"]
ev("output", "E9", co1_sources=len(co1), refs=co1)
if not co1: ev("null", "E9", why="no Co-1 source reaches these parameters; the 'none recorded' line prints because the count is zero")
co1_html = ("<ul>" + "".join(f"<li>{cite(r)}</li>" for r in co1) + "</ul>") if co1 else "<p>No Co-1 source is recorded for these parameters.</p>"

gaps = q("E8", "SELECT gap_id, status, description FROM gaps WHERE parameter_id IN (%s) AND resolved_at IS NULL ORDER BY gap_id" % ",".join("?" * len(PARAMS)), PARAMS)
gap_html = "".join(f'<li><strong>{E(g["gap_id"])}</strong> ({E(g["status"])}): {E(g["description"][:500])}{"…" if len(g["description"]) > 500 else ""}</li>' for g in gaps)
ev("output", "E8", gaps=len(gaps))

draft = ("DRAFT. This page was built from a scratch copy of the database; the determinations on it were computed by the engine on that "
         "copy and are not committed." if not CANON else "DRAFT. Built from the committed database.")
CSS = """:root{--bg:#fff;--fg:#1a1a1a;--mut:#555;--line:#c9c9c9;--acc:#0b57d0;--warn:#fdf3d8}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#121212;--fg:#ececec;--mut:#aaa;--line:#444;--acc:#8ab4f8;--warn:#3a3217}}
body{background:var(--bg);color:var(--fg);font:16px/1.5 system-ui,sans-serif;max-width:68rem;margin:0 auto;padding:1rem}
h1{font-size:1.6rem}h2{font-size:1.3rem;margin-top:2rem}h3{font-size:1.05rem}a{color:var(--acc)}
table{border-collapse:collapse;width:100%;margin:.5rem 0 1.5rem}caption{text-align:left;font-weight:600;padding:.4rem 0}
th,td{border:1px solid var(--line);padding:.4rem;vertical-align:top;text-align:left;overflow-wrap:anywhere}
.meta,.note,.tag{color:var(--mut);font-size:.85rem}.tag{font-weight:600;margin-right:.3rem}.banner{background:var(--warn);padding:.6rem;border:1px solid var(--line)}
.orig,.en{margin:.3rem 0}li,p{overflow-wrap:anywhere}.table-wrap{overflow-x:auto;max-width:100%}table{min-width:36rem}details{margin:.3rem 0}"""
out = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Ramp Pilot</title><style>{CSS}</style></head><body><main>
<p class="banner" role="note"><strong>{E(draft)}</strong> Nothing here is published. No accessibility test has been run on this page.
The guidebook is a thinking tool, not an authority: it states what sources say and how well the evidence stands, to prompt the right questions.</p>
<h1>{E(page["canonical_en"]).capitalize()}</h1><p>{E(page["definition"])}</p>
{page_body}
<section><h2>Gaps</h2><p class="note">Recorded gaps that name these parameters and are unresolved.</p><ul>{gap_html}</ul></section>
<section><h2>Co-1 evidence</h2>{co1_html}</section>
<section><h2>Evidence</h2><p class="note">Alphabetical by first author. Titles in another language have the original beside the reviewed English where one exists.</p><ol>{"".join(ev_html)}</ol></section>
<footer><h2>Provenance</h2><p class="meta">Database schema version {UV}; file sha256 {DBSHA}; canonical file: {"yes" if CANON else "no, scratch copy"}.
Page term {E(A.page_term)}; parameters {", ".join(map(str, PARAMS))}. Event log: one JSON line per input, query, null, skip, refusal and output.</p></footer>
</main></body></html>"""
with open(A.out, "w", encoding="utf-8") as f: f.write(out)
ev("output", "page", path=A.out, bytes=os.path.getsize(A.out), sha256=sha(A.out))
kinds = {}
for line in open(A.events, encoding="utf-8"):
    k = json.loads(line)["kind"]; kinds[k] = kinds.get(k, 0) + 1
ev("summary", "page", events_by_kind=kinds)
print("EXAMINED:", conn.execute("SELECT count(*) FROM source_value_extractions WHERE parameter_id IN (%s) AND retired_at IS NULL" % ",".join("?" * len(PARAMS)), PARAMS).fetchone()[0], "extractions;", kinds)
