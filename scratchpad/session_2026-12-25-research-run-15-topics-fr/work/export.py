"""Files for the second readers: every figure and statement of this run and the older ones of REF-01072. export.py [PART ...]; without a part, all are written."""
from lib import *
import sqlite3
c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True); c.row_factory = sqlite3.Row
def one(i):
    x = c.execute("""select x.*, t.canonical_en subj, t.definition d from source_value_extractions x left join base_parameters p using(parameter_id) left join terms t on t.term_id=coalesce(p.term_id,x.provision_term_id) where extraction_id=?""", (i,)).fetchone()
    tr = c.execute("select translated_text from translations where source_table='source_value_extractions' and source_column='claim_text' and source_row_key=? and superseded_by_translation_id is null", (str(i),)).fetchone()
    ln = [f"{l[0]} ({l[1]}): {l[2] or l[3]}" for l in c.execute("select identity_code,basis,basis_reason,basis_text from v_live_lens_links where extraction_id=? and identity_code is not null", (i,))]
    rel = [dict(z) for z in c.execute("select relation,to_extraction_id from extraction_relations where from_extraction_id=?", (i,))]
    return {k: v for k, v in dict(id=i, ref=x["ref_id"], subject=x["subj"], definition=x["d"], value=x["claimed_value"], unit=x["claimed_unit"], comparator=x["comparator"], as_written=x["value_as_written"], role=x["figure_role"], harm=x["harm_finding"] or None, echo_of=x["echo_of"], setting=x["setting"], where=x["source_section"], quote=x["claim_text"], english=tr and tr[0], groups=ln, relations=rel).items() if v}
pg = lambda i: int((re.search(r"PDF p\. (\d+)", c.execute("select source_section from source_value_extractions where extraction_id=?", (i,)).fetchone()[0]) or [0, 30])[1])
if __name__ == "__main__":
    ids = lambda ref: [i for i, in c.execute("select extraction_id from source_value_extractions where ref_id=? and retired_at is null order by 1", (ref,))]
    da = ids("REF-01072"); vo = ids("REF-01207"); cut = {"A": (0, 31), "B": (31, 48), "C": (48, 55), "D": (55, 999)}
    P_ = {k: [i for i in da if a <= pg(i) < b] for k, (a, b) in cut.items()} | {"E": vo[:len(vo) // 2], "F": vo[len(vo) // 2:] + ids("REF-01206")}
    for k, v in P_.items(): json.dump([one(i) for i in v], open(f"{W}/read_{k}.json", "w"), ensure_ascii=False, indent=0); print(k, len(v))
