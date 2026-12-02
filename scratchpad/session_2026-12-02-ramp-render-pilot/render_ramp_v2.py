#!/usr/bin/env python3
"""Ramp render v2: organized on the 2026-10-29/30 precedent (spec-page-design-requirements R1 to R16, tenets 1 to 10;
RENDER-CONTRACT-parameters-3-and-12). A pure function over one read-only connection; composes no value (C2);
writes outside the repository; every input, query, null, skip, refusal and output is one line of --events.

  python3 -I render_ramp_v2.py --db SCRATCH.db --baseline data/guidebook.db --out PAGE.html --events EVENTS.jsonl \
      --page-term TERM-089 --parameters 3,12,13 --session STEM [--engine-note p3:MOB=FILE ...]
"""
import argparse, datetime, hashlib, html, json, os, re, sqlite3, sys

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(REPO, "scripts"))
import dbcore  # noqa: E402

ap = argparse.ArgumentParser()
for a in ("db", "baseline", "out", "events", "page-term", "parameters", "session"): ap.add_argument("--" + a, required=True)
ap.add_argument("--engine-note", action="append", default=[])
A = ap.parse_args()
if os.path.abspath(A.out).startswith(REPO + os.sep): sys.exit("REFUSED: --out inside the repository")

SEQ = [0]
def ev(kind, element, **kw):
    SEQ[0] += 1
    with open(A.events, "a", encoding="utf-8") as f:
        f.write(json.dumps({"seq": SEQ[0], "ts": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                            "kind": kind, "element": element, **kw}, ensure_ascii=False) + "\n")
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()
def ro(p):
    c = sqlite3.connect(f"file:{p}?mode=ro", uri=True); c.row_factory = sqlite3.Row; c.execute("PRAGMA query_only=1"); return c
conn, base = ro(A.db), ro(A.baseline)
DBSHA, UV, CANON = sha(A.db), conn.execute("PRAGMA user_version").fetchone()[0], dbcore.is_canonical(A.db)
PARAMS = [int(x) for x in A.parameters.split(",")]
ev("input", "E14", db=A.db, db_sha256=DBSHA, user_version=UV, is_canonical=CANON, baseline=A.baseline, baseline_sha256=sha(A.baseline),
   page_term=A.page_term, parameters=PARAMS, session=A.session, events_file=A.events, out=A.out,
   parameters_source="command line: term_relations holds no pointer from the page term to its parameters")
NOTES = {}
for n in A.engine_note:
    k, p = n.split("=", 1); NOTES[k] = open(p, encoding="utf-8").read().strip(); ev("input", "E1", engine_note=k, file=p, bytes=len(NOTES[k]))

def q(element, sql, params=(), db=None, nullable=True):
    rows = (db or conn).execute(sql, params).fetchall()
    ev("query", element, sql=" ".join(sql.split())[:240], params=list(params), rows=len(rows))
    if not rows and nullable: ev("null", element, why="query returned no rows", sql=" ".join(sql.split())[:120], params=list(params))
    return rows
_SEEN = set()
def val(element, key, field, v):
    if v is None or (isinstance(v, str) and not v.strip()):
        if (element, key, field) not in _SEEN:
            _SEEN.add((element, key, field)); ev("null", element, key=key, field=field, why="cell is NULL or blank; printed as absent, not filled")
        return None
    return v
E = lambda s: html.escape("" if s is None else str(s), quote=True)
TIER = {"co1": "Co-1, co-primary with T1", "clinical": "clinical research", "sr_meta": "T2 synthesis", "code": "T6 code",
        "national_fw": "T5 national framework", "standard_eb": "T4 standard", "grey": "T3 grey"}
MARK = {"●": "T1, T2, Co-1 or Co-2 evidence", "◐": "T3 or T4 evidence", "○": "T5 or T6, the regulatory stratum", "⚠": "a grey, unverified or thin basis"}
def label(s): return (TIER.get(s["evidence_type"], s["evidence_type"] or "type not recorded") + (f"; tier {s['tier']}" if s["tier"] is not None else ""))

