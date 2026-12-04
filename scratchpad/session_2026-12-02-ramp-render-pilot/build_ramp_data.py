#!/usr/bin/env python3
"""Ramp page v3, step 1: derive data.json from a read-only database (a pure function of it). Selects, groups, counts and
flags; composes no figure (units convert exactly through dbcore.to_canonical). The page (ramp_page_template.html) reads
this file and does the selection the owner ruled (best practice = the most accommodating figure found, OD-63's four
figures) from the flags set here. Every input, query, null, skip, refusal and output is a line of --events.

  python3 -I build_ramp_data.py --db SCRATCH.db --baseline data/guidebook.db --out DIR --events EVENTS.jsonl \
      --page-term TERM-089 --parameters 3,12,13 --session STEM
"""
import argparse, datetime, hashlib, json, os, re, shutil, sqlite3, sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(REPO, "scripts")); sys.path.insert(0, REPO)
import dbcore  # noqa: E402
from schemas.tier_derivation import band  # noqa: E402

ap = argparse.ArgumentParser()
for a in ("db", "baseline", "out", "events", "page-term", "parameters", "session"): ap.add_argument("--" + a, required=True)
A = ap.parse_args()
if os.path.abspath(A.out).startswith(REPO + os.sep): sys.exit("REFUSED: --out inside the repository")
os.makedirs(A.out, exist_ok=True)

SEQ = [0]
def ev(kind, element, **kw):
    SEQ[0] += 1
    with open(A.events, "a", encoding="utf-8") as f:
        f.write(json.dumps({"seq": SEQ[0], "ts": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "kind": kind, "element": element, **kw}, ensure_ascii=False) + "\n")
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()
def ro(p):
    c = sqlite3.connect(f"file:{p}?mode=ro", uri=True); c.row_factory = sqlite3.Row; c.execute("PRAGMA query_only=1"); return c
conn, base = ro(A.db), ro(A.baseline)
PARAMS = [int(x) for x in A.parameters.split(",")]
DBSHA, UV, CANON = sha(A.db), conn.execute("PRAGMA user_version").fetchone()[0], dbcore.is_canonical(A.db)
ev("input", "E14", db=A.db, db_sha256=DBSHA, user_version=UV, is_canonical=CANON, baseline=A.baseline, baseline_sha256=sha(A.baseline), page_term=A.page_term,
   parameters=PARAMS, session=A.session, out=A.out, parameters_source="command line: term_relations holds no pointer from the page term to its parameters")

def q(element, sql, params=(), nullable=True):
    rows = conn.execute(sql, params).fetchall()
    ev("query", element, sql=" ".join(sql.split())[:200], params=list(params), rows=len(rows))
    if not rows and nullable: ev("null", element, why="query returned no rows", sql=" ".join(sql.split())[:100], params=list(params))
    return rows
_SEEN = set()
def nul(element, key, field):
    if (element, key, field) not in _SEEN:
        _SEEN.add((element, key, field)); ev("null", element, key=key, field=field, why="cell is NULL or blank; sent as absent, not filled")

# ---- units: exact, through the base's own conversion (dbcore.to_canonical) ------------------------------------
UNITS = dbcore.load_units(conn)
LEAD = re.compile(r"^(rise:run ratio|ratio|%|mm|cm|m|in|ft)(?=$|[\s(,;:])")
def canon(r):
    """(kind, canonical float, unit_source) or (None, None, None). A stored unit that is not a base unit but BEGINS with one
    (the stored unit carries prose, defect E5) is read from its leading token and said so."""
    v, u = (r["claimed_value"] or "").strip(), (r["claimed_unit"] or "").strip()
    if not v: return None, None, None
    src, unit = "stored", u
    if u not in UNITS:
        m = LEAD.match(u)
        if not m: return None, None, None
        unit, src = m.group(1), "recovered from the start of the stored unit text"
        if unit == "ratio": unit = "rise:run ratio"  # the bare unit 'ratio' (GAP-321, T-086): read as the base's ratio notation, said so
        if unit not in UNITS: return None, None, None
    kind = UNITS[unit].kind
    c = dbcore.to_canonical(conn, v, unit)
    return (kind, float(c), src, unit) if c is not None else (None, None, None)

