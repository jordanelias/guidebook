"""Writes the unread rows for four readers, each with its source's saved texts. Reads unread.json."""
import json, sqlite3, sys
sys.path.insert(0, "scripts/research"); import retrieval_log as rl
W = "scratchpad/session_2026-12-25-repair-run-9-to-13/work/"
c = sqlite3.connect("file:data/guidebook.db?mode=ro", uri=True); c.row_factory = sqlite3.Row
u = json.load(open(W + "unread.json"))
parts = {"A": u["4-can-fr"], "B": u["norway"] + u["5-topics-fr"] + u["7-topics-no"], "C": u["8-sweden"] + u["9-topics-sv"], "D": u["before the routine"], "E": u["E"], "F": u["F"]}
parts = {k: v for k, v in parts.items() if k in "EF"}  # A to D were written before the first migration
for p, ids in parts.items():
    rows = []
    for i in ids:
        x = c.execute("""select x.*, t.canonical_en subj, t.definition d from source_value_extractions x left join base_parameters p using(parameter_id) left join terms t on t.term_id=p.term_id where extraction_id=?""", (i,)).fetchone()
        tr = c.execute("select translated_text from translations where source_table='source_value_extractions' and source_column='claim_text' and source_row_key=? and superseded_by_translation_id is null", (str(i),)).fetchone()
        links = [f"{l['c']} ({l['basis']}): {l['basis_text']}" for l in c.execute("select coalesce(identity_code,icf_code,needs_code) c, basis, basis_text from v_live_lens_links where extraction_id=?", (i,))]
        rel = [dict(r) for r in c.execute("select relation,to_extraction_id,to_label,to_kind from extraction_relations where from_extraction_id=?", (i,))]
        rows.append({k: v for k, v in dict(id=i, ref=x["ref_id"], subject=x["subj"], definition=x["d"], value=x["claimed_value"], unit=x["claimed_unit"], comparator=x["comparator"], as_written=x["value_as_written"], role=x["figure_role"], harm=x["harm_finding"] or None, setting=x["setting"], where=x["source_section"], quote=x["claim_text"], english=tr and tr[0], groups=links, relations=rel, notes=(x["notes"] or "")[:900]).items() if v})
    src = {}
    for r in dict.fromkeys(x["ref"] for x in rows):
        s = c.execute("select pub_title,url,lang_detected from evidence_sources where ref_id=?", (r,)).fetchone()
        a = rl.artefacts_for_source(r, s["url"])
        src[r] = {"title": s[0], "url": s[1], "saved": [str(h.get('path') or h.get('artefact')) for h in a if h.get("exists")][:14]}
    json.dump({"sources": src, "rows": rows}, open(f"{W}read_{p}.json", "w"), ensure_ascii=False, indent=1)
    print(p, len(rows), {k: len(v["saved"]) for k, v in src.items()})