# ---- translations: original beside reviewed English (OD-30) ---------------------------------------------------
def translation(el, key, table, col, rowkey):
    rows = conn.execute("SELECT * FROM translations WHERE source_table=? AND source_column=? AND source_row_key=? AND superseded_by_translation_id IS NULL",
                        (table, col, str(rowkey))).fetchall()
    ev("query", el, sql="translations current for a cell", params=[table, col, str(rowkey)], rows=len(rows))
    if not rows: return None, "no translation recorded"
    rev = [r for r in rows if r["status"] == "reviewed"]
    if not rev:
        ev("skip", el, key=key, why=f"translation exists but status is {rows[0]['status']}, not reviewed; not shown (OD-30)")
        return None, f"a translation exists but is {rows[0]['status']}, not reviewed, so it is not shown"
    t = rev[0]; orig, _, why = dbcore.read_cell(conn, table, col, str(rowkey))
    if why or hashlib.sha256(orig.encode()).hexdigest() != t["source_sha256"] and hashlib.sha256(orig.strip().encode()).hexdigest() != t["source_sha256"]:
        ev("refuse", el, key=key, why=why or "original changed after it was translated; translation withheld"); return None, "the original changed after it was translated; translation withheld"
    return t, None
def tr_html(el, key, table, col, rowkey, original):
    t, why = translation(el, key, table, col, rowkey)
    if t:
        ev("output", el, key=key, shown="original beside reviewed English")
        return (f'<p class="orig"><span class="tag">Original</span> {E(original)}</p><p class="en"><span class="tag">English: {E(t["translator_kind"])} {E(t["translator_name"])}; '
                f'reviewed by {E(t["reviewed_by_kind"])} {E(t["reviewed_by_name"])}, {E(t["reviewed_at"])}</span> {E(t["translated_text"])}</p>')
    ev("output", el, key=key, shown="original only", reason=why)
    return f'<p class="orig"><span class="tag">As stored</span> {E(original)}</p>' + (f'<p class="note">{E(why)}.</p>' if why != "no translation recorded" else "")

# ---- sources ---------------------------------------------------------------------------------------------------
SRC = {}
def source(ref):
    if ref not in SRC:
        r = q("E7", "SELECT s.*, a.author_display AS ad, a.first_author_last AS fal FROM evidence_sources s LEFT JOIN v_evidence_authors a USING(ref_id) WHERE s.ref_id=?", (ref,))
        SRC[ref] = r[0] if r else None
    return SRC[ref]
def short(ref):
    s = source(ref)
    if not s: ev("refuse", "E7", ref_id=ref, why="source row absent"); return E(ref)
    a = val("E7", ref, "author (v_evidence_authors)", s["ad"]) or "author not recorded"
    first = a.split(";")[0] + (" et al." if ";" in a else "")
    return f'<a href="#{E(ref)}">{E(first)} ({E(s["pub_year"]) if s["pub_year"] else "n.d."})</a>'
def locator(r):
    parts = [f"{n} {r[c]}" for n, c in (("part", "loc_part"), ("division", "loc_division"), ("section", "loc_section"), ("subsection", "loc_subsection"),
             ("paragraph", "loc_paragraph"), ("clause", "loc_clause"), ("subclause", "loc_subclause")) if r[c] is not None]
    parts += [str(r[c]) for c in ("source_section", "clause_id", "loc_note") if r[c] is not None]
    if not parts: ev("null", "E3", key=r["extraction_id"], field="locator", why="no loc_*, source_section or clause_id: invariant I1 defect"); return "no locator recorded"
    return "; ".join(parts)
def fig(r):
    if r["value_as_written"]: return r["value_as_written"]
    return f'{r["claimed_value"]} {r["claimed_unit"] or ""}'.strip() if r["claimed_value"] is not None else None

# ---- load ------------------------------------------------------------------------------------------------------
page = q("E0", "SELECT term_id, canonical_en, definition FROM terms WHERE term_id=?", (A.page_term,), nullable=False)
if not page: ev("refuse", "E0", why="page term absent"); sys.exit(2)
page = page[0]
secs = {}
for p in PARAMS:
    r = q("E0", "SELECT p.parameter_id, t.canonical_en, t.definition FROM base_parameters p JOIN terms t USING(term_id) WHERE p.parameter_id=?", (p,))
    if r: secs[p] = r[0]
    else: ev("refuse", "E0", parameter_id=p, why="parameter absent; section not built")