# ---- translations ---------------------------------------------------------------------------------------------
def tr(el, key, table, col, rowkey):
    rows = conn.execute("SELECT * FROM translations WHERE source_table=? AND source_column=? AND source_row_key=? AND superseded_by_translation_id IS NULL", (table, col, str(rowkey))).fetchall()
    if not rows: return None, "no translation recorded"
    rev = [r for r in rows if r["status"] == "reviewed"]
    if not rev:
        ev("skip", el, key=key, why=f"translation exists but status is {rows[0]['status']}, not reviewed; not shown (OD-30)"); return None, f"a {rows[0]['status']} translation exists, not reviewed, so it is not shown"
    t = rev[0]; orig, _, why = dbcore.read_cell(conn, table, col, str(rowkey))
    if why or hashlib.sha256(orig.encode()).hexdigest() != t["source_sha256"] and hashlib.sha256(orig.strip().encode()).hexdigest() != t["source_sha256"]:
        ev("refuse", el, key=key, why=why or "original changed after it was translated; translation withheld"); return None, "the original changed after it was translated; withheld"
    return {"en": t["translated_text"], "by": f'{t["translator_kind"]} {t["translator_name"]}', "rev": f'{t["reviewed_by_kind"]} {t["reviewed_by_name"]}', "at": t["reviewed_at"]}, None

# ---- terms, parameters, lenses ---------------------------------------------------------------------------------
page = q("E0", "SELECT term_id, canonical_en, definition FROM terms WHERE term_id=?", (A.page_term,), nullable=False)
if not page: ev("refuse", "E0", why="page term absent"); sys.exit(2)
P = {}
for p in PARAMS:
    r = q("E0", "SELECT p.parameter_id, p.accessibility_direction, p.direction_ref_id, t.canonical_en, t.definition FROM base_parameters p JOIN terms t USING(term_id) WHERE p.parameter_id=?", (p,))
    if r: P[p] = dict(id=p, name=r[0]["canonical_en"], definition=r[0]["definition"], direction=r[0]["accessibility_direction"], direction_ref=r[0]["direction_ref_id"])
    else: ev("refuse", "E0", parameter_id=p, why="parameter absent; section not built")
    if r and not r[0]["direction_ref_id"]: ev("null", "E1", key=f"parameter {p}", field="direction_ref_id", why="direction recorded without a source (history); said on the page")
IDN = {r["identity_code"]: r["display_name"] for r in q("E4", "SELECT identity_code, display_name FROM base_taxonomy_identity")}
ICF = {r["icf_code"]: r["title"] for r in q("E4", "SELECT icf_code, title FROM base_icf")}
NEED = {r["need_code"]: (r["family"] + ": " + re.split(r"[;,]", r["design_obligation"] or "")[0].strip()[:80]) for r in q("E4", "SELECT need_code, family, design_obligation FROM access_needs")}
JKIND = {r["jurisdiction_code"]: r["kind"] for r in q("E4", "SELECT jurisdiction_code, kind FROM base_jurisdictions")}

# ---- sources ---------------------------------------------------------------------------------------------------
TYPE = {"co1": "Co-1, co-primary with T1", "clinical": "Clinical research", "sr_meta": "T2 synthesis", "code": "T6 code", "national_fw": "T5 national framework", "standard_eb": "T4 standard", "grey": "T3 grey"}
SRC = {}
def apa_names(ref):
    rows = q("E7", "SELECT position,last_name,first_name,is_corporate,corporate_name FROM evidence_source_authors WHERE ref_id=? ORDER BY position", (ref,), nullable=False)
    names = []
    for a in rows:
        if a["is_corporate"]: names.append(a["corporate_name"] or "")
        else:
            ini = " ".join(x[0] + "." for x in re.split(r"[\s-]+", (a["first_name"] or "").strip()) if x)
            names.append(f'{a["last_name"]}, {ini}'.strip(", "))
    if not names: nul("E7", ref, "authors"); return "Author not recorded", "~"
    first = (rows[0]["corporate_name"] if rows[0]["is_corporate"] else rows[0]["last_name"]) or "~"
    s = names[0] if len(names) == 1 else (", ".join(names[:-1]) + ", & " + names[-1])
    return s, first
