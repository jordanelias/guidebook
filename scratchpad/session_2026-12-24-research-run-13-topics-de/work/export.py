"""Files for the second readers: every figure and statement of this run and the older ones of REF-00468."""
from lib import *
import sqlite3
c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True); c.row_factory = sqlite3.Row
key = {v.get("extraction_id"): k for k, v in json.load(open(W + "/row_ids.json")).items() if isinstance(v, dict) and v.get("extraction_id") and re.match(r"[awc]\.\w+(\.\d+)?$", k)}
def out(ref, sess=None):
    R_ = []
    for x in c.execute("""select x.*, coalesce((select canonical_en||': '||definition from terms t join base_parameters p using(term_id) where p.parameter_id=x.parameter_id),(select canonical_en||': '||definition from terms t where t.term_id=x.provision_term_id)) subj from source_value_extractions x where ref_id=? and retired_at is null""", (ref,)):
        ln = [f"{(l[0] or l[1] or l[2])} ({l[3]}): {l[4] or ''}" for l in c.execute("select identity_code,icf_code,needs_code,basis,coalesce(basis_reason,basis_text) from extraction_lens_links where extraction_id=? and retired_at is null and identity_code is not null", (x["extraction_id"],))]
        tr = c.execute("select translated_text from translations where source_table='source_value_extractions' and source_row_key=? and superseded_by_translation_id is null", (str(x["extraction_id"]),)).fetchone()
        R_.append({k: v for k, v in dict(id=x["extraction_id"], key=key.get(x["extraction_id"]), measure_or_provision=x["subj"], value=x["claimed_value"], unit=x["claimed_unit"], comparator=x["comparator"], role=x["figure_role"], setting=x["setting"], where=x["source_section"], quote=x["claim_text"], english=tr and tr[0], groups=ln).items() if v is not None})
    return R_
if __name__ == "__main__":
    a = out("REF-00468"); pg = lambda x: int((re.search(r"PDF (?:page|p\.) (\d+)", x["where"]) or [0, 0])[1])
    chap = lambda x: 1 if re.match(r"(Anthropometry.*section )?(3\.|4\.1|4\.3\.[2-5])|Appendix", x["where"]) and not re.match(r"3\.3\.1[456]", x["where"]) else 2
    parts = [[x for x in a if chap(x) == n] for n in (1, 2)] + [out("REF-01194") + out("REF-01195")]
    for n, p in enumerate(parts, 1): json.dump(p, open(f"{W}/review_part_{n}.json", "w"), ensure_ascii=False, indent=0); print(n, len(p))