IDN = {r["identity_code"]: r["display_name"] for r in q("E4", "SELECT identity_code, display_name FROM base_taxonomy_identity")}
ICF = {r["icf_code"]: r["title"] for r in q("E4", "SELECT icf_code, title FROM base_icf")}
def lens_name(s_or_r):
    out = []
    if s_or_r["identity_code"]: out.append(f'{s_or_r["identity_code"]} {IDN.get(s_or_r["identity_code"], "")}')
    if s_or_r["icf_code"]: out.append(f'{s_or_r["icf_code"]} {ICF.get(s_or_r["icf_code"], "")}')
    if s_or_r["needs_code"]: out.append(f'{s_or_r["needs_code"]} (access need)')
    return "; ".join(out) or "no lens"

EX, SPECS, LENSES, CONDS, EXCL = {}, {}, {}, {}, {}
for p in secs:
    EX[p] = q("E2", """SELECT e.*, s.evidence_type, s.tier, s.pub_year FROM source_value_extractions e JOIN evidence_sources s USING(ref_id)
                       WHERE e.parameter_id=? AND e.retired_at IS NULL ORDER BY COALESCE(e.jurisdiction,'~'), s.evidence_type, s.tier, s.pub_year DESC, e.extraction_id""", (p,))
    SPECS[p] = q("E1", "SELECT * FROM specifications WHERE parameter_id=? AND retired_at IS NULL ORDER BY specification_id", (p,))
    LENSES[p] = q("E4", "SELECT DISTINCT l.identity_code, l.icf_code, l.needs_code FROM extraction_lens_links l JOIN source_value_extractions e USING(extraction_id) "
                        "WHERE e.parameter_id=? AND e.retired_at IS NULL AND l.retired_at IS NULL", (p,))
    for c in q("E12", "SELECT r.from_extraction_id f, r.to_extraction_id t FROM extraction_relations r JOIN source_value_extractions e ON e.extraction_id=r.from_extraction_id "
                      "WHERE e.parameter_id=? AND r.relation='condition_on'", (p,), nullable=False): CONDS.setdefault(c["f"], []).append(c["t"])
    for l in q("E1", "SELECT l.extraction_id, l.exclusion_reason FROM specification_extraction_links l JOIN specifications sp USING(specification_id) "
                     "WHERE sp.parameter_id=? AND sp.retired_at IS NULL AND l.exclusion_reason IS NOT NULL", (p,), nullable=False): EXCL[l["extraction_id"]] = l["exclusion_reason"]
used = {r["ref_id"] for p in EX for r in EX[p]}

# ---- hero + section 1: specification --------------------------------------------------------------------------
def spec_figure(s):
    f = []
    if s["value_max"] is not None: f.append(f'up to {E(s["value_max"])}')
    if s["value_min"] is not None: f.append(f'from {E(s["value_min"])}')
    return " ".join(f) + f' {E(s["value_unit"] or "")}'
def spec_block(p, s):
    k = f"spec {s['specification_id']}"; mk = s["marker"]
    if not mk:
        ev("refuse", "E15", key=k, why="displayed determination has no marker: unmarked is an error (CLAUDE.md section 6)"); mk_html = "<strong>UNMARKED: error</strong>"
    else: mk_html = f'<span class="mk">{E(mk)}</span> {E(MARK.get(mk, ""))}'
    nots = []
    try:
        for n in json.loads(s["value_notations"] or "[]"):
            nots.append(f'{E(n["notation"])} {E(n["max"]) if n.get("max") is not None else ""}{" from " + E(n["min"]) if n.get("min") is not None else ""} ({"as stated" if n.get("stated") else "converted by the engine"})')
    except Exception as e: ev("refuse", "E1", key=k, why=f"value_notations unreadable: {e}")
    flags = [t for c, t in (("regulatory_stratum_only", "Rests on the regulatory stratum alone: a weak, code-derived figure, not best practice."),
                            ("has_unverified_sources", "Rests in part on sources not verified."), ("rests_on_proxy_inference", "Rests on proxy inference."),
                            ("code_floor_only", "Code floor only.")) if s[c]]
    pres, abse = json.loads(s["confidence_dimensions_present"] or "[]"), json.loads(s["confidence_dimensions_absent"] or "[]")
    links = q("E1", "SELECT role, count(*) n FROM specification_extraction_links WHERE specification_id=? GROUP BY role", (s["specification_id"],))
    ev("output", "E1", key=k, state=s["state"], marker=mk, value_max=s["value_max"], value_min=s["value_min"], unit=s["value_unit"], derivation_sha=s["derivation_sha"], rule_version=s["rule_version"])
    prov = "PROVISIONAL" in (s["derivation_rationale"] or "")
    return (f'<p class="big">{spec_figure(s)}</p><p>{mk_html}</p>' + "".join(f"<p>{E(x)}</p>" for x in flags) +
            (f'<p class="note">Also stated as: {"; ".join(nots)}.</p>' if nots else "") +
            f'<details><summary>Derivation, what is absent, what would overturn it</summary><p>{E(s["confidence_synthesis_basis"])}</p><p>Present: {E("; ".join(pres))}. Absent: {E("; ".join(abse))}.</p>'
            f'<p>Overturned if: {E(s["falsification_condition"])}</p>'
            + (f'<p>{E(s["derivation_rationale"])}</p>' if prov else "") +
            f'<p class="note">Rule {E(s["rule_version"])}; derivation {E(s["derivation_sha"][:12])}; rests on {", ".join(E(l["role"]) + " " + str(l["n"]) for l in links)} extraction(s).</p></details>')