def mark_of(s):
    if s["evidence_type"] == "grey": return "⚠"
    if s["verification_status"] != "VERIFIED": return "⚠"  # ASSUMED (OD-99 Q1 unanswered): a value from a source not verified carries the warning marker
    return band(s["tier"], s["evidence_type"]).value
def source(ref):
    if ref in SRC: return SRC[ref]
    r = q("E7", "SELECT * FROM evidence_sources WHERE ref_id=?", (ref,))
    if not r: ev("refuse", "E7", ref_id=ref, why="source row absent"); SRC[ref] = None; return None
    s = r[0]; authors, first = apa_names(ref)
    where = s["journal_name"] or s["standard_number"] or s["report_number"] or s["publisher"] or s["institution"]
    if not where: nul("E7", ref, "venue")
    t, why = tr("E7", ref, "evidence_sources", "pub_title", ref) if s["pub_title"] else (None, None)
    sc = [x["text_scope"] for x in q("E11", "SELECT text_scope FROM source_scans WHERE ref_id=?", (ref,), nullable=False)]
    if not sc: ev("null", "E11", key=ref, why="no scan recorded; reading status shown as stored, no full reading inferred")
    m = [dict(study=x["study_population"], served=x["target_population"], grade=x["match_grade"], note=x["mismatch_note"]) for x in q("E10", "SELECT study_population,target_population,match_grade,mismatch_note FROM evidence_population_match WHERE ref_id=? OR source_ref=?", (ref, ref), nullable=False)]
    SRC[ref] = dict(ref=ref, authors=authors, first=first, year=s["pub_year"], title=s["pub_title"], title_tr=t, venue=where, edition=s["edition"], doi=s["doi"], url=s["url"],
                    etype=s["evidence_type"], type_label=TYPE.get(s["evidence_type"], s["evidence_type"]), tier=s["tier"], verification=s["verification_status"], superseded_by=s["superseded_by_ref_id"],
                    standard=s["standard_number"], scans=sc, match=m, mark=mark_of(s), jurisdiction=s["jurisdiction"], lang=(s["lang_detected"] or "").lower() or None)
    return SRC[ref]

# ---- readings --------------------------------------------------------------------------------------------------
READ, CONDS, EXCL = [], {}, {}
for p in P:
    for c in q("E12", "SELECT r.from_extraction_id f, r.to_extraction_id t FROM extraction_relations r JOIN source_value_extractions e ON e.extraction_id=r.from_extraction_id WHERE e.parameter_id=? AND r.relation='condition_on'", (p,), nullable=False): CONDS.setdefault(c["f"], []).append(c["t"])
    # an exclusion belongs to the determination it was made for: only a determination that shows a figure (not a pending cell, whose exclusions are every row outside its lens) is reported
    for l in q("E1", "SELECT l.extraction_id, l.exclusion_reason, sp.identity_code i, sp.icf_code f, sp.needs_code n FROM specification_extraction_links l JOIN specifications sp USING(specification_id) WHERE sp.parameter_id=? AND sp.retired_at IS NULL AND sp.state<>'pending' AND l.exclusion_reason IS NOT NULL", (p,), nullable=False):
        EXCL[l["extraction_id"]] = f'for the {l["i"] or l["f"] or l["n"]} determination: {l["exclusion_reason"]}'
BEARS = {}
for e in q("E12", "SELECT r.from_extraction_id f, r.relation, r.to_extraction_id t, r.to_label, r.quote FROM extraction_relations r JOIN source_value_extractions e ON e.extraction_id=r.from_extraction_id WHERE e.parameter_id IN (%s) AND r.relation IN ('insufficient','confirms','exceeds')" % ",".join("?" * len(P)), list(P), nullable=False):
    BEARS.setdefault(e["f"], []).append(dict(rel=e["relation"], to=e["t"], label=e["to_label"], quote=e["quote"]))
