"""Rows changed or written after the first second reading, for a reader who wrote neither. Writes again_1.json (changed) and again_2.json (new)."""
from export import *
F1 = json.load(open(W + "/fix1_ids.json")); ro = json.load(open(W + "/row_ids.json"))
bad = {x["id"] for p in "ABCDEF" for x in json.load(open(f"{W}/read_{p}_out.json"))["rows"] if x["ok"] is not True}
new = {v["extraction_id"] for k, v in ro.items() if re.match(r"[bwf]\.\w+(\.\d+)?$", k) and v.get("extraction_id")}
live = [i for i, in c.execute("select extraction_id from source_value_extractions where retired_at is null order by 1")]
for k, v in (("1", [i for i in live if i in bad]), ("2", [i for i in live if i in new])): json.dump([one(i) for i in v], open(f"{W}/again_{k}.json", "w"), ensure_ascii=False, indent=0); print(k, len(v))
a3 = {x["id"] for p in "12" if os.path.exists(f"{W}/again_{p}_out.json") for x in json.load(open(f"{W}/again_{p}_out.json"))["rows"] if x["ok"] is not True} | {ro[k]["extraction_id"] for k in ("b.sidr2", "w.gls3") if k in ro} | {4827}
v = [i for i in live if i in a3]; json.dump([one(i) for i in v], open(f"{W}/again_3.json", "w"), ensure_ascii=False, indent=0); print(3, len(v))