hero, spec1 = [], []
for p, sec in secs.items():
    live = [s for s in SPECS[p] if s["state"] != "pending"]
    have = {(s["identity_code"], s["icf_code"], s["needs_code"]) for s in SPECS[p]}
    rows = []
    for s in SPECS[p]:
        if s["state"] == "pending":
            g = q("E8", "SELECT gap_id, description FROM gaps WHERE gap_id=?", (s["gap_register_id"],)) if s["gap_register_id"] else []
            ev("null", "E1", key=f"spec {s['specification_id']}", field="value", why="state is pending: no value printed (C4)")
            rows.append(f'<div class="row"><div class="who">{E(lens_name(s))}</div><div class="what"><p><strong>Pending.</strong> No figure.</p>'
                        f'{"<p class=note>" + E(g[0]["gap_id"]) + ": " + E(g[0]["description"][:380]) + ("…" if len(g[0]["description"]) > 380 else "") + "</p>" if g else ""}</div></div>')
        else:
            rows.append(f'<div class="row"><div class="who">{E(lens_name(s))}</div><div class="what">{spec_block(p, s)}</div></div>')
    for r in LENSES[p]:
        k = (r["identity_code"], r["icf_code"], r["needs_code"])
        if k in have: continue
        note = NOTES.get(f"p{p}:{k[0] or k[1] or k[2]}")
        ev("null", "E1", key=f"p{p} {k}", why="readings carry this lens, no live determination on this database", engine_note=(note or "")[:600])
        rows.append(f'<div class="row"><div class="who">{E(lens_name(r))}</div><div class="what"><p><strong>No determination.</strong> {"The engine refused the cell: " + E(note) if note else "None has been written."}</p></div></div>')
    old = q("E1", "SELECT specification_id, state, value_max, value_unit, retired_at, retirement_reason FROM specifications WHERE parameter_id=? AND retired_at IS NOT NULL ORDER BY specification_id", (p,), nullable=False)
    if old:
        ev("output", "E1", parameter_id=p, retired_shown=len(old))
        rows.append('<details><summary>Earlier determinations, retired and kept as history</summary>' + "".join(
            f'<p class="note">#{o["specification_id"]} {E(o["state"])}{", up to " + E(o["value_max"]) + " " + E(o["value_unit"]) if o["value_max"] is not None else ""}; retired {E(o["retired_at"])}: {E(o["retirement_reason"] or "no reason recorded")}</p>' for o in old) + "</details>")
    spec1.append(f'<h3 id="s{p}">{E(sec["canonical_en"]).capitalize()}</h3><p class="note">{E(sec["definition"])}</p>' + "".join(rows))
    top = next((s for s in live if s["identity_code"] == "MOB"), live[0] if live else None)
    hero.append(f'<div class="hero-i"><p class="note">{E(sec["canonical_en"])}</p>' + (
        f'<p class="big">{spec_figure(top)}</p><p><span class="mk">{E(top["marker"] or "unmarked")}</span> {E(MARK.get(top["marker"], ""))}, for {E(lens_name(top))}</p><p class="note">{"Rests on proxy inference. " if top["rests_on_proxy_inference"] else ""}{"Regulatory stratum alone. " if top["regulatory_stratum_only"] else ""}Provisional.</p>' if top else
        '<p class="big">None yet</p><p class="note">No determination is held. See section 1.</p>') + "</div>")