LENS = {}
for l in q("E4", "SELECT l.extraction_id, l.identity_code i, l.icf_code f, l.needs_code n FROM extraction_lens_links l JOIN source_value_extractions e USING(extraction_id) WHERE e.parameter_id IN (%s) AND l.retired_at IS NULL" % ",".join("?" * len(P)), list(P)): LENS.setdefault(l["extraction_id"], []).append([l["i"], l["f"], l["n"]])
for p in P:
    for r in q("E2", "SELECT * FROM source_value_extractions WHERE parameter_id=? AND retired_at IS NULL ORDER BY COALESCE(jurisdiction,'~'), extraction_id", (p,)):
        k = r["extraction_id"]; s = source(r["ref_id"])
        c = canon(r)
        tt, why = tr("E3", k, "source_value_extractions", "claim_text", k)
        if r["claim_text"] is None: nul("E3", k, "claim_text")
        loc = [f"{n} {r[col]}" for n, col in (("part", "loc_part"), ("division", "loc_division"), ("section", "loc_section"), ("subsection", "loc_subsection"), ("paragraph", "loc_paragraph"), ("clause", "loc_clause"), ("subclause", "loc_subclause")) if r[col] is not None]
        loc += [str(r[col]) for col in ("source_section", "clause_id", "loc_note") if r[col] is not None]
        if not loc: ev("null", "E3", key=k, field="locator", why="no loc_*, source_section or clause_id: invariant I1 defect")
        # headline eligibility (the engine's own reading: a conditioned claim is a branch, not the headline; owner 2026-10-09: a skim is not publishable)
        why_not = None
        if r["figure_role"] != "claim": why_not = f"role is {r['figure_role']}, not a claim"
        elif r["comparator"] not in (None, "<=", "<", "="): why_not = f"comparator {r['comparator']} is not a maximum"
        elif r["extraction_method"] == "skim": why_not = "skim-graded: not publishable (owner 2026-10-09)"
        elif k in CONDS: why_not = "a branch: it carries a condition edge (not the headline)"
        elif r["echo_of"]: why_not = "an echo of a held figure (adds no independent value)"
        elif s and s["superseded_by"]: why_not = "its source is superseded (C10)"
        elif c[0] is None: why_not = "no figure the base's units can place (unit or value not convertible)"
        if r["figure_role"] == "claim" and why_not: ev("skip", "E1", key=k, field="headline", why=why_not)
        if c[0] and c[2] != "stored": ev("output", "E5", key=k, note=f"unit read from the start of the stored unit text: {c[3]!r} from {r['claimed_unit'][:60]!r}")
        jur_src = r["jurisdiction"] or (s["jurisdiction"] if s else None)
        READ.append(dict(id=k, p=p, jur=jur_src, jur_kind=JKIND.get(jur_src), tier=(s["tier"] if s else None), lang=(((s["lang"] if s else None) if (s and s["lang"] != "en") else None) or ("und" if tt else None)), role=r["figure_role"], ctype=r["claim_type"], comp=r["comparator"], val=r["claimed_value"], unit=r["claimed_unit"], vaw=r["value_as_written"],
                         kind=c[0], canon=c[1], unit_base=(c[3] if c[0] else None), unit_note=(c[2] if c[0] and c[2] != "stored" else None), text=r["claim_text"], tr=tt, tr_note=why if not tt else None,
                         loc="; ".join(loc) or None, status=r["extraction_status"], method=r["extraction_method"], ref=r["ref_id"], branch=k in CONDS, cond_on=CONDS.get(k, []),
                         excl=EXCL.get(k), lens=LENS.get(k, []), headline=why_not is None, why_not=why_not, mark=(s or {}).get("mark"), etype=(s or {}).get("etype"), setting=(r["setting"] or None), bears=BEARS.get(k, []), plain=bool(why_not is None and (r["setting"] or "").strip().lower() in ("", page[0]["canonical_en"].lower(), page[0]["canonical_en"].lower() + "s"))))
ev("output", "E2", readings=len(READ), headline=sum(1 for r in READ if r["headline"]))

# ---- specifications ---------------------------------------------------------------------------------------------
def lens_name(r):
    out = []
    if r["identity_code"]: out.append(f'{r["identity_code"]} {IDN.get(r["identity_code"], "")}')
    if r["icf_code"]: out.append(f'{r["icf_code"]} {ICF.get(r["icf_code"], "")}')
    if r["needs_code"]: out.append(f'{r["needs_code"]} (access need, {NEED.get(r["needs_code"], "")})')
    return "; ".join(out) or "no lens"
