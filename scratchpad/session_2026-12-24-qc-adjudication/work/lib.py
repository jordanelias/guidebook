"""Corrections of this session on the scratch copy (GUIDEBOOK_DB_PATH). Each step has a key and is kept in done.json when it succeeds, so a script can run again."""
import json, os, re, sqlite3, subprocess, sys
W = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(W + "/../../.."); S = "session_2026-12-24-qc-adjudication"; DB = os.environ["GUIDEBOOK_DB_PATH"]
assert os.path.abspath(DB) != R + "/data/guidebook.db"
ME = "claude-opus-5-6"; D = json.load(open(W + "/done.json")) if os.path.exists(W + "/done.json") else {}; FAILS = []
def save(): json.dump(D, open(W + "/done.json", "w"), ensure_ascii=False, indent=0)
def q(sql, *a):
    c = sqlite3.connect(f"file:{DB}?mode=ro", uri=True); c.row_factory = sqlite3.Row; r = [dict(x) for x in c.execute(sql, a)]; c.close(); return r
def db(key, *a):
    if key in D: return D[key]
    p = subprocess.run([sys.executable, "scripts/db.py", *map(str, a), "--session", S], cwd=R, capture_output=True, text=True)
    if p.returncode:
        t = (p.stderr or p.stdout).strip(); FAILS.append(key); print("FAIL", key, "|", t[max(t.find("REFUSING"), 0):][:700], "\n"); return None
    m = re.search(r"\{.*\}", p.stdout, re.S); D[key] = json.loads(m.group(0)) if m else {}; save(); return D[key]
eid = lambda d: d and (d.get("extraction_id") or d.get("id"))
KIND = lambda code: "--needs" if code.startswith("A-") else "--icf" if re.fullmatch(r"[bds]\d+", code) else "--identity"
def link(key, x, code, basis, text, reason=None, conn=None):
    a = ["add-lens-link", "--extraction-id", x, KIND(code), code, "--basis", basis, "--basis-text", text]
    if reason: a += ["--basis-reason", reason]
    if conn: a += ["--connection-ref", conn]
    return db(key, *a)
def unlink(x, code, reason):
    for l in q("select link_id from extraction_lens_links where extraction_id=? and retired_at is null and ? in (identity_code,icf_code,needs_code)", x, code):
        db(f"unlink{l['link_id']}", "retire-lens-link", "--link-id", l["link_id"], "--reason", reason)