# ---- section 2: master table by jurisdiction, then details ---------------------------------------------------
master, jur_rows = {}, {}
for p in secs:
    for r in EX[p]:
        if r["figure_role"] in ("claim", "condition") and r["claimed_value"] is not None:
            j = r["jurisdiction"] or "Jurisdiction not recorded"
            jur_rows.setdefault(j, {}).setdefault(p, []).append(r)
        else:
            val("E2", r["extraction_id"], "figure on a claim/condition row", r["claimed_value"] if r["figure_role"] != "finding" else "n/a (finding)")
ev("output", "E2", jurisdictions=len(jur_rows), note="master table has one row per jurisdiction holding a figure; rows with no figure are not rows (R3, C4)")
def cellhtml(rs):
    if not rs: return '<span class="note">—</span>'
    return "<br>".join(f'<a href="#x{r["extraction_id"]}"><strong>{E(r["comparator"] + " " if r["comparator"] else "")}{E(fig(r))}</strong></a>'
                       f'<span class="note"> {E(r["figure_role"])}{"; preliminary" if r["extraction_status"] == "preliminary" else ""}{"; not used in the determination" if r["extraction_id"] in EXCL else ""}</span>' for r in rs)
mrows = []
for j in sorted(jur_rows, key=lambda x: (x == "Jurisdiction not recorded", x)):
    refs = sorted({r["ref_id"] for p in jur_rows[j] for r in jur_rows[j][p]})
    under = "; ".join(f'{short(ref)} <i>{E(source(ref)["standard_number"] or source(ref)["pub_title"] or "")}{" " + E(source(ref)["edition"]) if source(ref)["edition"] else ""}</i> ({E(source(ref)["verification_status"])})' for ref in refs if source(ref))
    mrows.append(f'<tr><th scope="row" data-label="Jurisdiction">{E(j)}</th>' + "".join(f'<td data-label="{E(secs[p]["canonical_en"])}"{"" if jur_rows[j].get(p) else " class=empty"}>{cellhtml(jur_rows[j].get(p))}</td>' for p in secs) +
                 f'</tr><tr class="under"><td colspan="{1 + len(secs)}">{under}</td></tr>')
master_html = (f'<table class="m"><caption>One row per jurisdiction holding a figure. Each figure is as stated in its source, in the source\'s unit; the row beneath names the standard, its edition and its verification. '
               f'A figure leads to its reading below. Jurisdiction scope has no data home yet, so every jurisdiction held is shown.</caption><thead><tr><th scope="col">Jurisdiction</th>'
               + "".join(f'<th scope="col">{E(secs[p]["canonical_en"]).capitalize()}</th>' for p in secs) + "</tr></thead><tbody>" + "".join(mrows) + "</tbody></table>")
def reading(r):
    k = r["extraction_id"]
    st = r["extraction_status"] + (": a first reading, not confirmed" if r["extraction_status"] == "preliminary" else "")
    cd = ("<p>Applies when: " + "; ".join(f'<a href="#x{t}">reading #{t}</a>' for t in CONDS[k]) + "</p>") if k in CONDS else ""
    ex = f'<p class="note">Not used in the determination: {E(EXCL[k])}</p>' if k in EXCL else ""
    return (f'<article class="rd" id="x{k}"><p><strong>{E(r["comparator"] + " " if r["comparator"] else "")}{E(fig(r)) if fig(r) else "no figure"}</strong> '
            f'<span class="note">{E(r["figure_role"])} ({E(r["claim_type"])}); {E(secs[r["parameter_id"]]["canonical_en"])}; {E(r["jurisdiction"] or "jurisdiction not recorded")}</span></p>'
            f'<p class="note">{short(r["ref_id"])}, {E(label(source(r["ref_id"])))}; {E(locator(r))}; reading #{k}, {E(st)}</p>{cd}{ex}'
            f'{tr_html("E3", k, "source_value_extractions", "claim_text", k, r["claim_text"])}</article>')
details = "".join(f'<details><summary>{E(secs[p]["canonical_en"]).capitalize()}: {sum(1 for r in EX[p] if r["figure_role"] in ("claim","condition") and r["claimed_value"] is not None)} readings with a figure</summary>'
                  + "".join(reading(r) for r in EX[p] if r["figure_role"] in ("claim", "condition") and r["claimed_value"] is not None) + "</details>" for p in secs)