SPECS, OLD = [], []
for p in P:
    for s in q("E1", "SELECT * FROM specifications WHERE parameter_id=? AND retired_at IS NULL ORDER BY specification_id", (p,)):
        g = q("E8", "SELECT gap_id, description FROM gaps WHERE gap_id=?", (s["gap_register_id"],)) if s["gap_register_id"] else []
        cv = q("E1", "SELECT status, rationale FROM convergence_assessment WHERE convergence_id=?", (s["convergence_id"],)) if s["convergence_id"] else []
        if not cv: ev("null", "E1", key=f"spec {s['specification_id']}", field="convergence", why="no convergence assessment row: a pending cell has none, and the page says so")
        SPECS.append(dict(id=s["specification_id"], p=p, scale=s["design_scale"], ident=s["identity_code"], icf=s["icf_code"], need=s["needs_code"], who=lens_name(s), state=s["state"], marker=s["marker"], max=s["value_max"], min=s["value_min"], unit=s["value_unit"], notations=json.loads(s["value_notations"] or "[]"),
                          tier_basis=s["tier_basis"], stratum_only=bool(s["regulatory_stratum_only"]), unverified=bool(s["has_unverified_sources"]), proxy=bool(s["rests_on_proxy_inference"]), floor_only=bool(s["code_floor_only"]),
                          present=json.loads(s["confidence_dimensions_present"] or "[]"), absent=json.loads(s["confidence_dimensions_absent"] or "[]"), basis=s["confidence_synthesis_basis"], overturned=s["falsification_condition"],
                          rationale=s["derivation_rationale"], rule=s["rule_version"], sha=s["derivation_sha"][:12], conv=(dict(status=cv[0]["status"], rationale=cv[0]["rationale"]) if cv else None), gap=(g[0]["gap_id"] if g else None), gap_text=(g[0]["description"] if g else None)))
        if s["state"] == "pending": ev("null", "E1", key=f"spec {s['specification_id']}", field="value", why="state is pending: no figure sent (C4)")
    for o in q("E1", "SELECT specification_id, identity_code, icf_code, needs_code, state, value_max, value_unit, retired_at, retirement_reason FROM specifications WHERE parameter_id=? AND retired_at IS NOT NULL ORDER BY specification_id", (p,), nullable=False):
        OLD.append(dict(p=p, ident=o["identity_code"], icf=o["icf_code"], need=o["needs_code"], id=o["specification_id"], state=o["state"], max=o["value_max"], unit=o["value_unit"], at=o["retired_at"], reason=o["retirement_reason"]))

# ---- gaps, changes, sources by citation ------------------------------------------------------------------------
GAPS = []
for g in q("E8", "SELECT gap_id, category, status, description, parameter_id FROM gaps WHERE resolved_at IS NULL AND (parameter_id IN (%s) OR lower(description) LIKE '%%ramp%%') ORDER BY gap_id" % ",".join("?" * len(P)), list(P)):
    d = g["description"]; i = d.find("PROVISIONAL (pilot exercise")
    GAPS.append(dict(id=g["gap_id"], cat=g["category"], status=g["status"], text=(d[:i] if i >= 0 else d), prov=(d[i:] if i >= 0 else None), p=g["parameter_id"]))
    if i < 0: ev("null", "E8", key=g["gap_id"], field="provisional disposition", why="no provisional disposition recorded")
CHANGED = []
for (t,) in base.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY 1").fetchall():
    cols = {c[1] for c in conn.execute(f'PRAGMA table_info("{t}")')}
    n_new = conn.execute(f'SELECT count(*) FROM "{t}"').fetchone()[0] - base.execute(f'SELECT count(*) FROM "{t}"').fetchone()[0]
    n_touch = max([conn.execute(f'SELECT count(*) FROM "{t}" WHERE "{c}"=?', (A.session,)).fetchone()[0] for c in ("created_by_session", "updated_by_session") if c in cols] or [0])
    if n_new or n_touch: CHANGED.append([t, n_new, n_touch])
ev("output", "E14", tables_changed=len(CHANGED), detail=CHANGED)
cited = sorted({r["ref"] for r in READ})
SOURCES = {ref: source(ref) for ref in cited if source(ref)}
for ref, s in SOURCES.items():
    s["cited"] = {str(p): sum(1 for r in READ if r["ref"] == ref and r["p"] == p) for p in P if any(r["ref"] == ref and r["p"] == p for r in READ)}
