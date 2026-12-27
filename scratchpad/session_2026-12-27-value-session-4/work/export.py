"""Packets for the second readers, in the shape .claude/agents/second-reader.md gives. export.py NAME ID [ID ...] or NAME A-B ranges."""
from lib import *
import sqlite3
c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True); c.row_factory = sqlite3.Row
def one(i):
    x = c.execute("select x.*, t.canonical_en subj, t.definition d from source_value_extractions x left join base_parameters p using(parameter_id) left join terms t on t.term_id=coalesce(p.term_id,x.provision_term_id) where extraction_id=?", (i,)).fetchone()
    tr = c.execute("select translated_text from translations where source_table='source_value_extractions' and source_column='claim_text' and source_row_key=? and superseded_by_translation_id is null", (str(i),)).fetchone()
    ln = [f"{l[0] or l[1] or l[2]} ({l[3]}): '{l[4]}'" + (f" -- {l[5]}" if l[5] else "") + (f" [source that joins group and measure: {l[6]}]" if l[6] else "") for l in c.execute("select identity_code,icf_code,needs_code,basis,basis_text,basis_reason,connection_ref_id from v_live_lens_links where extraction_id=? order by link_id", (i,))]
    rel = [dict(z) for z in c.execute("select relation,to_extraction_id,to_label,stated,quote from extraction_relations where from_extraction_id=?", (i,))]
    return dict(id=i, ref=x["ref_id"], subject=x["subj"], definition=x["d"], **{k: x[k] for k in ("claimed_value", "claimed_unit", "value_as_written", "comparator", "figure_role", "setting")}, quote=x["claim_text"], where=x["source_section"], english=tr and tr[0], groups=ln, relations=rel, **{k: x[k] for k in ("echo_of", "root_type", "root_ref_id", "measurement_paradigm", "device_class", "harm_finding")})
if __name__ == "__main__":
    ids = [i for a in sys.argv[2:] for i in (range(int(a.split("-")[0]), int(a.split("-")[1]) + 1) if "-" in a else [int(a)])]
    ids = [i for i in ids if c.execute("select 1 from source_value_extractions where extraction_id=? and retired_at is null", (i,)).fetchone()]
    json.dump({"rows": [one(i) for i in ids]}, open(f"{W}/{sys.argv[1]}.json", "w"), ensure_ascii=False, indent=0); print(sys.argv[1], len(ids))
