"""Rows changed or written after the first second reading, for a reader who wrote neither. Writes again_1.json and again_2.json."""
from export import *
F1 = json.load(open(W + "/fix1_ids.json")); ro = json.load(open(W + "/row_ids.json"))
chg = {int(k[1:]) for k in F1 if re.fullmatch(r"s\d+", k)} | {ro[k]["extraction_id"] for k in ("p.alm", "p.sgr.2", "p.lal", "d.cog", "g.glb", "d.stt", "p.scl")}
new = {v["extraction_id"] for k, v in ro.items() if re.match(r"[qeh]\.\w+(\.\d+)?$", k) and v.get("extraction_id")}
ids = [i for i, in c.execute("select extraction_id from source_value_extractions where retired_at is null order by 1") if i in chg | new]
h = [i for i in ids if i in chg]; n = [i for i in ids if i in new]
for k, v in (("1", h), ("2", n)): json.dump([one(i) for i in v], open(f"{W}/again_{k}.json", "w"), ensure_ascii=False, indent=0); print(k, len(v))