ev("output", "E7", sources=len(SOURCES))
co1 = [r for r, s in SOURCES.items() if s["etype"] == "co1"]
ev("output", "E9", co1_sources=len(co1), refs=co1)
if not co1: ev("null", "E9", why="no Co-1 source reaches these parameters; the 'none recorded' line prints because the count is zero")

# ---- the pipeline ledger: what each stage holds for these parameters, each number written with the SQL that derives it -----
PIDS = ",".join(str(x) for x in P)
REFS = f"(SELECT DISTINCT ref_id FROM source_value_extractions WHERE parameter_id IN ({PIDS}) AND retired_at IS NULL)"
EXI = f"(SELECT extraction_id FROM source_value_extractions WHERE parameter_id IN ({PIDS}) AND retired_at IS NULL)"
def count(sql):
    if sql.startswith("--"): return None
    try: n = conn.execute(sql).fetchone()[0]
    except Exception as e: ev("refuse", "E16", sql=sql[:160], why=str(e)); return None
    ev("query", "E16", sql=sql[:200], rows=1, value=n)
    if not n: ev("null", "E16", sql=sql[:160], why="count is zero")
    return n
def grouped(sql):
    try: rows = conn.execute(sql).fetchall()
    except Exception as e: ev("refuse", "E16", sql=sql[:160], why=str(e)); return []
    ev("query", "E16", sql=sql[:200], rows=len(rows))
    if not rows: ev("null", "E16", sql=sql[:160], why="no rows")
    return [[("none" if r[0] is None else str(r[0])), r[1]] for r in rows]
def item(label, sql, by=False):
    return dict(label=label, sql=sql, rows=grouped(sql) if by else None, n=None if by else count(sql))
STAGES = [
 dict(id="base", name="Base", what="The vocabulary every other stage points into: the page term, the parameters, their terms, and the lenses.", items=[
   item("Terms the ramp sources' observed phrases were adjudicated to", f"SELECT count(DISTINCT a.term_id) FROM term_adjudications a JOIN observed_terms o USING(observation_id) WHERE o.ref_id IN {REFS} AND a.term_id IS NOT NULL"),
   item("Parameters under determination", f"SELECT count(*) FROM base_parameters WHERE parameter_id IN ({PIDS}) AND status='active'"),
   item("Parameters with a direction recorded, and whether a source backs it", f"SELECT CASE WHEN direction_ref_id IS NULL THEN 'direction, no source (history)' ELSE 'direction with source' END, count(*) FROM base_parameters WHERE parameter_id IN ({PIDS}) AND accessibility_direction IS NOT NULL GROUP BY 1", True)]),
 dict(id="research", name="Research", what="What was searched, screened and mined. This exercise did not search anew: it ran the evidence already held.", items=[
   item("Logged searches that reached these parameters", f"SELECT count(*) FROM search_executions WHERE parameter_id IN ({PIDS})"),
   item("Ramp sources by citation-mining state", f"SELECT citation_mining_status, count(*) FROM evidence_sources WHERE ref_id IN {REFS} GROUP BY 1", True)]),
 dict(id="evidence", name="Evidence", what="What was admitted, its identity and its verification; each source read against the whole parameter catalogue.", items=[
   item("Sources holding a live ramp figure, by verification", f"SELECT verification_status, count(*) FROM evidence_sources WHERE ref_id IN {REFS} GROUP BY 1", True),
   item("Catalogue and targeted scans recorded on those sources, by scope", f"SELECT coalesce(mode,'?')||' / '||coalesce(text_scope,'?'), count(*) FROM source_scans WHERE ref_id IN {REFS} GROUP BY 1", True),
   item("Source-by-parameter readings still owed (v_reading_owed)", f"SELECT count(*) FROM v_reading_owed WHERE ref_id IN {REFS}"),
   item("Reviewed English renderings beside originals (figures)", f"SELECT count(*) FROM translations WHERE source_table='source_value_extractions' AND status='reviewed' AND superseded_by_translation_id IS NULL AND CAST(source_row_key AS INTEGER) IN {EXI}")]),
 dict(id="judgment", name="Judgment", what="What each source asserts for each parameter, whether the reading is sound, and which people or needs it bears on.", items=[
   item("Live figures by role and reading status", f"SELECT figure_role||' / '||extraction_status, count(*) FROM source_value_extractions WHERE parameter_id IN ({PIDS}) AND retired_at IS NULL GROUP BY 1 ORDER BY 2 DESC", True),
   item("Live figures by reading method", f"SELECT extraction_method, count(*) FROM source_value_extractions WHERE parameter_id IN ({PIDS}) AND retired_at IS NULL GROUP BY 1", True),
   item("Live lens links on those figures", f"SELECT count(*) FROM extraction_lens_links WHERE extraction_id IN {EXI} AND retired_at IS NULL"),
   item("Observed phrases on ramp sources, by adjudication outcome", f"SELECT coalesce(a.outcome,'not yet adjudicated'), count(*) FROM observed_terms o LEFT JOIN term_adjudications a USING(observation_id) WHERE o.ref_id IN {REFS} GROUP BY 1", True),
   item("Determination gates open on these parameters", f"SELECT count(*) FROM determination_gates WHERE parameter_id IN ({PIDS}) AND resolved_at IS NULL")]),
 dict(id="synthesis", name="Synthesis", what="What the judgments say together: how figures condition each other, where populations or parameters conflict, and whether the sources converge.", items=[
   item("Edges between ramp figures, by kind", f"SELECT relation, count(*) FROM extraction_relations WHERE from_extraction_id IN {EXI} GROUP BY 1", True),
   item("Convergence assessments behind live determinations", f"SELECT count(DISTINCT convergence_id) FROM specifications WHERE parameter_id IN ({PIDS}) AND retired_at IS NULL AND convergence_id IS NOT NULL"),
   item("Cross-parameter or cross-population connections filed (ramp)", "SELECT count(*) FROM connections WHERE retired_at IS NULL AND lower(description) LIKE '%ramp%'"),
   item("Conflicts mapped on these parameters", f"SELECT count(*) FROM conflicts WHERE parameter_id IN ({PIDS})")]),
 dict(id="specification", name="Specification", what="The determination, computed by the engine and never written: a figure, a marker, the evidence it rests on and what would overturn it.", items=[
   item("Live determinations by state", f"SELECT state, count(*) FROM specifications WHERE parameter_id IN ({PIDS}) AND retired_at IS NULL GROUP BY 1", True),
   item("Retired determinations kept as history", f"SELECT count(*) FROM specifications WHERE parameter_id IN ({PIDS}) AND retired_at IS NOT NULL")]),
 dict(id="render", name="Render", what="This page: read from the database when built, with nothing committed. It selects and formats; the best-practice figure and the four code-body figures are selections from the stored figures, in the recorded direction.", items=[
   item("Figures the page can place on a unit scale (headline-eligible)", "-- derived by this build from the flags in data.json")])]