# ---- section 3: why it matters (findings) --------------------------------------------------------------------
why = []
for p in secs:
    fs = [r for r in EX[p] if r["figure_role"] == "finding"]
    ev("output", "E6", parameter_id=p, findings=len(fs))
    why.append(f'<h3>{E(secs[p]["canonical_en"]).capitalize()}</h3>' + ("<ul>" + "".join(f'<li id="x{r["extraction_id"]}">{reading(r)}</li>' for r in fs) + "</ul>" if fs else '<p class="note">No finding is recorded for this parameter.</p>'))

# ---- section 4: evidence, 5 gaps, 6 about --------------------------------------------------------------------
refs = sorted(used, key=lambda r: ((source(r)["fal"] or "~").lower() if source(r) else "~", r)); ev("output", "E7", sources=len(refs))
evl, co1 = [], []
for ref in refs:
    s = source(ref)
    if not s: continue
    where = val("E7", ref, "venue (journal, standard number, report number, publisher or institution)", s["journal_name"] or s["standard_number"] or s["report_number"] or s["publisher"] or s["institution"])
    m = q("E10", "SELECT target_population, study_population, match_grade, mismatch_note FROM evidence_population_match WHERE ref_id=? OR source_ref=?", (ref, ref), nullable=False)
    sc = q("E11", "SELECT text_scope FROM source_scans WHERE ref_id=?", (ref,), nullable=False)
    if not sc: ev("null", "E11", key=ref, why="no scan recorded: reading status printed as stored; no full reading is inferred")
    cited = sorted({f'{secs[p]["canonical_en"]}' for p in EX for r in EX[p] if r["ref_id"] == ref})
    if s["evidence_type"] == "co1": co1.append(ref)
    evl.append(f'<li id="{E(ref)}"><p>{E(s["ad"] or "Author not recorded")} ({E(s["pub_year"] or "n.d.")}). {E(s["pub_title"] or "title not recorded")}{". " + E(where) if where else ""}'
               f'{". " + E(s["edition"]) if s["edition"] else ""}{" " + E(s["doi"]) if s["doi"] else (" " + E(s["url"]) if s["url"] else "")}</p>'
               f'{tr_html("E7", ref, "evidence_sources", "pub_title", ref, s["pub_title"]) if s["pub_title"] else ""}'
               f'<p class="note">{E(ref)}; {E(label(s))}; verification: {E(s["verification_status"] or "not recorded")}{"; SUPERSEDED by " + E(s["superseded_by_ref_id"]) if s["superseded_by_ref_id"] else ""}'
               f'{"; scans: " + E(", ".join(x["text_scope"] or "scope not stated" for x in sc)) if sc else "; no scan recorded"}. Cited on: {E(", ".join(cited))}.</p>'
               + ("<p class='note'>Study population against population served: " + "; ".join(f'{E(x["study_population"] or "not recorded")} against {E(x["target_population"] or "not recorded")}, grade {E(x["match_grade"])}{" (" + E(x["mismatch_note"]) + ")" if x["mismatch_note"] else ""}' for x in m) + "</p>" if m else "") + "</li>")
ev("output", "E9", co1_sources=len(co1), refs=co1)
if not co1: ev("null", "E9", why="no Co-1 source reaches these parameters; the 'none recorded' line prints because the count is zero")
co1h = "<ul>" + "".join(f"<li>{short(r)}: {E(source(r)['pub_title'])}</li>" for r in co1) + "</ul>" if co1 else "<p>No Co-1 source is recorded for these parameters.</p>"
gaps = q("E8", "SELECT gap_id, status, description FROM gaps WHERE resolved_at IS NULL AND (parameter_id IN (%s) OR gap_id IN (SELECT gap_id FROM gaps WHERE lower(description) LIKE '%%ramp%%')) ORDER BY gap_id" % ",".join("?" * len(PARAMS)), PARAMS)
ev("output", "E8", gaps=len(gaps))
def gap_li(g):
    d = g["description"]; i = d.find("PROVISIONAL (pilot exercise")
    prov = d[i:] if i >= 0 else None
    body = (d[:i] if i >= 0 else d)
    return (f'<li><strong>{E(g["gap_id"])}</strong> ({E(g["status"])}): {E(body[:420])}{"…" if len(body) > 420 else ""}' +
            (f'<p class="note"><strong>Provisional disposition.</strong> {E(prov)}</p>' if prov else '<p class="note">No provisional disposition recorded in this exercise.</p>') + "</li>")
