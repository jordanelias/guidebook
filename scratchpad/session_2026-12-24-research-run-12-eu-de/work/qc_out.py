"""Changed rows back to preliminary, and what the next reader reads: qc_rows.json, translations_for_review_qc.json."""
import sqlite3
from lib import *
r = Run("qc_ids"); q = json.load(open(W + "/qc_ids.json"))
P = lambda: sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
for i, why in ((3958, "its setting now carries note 1"), (3702, "it moved to another parameter"), (3746, "it moved to another parameter"), (3827, "it moved to another parameter"), (3496, "it moved to another parameter"), (3594, "it moved to another parameter")):
    r(f"pre{i}", "amend-extraction", "--extraction-id", i, "--field", "extraction_status", "--value", "preliminary", "--reason", f"Quality control: {why}; to be read again by another instance.")
for i in (3674, 3675):
    r(f"cmp{i}", "amend-extraction", "--extraction-id", i, "--field", "comparator", "--value", "approx", "--reason", "Quality control: the Code says 'about 1500 mm and 1100 mm' (5.2.2(g)), not exactly.")
    r(f"pre{i}", "amend-extraction", "--extraction-id", i, "--field", "extraction_status", "--value", "preliminary", "--reason", "Quality control: its comparator was changed; to be read again by another instance.")
r.end()
new = [v["extraction_id"] for k, v in q.items() if k.startswith("q.") and k.count(".") == 1] + [q["kr19"]["extraction_id"]]
chg = {3674: "comparator = to approx", 3675: "comparator = to approx", 3958: "setting", 3917: "setting", 3947: "setting", 3954: "setting", 3987: "setting", 3455: "setting", 3702: "parameter 139 to 56", 3746: "parameter 140 to 87", 3827: "parameter 138 to 121", 3496: "parameter 137 to 125", 3594: "parameter 137 to 125", 3450: "group links", 3451: "group links", 3452: "group links", 4006: "group links", 3992: "group links"}
c = P(); c.row_factory = sqlite3.Row; out = []
for i in new + list(chg):
    x = c.execute("""SELECT x.*, t.canonical_en name, t.definition de FROM source_value_extractions x LEFT JOIN base_parameters p USING (parameter_id) JOIN terms t ON t.term_id=coalesce(p.term_id, x.provision_term_id) WHERE x.extraction_id=?""", (i,)).fetchone()
    g = [dict(code=a, basis=b, words=w, reason=y) for a, b, w, y in c.execute("select coalesce(identity_code,icf_code,needs_code),basis,basis_text,basis_reason from extraction_lens_links where retired_at is null and extraction_id=?", (i,))]
    en = c.execute("select translated_text from translations where source_table='source_value_extractions' and source_row_key=? and superseded_by_translation_id is null and translated_text is not null", (str(i),)).fetchone()
    out.append(dict(id=i, what="changed: " + chg[i] if i in chg else "new", ref=x["ref_id"], clause=x["loc_clause"], place=x["source_section"], quote=x["claim_text"], parameter_or_provision=x["name"], definition=x["de"], value=x["claimed_value"], unit=x["claimed_unit"], comparator=x["comparator"], role=x["figure_role"], harm=x["harm_finding"], setting=x["setting"], groups=g, english=en and en[0], status=x["extraction_status"]))
json.dump(out, open(W + "/qc_rows.json", "w"), ensure_ascii=False, indent=1)
tr = [dict(translation_id=a, table=t, row=k, original=(c.execute("select claim_text from source_value_extractions where extraction_id=?", (k,)) if t == "source_value_extractions" else c.execute("select pub_title from evidence_sources where ref_id=?", (k,))).fetchone()[0], english=e) for a, t, k, e in c.execute("select translation_id, source_table, source_row_key, translated_text from translations where status='translated' and superseded_by_translation_id is null and created_by_session=? order by 1", (S,))]
json.dump(tr, open(W + "/translations_for_review_qc.json", "w"), ensure_ascii=False, indent=1)
print(len(new), "new", len(chg), "changed", len(tr), "translations", [o["id"] for o in out if o["status"] != "preliminary"], min(new), max(new))