STAGES[-1]["items"][0]["n"] = sum(1 for r in READ if r["headline"])
STAGES.append(dict(id="audit", name="Adversarial audit", what="A separate read-only critic attacks the run before it is shown. Two critics ran: the first sustained a critical finding (a statute echo given Co-1 strength in the gradient cell) and several high ones, all repaired or the determination retired; the second sustained a bug in this page's own headline selection and six determinations resting on conditions the engine does not read, which were retired. The pipeline allows one recorded pass per batch, so the second is in the session record, not in the table counted below.", items=[
   item("Adversarial passes recorded against this session", f"SELECT count(*) FROM adversarial_passes WHERE subject_session LIKE '%{A.session}%'"),
   item("Determinations retired in this exercise, by reason given (first words)", f"SELECT substr(retirement_reason, 1, 90), count(*) FROM specifications WHERE parameter_id IN ({PIDS}) AND retired_at IS NOT NULL AND created_by_session='{A.session}' GROUP BY 1", True)])); ev("output", "E16", stages=len(STAGES))
for p_ in P:
    ks = [r["kind"] for r in READ if r["p"] == p_ and r["kind"]]
    P[p_]["kind"] = max(set(ks), key=ks.count) if ks else None
    if not ks: ev("null", "E0", key=f"parameter {p_}", field="quantity kind", why="no reading of this parameter could be placed on a unit scale")
WEIGHTS = []
for w in q("E13", "SELECT audience, use_pattern, tier_weights, notes FROM weighting_profile ORDER BY rowid", nullable=False):
    try: tw = json.loads(w["tier_weights"] or "{}")
    except Exception as e: ev("refuse", "E13", why=f"tier_weights unreadable: {e}"); tw = {}
    WEIGHTS.append(dict(audience=w["audience"], use=w["use_pattern"], foreground=tw.get("foreground", []), delta=tw.get("delta"), notes=w["notes"]))