if not any("PROVISIONAL (pilot exercise" in g["description"] for g in gaps): ev("null", "E8", why="no gap carries a provisional disposition")

# derived provenance of what this exercise changed on the scratch copy
changed = []
for (t,) in base.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY 1").fetchall():
    cols = {c[1] for c in conn.execute(f'PRAGMA table_info("{t}")')}
    n_new = conn.execute(f'SELECT count(*) FROM "{t}"').fetchone()[0] - base.execute(f'SELECT count(*) FROM "{t}"').fetchone()[0]
    n_touch = 0
    for c in ("created_by_session", "updated_by_session"):
        if c in cols: n_touch = max(n_touch, conn.execute(f'SELECT count(*) FROM "{t}" WHERE "{c}"=?', (A.session,)).fetchone()[0])
    if n_new or n_touch: changed.append((t, n_new, n_touch))
ev("output", "E14", tables_changed=len(changed), detail=changed)
ch_html = ("<ul>" + "".join(f"<li>{E(t)}: {n:+d} rows against the committed database; {m} row(s) stamped by this exercise's session</li>" for t, n, m in changed) + "</ul>") if changed else "<p>No row differs from the committed database.</p>"

NAV = [("s1", "1 Specification"), ("s2", "2 By jurisdiction"), ("s3", "3 Why it matters"), ("s4", "4 Evidence"), ("s5", "5 Gaps"), ("s6", "6 About")]
CSS = """*{box-sizing:border-box}body{margin:0;background:#fff;color:#000;font:16px/1.5 Helvetica,Arial,sans-serif}
a{color:#000;text-decoration:underline}a:focus,summary:focus,button:focus{outline:3px solid #0b57d0;outline-offset:2px}
nav{position:sticky;top:0;background:#fff;border-bottom:1px solid #bbb;padding:0 1rem;z-index:2;display:flex;flex-wrap:nowrap;gap:0 1.25rem;overflow-x:auto;white-space:nowrap}
nav a{font-size:13px;min-height:44px;display:inline-flex;align-items:center;flex:none}
section,.rd,h3[id]{scroll-margin-top:3.25rem}table.m td a{display:inline-block;padding:.15rem 0}
main{max-width:76rem;margin:0 auto;padding:0 1rem 4rem}
h1{font-size:36px;line-height:1.1;margin:1.5rem 0 .5rem;font-weight:700}h2{font-size:24px;font-weight:700;margin:0}h3{font-size:16px;font-weight:700;margin:1.5rem 0 .25rem}
.note,.tag,caption,summary+*.note{font-size:13px;color:#555}.tag{font-weight:700;margin-right:.4rem;color:#555}
.box{border:2px solid #000;padding:.75rem 1rem;margin:1rem 0}
.hero{display:grid;grid-template-columns:repeat(auto-fit,minmax(14rem,1fr));gap:1rem;border-top:4px solid #000;padding-top:1rem}
.hero-i p{margin:.1rem 0}.big{font-size:24px;font-weight:700}.mk{font-weight:700}
section{border-top:4px solid #000;margin-top:2.5rem;padding-top:.75rem;display:grid;grid-template-columns:minmax(0,3fr) minmax(0,9fr);gap:0 1.5rem}
section>h2{grid-column:1}section>.c{grid-column:2;min-width:0}
.row{display:grid;grid-template-columns:minmax(0,3fr) minmax(0,9fr);gap:0 1rem;border-top:1px solid #bbb;padding:.5rem 0}.who{font-size:13px;color:#555}
table.m{width:100%;border-collapse:collapse}table.m caption{text-align:left;padding:.25rem 0 .5rem}
table.m th,table.m td{border-top:1px solid #bbb;padding:.35rem .4rem;text-align:left;vertical-align:top;overflow-wrap:anywhere}
tr.under td{font-size:13px;color:#555;border-top:0;padding-top:0}
details{margin:.5rem 0}summary{cursor:pointer;min-height:44px;display:flex;align-items:center;font-weight:700}
.rd{border-top:1px solid #bbb;padding:.5rem 0}.rd p,li p{margin:.2rem 0}.orig,.en{margin:.3rem 0}
li,p{overflow-wrap:anywhere}ol,ul{padding-left:1.25rem}
@media (max-width:760px){section{grid-template-columns:1fr}section>h2,section>.c{grid-column:1}.row{grid-template-columns:1fr}
table.m td.empty{display:none}table.m thead{position:absolute;left:-9999px}.box{padding:.6rem .75rem}h1{font-size:32px}table.m tr{display:block}table.m th,table.m td{display:block;border:0;padding:.15rem 0}
table.m th[scope=row]{border-top:1px solid #000;padding-top:.5rem;font-size:16px}table.m td[data-label]::before{content:attr(data-label) ": ";font-size:13px;color:#555}}"""
sec = lambda i, title, inner: f'<section id="{i}" aria-labelledby="{i}h"><h2 id="{i}h">{title}</h2><div class="c">{inner}</div></section>'
out = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Ramp, draft pilot</title><style>{CSS}</style></head><body>
<nav aria-label="Sections">{"".join(f'<a href="#{i}">{E(t)}</a>' for i, t in NAV)}</nav><main>
<h1>{E(page["canonical_en"]).capitalize()}</h1><p>{E(page["definition"])}</p>
<div class="box" role="note"><strong>DRAFT, PROVISIONAL.</strong> {"Built from a scratch copy of the database: determinations here were computed on that copy, under assumed answers to questions the owner has not ruled on (stated in section 6), and are not committed." if not CANON else "Built from the committed database."} No accessibility test has been run on this page. This guidebook states what sources say and how well the evidence stands, to prompt the right questions; it is not an authority.</div>
<div class="hero" aria-label="What the stated rule derives">{"".join(hero)}</div>
{sec("s1", "1 Specification", '<p class="note">Who the figure is for, the figure, and its basis. The rule is the guidebook\'s own choice and the adjudication is the author\'s judgment. A marker describes the evidence behind a figure; it is not an endorsement.</p>' + "".join(spec1))}
{sec("s2", "2 By jurisdiction", master_html + "<h3>The readings</h3>" + details)}
{sec("s3", "3 Why it matters", '<p class="note">What the sources found, in their own words, with the reviewed English beside any original in another language.</p>' + "".join(why))}
{sec("s4", "4 Evidence", '<p class="note">Alphabetical by first author. Co-1 evidence is co-primary with T1.</p>' + "<h3>Co-1 evidence</h3>" + co1h + "<ol>" + "".join(evl) + "</ol>")}
{sec("s5", "5 Gaps", '<p class="note">Unresolved gaps that name a ramp, each with the disposition this exercise gave it. A disposition is provisional and closes nothing.</p><ul>' + "".join(gap_li(g) for g in gaps) + "</ul>")}
{sec("s6", "6 About this page", f'''<p>Database schema version {UV}; file sha256 {DBSHA}; canonical file: {"yes" if CANON else "no, a scratch copy"}. Compared against {E(os.path.basename(A.baseline))} sha256 {sha(A.baseline)}.</p>
<h3>What this exercise changed on the scratch copy</h3>{ch_html}
<h3>Assumed answers</h3><p>The owner has not ruled on OD-92, OD-99 or OD-100. The engine copy used here assumes: a value stated by a source that is not verified carries the warning marker; where the sources that state a value carry different marks, the value carries the warning marker if any does, else the floor of the mean of their circles. Where an assumption was used, the determination's own derivation says so. The committed engine refuses such cells.</p>
<h3>Not built here</h3><p>Lens, unit and audience controls; the four comparison figures of OD-63 (T-124); the jurisdiction scope list (no data home); jurisdiction names (the base holds codes only); any accessibility test.</p>
<h3>Event log</h3><p>Every input, query, null, skip, refusal and output of this build is one line of a JSON log kept with the session record.</p>''')}
</main></body></html>"""
with open(A.out, "w", encoding="utf-8") as f: f.write(out)
ev("output", "page", path=A.out, bytes=os.path.getsize(A.out), sha256=sha(A.out))
kinds = {}
for line in open(A.events, encoding="utf-8"): k = json.loads(line)["kind"]; kinds[k] = kinds.get(k, 0) + 1
ev("summary", "page", events_by_kind=kinds)
print("EXAMINED:", sum(len(v) for v in EX.values()), "extractions;", kinds)