def translate(key, x, en, carried=None):
    t = db(key + ".tr", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", x, "--target-language", "EN", "--stage", "judgment", "--text", en, "--translator-kind", "model", "--translator-name", ME)
    if t and carried:
        db(key + ".rv", "review-translation", "--translation-id", t.get("translation_id") or t.get("id"), "--verdict", "reviewed", "--reviewer-kind", "model", "--reviewer-name", ME + " (independent reviewing instance)", "--reason", f"The original and the English are unchanged from translation {carried}, which that instance reviewed; carried to the row that replaces its row.")
def links_of(x):
    return [(l["identity_code"] or l["icf_code"] or l["needs_code"], l["basis"], l["basis_text"], l["basis_reason"], l["connection_ref_id"]) for l in q("select * from extraction_lens_links where extraction_id=? and retired_at is null order by link_id", x)]
def rels_of(x): return q("select * from extraction_relations where from_extraction_id=? order by relation_id", x)
LOC = [f"loc_{k}{e}" for k in ("division", "part", "section", "subsection", "paragraph", "clause", "subclause") for e in ("", "_end")] + ["locator_scheme", "loc_note"]
def add(key, row, links, en=None, rels=(), carried=None):
    """row: columns of source_value_extractions. links: (code, basis, text[, reason, connection]). rels: relation rows, or ()."""
    a = ["add-extraction"]
    if row.get("clause_id"): row = {k: v for k, v in row.items() if k not in LOC and k != "source_section"}
    for c in ["ref_id", "parameter_id", "provision_term_id", "claim_type", "claimed_value", "claimed_unit", "value_as_written", "claim_text", "source_section", "jurisdiction", "setting", "extraction_method", "extraction_status", "root_id", "root_type", "root_ref_id", "echo_of", "measurement_paradigm", "device_class", "root_population_note", "root_classification_basis", "file_anchor", "clause_id", "figure_role", "comparator", "verbatim_exempt"] + LOC:
        if row.get(c) is not None and not (c == "extraction_status" and row.get("provision_term_id")): a += ["--" + c.replace("_", "-"), row[c]]
    if row.get("contested"): a += ["--contested", 1]
    if row.get("harm_finding"): a.append("--harm-finding")
    head = links[0]; same = [l for l in links if tuple(l[1:]) == tuple(head[1:])]
    for l in same: a += [KIND(l[0]), l[0]]
    a += ["--lens-basis", head[1], "--lens-basis-text", head[2]]
    if len(head) > 3 and head[3]: a += ["--lens-basis-reason", head[3]]
    if len(head) > 4 and head[4]: a += ["--lens-connection-ref", head[4]]
    if not rels: a += ["--relation", "none"]
    kinds = any(r.get("input_role") for r in rels)
    for r in rels:
        a += ["--relation", r["relation"], "--to-extraction", r.get("to_extraction_id") or "-", "--to-label", r.get("to_label") or "-", "--to-kind", r.get("to_kind") or "-", "--stated", r["stated"], "--quote", r["quote"]]
        if kinds: a += ["--input-role", r.get("input_role") or "-"]
    x = eid(db(key, *a))
    if x is None: return None
    for l in links:
        if l not in same: link(f"{key}+{l[0]}", x, *l)
    if en: translate(key, x, en, carried)
    return x
def clone(old, reason, en=None, links=None, drop=(), more=(), rels=None, **ch):
    """Retire a figure and write it again with what `ch` changes; figures resting on it are written again too, resting on the new one."""
    key = f"re{old}"; o = q("select * from source_value_extractions where extraction_id=?", old)[0]
    if o["retired_at"] and key not in D: print("already retired", old); return None
    row = {**o, **ch}
    if "source_section" in ch or any(k in ch for k in LOC): row["clause_id"] = ch.get("clause_id")
    m = re.search(r"\[VERBATIM-EXEMPT: (.*?)\](?: \(page renders| \|\||$)", o["notes"] or "", re.S)
    if m and "verbatim_exempt" not in ch: row["verbatim_exempt"] = m.group(1)
    t = None
    if en is None and row["claim_text"] == o["claim_text"]:
        t = q("select translation_id,translated_text from translations where source_table='source_value_extractions' and source_column='claim_text' and source_row_key=? and superseded_by_translation_id is null", str(old))
        en = t[0]["translated_text"] if t else None
    ls = [l for l in (links if links is not None else links_of(old)) if l[0] not in drop] + list(more)
    if any(k in D for k in (key,)) is False and rels is None: rels = rels_of(old)
    x = add(key, row, ls, en, rels or (), carried=t[0]["translation_id"] if t else None)
    if x is None: return None
    for d in q("select distinct r.from_extraction_id f from extraction_relations r join source_value_extractions f on f.extraction_id=r.from_extraction_id where r.to_extraction_id=? and f.retired_at is null", old):
        if d["f"] == x: continue
        clone(d["f"], f"It rested on extraction {old}, corrected and written again as {x}; written again on that row.", rels=[{**r, "to_extraction_id": x if r["to_extraction_id"] == old else r["to_extraction_id"]} for r in rels_of(d["f"])])
    db(f"ret{old}", "retire-extraction", "--extraction-id", old, "--reason", f"{reason} Written again as extraction {x}.")
    return x
def retire(x, reason): db(f"ret{x}", "retire-extraction", "--extraction-id", x, "--reason", reason)
def retranslate(tid, en, why):
    t = q("select * from translations where translation_id=?", tid)[0]
    db(f"tr{tid}", "record-translation", "--source-table", t["source_table"], "--source-column", t["source_column"], "--source-row-id", t["source_row_key"], "--target-language", "EN", "--stage", "judgment", "--text", en, "--translator-kind", "model", "--translator-name", ME, "--supersedes", tid)
def hand(issue, table, pk, row, col, after, reason):
    """One cell, by hand, logged. Never a tier, an identifier, a vocabulary value, a finding, or a bibliographic fact not in something fetched."""
    c = sqlite3.connect(DB); c.execute("pragma foreign_keys=on"); cols = [r[1] for r in c.execute(f'pragma table_info("{table}")')]
    got = c.execute(f'select "{col}" from "{table}" where "{pk}"=?', (row,)).fetchone()
    if got is None: raise SystemExit(f"no row {table} {row}")
    b = got[0]
    if b == after: return
    now = c.execute("select strftime('%Y-%m-%d %H:%M','now')").fetchone()[0]; st = f'UPDATE "{table}" SET "{col}"=?' + (', "updated_at"=?, "updated_by_session"=?' if "updated_at" in cols else "") + f' WHERE "{pk}"={row!r}'
    c.execute(f'UPDATE "{table}" SET "{col}"=?' + (', "updated_at"=?, "updated_by_session"=?' if "updated_at" in cols else "") + f' WHERE "{pk}"=?', ((after, now, S, row) if "updated_at" in cols else (after, row)))
    a = c.execute(f'select "{col}" from "{table}" where "{pk}"=?', (row,)).fetchone()[0]; c.commit(); c.close()
    open(f"{R}/scratchpad/{S}/spot-repairs.jsonl", "a").write(json.dumps(dict(issue_key=issue, model=ME, table=table, row_key=str(row), column=col, before=b, after=a, statement=st, reason=reason, recheck=f"read back as {a!r}"), ensure_ascii=False) + "\n")
def issue(key, tool, message, command=None, held_back=None):
    p = f"{R}/scratchpad/{S}/issues.jsonl"
    if os.path.exists(p) and any(json.loads(l)["issue_key"] == key for l in open(p)): return
    import datetime
    open(p, "a").write(json.dumps(dict(issue_key=key, ts=datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S"), session=S, tool=tool, message=message, command=command, held_back=held_back), ensure_ascii=False) + "\n")