ev("output", "E13", weighting_profiles=len(WEIGHTS))
# synthesis stage: connections that name one of the page's parameters (read as filed; head = first sentence, not_est = the filer's own "Not established" tail)
import re as _re
CONNS = []
for c_ in q("E14", f"SELECT c.con_id, c.connection_type, c.confidence, c.status, c.opus_reviewed, c.description FROM connections c WHERE c.retired_at IS NULL AND c.con_id IN (SELECT con_id FROM connection_targets WHERE parameter_id IN ({PIDS})) ORDER BY c.con_id"):
    tg = q("E14", "SELECT parameter_id, identity_code, extraction_id FROM connection_targets WHERE con_id=?", (c_["con_id"],))
    d_ = c_["description"] or ""; m_ = _re.search(r"(?<=[a-z\)\]'\"])\.\s+(?=[A-Z])", d_); head = d_[:m_.start() + 1] if m_ else d_
    body = d_[len(head):].strip(); ne = ""
    if "Not established:" in body: body, ne = body.split("Not established:", 1); body = body.strip(); ne = ne.strip()
    CONNS.append(dict(id=c_["con_id"], type=c_["connection_type"], conf=c_["confidence"], status=c_["status"], reviewed=bool(c_["opus_reviewed"]), head=head, body=body, not_est=ne,
                      params=sorted({t["parameter_id"] for t in tg if t["parameter_id"] is not None}), pops=sorted({t["identity_code"] for t in tg if t["identity_code"]}), ext=sorted({t["extraction_id"] for t in tg if t["extraction_id"] is not None})))
ev("output", "E14", connections=len(CONNS))
ECON = [dict(id=e_["entry_id"], pillar=e_["pillar"], kind=e_["entry_type"], jur=e_["jurisdiction"], finding=e_["finding"], status=e_["status"]) for e_ in q("E15", "SELECT entry_id, pillar, entry_type, jurisdiction, finding, status FROM economics_entries WHERE (finding LIKE '%ramp%' OR source LIKE '%ramp%') AND status IS NOT NULL")]
ev("output", "E15", economics=len(ECON))
units = {u: dict(kind=r.kind, num=r.factor.numerator, den=r.factor.denominator, form=r.figure_form, system=r.system) for u, r in UNITS.items()}
data = dict(meta=dict(n_countries=sum(1 for v in JKIND.values() if v == "country"), schema=UV, sha=DBSHA, canonical=CANON, baseline_sha=sha(A.baseline), session=A.session, generated=datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d"), changed=CHANGED),
            page=dict(term=A.page_term, name=page[0]["canonical_en"], definition=page[0]["definition"]), params=list(P.values()), specs=SPECS, old=OLD, readings=READ, sources=SOURCES,
            gaps=GAPS, stages=STAGES, weights=WEIGHTS, conns=CONNS, econ=ECON, units=units, lens=dict(identity=IDN, icf=ICF, need=NEED), co1=co1)
out = os.path.join(A.out, "data.json")
_k = {}
for _l in open(A.events, encoding="utf-8"): _x = json.loads(_l)["kind"]; _k[_x] = _k.get(_x, 0) + 1
data["events"] = _k
with open(out, "w", encoding="utf-8") as f: json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
shutil.copy(os.path.join(HERE, "ramp_page_template.html"), os.path.join(A.out, "index.html"))
shutil.copy(os.path.join(HERE, "ramp_report_template.html"), os.path.join(A.out, "build-report.html"))
ev("output", "data", path=out, bytes=os.path.getsize(out), sha256=sha(out), readings=len(READ), sources=len(SOURCES))
ev("output", "page", path=os.path.join(A.out, "index.html"), bytes=os.path.getsize(os.path.join(A.out, "index.html")), sha256=sha(os.path.join(A.out, "index.html")))
kinds = {}
for line in open(A.events, encoding="utf-8"): k = json.loads(line)["kind"]; kinds[k] = kinds.get(k, 0) + 1
ev("summary", "page", events_by_kind=kinds)
print("EXAMINED:", len(READ), "readings;", kinds)
